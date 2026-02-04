from http.client import HTTPResponse

from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')

def a_propos(request):
    return render(request, 'a_propos.html')

def contact(request):
    return render(request, 'contact.html')

def base(request):
    return render(request, 'base.html')
