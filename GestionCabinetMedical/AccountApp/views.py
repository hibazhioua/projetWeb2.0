from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Doctor
from .forms import DoctorForm


def home(request, classe):
    return HttpResponse(f'bonjour {classe}')
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctorlist.html', {'doctors': doctors})

class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'Account/doctorform.html'
    success_url = reverse_lazy('doctor_list')

def doctor_detail(request, doctor_id):
    # try:
    #     doctor = Doctor.objects.get(id=doctor_id)
    # except Doctor.DoesNotExist:
    #     return HttpResponse("Doctor not found", status=404)
    doctor=get_object_or_404(Doctor, id=doctor_id)
    appointments = doctor.appointments.all()
    return render(
        request,
        'Account/doctordetails.html',
        {'doctor': doctor, 'appointments': appointments},
    )
