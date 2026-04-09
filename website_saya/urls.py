#The `urlpatterns` list routes URLs to views. For more information please see:
# https://docs.djangoproject.com/en/6.0/topics/http/urls/

from django.contrib import admin
from django.urls import path
from dirara import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('kontak/', views.kontak, name='kontak'),
    path('biodata/', views.biodata, name='biodata'),
]