from django.shortcuts import render
from django.urls import path
from .import views 

urlpatterns = [
    path('',views.home, name='home'),
    path('sigin/',views.signin,name='signin'),
    path('login/',views.login,name='listing'),
    path('register/',views.register,name='register'),
    path('listing/',views.food_listing,name='listing'),
    path('donate/',views.donate,name='donate'),
    ]
    