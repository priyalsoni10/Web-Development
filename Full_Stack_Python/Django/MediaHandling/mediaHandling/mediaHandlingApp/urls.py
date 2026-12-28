from django.urls import path
from . import views 

urlpatterns = [
   path('data', views.getAllData),
   path('addData', views.addNewProduct)
]