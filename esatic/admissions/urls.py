from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('inscription/', views.apply, name='apply'),
    path('recu/<str:application_number>/', views.receipt, name='receipt'),
]
