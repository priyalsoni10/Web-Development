from django.shortcuts import render
from django.http import HttpResponse,HttpRequest


# Create your views here.
def Home(request:HttpRequest) ->HttpResponse :
    return render(request, 'Home.html')
