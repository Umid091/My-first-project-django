from django.shortcuts import render
from django.http import HttpResponse


def test_func(request):
    return HttpResponse("Assalomu alaykum, Django!")

def test2_func(request):
    return HttpResponse("Bu ikkinchi test funksiyasi.")

# Create your views here.
