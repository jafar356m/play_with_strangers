"""
Serializers for authentication and user profile.
"""
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, PlayerProfile


class PlayerProfileSerializer(serializers.ModelSerializer):
    """Serializer for player profile."""
    
    class Meta:
        model = PlayerProfile
        fields = [
            'skill_level', 'preferred_position', 'skill_score',
            'total_matches', 'avatar', 'bio', 'location'
        ]
        read_only_fields = ['skill_score', 'total_matches']


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user with nested profile."""
    profile = PlayerProfileSerializer(required=False)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'phone', 'first_name',
            'last_name', 'is_verified', 'profile', 'created_at'
        ]
        read_only_fields = ['id', 'is_verified', 'created_at']


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    profile = PlayerProfileSerializer(required=False)
    
    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password2',
            'first_name', 'last_name', 'phone', 'profile'
        ]
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        profile_data = validated_data.pop('profile', {})
        validated_data.pop('password2')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            phone=validated_data.get('phone', ''),
        )
        
        # Create player profile
        PlayerProfile.objects.create(user=user, **profile_data)
        
        return user


class LoginSerializer(serializers.Serializer):
    """Serializer for user login."""
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)
