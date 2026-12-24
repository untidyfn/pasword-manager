import base64
from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from unittest.mock import patch, MagicMock
from .models import WebAuthnCredential

class RegisterViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/auth/register/'

    def test_register_user_success(self):
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'Strongpassword123!',
            'password_confirm': 'Strongpassword123!'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(username='testuser').exists())

    def test_register_duplicate_email(self):
        User.objects.create_user(username='existing', email='test@example.com', password='password123')
        
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'Strongpassword123!',
            'password_confirm': 'Strongpassword123!'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 400)

class LoginViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/auth/login/'
        self.user = User.objects.create_user(
            username='testuser', 
            email='test@example.com', 
            password='Strongpassword123!'
        )

    def test_login_success(self):
        data = {
            'login': 'testuser',
            'password': 'Strongpassword123!'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('access_token', response.data)
        self.assertIn('refresh_token', response.data)

    def test_login_invalid_credentials(self):
        data = {
            'login': 'testuser',
            'password': 'Wrongpassword123!'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.data['error'], 'Invalid credentials')

class CookieAuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='cookieuser', password='Strongpassword123!')
        self.login_url = '/api/auth/login/'
        self.logout_url = '/api/auth/logout/'
        self.refresh_url = '/api/auth/refresh/'

    def test_login_sets_cookie_when_remember_is_true(self):
        data = {'login': 'cookieuser', 'password': 'Strongpassword123!', 'remember': True}
        response = self.client.post(self.login_url, data, format='json')
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('refresh_token', response.cookies)
        self.assertTrue(response.cookies['refresh_token']['httponly'])

    def test_logout_clears_cookie(self):
        login_data = {'login': 'cookieuser', 'password': 'Strongpassword123!', 'remember': True}
        login_response = self.client.post(self.login_url, login_data, format='json')

        logout_response = self.client.post(self.logout_url)
        self.assertEqual(logout_response.status_code, 200)
        
        self.assertIn('refresh_token', logout_response.cookies)
        self.assertEqual(logout_response.cookies['refresh_token']['max-age'], 0)

    def test_refresh_works_with_cookie(self):
        login_data = {'login': 'cookieuser', 'password': 'Strongpassword123!', 'remember': True}
        self.client.post(self.login_url, login_data, format='json')
        
        refresh_response = self.client.post(self.refresh_url)
        
        self.assertEqual(refresh_response.status_code, 200)
        self.assertIn('access_token', refresh_response.data)

class MeViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='meuser', 
            email='me@example.com', 
            password='strongpassword123'
        )
        self.url = '/api/auth/me/'

    def test_unauthenticated_returns_401(self):
        # We do NOT authenticate the client. It should fail.
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 401)

    def test_authenticated_returns_profile(self):
        # force_authenticate bypasses the JWT check for testing purposes
        self.client.force_authenticate(user=self.user)
        
        response = self.client.get(self.url)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['username'], 'meuser')
        self.assertEqual(response.data['email'], 'me@example.com')
        self.assertIn('id', response.data)
        self.assertIn('date_joined', response.data)

class ChangePasswordViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='pwuser', password='oldpassword123')
        self.client.force_authenticate(user=self.user)
        self.url = '/api/auth/change-password/'

    def test_change_password_success(self):
        data = {
            'old_password': 'oldpassword123',
            'new_password': 'newpassword456',
            'new_password_confirm': 'newpassword456'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('newpassword456'))

    def test_wrong_old_password(self):
        data = {
            'old_password': 'wrongpassword',
            'new_password': 'newpassword456',
            'new_password_confirm': 'newpassword456'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_mismatched_new_passwords(self):
        data = {
            'old_password': 'oldpassword123',
            'new_password': 'newpassword456',
            'new_password_confirm': 'differentpassword789'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)

    def test_unauthenticated_returns_401(self):
        self.client.force_authenticate(user=None)
        data = {
            'old_password': 'oldpassword123',
            'new_password': 'newpassword456',
            'new_password_confirm': 'newpassword456'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 401)

class WebAuthnRegistrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='webauthnuser', password='strongpassword123')
        self.client.force_authenticate(user=self.user)

    @patch('users.views.generate_registration_options')
    def test_options_endpoint_returns_challenge(self, mock_generate):
        # Mock the library to return fake options
        mock_options = MagicMock()
        mock_options.challenge = b'fake_challenge_bytes'
        mock_generate.return_value = mock_options
        
        with patch('users.views.options_to_json', return_value='{"challenge": "fake"}'):
            response = self.client.post('/api/auth/webauthn/register/options/')
            
        self.assertEqual(response.status_code, 200)
        self.assertIn('webauthn_challenge', self.client.session)

    @patch('users.views.verify_registration_response')
    def test_verify_endpoint_saves_credential(self, mock_verify):
        # Set up the session challenge manually
        session = self.client.session
        challenge_b64 = base64.urlsafe_b64encode(b'fake_challenge_bytes').decode('utf-8')
        session['webauthn_challenge'] = challenge_b64
        session.save()

        # Mock the verification result
        mock_credential = MagicMock()
        mock_credential.credential_id = b'fake_credential_id'
        mock_credential.public_key = b'fake_public_key'
        mock_credential.sign_count = 0
        mock_verify.return_value = mock_credential

        # Send the fake client response
        response = self.client.post('/api/auth/webauthn/register/verify/', {
            "id": "fake_id",
            "rawId": "fake_raw_id",
            "response": {}
        }, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertTrue(WebAuthnCredential.objects.filter(user=self.user).exists())
        
        # Ensure challenge was cleared
        self.assertNotIn('webauthn_challenge', self.client.session)

class WebAuthnLoginTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='webauthnuser', password='strongpassword123')
        
        # Create a fake credential in the DB
        self.credential = WebAuthnCredential.objects.create(
            user=self.user,
            credential_id=base64.urlsafe_b64encode(b'fake_credential_id').decode('utf-8').rstrip('='),
            public_key='fake_public_key',
            sign_count=0,
        )
        self.options_url = '/api/auth/webauthn/login/options/'
        self.verify_url = '/api/auth/webauthn/login/verify/'

    @patch('users.views.generate_authentication_options')
    def test_login_options_returns_challenge(self, mock_generate):
        mock_options = MagicMock()
        mock_options.challenge = b'fake_login_challenge'
        mock_generate.return_value = mock_options
        
        with patch('users.views.options_to_json', return_value='{"challenge": "fake"}'):
            response = self.client.post(self.options_url, {"username": "webauthnuser"}, format='json')
            
        self.assertEqual(response.status_code, 200)
        self.assertIn('webauthn_login_challenge', self.client.session)

    @patch('users.views.verify_authentication_response')
    def test_login_verify_returns_tokens(self, mock_verify):
        # Set up session challenge
        session = self.client.session
        challenge_b64 = base64.urlsafe_b64encode(b'fake_login_challenge').decode('utf-8')
        session['webauthn_login_challenge'] = challenge_b64
        session.save()

        # Mock the verification result
        mock_auth = MagicMock()
        mock_auth.credential_id = b'fake_credential_id' 
        mock_auth.new_sign_count = 1
        mock_verify.return_value = mock_auth

        # Send the fake client response
        response = self.client.post(self.verify_url, {
            "id": "fake_id",
            "rawId": "fake_raw_id",
            "response": {}
        }, format='json')

        self.assertEqual(response.status_code, 200)
        self.assertIn('access_token', response.data)
        
        # Verify sign count was updated in DB
        self.credential.refresh_from_db()
        self.assertEqual(self.credential.sign_count, 1)