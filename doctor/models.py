from django.db import models
from django.utils import timezone


class Patient(models.Model):
    STATUS_ADMITTED = "admitted"
    STATUS_IN_TREATMENT = "in_treatment"
    STATUS_DISCHARGED = "discharged"
    STATUS_CHOICES = [
        (STATUS_ADMITTED, "Admitted"),
        (STATUS_IN_TREATMENT, "In Treatment"),
        (STATUS_DISCHARGED, "Discharged"),
    ]

    GENDER_MALE = "male"
    GENDER_FEMALE = "female"
    GENDER_OTHER = "other"
    GENDER_CHOICES = [
        (GENDER_MALE, "Male"),
        (GENDER_FEMALE, "Female"),
        (GENDER_OTHER, "Other"),
    ]

    patient_id = models.CharField(max_length=20)
    name = models.CharField(max_length=160)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    contact = models.CharField(max_length=30)
    problem = models.TextField()
    specialization = models.CharField(max_length=100, blank=True, default="")
    doctor = models.ForeignKey(
        "accounts.OPDDoctor",
        on_delete=models.PROTECT,
        related_name="patients",
        null=True,
        blank=True,
    )
    admission_date = models.DateField(default=timezone.now)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_ADMITTED
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "patient_id"], name="unique_patient_id_per_doctor"
            )
        ]

    def __str__(self) -> str:
        return f"{self.patient_id} - {self.name}"


class PatientRecord(models.Model):
    LEVEL_MILD = "mild"
    LEVEL_MODERATE = "moderate"
    LEVEL_SEVERE = "severe"
    LEVEL_CRITICAL = "critical"
    LEVEL_CHOICES = [
        (LEVEL_MILD, "Mild"),
        (LEVEL_MODERATE, "Moderate"),
        (LEVEL_SEVERE, "Severe"),
        (LEVEL_CRITICAL, "Critical"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(
        "accounts.OPDDoctor",
        on_delete=models.PROTECT,
        related_name="patient_records",
        null=True,
        blank=True,
    )
    visit_date = models.DateTimeField(default=timezone.now)
    visit_no = models.PositiveIntegerField(default=1)
    disease_level = models.CharField(
        max_length=20, choices=LEVEL_CHOICES, default=LEVEL_MILD
    )
    symptoms = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    feedback = models.TextField(blank=True, default="")

    def __str__(self) -> str:
        return f"{self.patient} (Visit {self.visit_no})"


class PatientDocument(models.Model):
    CATEGORY_GENERAL = "general"
    CATEGORY_LAB = "lab"
    CATEGORY_SCAN = "scan"
    CATEGORY_PRESCRIPTION = "prescription"
    CATEGORY_DISCHARGE = "discharge"
    CATEGORY_CHOICES = [
        (CATEGORY_GENERAL, "General"),
        (CATEGORY_LAB, "Lab"),
        (CATEGORY_SCAN, "Scan"),
        (CATEGORY_PRESCRIPTION, "Prescription"),
        (CATEGORY_DISCHARGE, "Discharge"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(
        "accounts.OPDDoctor",
        on_delete=models.PROTECT,
        related_name="patient_documents",
        null=True,
        blank=True,
    )
    title = models.CharField(max_length=150)
    category = models.CharField(
        max_length=20, choices=CATEGORY_CHOICES, default=CATEGORY_GENERAL
    )
    document = models.FileField(upload_to="patient_documents/%Y/%m/%d/")
    notes = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.patient} - {self.title}"
