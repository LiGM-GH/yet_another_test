from django.urls import include, path
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter

from web_server import parkings
from web_server.viewsets import ParkingViewSet

from . import views

router = DefaultRouter()
router.register("", ParkingViewSet, "parks")

urlpatterns = [
    path("parks/", include(router.urls)),
    path("", views.index, name="index"),
    path("token", views.token, name="token"),
    path("parkings", parkings.get_parkings, name="parkings"),
    path("parkings_get/<id>", parkings.update_parking, name="parkings_update"),
    path("parkings_delete/<id>", parkings.delete_parking, name="parkings_delete"),
    path("parkings_create", parkings.create_parking, name="parkings_create"),
]
