"""
URL routing for turf endpoints.
"""
from django.urls import path
from .views import TurfListView, TurfDetailView, TurfSlotAvailabilityView

urlpatterns = [
    path('', TurfListView.as_view(), name='turf-list'),
    path('<int:pk>/', TurfDetailView.as_view(), name='turf-detail'),
    path('<int:turf_id>/slots/', TurfSlotAvailabilityView.as_view(), name='turf-slots'),
]
