from django.urls import path
from .consumers import ChatConsumer

websocket_urlpatterns = [
    path("ws/chat/<int:user1>/<int:user2>/", ChatConsumer.as_asgi()),
]
