from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def hello(request):
    return HttpResponse("<h1>Hello from the hello view!</h1>")

def home(request):
    return HttpResponse("<h1>Welcome to the home page!</h1>")
 