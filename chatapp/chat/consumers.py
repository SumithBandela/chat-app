import json 
from channels.generic.websocket import AsyncWebsocketConsumer


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        user1 = self.scope["url_route"]["kwargs"]["user1"]
        user2 = self.scope["url_route"]["kwargs"]["user2"]

        self.group_name = f"chat_{min(user1,user2)}_{max(user1,user2)}"

        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))