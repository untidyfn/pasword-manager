import re
from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=12)
    password_confirm = serializers.CharField(write_only=True, min_length=12)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password_confirm')

    def validate_username(self, value):
        """Check that username is not just whitespace (matches JS .trim())"""
        if not value or not value.strip():
            raise serializers.ValidationError("Username is required.")
        return value

    def validate_email(self, value):
        """Check email format and uniqueness"""
        if not value or not value.strip():
            raise serializers.ValidationError("Email is required.")
        
        if not re.match(r'\S+@\S+\.\S+', value):
            raise serializers.ValidationError("Please enter a valid email address.")
            
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_password(self, value):
        """Check password complexity rules"""
        if not value:
            raise serializers.ValidationError("Password is required.")
        if len(value) < 12:
            raise serializers.ValidationError("Password must be at least 12 characters.")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Password must have at least 1 capital letter.")
        if not re.search(r'[0-9]', value):
            raise serializers.ValidationError("Password must be at least 1 number.")
        if not re.search(r'[!@#$%^&*]', value):
            raise serializers.ValidationError("Password must be at least 1 special symbol.")
        return value

    def validate(self, attrs):
        """Check that the passwords match."""
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({"password_confirm": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        """Create and return a new user."""
        validated_data.pop('password_confirm')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True, min_length=8)
    new_password_confirm = serializers.CharField(required=True, write_only=True, min_length=8)

    def validate_old_password(self, value):
        """Check that the old password is correct for the current user."""
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect.")
        return value

    def validate(self, attrs):
        """Check that the new passwords match."""
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError({"new_password_confirm": "New passwords do not match."})
        return attrs