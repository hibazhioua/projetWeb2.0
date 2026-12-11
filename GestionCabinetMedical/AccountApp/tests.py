from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AppointmentApp.models import Appointment
from .models import Doctor, Patient, specialty


class DoctorCreateTests(TestCase):
    def test_create_doctor_and_assign_specialty(self):
        cardiology = specialty.objects.create(name="Cardiologie")

        response = self.client.post(
            reverse("doctor_create"),
            {
                "username": "drmartin",
                "first_name": "Marie",
                "last_name": "Martin",
                "email": "marie@example.com",
                "license_number": "ABC123",
                "phone": "12345678",
                "specialty": [str(cardiology.pk)],
                "password": "Secure-test-password-74!",
            },
        )

        self.assertRedirects(response, reverse("doctor_list"))
        doctor = Doctor.objects.get(username="drmartin")
        self.assertTrue(doctor.check_password("Secure-test-password-74!"))
        self.assertEqual(list(doctor.specialty.all()), [cardiology])

    def test_invalid_doctor_form_is_redisplayed(self):
        response = self.client.post(
            reverse("doctor_create"),
            {
                "username": "drinvalid",
                "license_number": "ABC123",
                "phone": "123",
                "password": "short",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Doctor.objects.filter(username="drinvalid").exists())

    def test_doctor_details_show_only_that_doctors_appointments(self):
        doctor = Doctor.objects.create_user(
            username="doctorappointments",
            password="Secure-test-password-74!",
            first_name="Marie",
            last_name="Martin",
            license_number="DOC123",
            phone="12345678",
        )
        other_doctor = Doctor.objects.create_user(
            username="otherdoctor",
            password="Secure-test-password-74!",
            license_number="DOC456",
            phone="87654321",
        )
        patient = Patient.objects.create_user(
            username="patientappointments",
            password="Secure-test-password-74!",
            national_id="11223344",
            phone="22334455",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        future_date = timezone.localdate() + timedelta(days=1)
        Appointment.objects.create(
            doctor=doctor,
            patient=patient,
            reason="Consultation privée",
            appointment_date=future_date,
        )
        Appointment.objects.create(
            doctor=other_doctor,
            patient=patient,
            reason="Rendez-vous d'un autre médecin",
            appointment_date=future_date,
            status=Appointment.Status.CANCELLED,
        )

        response = self.client.get(
            reverse("doctor_detail", args=[doctor.pk])
        )

        self.assertContains(response, future_date.strftime("%d/%m/%Y"))
        self.assertContains(response, "En attente")
        self.assertNotContains(response, "Annulé")
        self.assertNotContains(response, "Consultation privée")
