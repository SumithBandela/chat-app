from django.urls import path
from .views import (
    AddContactView,
    ContactListView,
)


urlpatterns = [
    path("contacts/add/", AddContactView.as_view()),
    path("contacts/", ContactListView.as_view()),
]