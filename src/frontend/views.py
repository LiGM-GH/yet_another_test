from logging import warning
from django.http import JsonResponse, request
from django.shortcuts import render
from zeep import Client
from zeep.transports import Transport


def parkings(request):
    return render(request, "frontend/template.html")


def values(request: request.HttpRequest):
    client = Client(
        "https://www.dataaccess.com/webservicesserver/NumberConversion.wso?WSDL"
    )

    value = request.GET.get("value");
    warning(f"{value = }")
    result = client.service.NumberToWords(value)
    print(result)
    return JsonResponse({"value": result})
