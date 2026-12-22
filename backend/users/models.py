from django.db import models
from django.contrib.auth.models import User

class WebAuthnCredential(models.Model):
    user = models.ForeignKey(
        User, 
        verbose_name='user', 
        on_delete=models.CASCADE, 
        related_name='webauthn_credentials'
    )
    
    credential_id = models.TextField(verbose_name='credential id') 
    public_key = models.TextField(verbose_name='public key') 
    
    sign_count = models.IntegerField(verbose_name='sign count', default=0)

    class Meta:
        verbose_name = 'WebAuthn Credential'
        verbose_name_plural = 'WebAuthn Credentials'

    def __str__(self):
        return f"WebAuthn key for {self.user.username}"