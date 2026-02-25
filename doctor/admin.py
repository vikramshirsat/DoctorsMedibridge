from django.contrib import admin

from .models import (
    Patient,
    PatientDocument,
    PatientRecord,
)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "patient_id",
        "name",
        "specialization",
        "doctor",
        "status",
        "is_active",
        "admission_date",
    )
    list_filter = ("specialization", "status", "is_active")
    search_fields = ("patient_id", "name", "contact")


@admin.register(PatientRecord)
class PatientRecordAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "visit_no", "disease_level", "visit_date")
    list_filter = ("visit_date",)


@admin.register(PatientDocument)
class PatientDocumentAdmin(admin.ModelAdmin):
    list_display = ("patient", "title", "category", "doctor", "uploaded_at")
    list_filter = ("category", "uploaded_at")
    search_fields = ("patient__patient_id", "patient__name", "title", "category")
