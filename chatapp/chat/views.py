from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from rest_framework.permissions import IsAuthenticated
from accounts.models import Users
from .models import Message
from rest_framework import status
from contacts.models import Contact
from django.db.models import Q
# Create your views here.

class SendMessageView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        receiver_id = request.data.get('receiver_id')
        text = request.data.get('text')
        
        if not receiver_id or not text:
            return Response({"error": "receiver_id and text are required"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            receiver = Users.objects.get(id=receiver_id)
        except Users.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        
        msg = Message.objects.create(
            sender=request.user,
            receiver=receiver,
            text=text
        )
        channel_layer = get_channel_layer()
        group = f"chat_{min(request.user.id, receiver.id)}_{max(request.user.id, receiver.id)}"
        async_to_sync(channel_layer.group_send)(
            group,
            {
                'type': 'chat.message',
                "message": msg.text,
                "sender": request.user.email,
                "time": str(msg.created_at)
            }
        )
        return Response({"status":"Message sent"},status=status.HTTP_201_CREATED)





class ChatListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

      
        messages = Message.objects.filter(
            Q(sender=user) | Q(receiver=user)
        ).select_related("sender", "receiver")

        chat_with_users = {}
        for msg in messages:
            other = msg.receiver if msg.sender == user else msg.sender
            chat_with_users[other.id] = {
                "id": other.id,
                "username": other.username,
                "email": other.email,
                "first_name": other.first_name,
                "last_name": other.last_name,
                "last_message": msg.text,
                "last_message_time": msg.created_at
            }

        return Response(list(chat_with_users.values()))


class MessageListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, receiver_id):
        msgs = Message.objects.filter(
            (Q(sender=request.user) & Q(receiver_id=receiver_id)) |
            (Q(receiver=request.user) & Q(sender_id=receiver_id))
        ).order_by("created_at")

        return Response([
            {
                "id": m.id,
                "sender": m.sender.id,
                "receiver": m.receiver.id,
                "text": m.text,
                "created_at": m.created_at,
            }
            for m in msgs
        ])
