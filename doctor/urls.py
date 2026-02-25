from django.urls import path

from . import views

urlpatterns = [
    path("logout/", views.doctor_logout, name="doctor_logout"),
    path("change-password/", views.doctor_change_password, name="doctor_change_password"),
    path("dashboard/", views.doctor_dashboard, name="doctors"),
    path("dashboard/", views.doctor_dashboard, name="doctor_dashboard"),
    path("doctors/patients/", views.patient_list, name="patients_list"),
    path("patients/discharged/", views.discharged_patient_list, name="discharged_patients_list"),
    path("patients/add/", views.patient_create, name="patient_add"),
    path("patients/<int:pk>/edit/", views.patient_update, name="patient_edit"),
    path("patients/<int:pk>/delete/", views.patient_delete, name="patient_delete"),
    path("patients/<int:pk>/history/", views.patient_history, name="patient_history"),
]
