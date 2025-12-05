"""
URL routing for notification endpoints.
"""
from django.urls import path
from .views import NotificationListView, MarkAsReadView, MarkAllReadView

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification-list'),
    path('<int:notification_id>/read/', MarkAsReadView.as_view(), name='mark-as-read'),
    path('mark-all-read/', MarkAllReadView.as_view(), name='mark-all-read'),
]
