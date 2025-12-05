"""
Notification models for user notifications.
"""
from django.db import models
from apps.authentication.models import User
from apps.matches.models import Match


class Notification(models.Model):
    """User notification model."""
    NOTIFICATION_TYPES = [
        ('match_join', 'Player Joined Match'),
        ('match_full', 'Match Full'),
        ('match_reminder', 'Match Reminder'),
        ('match_created', 'Match Created'),
        ('best_slot_found', 'Best Slot Found'),
        ('payment_success', 'Payment Successful'),
        ('payment_failed', 'Payment Failed'),
        ('match_cancelled', 'Match Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    related_match = models.ForeignKey(Match, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.title}"

    class Meta:
        ordering = ['-created_at']
