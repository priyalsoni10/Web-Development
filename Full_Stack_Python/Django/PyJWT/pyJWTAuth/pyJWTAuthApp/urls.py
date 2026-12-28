from django.urls import path
from . import views
urlpatterns = [
    path('login/',views.userLogin),
    path('home/',views.userVerify),
    path('protected/', views.protectedView)
]