from django.urls import path
from . import views

urlpatterns = [
    path('home/<str:classe>/', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/add/', views.DoctorCreateView.as_view(), name='doctor_create'),
    path('doctors/<int:doctor_id>/', views.doctor_detail, name='doctor_detail')
]