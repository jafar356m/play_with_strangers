"""
Authentication models for user and player profile.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    """
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email


class PlayerProfile(models.Model):
    """
    Player profile with football-specific information.
    """
    SKILL_LEVELS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('pro', 'Professional'),
    ]

    POSITIONS = [
        ('goalkeeper', 'Goalkeeper'),
        ('defender', 'Defender'),
        ('midfielder', 'Midfielder'),
        ('forward', 'Forward'),
        ('any', 'Any Position'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    skill_level = models.CharField(max_length=20, choices=SKILL_LEVELS, default='beginner')
    preferred_position = models.CharField(max_length=20, choices=POSITIONS, default='any')
    skill_score = models.FloatField(default=3.0)  # Average rating from 1-5
    total_matches = models.IntegerField(default=0)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    def update_skill_score(self):
        """Update skill score based on ratings."""
        from apps.ratings.models import Rating
        ratings = Rating.objects.filter(rated_player=self.user)
        if ratings.exists():
            avg_score = ratings.aggregate(models.Avg('score'))['score__avg']
            self.skill_score = round(avg_score, 2)
            self.save()
