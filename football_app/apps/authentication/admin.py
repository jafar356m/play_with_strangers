from django.contrib import admin
from .models import User, PlayerProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'username', 'is_verified', 'created_at']
    search_fields = ['email', 'username']
    list_filter = ['is_verified', 'created_at']


@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill_level', 'preferred_position', 'skill_score', 'total_matches']
    search_fields = ['user__username', 'user__email']
    list_filter = ['skill_level', 'preferred_position']
