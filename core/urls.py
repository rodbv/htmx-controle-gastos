from django.urls import path

from . import views

urlpatterns = [
    path("", views.conta_list, name="conta_list"),
]
