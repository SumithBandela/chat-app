from django.db import models
from django.conf import settings
# Create your models here.


class Contact(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='owner')
    contact = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='contact')


    def __str__(self):
        return f"{self.user.email} - {self.contact.email}"


