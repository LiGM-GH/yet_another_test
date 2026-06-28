from django.urls import path, include
from django.contrib.auth.models import User
from rest_framework import routers, serializers, viewsets

from web_server.models import Parking


# Serializers define the API representation.
class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "is_staff"]


class ParkingSer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Parking
        fields = [
            "id",
            "creation_date",
            "city",
            "address",
            "guarded",
            "responsible",
            "available_mon_start",
            "available_mon_end",
            "available_tue_start",
            "available_tue_end",
            "available_wed_start",
            "available_wed_end",
            "available_thu_start",
            "available_thu_end",
            "available_fri_start",
            "available_fri_end",
            "available_sat_start",
            "available_sat_end",
            "available_sun_start",
            "available_sun_end",
        ]


# ViewSets define the view behavior.
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# Routers provide an easy way of automatically determining the URL conf.
router = routers.DefaultRouter()
router.register(r"users", UserViewSet)

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path("", include(router.urls)),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
]
