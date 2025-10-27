from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def agenda(request, data):
    try:
        data_obj = datetime.strptime(data, "%Y-%m-%d")
        return HttpResponse(f"Agenda do dia: {data_obj.strftime('%d/%m/%Y')}")
    except ValueError:
        return HttpResponse("Data inválida", status=400)

