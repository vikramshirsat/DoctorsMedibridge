from django.db import models
from django.contrib.auth.models import User

class OPDDoctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    doctor_name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    aadhar = models.CharField(max_length=12, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    specialization = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100, blank=True)
    consultation_fee = models.IntegerField(default=0)
    photo = models.ImageField(upload_to='doctors/photos/', blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=[('ACTIVE', 'Active'), ('INACTIVE', 'Inactive')],
        default='ACTIVE'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.doctor_name


class PharmacyHead(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    aadhar_number = models.CharField(max_length=12, unique=True)
    photo = models.ImageField(upload_to='pharmacy_heads/')
    joining_date = models.DateField()

    def __str__(self):
        return self.name


class StaffHead(models.Model):   # 👈 CAPITAL S (important)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    aadhar_number = models.CharField(max_length=12, unique=True)
    # aadhar_number = models.CharField(max_length=12, unique=True)

    photo = models.ImageField(upload_to='staff_heads/')
    joining_date = models.DateField()

    def __str__(self):
        return self.name
    
    
from django.db import models
from django.contrib.auth.models import User

class WardManager(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    aadhar_number = models.CharField(max_length=12, unique=True)
    photo = models.ImageField(upload_to='ward_managers/')
    joining_date = models.DateField()

    def __str__(self):
        return self.name
    
    
#  parth integration


# from django.db import models
# from django.utils import timezone


# class Patient(models.Model):
#     first_name = models.CharField(max_length=50)
#     last_name = models.CharField(max_length=50)

#     def __str__(self):
#         return f"{self.first_name} {self.last_name}"


# class Ward(models.Model):

#     WARD_TYPES = [
#         ('GEN', 'General Ward'),
#         ('SEM', 'Semi Special'),
#         ('SPE', 'Special'),
#         ('ICU', 'ICU'),
#     ]

#     name = models.CharField(max_length=100)
#     ward_type = models.CharField(max_length=3, choices=WARD_TYPES)
#     floor_number = models.IntegerField()

#     def __str__(self):
#         return f"{self.name} - {self.get_ward_type_display()}"


# class Bed(models.Model):
#     ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='beds')
#     bed_number = models.CharField(max_length=10)
#     price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
#     is_occupied = models.BooleanField(default=False)

#     class Meta:
#         unique_together = ('ward', 'bed_number')

#     def __str__(self):
#         status = "Occupied" if self.is_occupied else "Available"
#         return f"{self.ward.name} - Bed {self.bed_number} ({status})"


# class Admission(models.Model):
#     patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
#     bed = models.ForeignKey(Bed, on_delete=models.PROTECT)
#     admission_date = models.DateTimeField(default=timezone.now)
#     discharge_date = models.DateTimeField(null=True, blank=True)
#     is_active = models.BooleanField(default=True)
#     reason = models.TextField()

#     def save(self, *args, **kwargs):
#         if self.is_active and not self.discharge_date:
#             self.bed.is_occupied = True
#             self.bed.save()
#         super().save(*args, **kwargs)

#     def discharge(self):
#         self.discharge_date = timezone.now()
#         self.is_active = False
#         self.save()

#         self.bed.is_occupied = False
#         self.bed.save()

#     def __str__(self):
#         return f"{self.patient} admitted to {self.bed}"
