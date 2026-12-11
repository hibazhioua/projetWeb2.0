from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import Doctor


class DoctorForm(forms.ModelForm):
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput,
        validators=[validate_password],
    )

    class Meta:
        model = Doctor
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "license_number",
            "phone",
            "specialty",
        )
        labels = {
            "username": "Nom d'utilisateur",
            "first_name": "Prénom",
            "last_name": "Nom",
            "license_number": "Numéro de licence",
            "phone": "Téléphone",
            "specialty": "Spécialité(s)",
        }
        widgets = {
            "specialty": forms.CheckboxSelectMultiple,
        }

    def save(self, commit=True):
        doctor = super().save(commit=False)
        doctor.set_password(self.cleaned_data["password"])
        if commit:
            doctor.save()
            self.save_m2m()
        return doctor
