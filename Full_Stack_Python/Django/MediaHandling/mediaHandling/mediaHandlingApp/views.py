from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializer import ProductSerializer
from .models import Product
from  rest_framework.request import Request
from rest_framework.response import Response
# Create your views here.

@api_view(['GET'])
def getAllData(request:Request) -> Response:
    data = Product.objects.all()
    serializer = ProductSerializer(data,many = True)
    return Response(serializer.data)

@api_view(["POST"])
def addNewProduct(request: Request) -> Response:
    productData = ProductSerializer(data = request.data)
    if productData.is_valid():
        productData.save()
        return Response("Product Added Successfully...")
    return Response("Product Added Faiiled...")


