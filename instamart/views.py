from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def choclates(request):
    return HttpResponse('<h2><u>Orderded choclates Received SuccessFully</u></h2> <ul><li>Daiiry Milk</li><li>perk</li></ul>')