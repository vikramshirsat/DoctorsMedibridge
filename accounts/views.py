from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import OPDDoctor
from .models import StaffHead
from .models import PharmacyHead
from .models import WardManager
import random
import string
from django.contrib.auth.decorators import login_required, user_passes_test

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, "Invalid username or password")
            return redirect('login')

        # ---------- ADMIN ----------
        if role == 'ADMIN':
            if user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')
            else:
                messages.error(request, "You are not authorized as Admin")

        # ---------- OPD DOCTOR ----------
        elif role == 'OPD':
            if hasattr(user, 'opddoctor'):
                login(request, user)
                return redirect('doctors')
            else:
                messages.error(request, "You are not an OPD Doctor")

        # ---------- STAFF HEAD ----------
        elif role == 'STAFF':
            if hasattr(user, 'staffhead'):
                login(request, user)
                return redirect('staff_home') 
            else:
                messages.error(request, "You are not a Staff Head")

        # ---------- PHARMACY HEAD ----------
        elif role == 'PHARMACY':
            if hasattr(user, 'pharmacyhead'):
                login(request, user)
                return redirect('billing_dashboard')
            else:  
                messages.error(request, "You are not a Pharmacy Head")

        # ---------- WARD MANAGER ----------
        elif role == 'WARD':
            if hasattr(user, 'wardmanager'):
                login(request, user)
                return redirect('ward_manager_dashboard')
            else:
                messages.error(request, "You are not a Ward Manager")

        else:
            messages.error(request, "Invalid role selected")

    return render(request, 'login.html')



def admin_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if not request.user.is_superuser:
        return redirect('login')

    return render(request, 'admin.html')

from .models import OPDDoctor

def admin_dashboard(request):
    total_opd_doctors = OPDDoctor.objects.count()

    context = {
        'total_opd_doctors': total_opd_doctors,
    }
    return render(request, 'admin.html', context)

def admin_dashboard(request):

    ward_manager_exists = WardManager.objects.exists()
    pharmacy_head_exists = PharmacyHead.objects.exists()
    staff_head_exists = StaffHead.objects.exists()

    return render(request, "admin.html", {
        "ward_manager_exists": ward_manager_exists,
        "pharmacy_head_exists": pharmacy_head_exists,
        "staff_head_exists": staff_head_exists
    })

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def addopd(request):
    if not request.user.is_superuser:
        return redirect('login')

    if request.method == "POST":
        doctor_name = request.POST.get('doctor_name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        aadhar = request.POST.get('aadhar')
        address = request.POST.get('address')
        specialization = request.POST.get('specialization')
        qualification = request.POST.get('qualification')
        fee = request.POST.get('fee')
        status = request.POST.get('status')
        username = request.POST.get('username')
        password = request.POST.get('password')
        photo = request.FILES.get('photo')

        if User.objects.filter(username=username).exists():
            return redirect('addopd')

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        OPDDoctor.objects.create(
            user=user,
            doctor_name=doctor_name,
            mobile=mobile,
            email=email,
            aadhar=aadhar,
            address=address,
            specialization=specialization,
            qualification=qualification,
            consultation_fee=fee,
            status=status,
            photo=photo
        )
        return redirect('admin_dashboard')

    return render(request, 'addopd.html')



def opd_dashboard(request):
    return render(request,'opd_dashboard.html')

def doctors(request):
    return render(request,'doctors.html')


def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=8))



# =================================
from django.shortcuts import render
from .models import OPDDoctor


def view_opd_doctors(request):
    doctors = OPDDoctor.objects.all()
    return render(request, 'showdoctors.html', {'doctors': doctors})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import OPDDoctor


def update_opd_doctor(request, pk):
    doctor = get_object_or_404(OPDDoctor, pk=pk)

    if request.method == "POST":
        doctor.doctor_name = request.POST.get('doctor_name')
        doctor.mobile = request.POST.get('mobile')
        doctor.email = request.POST.get('email')
        doctor.specialization = request.POST.get('specialization')
        doctor.fee = request.POST.get('fee')
        doctor.status = request.POST.get('status')
        doctor.save()

        return redirect('view_opd_doctors')

    return render(request, 'update_doctor.html', {'doctor': doctor})


def delete_opd_doctor(request, pk):
    doctor = get_object_or_404(OPDDoctor, pk=pk)
    doctor.delete()
    return redirect('view_opd_doctors')

def delete_opd_doctor(request, pk):
    doctor = get_object_or_404(OPDDoctor, pk=pk)
    doctor.delete()
    return redirect('view_opd_doctors')
# ==================================
# Admin check
def is_admin(user):
    return user.is_authenticated and user.is_superuser
@login_required
@user_passes_test(is_admin)
def add_pharmacy_head(request):

    if PharmacyHead.objects.exists():
        return redirect('admin_dashboard')

    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        aadhar = request.POST.get('aadhar')
        joining_date = request.POST.get('joining_date')
        username = request.POST.get('username')
        password = request.POST.get('password')
        photo = request.FILES.get('photo')

        if User.objects.filter(username=username).exists():
            return redirect('add_pharmacy_head')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        PharmacyHead.objects.create(
            user=user,
            name=name,
            mobile_number=mobile,
            aadhar_number=aadhar,
            joining_date=joining_date,
            photo=photo
        )

        return redirect('admin_dashboard')

    return render(request, 'add_pharmacy_head.html')

@login_required
@user_passes_test(is_admin)
def view_pharmacy_head(request):
    pharmacy_head = PharmacyHead.objects.first()
    return render(request, 'view_pharmacy_head.html', {
        'pharmacy_head': pharmacy_head
    })


@login_required
@user_passes_test(is_admin)
def update_pharmacy_head(request, id):

    pharmacy_head = PharmacyHead.objects.get(id=id)

    if request.method == "POST":
        pharmacy_head.name = request.POST.get('name')
        pharmacy_head.mobile_number = request.POST.get('mobile')
        pharmacy_head.aadhar_number = request.POST.get('aadhar')
        pharmacy_head.address = request.POST.get('address')
        pharmacy_head.joining_date = request.POST.get('joining_date')

        if request.FILES.get('photo'):
            pharmacy_head.photo = request.FILES.get('photo')
        pharmacy_head.save()
        return redirect('view_pharmacy_head')

    return render(request, 'update_pharmacy_head.html', {
        'pharmacy_head': pharmacy_head
    })


@login_required
@user_passes_test(is_admin)
def delete_pharmacy_head(request, id):
    pharmacy_head = PharmacyHead.objects.get(id=id)
    pharmacy_head.user.delete() 
    return redirect('admin_dashboard')

def pharmacy_dashboard(request):
    return render(request,'pharmacy_dashboard.html')

@login_required
@user_passes_test(is_admin)
def add_staff_head(request):

    if StaffHead.objects.exists():
        return redirect('admin_dashboard')

    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        aadhar = request.POST.get('aadhar_number')
        
        joining_date = request.POST.get('joining_date')
        username = request.POST.get('username')
        password = request.POST.get('password')
        photo = request.FILES.get('photo')

        if User.objects.filter(username=username).exists():
            return redirect('add_staff_head')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        StaffHead.objects.create(
            user=user,
            name=name,
            mobile_number=mobile,
         
            aadhar_number=aadhar,
            joining_date=joining_date,
            photo=photo
        )

        return redirect('admin_dashboard')

    return render(request, 'add_staff_head.html')


@login_required
@user_passes_test(is_admin)
def view_staff_head(request):
    staff_head = StaffHead.objects.first()
    return render(request, 'view_staff_head.html', {
        'staff_head': staff_head
    })

@login_required
@user_passes_test(is_admin)
def update_staff_head(request, id):

    staff_head = StaffHead.objects.get(id=id)

    if request.method == "POST":
        staff_head.name = request.POST.get('name')
        staff_head.mobile_number = request.POST.get('mobile')
        staff_head.aadhar_number = request.POST.get('aadhar')
        staff_head.address = request.POST.get('address')
        staff_head.joining_date = request.POST.get('joining_date')

        if request.FILES.get('photo'):
            staff_head.photo = request.FILES.get('photo')

        staff_head.save()
        return redirect('view_staff_head')

    return render(request, 'update_staff_head.html', {
        'staff_head': staff_head
    })


@login_required
@user_passes_test(is_admin)
def delete_staff_head(request, id):

    staff_head = StaffHead.objects.get(id=id)
    staff_head.user.delete() 
    return redirect('admin_dashboard')

@login_required
@user_passes_test(is_admin)
def delete_ward_manager(request, id):
    ward_manager = ward_manager.objects.get(id=id)
    ward_manager.user.delete() 
    return redirect('admin_dashboard')



def staff_dashboard(request):
    return render(request,'staff_head_dashboard.html')

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


@login_required
def add_ward_manager(request):
    if not request.user.is_superuser:
        return redirect('login')
    if WardManager.objects.exists():
        return redirect('admin_dashboard')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        name = request.POST.get('name')
        mobile_number = request.POST.get('mobile')
        address = request.POST.get('address')
        aadhar_number = request.POST.get('aadhar_number')
        joining_date = request.POST.get('joining_date')
        photo = request.FILES.get('photo')

        if User.objects.filter(username=username).exists():
            return redirect('add_ward_manager')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        WardManager.objects.create(
            user=user,
            name=name,
            mobile_number=mobile_number,
            address=address,
            aadhar_number=aadhar_number,
            joining_date=joining_date,
            photo=photo
        )

        return redirect('admin_dashboard')

    return render(request, 'add_ward_manager.html')

@login_required
@user_passes_test(is_admin)
def view_ward_manager(request):
    ward_manager = WardManager.objects.all()
    return render(request, 'view_ward_manager.html', {'ward_manager': ward_manager})


@login_required
@user_passes_test(is_admin)
def update_ward_manager(request, id):
    ward_manager = get_object_or_404(WardManager, id=id)

    if request.method == "POST":
        ward_manager.name = request.POST['name']
        ward_manager.mobile_number = request.POST['mobile']
        ward_manager.aadhar_number = request.POST['aadhar']
        ward_manager.address = request.POST['address']
        ward_manager.joining_date = request.POST['joining_date']

        if request.FILES.get('photo'):
            ward_manager.photo = request.FILES.get('photo')

        ward_manager.save()

        return redirect('view_ward_manager')

    return render(request, 'update_ward_manager.html', {'ward_manager': ward_manager})


@login_required
@user_passes_test(is_admin)
def delete_ward_manager(request, id):
    ward_manager = get_object_or_404(WardManager, id=id)
    ward_manager.user.delete() 
    return redirect('admin_dashboard')



def ward_manager_dashboard(request):
    wards = Ward.objects.all()
    total_beds = Bed.objects.count()
    occupied_beds = Bed.objects.filter(is_occupied=True).count()
    available_beds = total_beds - occupied_beds

    return render(
        request,
        'ward_manager_dashboard.html',
        {
            'wards': wards,
            'total_beds': total_beds,
            'occupied': occupied_beds,
            'available': available_beds,
        }
    )


# ###################################3
from django.shortcuts import render, redirect, get_object_or_404
from .models import OPDDoctor
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

def showdoctors(request):
    return render(request,'showdoctors.html')

@login_required
def view_doctors(request):
    doctors = OPDDoctor.objects.select_related('user').all()
    return render(request, 'showdoctors.html', {'doctors': doctors})


@login_required
def delete_doctor(request, id):
    doctor = get_object_or_404(OPDDoctor, id=id)
    doctor.user.delete()
    doctor.delete()
    return redirect('view_doctors')



from django.shortcuts import render, redirect, get_object_or_404
from .models import OPDDoctor
from django.contrib.auth.decorators import login_required

@login_required
def update_doctor(request, id):
    doctor = get_object_or_404(OPDDoctor, id=id)

    if request.method == "POST":
        doctor.doctor_name = request.POST.get('doctor_name')
        doctor.mobile = request.POST.get('mobile')
        doctor.email = request.POST.get('email')
        doctor.specialization = request.POST.get('specialization')
        doctor.qualification = request.POST.get('qualification')
        doctor.consultation_fee = request.POST.get('consultation_fee')
        doctor.status = request.POST.get('status')
        doctor.address = request.POST.get('address')

        if request.FILES.get('photo'):
            doctor.photo = request.FILES.get('photo')

        doctor.save()

        return redirect('view_doctors')

    return render(request, 'update_doctor.html', {'doctor': doctor})



# ward manager integration parth
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Patient, Ward, Bed, Admission
from .forms import AdmissionForm

def ward_dashboard(request):
    wards = Ward.objects.all()
    total_beds = Bed.objects.count()
    occupied_beds = Bed.objects.filter(is_occupied=True).count()
    available_beds = total_beds - occupied_beds

    return render(
        request,
        'ward_manager_dashboard.html',
        {
            'wards': wards,
            'total_beds': total_beds,
            'occupied': occupied_beds,
            'available': available_beds,
        }
    )
    
def ward_detail(request, ward_id):
    ward = get_object_or_404(Ward, id=ward_id)
    beds = Bed.objects.filter(ward=ward)

    active_admissions = {
        adm.bed_id: adm
        for adm in Admission.objects.filter(
            bed__ward=ward,
            is_active=True
        ).select_related('patient') 
    }

    return render(
        request,
        'ward_detail.html',
        {
            'ward': ward,
            'beds': beds,
            'active_admissions': active_admissions
        }
    )

def admit_patient(request):
    if request.method == 'POST':

        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        
        bed_id = request.POST.get('bed')
        notes = request.POST.get('notes')
        new_patient = Patient.objects.create(
            first_name=f_name,
            last_name=l_name,
        )

        bed = get_object_or_404(Bed, id=bed_id)
        Admission.objects.create(
        patient=new_patient,
        bed=bed,
        is_active=True,
        reason=notes  #
        )

        bed.is_occupied = True
        bed.save()

        messages.success(request, f"New patient {f_name} {l_name} admitted successfully!")
        return redirect('ward_dashboard')

    beds = Bed.objects.filter(is_occupied=False).select_related('ward')
    return render(request, 'admit_patient.html', {'beds': beds})

def discharge_patient(request, admission_id):
    admission = get_object_or_404(
        Admission,
        id=admission_id,
        is_active=True
    )
    if request.method == 'POST' or 'confirm' in request.GET:
        ward_id = admission.bed.ward.id
        admission.discharge()
        messages.info(
            request,
            f"Patient {admission.patient} has been discharged."
        )
        return redirect('ward_detail', ward_id=ward_id)

    return render(
        request,
        'confirm_discharge.html',
        {'admission': admission}
    )

def patient_list(request):
    patients = Patient.objects.all().order_by('last_name')
    return render(
        request,
        'patient_list.html',
        {'patients': patients}
    )

def patient_detail(request, id):
    patient = get_object_or_404(Patient, id=id)
    admissions = (
        Admission.objects
        .filter(patient=patient)
        .select_related('bed', 'bed__ward')
        .order_by('-admission_date')
    )

    return render(
        request,
        'patient_detail.html',
        {
            'patient': patient,
            'admissions': admissions
        }
    )



