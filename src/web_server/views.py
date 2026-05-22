from django.contrib.auth.forms import authenticate
from django.shortcuts import render


def index(request):
    return render(request, "main.html")
