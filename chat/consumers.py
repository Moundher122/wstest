from asyncio import sleep
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Message


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "broadcast_group"
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    # Receive message from WebSocket
    async def receive(self, text_data):
        await sleep(1)  # Simulate processing delay
        text_data_json = json.loads(text_data)
        message = text_data_json.get("message", "")

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "message": message,
            },
        )
        await self.save_message(message)

    
    async def chat_message(self, event):
        message = event["message"]

        await self.send(text_data=json.dumps({"type": "chat_message", "message": message}))

    async def broadcast_message(self, event):
        message = event["message"]

        await self.send(text_data=json.dumps({"type": "broadcast", "message": message}))

    @sync_to_async
    def save_message(self, content):
        Message.objects.create(content=content)

