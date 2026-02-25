from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from django.core.exceptions import ValidationError

from .models import Patient, PatientDocument, PatientRecord


class DoctorPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )


class PatientForm(forms.ModelForm):
    def __init__(self, *args, opd_doctor=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.opd_doctor = opd_doctor

    class Meta:
        model = Patient
        fields = ["patient_id", "name", "age", "gender", "contact", "problem", "status"]
        widgets = {
            "patient_id": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "age": forms.NumberInput(attrs={"class": "form-control"}),
            "gender": forms.Select(attrs={"class": "form-select"}),
            "contact": forms.TextInput(attrs={"class": "form-control"}),
            "problem": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "status": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_patient_id(self):
        patient_id = self.cleaned_data["patient_id"]
        duplicate = Patient.objects.filter(patient_id=patient_id)
        if self.opd_doctor is not None:
            duplicate = duplicate.filter(doctor=self.opd_doctor)
        elif self.instance.pk:
            duplicate = duplicate.filter(doctor=self.instance.doctor)
        if self.instance.pk:
            duplicate = duplicate.exclude(pk=self.instance.pk)
        if duplicate.exists():
            raise ValidationError("ID already used for this doctor.")
        return patient_id


class PatientUpdateForm(PatientForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["patient_id"].disabled = True


class PatientRecordForm(forms.ModelForm):
    class Meta:
        model = PatientRecord
        fields = ["disease_level", "symptoms", "notes", "feedback"]
        widgets = {
            "disease_level": forms.Select(attrs={"class": "form-select"}),
            "symptoms": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "feedback": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class PatientDocumentForm(forms.ModelForm):
    class Meta:
        model = PatientDocument
        fields = ["title", "category", "document", "notes"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "document": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
