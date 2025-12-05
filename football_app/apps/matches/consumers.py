"""
WebSocket consumer for real-time match lobby chat and updates.
"""
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model

User = get_user_model()


class MatchLobbyConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for match lobby.
    Handles real-time chat and match updates.
    """
    
    async def connect(self):
        """Handle WebSocket connection."""
        self.match_id = self.scope['url_route']['kwargs']['match_id']
        self.room_group_name = f'match_{self.match_id}'
        self.user = self.scope['user']
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
        
        # Send join notification to room
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'player_joined',
                'user_id': self.user.id,
                'username': self.user.username,
            }
        )
    
    async def disconnect(self, close_code):
        """Handle WebSocket disconnection."""
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        
        # Send leave notification to room
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'player_left',
                'user_id': self.user.id,
                'username': self.user.username,
            }
        )
    
    async def receive(self, text_data):
        """Receive message from WebSocket."""
        data = json.loads(text_data)
        message_type = data.get('type', 'chat_message')
        
        if message_type == 'chat_message':
            message = data.get('message', '')
            
            # Send message to room group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'chat_message',
                    'message': message,
                    'user_id': self.user.id,
                    'username': self.user.username,
                }
            )
        
        elif message_type == 'match_update':
            # Handle match status updates
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'match_update',
                    'data': data.get('data', {}),
                }
            )
    
    async def chat_message(self, event):
        """Send chat message to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'chat_message',
            'message': event['message'],
            'user_id': event['user_id'],
            'username': event['username'],
        }))
    
    async def player_joined(self, event):
        """Send player joined notification to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'player_joined',
            'user_id': event['user_id'],
            'username': event['username'],
        }))
    
    async def player_left(self, event):
        """Send player left notification to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'player_left',
            'user_id': event['user_id'],
            'username': event['username'],
        }))
    
    async def match_update(self, event):
        """Send match update to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'match_update',
            'data': event['data'],
        }))
