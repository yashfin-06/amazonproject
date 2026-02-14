from django.shortcuts import render, HttpResponse

# Create your views here.


def login_view(request):
    print("login view called")
    return HttpResponse("<h1>Login page is working")
