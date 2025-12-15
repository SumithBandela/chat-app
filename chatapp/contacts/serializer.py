from rest_framework import serializers
from .models import Contact
from accounts.models import Users

class AddContactSerializer(serializers.ModelSerializer):
    contact = serializers.PrimaryKeyRelatedField(queryset=Users.objects.all())

    class Meta:
        model = Contact
        fields = ['contact']

    def validate_contact(self, contact):
        if not Users.objects.filter(id=contact.id).exists():
            raise serializers.ValidationError("User does not exist")
        return contact
    
    def validate(self, data):
        request = self.context.get('request')
        if not request:
            raise serializers.ValidationError("Request context not available")
        
        user = request.user
        contact = data.get('contact')
        
        if user == contact:
            raise serializers.ValidationError("Cannot add yourself as a contact")
        
        if Contact.objects.filter(user=user, contact=contact).exists():
            raise serializers.ValidationError("This contact already exists")
        
        return data
    
    def create(self, validated_data):
        user = self.context['request'].user
        contact = validated_data['contact']
        return Contact.objects.create(user=user, contact=contact)