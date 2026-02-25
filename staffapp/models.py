from django.db import models


class Staff(models.Model):

    DEPARTMENT_CHOICES = [
        ('ENT', 'ENT'),
        ('Dentist', 'Dentist'),
        ('Pharmacist', 'Pharmacist'),
        ('Pediatrics', 'Pediatrics'),
        ('Ortho', 'Ortho'),
        ('Radiologist', 'Radiologist'),
        ('ICU', 'ICU'),
        ('Cardiologist', 'Cardiologist'),
        ('Pathology', 'Pathology'),
    ]

    ROLE_CHOICES = [
        ('Nurse', 'Nurse'),
        ('Helper', 'Helper'),
        ('Junior Assistant', 'Junior Assistant'),
        ('Senior Assistant', 'Senior Assistant'),
        ('Sweeper', 'Sweeper'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)

    role = models.CharField(
        max_length=50,
        choices=ROLE_CHOICES,
        null=True,
        blank=True
    )

    department = models.CharField(
        max_length=50,
        choices=DEPARTMENT_CHOICES,
        null=True,
        blank=True
    )

    age = models.IntegerField(null=True, blank=True)

    aadhar = models.CharField(
        max_length=12,
        default='000000000000',
        blank=True
    )

    address = models.TextField(null=True, blank=True)

    photo = models.ImageField(
        upload_to='staff_photos/',
        null=True,
        blank=True
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        null=True,
        blank=True
    )

    # date_of_birth = models.DateField(null=True, blank=True)
    
    mobile = models.BigIntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name