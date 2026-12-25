import json
import base64
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.conf import settings
from .serializers import RegisterSerializer, ChangePasswordSerializer
from webauthn import (
    generate_registration_options,
    verify_registration_response,
    generate_authentication_options,
    verify_authentication_response,
)
from webauthn.helpers import bytes_to_base64url, options_to_json, base64url_to_bytes
# Make sure the webauthn version is 2.0+
from webauthn.helpers.exceptions import InvalidRegistrationResponse, InvalidAuthenticationResponse
from .models import WebAuthnCredential

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User created successfully."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        login = request.data.get('login')
        password = request.data.get('password')
        remember = request.data.get('remember', False)

        user = authenticate(request, username=login, password=password)

        if user is None:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        response_data = {
            "access_token": str(refresh.access_token),
            "refresh_token": str(refresh), 
        }
        
        response = Response(response_data, status=status.HTTP_200_OK)

        if remember:
            response.set_cookie(
                key='refresh_token',
                value=str(refresh),
                httponly=True,
                secure=not settings.DEBUG,
                samesite='Strict',
                max_age=604800,
            )
            
        return response
class LogoutView(APIView):
    permission_classes = [AllowAny] 

    def post(self, request):
        response = Response({"message": "Logged out successfully."}, status=status.HTTP_200_OK)
        
        response.delete_cookie('refresh_token')
        
        try:
            refresh_token = request.COOKIES.get('refresh_token')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
        except Exception:
            pass 
            
        return response
class CookieRefreshView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')
        
        if not refresh_token:
            return Response({"error": "No refresh token found."}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            token = RefreshToken(refresh_token)
            return Response({"access_token": str(token.access_token)}, status=status.HTTP_200_OK)
        except Exception:
            return Response({"error": "Invalid or expired refresh token."}, status=status.HTTP_401_UNAUTHORIZED)
class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'date_joined': user.date_joined,
        }, status=status.HTTP_200_OK)
class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        user.set_password(serializer.validated_data['new_password'])
        user.save()

        return Response({"message": "Password changed successfully."}, status=status.HTTP_200_OK)
class WebAuthnRegistrationOptionsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        
        # Generate the cryptographic challenge and options
        options = generate_registration_options(
            rp_id=settings.WEBAUTHN_RP_ID,
            rp_name=settings.WEBAUTHN_RP_NAME,
            user_id=str(user.id),
            user_name=user.username,
        )

        # Store the challenge in the session to verify it later.
        challenge_b64 = base64.urlsafe_b64encode(options.challenge).decode('utf-8')
        request.session['webauthn_challenge'] = challenge_b64

        return Response(json.loads(options_to_json(options)))
class WebAuthnRegistrationVerificationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Retrieve the challenge stored in session
        challenge_b64 = request.session.get('webauthn_challenge')
        if not challenge_b64:
            return Response({"error": "No registration challenge found. Please start over."}, status=400)

        challenge = base64.urlsafe_b64decode(challenge_b64)

        try:
            # Verify the response from the user's hardware (FaceID/YubiKey)
            credential = verify_registration_response(
                credential=request.data,
                expected_challenge=challenge,
                expected_rp_id=settings.WEBAUTHN_RP_ID,
                expected_origin=settings.WEBAUTHN_ORIGIN,
            )
        except InvalidRegistrationResponse as e:
            return Response({"error": f"Verification failed: {str(e)}"}, status=400)

        WebAuthnCredential.objects.create(
            user=request.user,
            credential_id=bytes_to_base64url(credential.credential_id),
            public_key=bytes_to_base64url(credential.public_key),
            sign_count=credential.sign_count,
        )

        # Clear the challenge from the session (One-time use only)
        del request.session['webauthn_challenge']

        return Response({"message": "Biometric credential registered successfully."}, status=201)
class WebAuthnLoginOptionsView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        if not username:
            return Response({"error": "Username is required."}, status=400)
        try:
            user = User.objects.get(username=username)
            credentials = WebAuthnCredential.objects.filter(user=user)
        except User.DoesNotExist:
            return Response({"error": "Invalid credentials."}, status=401)

        if not credentials.exists():
            return Response({"error": "No biometric keys registered for this user."}, status=400)

        allowed_credentials = [
            {
                "id": base64url_to_bytes(cred.credential_id),
                "type": "public-key",
            }
            for cred in credentials
        ]

        # Generate the authentication challenge
        options = generate_authentication_options(
            rp_id=settings.WEBAUTHN_RP_ID,
            user_verification="preferred",
            allowed_credentials=allowed_credentials,
        )

        # Store challenge in session
        challenge_b64 = base64.urlsafe_b64encode(options.challenge).decode('utf-8')
        request.session['webauthn_login_challenge'] = challenge_b64

        return Response(json.loads(options_to_json(options)))
class WebAuthnLoginVerificationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        challenge_b64 = request.session.get('webauthn_login_challenge')
        if not challenge_b64:
            return Response({"error": "No login challenge found."}, status=400)

        challenge = base64.urlsafe_b64decode(challenge_b64)

        try:
            # Verify the assertion from the user's hardware
            authentication = verify_authentication_response(
                credential=request.data,
                expected_challenge=challenge,
                expected_rp_id=settings.WEBAUTHN_RP_ID,
                expected_origin=settings.WEBAUTHN_ORIGIN,
            )
        except InvalidAuthenticationResponse as e:
            return Response({"error": f"Verification failed: {str(e)}"}, status=400)

        # Find the credential in the database
        credential_id = bytes_to_base64url(authentication.credential_id)
        try:
            db_credential = WebAuthnCredential.objects.get(credential_id=credential_id)
        except WebAuthnCredential.DoesNotExist:
            return Response({"error": "Credential not found."}, status=400)

        # Update the sign count to prevent replay attacks
        db_credential.sign_count = authentication.new_sign_count
        db_credential.save()

        # Generate JWT tokens for the user
        user = db_credential.user
        refresh = RefreshToken.for_user(user)

        # Clear the challenge
        del request.session['webauthn_login_challenge']

        return Response({
            "access_token": str(refresh.access_token),
            "refresh_token": str(refresh),
        }, status=200)
class WebAuthnStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        has_credential = WebAuthnCredential.objects.filter(user=request.user).exists()
        return Response({"has_credential": has_credential})