from django.http import HttpResponse
from django.shortcuts import render

def resume(request):
    return render(request, "resume.html")

def home(request):
    return render(request, "home.html")