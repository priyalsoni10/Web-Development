from django.shortcuts import render
from django.http import HttpResponse ,HttpRequest

# Create your views here.
Data = [
        {
            'id':1,
            'name' : 'Burger',
            'price' : 200
        }, 
          {
            'id':2,
            'name' : 'Pizza',
            'price' : 200
        }, 
          {
            'id':1,
            'name' : 'Pasta',
            'price' : 200
        },
    ]
def MainMenu(request:HttpRequest) ->HttpResponse :
    return render(request, 'MainMenu.html',{'Data':Data})

def JainMenu(request:HttpRequest) ->HttpResponse :
    return render(request, 'JainMenu.html',{'Data':Data})