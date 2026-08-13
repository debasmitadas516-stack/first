from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def desert(request):
    return HttpResponse('<h1>everyone likes desert</h1>') 
