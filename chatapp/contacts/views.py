from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import AddContactSerializer
from .models import Contact
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

# Create your views here.

class AddContactView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AddContactSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    


class ContactListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        contacts = Contact.objects.filter(user=request.user).select_related("contact")
        data = [
            {
                "id": c.contact.id,
                "username": c.contact.username,
                "email": c.contact.email,
                "first_name": c.contact.first_name,
                "last_name": c.contact.last_name,
            }
            for c in contacts
        ]
        return Response(data)

 