from django.urls import path

from . import views

app_name = "tabletalk"

urlpatterns = [
    path("", views.index, name="index"),
]
