from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view,permission_classes       
from rest_framework.permissions import IsAuthenticatedOrReadOnly
import jwt
from django.http import JsonResponse
from django.conf import settings
# Create your views here.
SECRET_KEY = settings.SECRET_KEY

# Token genearte
def userLogin(request):
    token = jwt.encode({"user_id":1},
              SECRET_KEY,algorithm ="HS256")
    return JsonResponse({"token": token})
# Token verify 
    
def userVerify(request):
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return JsonResponse({"error":" No token "})
    try:
            token = auth_header.split(" ")[1]
            data = jwt.decode(token,SECRET_KEY,algorithms = ["HS256"])
            return JsonResponse({"Welcome User": data})
    except:
         return JsonResponse({"error":"Invalid token"})


# Protected view
def protectedView(request):
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return JsonResponse({"error": "No token"})

    try:
        token = auth_header.split(" ")[1]
        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return JsonResponse({"message": "This is protected data"})
    
    except:
        return JsonResponse({"error": "Invalid token"})         
        

    