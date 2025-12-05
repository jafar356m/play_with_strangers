"""
WebSocket URL routing for matches app.
"""
from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/match/(?P<match_id>\d+)/$', consumers.MatchLobbyConsumer.as_asgi()),
]
