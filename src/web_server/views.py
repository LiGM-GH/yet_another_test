from django.contrib.auth.forms import authenticate
from django.shortcuts import render

from web_server.models import Parking


def index(request):
    return render(request, "main.html", {"parkings": Parking.objects.all()})
