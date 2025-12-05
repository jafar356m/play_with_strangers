from django.contrib import admin
from .models import Rating


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['rater', 'rated_player', 'match', 'score', 'created_at']
    search_fields = ['rater__username', 'rated_player__username']
    list_filter = ['score', 'created_at']
    readonly_fields = ['created_at']
