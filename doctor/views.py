from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.db import models
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .decorators import doctor_required
from .forms import (
    DoctorPasswordChangeForm,
    PatientDocumentForm,
    PatientForm,
    PatientRecordForm,
    PatientUpdateForm,
)
from .models import Patient, PatientDocument, PatientRecord


def _get_opd_doctor(user):
    return getattr(user, "opddoctor", None)


def _profile_context(user):
    return {"opd_doctor": _get_opd_doctor(user)}


@require_POST
def doctor_logout(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
@doctor_required
def doctor_change_password(request):
    form = DoctorPasswordChangeForm(request.user, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Password updated successfully.")
        return redirect("doctor_dashboard")
    context = {"form": form}
    context.update(_profile_context(request.user))
    return render(request, "change_password.html", context)


@login_required(login_url="login")
@doctor_required
def doctor_dashboard(request):
    opd_doctor = _get_opd_doctor(request.user)
    if opd_doctor is None:
        messages.error(request, "This account is not authorized for doctor access.")
        return redirect("login")

    today = timezone.localdate()
    last_week = today - timedelta(days=6)

    patients = Patient.objects.filter(doctor=opd_doctor, is_active=True)

    total_patients = patients.count()
    todays_patients = patients.filter(admission_date=today).count()
    male_count = patients.filter(gender=Patient.GENDER_MALE).count()
    female_count = patients.filter(gender=Patient.GENDER_FEMALE).count()
    new_patients = patients.filter(admission_date__gte=last_week).count()
    discharged_count = patients.filter(status=Patient.STATUS_DISCHARGED).count()

    recent_patients = patients.order_by("-admission_date", "-created_at")[:5]
    top_problems = (
        patients.values("problem")
        .annotate(count=Count("id"))
        .order_by("-count")[:3]
    )

    context = {
        "opd_doctor": opd_doctor,
        "total_patients": total_patients,
        "todays_patients": todays_patients,
        "male_count": male_count,
        "female_count": female_count,
        "new_patients": new_patients,
        "discharged_count": discharged_count,
        "recent_patients": recent_patients,
        "top_problems": top_problems,
    }
    return render(request, "home.html", context)


def _build_patient_list_context(
    request, patients, force_status="", allowed_statuses=None
):
    query = request.GET.get("q", "").strip()
    gender = request.GET.get("gender", "").strip()
    status = request.GET.get("status", "").strip()
    date_from = request.GET.get("date_from", "").strip()
    date_to = request.GET.get("date_to", "").strip()

    if query:
        patients = patients.filter(
            models.Q(name__icontains=query)
            | models.Q(patient_id__icontains=query)
            | models.Q(contact__icontains=query)
        )
    if gender:
        patients = patients.filter(gender=gender)
    if force_status:
        status = force_status
        patients = patients.filter(status=force_status)
    elif status:
        if allowed_statuses and status not in allowed_statuses:
            status = ""
        else:
            patients = patients.filter(status=status)
    if not force_status and not status:
        patients = patients.filter(is_active=True)
        if allowed_statuses:
            patients = patients.filter(status__in=allowed_statuses)
    if date_from:
        patients = patients.filter(admission_date__gte=date_from)
    if date_to:
        patients = patients.filter(admission_date__lte=date_to)

    sort = request.GET.get("sort", "created")
    direction = request.GET.get("direction", "desc")
    sort_map = {
        "id": "patient_id",
        "name": "name",
        "age": "age",
        "status": "status",
        "admitted": "admission_date",
        "created": "created_at",
    }
    order_field = sort_map.get(sort, "created_at")
    if direction == "asc":
        patients = patients.order_by(order_field)
    else:
        patients = patients.order_by(f"-{order_field}")

    paginator = Paginator(patients, 10)
    page_obj = paginator.get_page(request.GET.get("page"))

    params_no_page = request.GET.copy()
    params_no_page.pop("page", None)
    query_without_page = params_no_page.urlencode()

    def build_sort_url(key):
        params = request.GET.copy()
        params.pop("page", None)
        if sort == key:
            params["direction"] = "asc" if direction == "desc" else "desc"
        else:
            params["direction"] = "asc"
        params["sort"] = key
        return params.urlencode()

    sort_urls = {
        "id": build_sort_url("id"),
        "name": build_sort_url("name"),
        "age": build_sort_url("age"),
        "status": build_sort_url("status"),
        "admitted": build_sort_url("admitted"),
    }
    return {
        "patients": page_obj,
        "page_obj": page_obj,
        "query": query,
        "gender": gender,
        "status": status,
        "date_from": date_from,
        "date_to": date_to,
        "sort": sort,
        "direction": direction,
        "sort_urls": sort_urls,
        "query_without_page": query_without_page,
        "force_status": force_status,
    }


@login_required(login_url="login")
@doctor_required
def patient_list(request):
    opd_doctor = _get_opd_doctor(request.user)
    patients = Patient.objects.filter(doctor=opd_doctor)
    context = _build_patient_list_context(
        request,
        patients,
        allowed_statuses=[Patient.STATUS_ADMITTED, Patient.STATUS_IN_TREATMENT],
    )
    context["page_title"] = "Patients"
    context["show_add_button"] = True
    context["show_status_filter"] = True
    context.update(_profile_context(request.user))
    return render(request, "patients_list.html", context)


@login_required(login_url="login")
@doctor_required
def discharged_patient_list(request):
    opd_doctor = _get_opd_doctor(request.user)
    patients = Patient.objects.filter(doctor=opd_doctor)
    context = _build_patient_list_context(
        request, patients, force_status=Patient.STATUS_DISCHARGED
    )
    context["page_title"] = "Discharged Patients"
    context["show_add_button"] = False
    context["show_status_filter"] = True
    context.update(_profile_context(request.user))
    return render(request, "patients_list.html", context)


@login_required(login_url="login")
@doctor_required
def patient_create(request):
    opd_doctor = _get_opd_doctor(request.user)
    form = PatientForm(request.POST or None, opd_doctor=opd_doctor)
    if request.method == "POST" and form.is_valid():
        patient = form.save(commit=False)
        patient.doctor = opd_doctor
        patient.specialization = (opd_doctor.specialization or "").strip()
        patient.save()
        messages.success(request, "Patient added successfully.")
        return redirect("patients_list")
    context = {"form": form, "title": "Add Patient"}
    context.update(_profile_context(request.user))
    return render(request, "patient_form.html", context)


@login_required(login_url="login")
@doctor_required
def patient_update(request, pk):
    opd_doctor = _get_opd_doctor(request.user)
    patient = get_object_or_404(
        Patient,
        pk=pk,
        doctor=opd_doctor,
        is_active=True,
    )
    form = PatientUpdateForm(
        request.POST or None, instance=patient, opd_doctor=opd_doctor
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Patient updated successfully.")
        return redirect("patients_list")
    context = {"form": form, "title": "Update Patient"}
    context.update(_profile_context(request.user))
    return render(request, "patient_form.html", context)


@login_required(login_url="login")
@doctor_required
@require_POST
def patient_delete(request, pk):
    opd_doctor = _get_opd_doctor(request.user)
    patient = get_object_or_404(
        Patient,
        pk=pk,
        doctor=opd_doctor,
    )
    patient.delete()
    messages.success(request, "Patient deleted.")
    return redirect("patients_list")


@login_required(login_url="login")
@doctor_required
def patient_history(request, pk):
    opd_doctor = _get_opd_doctor(request.user)
    patient = get_object_or_404(
        Patient,
        pk=pk,
        doctor=opd_doctor,
        is_active=True,
    )
    records = PatientRecord.objects.filter(patient=patient).order_by("-visit_date")
    documents = PatientDocument.objects.filter(patient=patient).order_by("-uploaded_at")

    record_form = PatientRecordForm(prefix="record")
    document_form = PatientDocumentForm(prefix="document")

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "add_record":
            record_form = PatientRecordForm(request.POST, prefix="record")
        if action == "add_record" and record_form.is_valid():
            record = record_form.save(commit=False)
            record.patient = patient
            record.doctor = opd_doctor
            last_visit = (
                PatientRecord.objects.filter(patient=patient).order_by("-visit_no").first()
            )
            record.visit_no = 1 if last_visit is None else last_visit.visit_no + 1
            record.save()
            messages.success(request, "Record added.")
            return redirect("patient_history", pk=patient.pk)

        if action == "add_document":
            document_form = PatientDocumentForm(
                request.POST, request.FILES, prefix="document"
            )
        if action == "add_document" and document_form.is_valid():
            patient_document = document_form.save(commit=False)
            patient_document.patient = patient
            patient_document.doctor = opd_doctor
            patient_document.save()
            messages.success(request, "Document uploaded.")
            return redirect("patient_history", pk=patient.pk)

    context = {
        "patient": patient,
        "records": records,
        "documents": documents,
        "record_form": record_form,
        "document_form": document_form,
    }
    context.update(_profile_context(request.user))
    return render(request, "patient_history.html", context)
