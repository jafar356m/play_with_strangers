"""
Match and player availability models.
"""
from django.db import models
from django.core.validators import MinValueValidator
from apps.authentication.models import User
from apps.turfs.models import Turf, TurfSlot


class Match(models.Model):
    """Football match model."""
    MATCH_TYPES = [
        ('5v5', '5 vs 5'),
        ('7v7', '7 vs 7'),
        ('11v11', '11 vs 11'),
    ]
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('full', 'Full'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    host = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hosted_matches')
    turf = models.ForeignKey(Turf, on_delete=models.CASCADE, related_name='matches')
    slot = models.ForeignKey(TurfSlot, on_delete=models.CASCADE, related_name='match_details', null=True)
    
    match_type = models.CharField(max_length=10, choices=MATCH_TYPES, default='5v5')
    max_players = models.IntegerField(validators=[MinValueValidator(2)])
    current_players = models.IntegerField(default=1)  # Host is included
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    cost_per_player = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)],
        null=True,
        blank=True
    )
    
    description = models.TextField(blank=True)
    is_auto_created = models.BooleanField(default=False)  # Created by matching engine
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.match_type} at {self.turf.name} - {self.status}"

    class Meta:
        ordering = ['-created_at']
    
    def update_status(self):
        """Update match status based on player count."""
        if self.current_players >= self.max_players:
            self.status = 'full'
        elif self.status == 'full' and self.current_players < self.max_players:
            self.status = 'open'
        self.save()


class MatchPlayer(models.Model):
    """Players participating in a match."""
    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('refunded', 'Refunded'),
    ]
    
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='players')
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='joined_matches')
    joined_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')

    def __str__(self):
        return f"{self.player.username} in {self.match}"

    class Meta:
        unique_together = ['match', 'player']


class PlayerAvailability(models.Model):
    """Player's available time slots for matching."""
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='availabilities')
    available_slots = models.JSONField(
        help_text="List of time ranges: [{'date': '2025-12-04', 'start_time': '18:00', 'end_time': '20:00'}]"
    )
    match_type_preference = models.CharField(max_length=10, default='5v5')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.player.username}'s availability"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Player Availabilities'
