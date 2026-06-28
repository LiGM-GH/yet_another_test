from django.urls import include, path
from rest_framework import routers

from frontend.views import parkings, values
from web_server.viewsets import ParkingViewSet

router = routers.DefaultRouter()
router.register("", ParkingViewSet, "parkings")

urlpatterns = [
    path("", include(router.urls)),
    path("view", parkings),
    path("soap", values),
]
