from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import OPDDoctor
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
                return redirect('staff_dashboard')
            else:
                messages.error(request, "You are not a Staff Head")

        # ---------- PHARMACY HEAD ----------
        elif role == 'PHARMACY':
            if hasattr(user, 'pharmacyhead'):
                login(request, user)
                return redirect('pharmacy_dashboard')
            else:
                messages.error(request, "You are not a Pharmacy Head")

        # ---------- WARD MANAGER ----------
        elif role == 'WARD':
            if hasattr(user, 'wardmanager'):
                login(request, user)
                return redirect('ward_dashboard')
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


def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def addopd(request):
    # Only admin allowed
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

        # Check duplicate username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('addopd')

        # Create login user
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # Save OPD Doctor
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

        messages.success(request, "OPD Doctor added successfully")
        return redirect('admin_dashboard')

    return render(request, 'addopd.html')



def opd_dashboard(request):
    return render(request,'opd_dashboard.html')

def doctors(request):
    return render(request,'doctors.html')


def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

from .models import PharmacyHead

# Admin check
def is_admin(user):
    return user.is_authenticated and user.is_superuser

@login_required
@user_passes_test(is_admin)
def add_pharmacy_head(request):

    if request.method == "POST":
        name = request.POST['name']
        mobile = request.POST['mobile']
        aadhar = request.POST['aadhar']
        joining_date = request.POST['joining_date']
        username = request.POST['username']
        password = request.POST['password']
        photo = request.FILES.get('photo')

        # Create User
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # Create Pharmacy Head Profile
        PharmacyHead.objects.create(
            user=user,
            name=name,
            mobile_number=mobile,
            aadhar_number=aadhar,
            joining_date=joining_date,
            photo=photo
        )

        messages.success(request, "Pharmacy Head added successfully")
        return redirect('admin_dashboard')

    return render(request, 'add_pharmacy_head.html')

def pharmacy_dashboard(request):
    return render(request,'pharmacy_dashboard.html')


# ---------staffhead

from .models import StaffHead
@login_required
@user_passes_test(is_admin)
def add_staff_head(request):

    if request.method == "POST":
        name = request.POST['name']
        mobile = request.POST['mobile']
        aadhar = request.POST['aadhar_number']
        joining_date = request.POST['joining_date']
        username = request.POST['username']
        password = request.POST['password']
        photo = request.FILES.get('photo')

        # Create User
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # Create Pharmacy Head Profile
        StaffHead.objects.create(
            user=user,
            name=name,
            mobile_number=mobile,
            aadhar_number=aadhar,
            joining_date=joining_date,
            photo=photo
        )

        messages.success(request, "staff Head added successfully")
        return redirect('admin_dashboard')

    return render(request, 'add_staff_head.html')

def staff_dashboard(request):
    return render(request,'staff_head_dashboard.html')




from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import WardManager

@login_required
def add_ward_manager(request):
    if not request.user.is_superuser:
        return redirect('login')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        name = request.POST.get('name')
        mobile_number = request.POST.get('mobile')
        address = request.POST.get('address')
        aadhar_number = request.POST.get('aadhar_number')
        joining_date = request.POST.get('joining_date')
        photo = request.FILES.get('photo')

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
    doctor.user.delete()   # deletes linked auth user
    doctor.delete()
    return redirect('view_doctors')


@login_required
def update_doctor(request, id):
    doctor = get_object_or_404(OPDDoctor, id=id)

    if request.method == "POST":
        doctor.doctor_name = request.POST.get('doctor_name')
        doctor.mobile = request.POST.get('mobile')
        doctor.specialization = request.POST.get('specialization')
        doctor.save()
        return redirect('view_doctors')

    return render(request, 'admin/update_doctor.html', {'doctor': doctor})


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

        # PHOTO UPDATE (only if new photo uploaded)
        if request.FILES.get('photo'):
            doctor.photo = request.FILES.get('photo')

        doctor.save()

        return redirect('view_doctors')

    return render(request, 'update_doctor.html', {'doctor': doctor})



# # ward manager integration parth

# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib import messages
# from django.utils import timezone
# from .models import Patient, Ward, Bed, Admission
# from .forms import AdmissionForm

# def ward_dashboard(request):
#     wards = Ward.objects.all()
#     total_beds = Bed.objects.count()
#     occupied_beds = Bed.objects.filter(is_occupied=True).count()
#     available_beds = total_beds - occupied_beds

#     return render(
#         request,
#         'ward_manager_dashboard.html',
#         {
#             'wards': wards,
#             'total_beds': total_beds,
#             'occupied': occupied_beds,
#             'available': available_beds,
#         }
#     )
    
    
    
    
    

# def ward_detail(request, ward_id):
#     ward = get_object_or_404(Ward, id=ward_id)
    
#     # FIX: Removed .select_related('patient') because Bed doesn't have a patient field.
#     # We use select_related('ward') if you need ward info for each bed.
#     beds = Bed.objects.filter(ward=ward)

#     # Map bed_id → active admission
#     # We include select_related('patient') here because Admission DOES have a patient.
#     active_admissions = {
#         adm.bed_id: adm
#         for adm in Admission.objects.filter(
#             bed__ward=ward,
#             is_active=True
#         ).select_related('patient') 
#     }

#     return render(
#         request,
#         'ward_detail.html',
#         {
#             'ward': ward,
#             'beds': beds,
#             'active_admissions': active_admissions
#         }
#     )

# def admit_patient(request):
#     if request.method == 'POST':
#         # 1. Get New Patient Data
#         f_name = request.POST.get('first_name')
#         l_name = request.POST.get('last_name')
#         age = request.POST.get('age')
#         gender = request.POST.get('gender')
        
#         # 2. Get Admission Data
#         bed_id = request.POST.get('bed')
#         notes = request.POST.get('notes')

#         # 3. Create the Patient Record first
#         new_patient = Patient.objects.create(
#             first_name=f_name,
#             last_name=l_name,
#         )

#         # 4. Get the Bed and Create Admission
#         bed = get_object_or_404(Bed, id=bed_id)
#         Admission.objects.create(
#         patient=new_patient,
#         bed=bed,
#         is_active=True,
#         reason=notes  # Use 'reason' because that's what is in your models.py
#         )

#         # 5. Mark Bed as Occupied
#         bed.is_occupied = True
#         bed.save()

#         messages.success(request, f"New patient {f_name} {l_name} admitted successfully!")
#         return redirect('ward_dashboard')

#     # GET request: Show only beds that are empty
#     beds = Bed.objects.filter(is_occupied=False).select_related('ward')
#     return render(request, 'admit_patient.html', {'beds': beds})

# def discharge_patient(request, admission_id):
#     admission = get_object_or_404(
#         Admission,
#         id=admission_id,
#         is_active=True
#     )

#     # Simplified: Handle both the confirmation page (POST) and direct link (GET)
#     # depending on how you want your app to behave.
#     if request.method == 'POST' or 'confirm' in request.GET:
#         ward_id = admission.bed.ward.id
#         admission.discharge() # Ensure this method updates bed.is_occupied = False
#         messages.info(
#             request,
#             f"Patient {admission.patient} has been discharged."
#         )
#         return redirect('ward_detail', ward_id=ward_id)

#     return render(
#         request,
#         'confirm_discharge.html',
#         {'admission': admission}
#     )

# def patient_list(request):
#     patients = Patient.objects.all().order_by('last_name')
#     return render(
#         request,
#         'patient_list.html',
#         {'patients': patients}
#     )

# def patient_detail(request, id):
#     patient = get_object_or_404(Patient, id=id)
#     admissions = (
#         Admission.objects
#         .filter(patient=patient)
#         .select_related('bed', 'bed__ward')
#         .order_by('-admission_date')
#     )

#     return render(
#         request,
#         'patient_detail.html',
#         {
#             'patient': patient,
#             'admissions': admissions
#         }
#     )

