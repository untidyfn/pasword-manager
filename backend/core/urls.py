from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from users.views import (
    RegisterView, LoginView, LogoutView, 
    CookieRefreshView, MeView, ChangePasswordView,
    WebAuthnRegistrationOptionsView, WebAuthnRegistrationVerificationView,
    WebAuthnLoginOptionsView, WebAuthnLoginVerificationView,
    WebAuthnStatusView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/register/', RegisterView.as_view(), name='register'),
    path('api/auth/login/', LoginView.as_view(), name='login'),
    path('api/auth/logout/', LogoutView.as_view(), name='logout'),
    path('api/auth/refresh/', CookieRefreshView.as_view(), name='cookie_refresh'),
    path('api/auth/me/', MeView.as_view(), name='me'),
    path('api/auth/change-password/', ChangePasswordView.as_view(), name='change_password'),
    path('api/auth/webauthn/register/options/', WebAuthnRegistrationOptionsView.as_view(), name='webauthn_options'),
    path('api/auth/webauthn/register/verify/', WebAuthnRegistrationVerificationView.as_view(), name='webauthn_verify'),
    path('api/auth/webauthn/login/options/', WebAuthnLoginOptionsView.as_view(), name='webauthn_login_options'),
    path('api/auth/webauthn/login/verify/', WebAuthnLoginVerificationView.as_view(), name='webauthn_login_verify'),
    path('api/auth/webauthn/status/', WebAuthnStatusView.as_view(), name='webauthn_status')
]