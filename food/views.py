from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def biryani(request):
    return HttpResponse('<h2>HYD dum biryani & Meghana biryani Recived</h2>')