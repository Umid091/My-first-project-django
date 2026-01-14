from django.shortcuts import render
from django.http import HttpResponse

def user_test1(request):
    return HttpResponse("Assalomu alaykum, User App1!")

def user_test2(request):
    return HttpResponse("Bu ikkinchi test funksiyasi User App1.")


# Create your views here.
