from django.http import HttpResponse
from django.shortcuts import render
from .models import Doctor

def home(request):
    return HttpResponse("bonjour 3A17")
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctorlist.html', {'doctors': doctors})
