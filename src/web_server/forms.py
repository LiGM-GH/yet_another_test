from django.forms import ModelForm

from web_server.models import Parking


class ParkingForm(ModelForm):
    class Meta:
        model = Parking
        fields = "__all__"
