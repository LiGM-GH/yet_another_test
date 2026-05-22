from django.urls import path

from web_server import parkings

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("parkings", parkings.get_parkings, name="parkings"),
]
