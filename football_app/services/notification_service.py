"""
Notification Service for sending notifications to users.
"""
from .models import Notification
from apps.authentication.models import User
from apps.matches.models import Match


class NotificationService:
    """Service for creating and sending notifications."""
    
    @staticmethod
    def send_match_join_notification(match: Match, player: User):
        """Send notification when a player joins a match."""
        # Notify host
        Notification.objects.create(
            user=match.host,
            type='match_join',
            title='Player Joined Your Match',
            message=f'{player.username} has joined your {match.match_type} match at {match.turf.name}',
            related_match=match
        )
        
        # Notify all other players
        for match_player in match.players.exclude(player=player):
            Notification.objects.create(
                user=match_player.player,
                type='match_join',
                title='New Player Joined',
                message=f'{player.username} has joined the match',
                related_match=match
            )
    
    @staticmethod
    def send_match_full_notification(match: Match):
        """Send notification when a match is full."""
        for match_player in match.players.all():
            Notification.objects.create(
                user=match_player.player,
                type='match_full',
                title='Match is Full!',
                message=f'Your {match.match_type} match at {match.turf.name} is now full and ready to play!',
                related_match=match
            )
    
    @staticmethod
    def send_match_reminder(match: Match):
        """Send reminder notification before match starts."""
        for match_player in match.players.all():
            Notification.objects.create(
                user=match_player.player,
                type='match_reminder',
                title='Match Reminder',
                message=f'Your match at {match.turf.name} is starting soon!',
                related_match=match
            )
    
    @staticmethod
    def send_best_slot_notification(players: list, slot_info: dict):
        """Send notification about best available slot."""
        for player in players:
            Notification.objects.create(
                user=player,
                type='best_slot_found',
                title='Best Match Slot Found!',
                message=f"We found a great time slot on {slot_info['date']} at {slot_info['start_time']}",
                related_match=slot_info.get('match')
            )
    
    @staticmethod
    def send_match_created_notification(match: Match, players: list):
        """Send notification when auto-match is created."""
        for player in players:
            Notification.objects.create(
                user=player,
                type='match_created',
                title='Match Created For You!',
                message=f'A {match.match_type} match has been created at {match.turf.name}',
                related_match=match
            )
    
    @staticmethod
    def send_payment_notification(user: User, match: Match, success: bool):
        """Send payment status notification."""
        if success:
            Notification.objects.create(
                user=user,
                type='payment_success',
                title='Payment Successful',
                message=f'Your payment for the match at {match.turf.name} was successful',
                related_match=match
            )
        else:
            Notification.objects.create(
                user=user,
                type='payment_failed',
                title='Payment Failed',
                message=f'Your payment for the match at {match.turf.name} failed. Please try again.',
                related_match=match
            )
