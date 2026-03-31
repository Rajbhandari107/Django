from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.   

def aboutus(request):
    return HttpResponse("Welcome to Heaven")

def meow(request):
    return HttpResponse("Welcome to MeowWorld")

def course(request):
    return HttpResponse("<b>Choose a course!</b>")

def meowdetails(request,meowid):
    return HttpResponse(meow)

def homePage(request):
    return render(request,"index.html")