from rest_framework import viewsets, permissions

from web_server.serializers import ParkingSer
from .models import Parking


class ParkingViewSet(viewsets.ModelViewSet):
    queryset = Parking.objects.all()
    permission_classes = [
        permissions.IsAuthenticated,
    ]
    serializer_class = ParkingSer
