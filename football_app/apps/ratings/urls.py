"""
URL routing for rating endpoints.
"""
from django.urls import path
from .views import SubmitRatingView, PlayerRatingsView

urlpatterns = [
    path('submit/', SubmitRatingView.as_view(), name='submit-rating'),
    path('player/<int:player_id>/', PlayerRatingsView.as_view(), name='player-ratings'),
]
