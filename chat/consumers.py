import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import PrivateMessage

class PrivateChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Get the other user's ID from URL
        self.other_user_id = self.scope['url_route']['kwargs']['user_id']
        self.room_name = f"chat_{min(self.scope['user'].id, int(self.other_user_id))}_{max(self.scope['user'].id, int(self.other_user_id))}"
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        # Receive message from WebSocket
        data = json.loads(text_data)
        message = data['message']
        sender_id = self.scope['user'].id
        receiver_id = int(self.other_user_id)
        
        # Save message to database
        await self.save_message(sender_id, receiver_id, message)
        
        # Send message to room group
        await self.channel_layer.group_send(
            self.room_name,
            {
                'type': 'chat_message',
                'message': message,
                'sender': self.scope['user'].username,
                'sender_id': sender_id
            }
        )
    
    async def chat_message(self, event):
        # Receive message from room group and send to WebSocket
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'sender': event['sender'],
            'sender_id': event['sender_id']
        }))
    
    @database_sync_to_async
    def save_message(self, sender_id, receiver_id, message):
        sender = User.objects.get(id=sender_id)
        receiver = User.objects.get(id=receiver_id)
        PrivateMessage.objects.create(
            sender=sender,
            receiver=receiver,
            message=message
        )