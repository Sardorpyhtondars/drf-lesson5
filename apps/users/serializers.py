from rest_framework import serializers
from .models import CustomUser
import re


class RegisterSerializer(serializers.Serializer):
    """Validates registration input: username, email, password, confirm_password."""
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'password', 'password2']

    def validate_password(self, value):
        if len(value)<8:
            raise serializers.ValidationError("Password must be at least 8 characters.")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'\d', value):
            raise serializers.ValidationError("Password must contain at least one digit.")
        return value

    def validate(self, attrs):
        if attrs['password1']!=attrs['password2']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password1'],
            confirm_password=validated_data['password2']
        )
        return user

class LoginSerializer(serializers.Serializer):
    """Validates login credentials: email, password."""
    def validate(self, attrs):
        email=attrs['email']
        password=attrs['password']
        user=CustomUser.objects.authenticate(email=email, password=password)
        if user is None:
            raise serializers.ValidationError({"email": "Invalid email or password."})
        return attrs
    pass


class LogoutSerializer(serializers.Serializer):
    """Accepts a refresh token for blacklisting."""
    refresh = serializers.CharField()

    def validate_refresh(self, value):
        if not value:
            raise serializers.ValidationError("Refresh token is required.")
        return value


class ProfileSerializer(serializers.ModelSerializer):
    """Serializes user profile for read and update."""
    pass


class PasswordResetRequestSerializer(serializers.Serializer):
    """Validates password reset request: email."""
    pass


class PasswordResetConfirmSerializer(serializers.Serializer):
    """Validates password reset confirmation: token, new_password, confirm_password."""
    pass

class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()

    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'profile']

    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', {})
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        profile = instance.profile
        for attr, value in profile_data.items():
            setattr(profile, attr, value)
        profile.save()
        return instance
