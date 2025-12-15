from django.urls import path
from .views import (
    SendMessageView,
    MessageListView,
    ChatListView
)

urlpatterns = [

    path("messages/send/", SendMessageView.as_view()),
    path("messages/<int:receiver_id>/", MessageListView.as_view()),
    path("chats/", ChatListView.as_view()),
]
