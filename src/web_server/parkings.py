from http import HTTPStatus
from logging import error
from django.core import serializers
from django.http import HttpRequest
from django.contrib.auth.decorators import login_required
from django.shortcuts import HttpResponse, get_object_or_404, redirect, render

from web_server.forms import ParkingForm
from web_server.models import Parking

@login_required
def create_parking(request: HttpRequest):
    if request.method == "GET":
        form = ParkingForm()
        return render(request, "single_form.html", {"parking": form})

    error(f"{request.POST = }")
    form = ParkingForm(request.POST)
    model = form.save()

    return render(request, "single_parking.html", {"parking": model})

@login_required
def get_parkings(request: HttpRequest):
    data = Parking.objects.all()
    json = serializers.serialize("json", data)
    return HttpResponse(json, content_type="application/json")


@login_required
def delete_parking(request: HttpRequest, id):
    param = get_object_or_404(Parking, id=id)
    param.delete()
    return redirect("/")


@login_required
def update_parking(request: HttpRequest, id):
    if request.method == "GET":
        parking = get_object_or_404(Parking, id=id)
        form = ParkingForm(instance=parking)
        return render(request, "single_form.html", {"parking": form, "id": id})

    error(f"{request.POST = }")
    parking = get_object_or_404(Parking, id=id)
    form = ParkingForm(request.POST, instance=parking)
    if form.is_valid():
        model = form.save()

        return render(request, "single_parking.html", {"parking": model})
    return HttpResponse("")
