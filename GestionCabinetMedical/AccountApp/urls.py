from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('doctors/', views.doctor_list, name='appointment_list')
]