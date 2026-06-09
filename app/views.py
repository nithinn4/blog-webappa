from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def new(request):
    return HttpResponse("hello world hheey")
def home(request):
    return render(request,'index.html')
def login(request):
    return render(request,'login.html')
def regform(request):
    return render(request,'regform.html')
def blog(request):
    return render(request,'blog.html')

