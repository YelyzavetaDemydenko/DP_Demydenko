from django.http import HttpResponse
from django.shortcuts import render

def resume(request):
    return HttpResponse("Резюме")

def home(request):
    return render(request, "home.html", {"greeting": "Ласкаво просимо на сторінку!"})