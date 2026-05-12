from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Virat Kholi</h1>')
def vice_captain(request):
     return HttpResponse('<h1>virat</h1>')