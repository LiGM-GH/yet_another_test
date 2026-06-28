from django.contrib.auth.forms import authenticate
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie

from web_server.models import Parking


def index(request):
    return render(request, "main.html", {"parkings": Parking.objects.all()})


@ensure_csrf_cookie
def token(request):
    return render(request, "registration/csrf_token.html")


def auth_me(request):
    user = request.user
    if user.is_authenticated:
        return JsonResponse({"authenticated": True})
    return JsonResponse({"authenticated": False})
