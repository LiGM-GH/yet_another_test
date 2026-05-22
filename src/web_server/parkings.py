from django.core import serializers
from django.http import JsonResponse
from django.shortcuts import HttpResponse

from web_server.models import Parking


def get_parkings(request):
    if request.user.is_authenticated:
        data = Parking.objects.all()
        json = serializers.serialize("json", data)
        return JsonResponse(json, safe=False)
    else:
        return HttpResponse(
            "401 unauthorized should be my answer, but you're lucky and you get this text."
        )
