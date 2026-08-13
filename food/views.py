from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def coaldrinks(request):
    return HttpResponse('<h1>coaldrinks always likes him</h1>')  