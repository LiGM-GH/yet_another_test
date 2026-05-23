from django.urls import path

from web_server import parkings

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("parkings", parkings.get_parkings, name="parkings"),
    path("parkings_get/<id>", parkings.update_parking, name="parkings_update"),
    path("parkings_delete/<id>", parkings.delete_parking, name="parkings_delete"),
    path("parkings_create", parkings.create_parking, name="parkings_create"),
]
