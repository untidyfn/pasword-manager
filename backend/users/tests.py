from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User

class RegisterViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/auth/register/'

    def test_register_user_success(self):
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'strongpassword123',
            'password_confirm': 'strongpassword123'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(username='testuser').exists())

    def test_register_duplicate_email(self):
        User.objects.create_user(username='existing', email='test@example.com', password='password123')
        
        data = {
            'username': 'newuser',
            'email': 'test@example.com',
            'password': 'strongpassword123',
            'password_confirm': 'strongpassword123'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, 400)