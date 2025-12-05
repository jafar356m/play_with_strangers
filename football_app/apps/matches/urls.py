"""
URL routing for match endpoints.
"""
from django.urls import path
from .views import (
    MatchListView, MatchDetailView, CreateMatchView,
    JoinMatchView, LeaveMatchView, MyMatchesView,
    SubmitAvailabilityView, FindBestSlotView
)

urlpatterns = [
    path('', MatchListView.as_view(), name='match-list'),
    path('<int:pk>/', MatchDetailView.as_view(), name='match-detail'),
    path('create/', CreateMatchView.as_view(), name='match-create'),
    path('<int:match_id>/join/', JoinMatchView.as_view(), name='match-join'),
    path('<int:match_id>/leave/', LeaveMatchView.as_view(), name='match-leave'),
    path('my-matches/', MyMatchesView.as_view(), name='my-matches'),
    path('availability/', SubmitAvailabilityView.as_view(), name='submit-availability'),
    path('find-best-slot/', FindBestSlotView.as_view(), name='find-best-slot'),
]
