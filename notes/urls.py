from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list_create, name="note-list-create"),
    path("<int:note_id>/", views.note_detail, name="note-detail"),
]
