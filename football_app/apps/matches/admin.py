from django.contrib import admin
from .models import Match, MatchPlayer, PlayerAvailability


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['id', 'match_type', 'turf', 'host', 'status', 'current_players', 'max_players', 'created_at']
    search_fields = ['host__username', 'turf__name']
    list_filter = ['status', 'match_type', 'is_auto_created', 'created_at']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MatchPlayer)
class MatchPlayerAdmin(admin.ModelAdmin):
    list_display = ['match', 'player', 'payment_status', 'joined_at']
    search_fields = ['player__username', 'match__id']
    list_filter = ['payment_status', 'joined_at']


@admin.register(PlayerAvailability)
class PlayerAvailabilityAdmin(admin.ModelAdmin):
    list_display = ['player', 'match_type_preference', 'is_active', 'created_at']
    search_fields = ['player__username']
    list_filter = ['match_type_preference', 'is_active', 'created_at']
