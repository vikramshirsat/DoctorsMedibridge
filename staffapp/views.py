from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Staff
from django.db.models import Count
# from django.contrib.auth import logout

# ---------------------------
# Staff Dashboard
# ---------------------------
def home(request):
    return render(request, 'staff_home.html')


# ---------------------------
# View All Staff
# ---------------------------
def view_staff(request):
    staff_qs = Staff.objects.all()

    # Get role filter from GET parameter
    role_filter = request.GET.get('role')
    if role_filter:
        staff_qs = staff_qs.filter(role=role_filter)

    # Count all roles safely
    role_summary = {}
    all_roles = Staff.objects.values_list('role', flat=True).distinct()
    for role in all_roles:
        count = Staff.objects.filter(role=role).count()
        # Replace spaces with underscores for template keys
        key = role.replace(" ", "_")
        role_summary[key] = count

    # Total staff count
    role_summary['Total_Staff'] = Staff.objects.count()

    return render(request, 'view_staff.html', {
        'staff_list': staff_qs,
        'role_summary': role_summary,
        'role_filter': role_filter or "All"
    })
# ---------------------------
# Add Staff
# ---------------------------
def add_staff(request):
    if request.method == 'POST':
        photo = request.FILES.get('photo') 
        name = request.POST.get('name')
        role = request.POST.get('role')
        department = request.POST.get('department')
        age = request.POST.get('age')
        aadhar = request.POST.get('aadhar')
        address = request.POST.get('address')
        mobile = request.POST.get('mobile')
        gender = request.POST.get('gender')
        

        # Save to database
        Staff.objects.create(
            name=name,
            role=role,
            department=department,
            age=age,
            aadhar=aadhar,
            address=address,
            photo=photo,
            mobile=mobile,
            gender=gender
            
        )

        # Redirect to view staff page after saving
        messages.success(request, "Staff added successfully!")
        return redirect('add_staff')

    return render(request, 'add_staff.html')


# ---------------------------
# Update Staff
# ---------------------------
def update_staff(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':
        staff.name = request.POST.get('name')
        staff.role = request.POST.get('role')
        staff.department = request.POST.get('department')
        staff.age = request.POST.get('age')
        staff.aadhar = request.POST.get('aadhar')
        staff.address = request.POST.get('address')
        staff.mobile = request.POST.get('mobile')
        staff.gender = request.POST.get('gender')
        if 'photo' in request.FILES:
            staff.photo = request.FILES['photo']
        
        staff.save()
        messages.success(request, "Staff updated successfully!")
        # return redirect('update_staff', id=staff.id)
        return redirect("view_staff")

    return render(request, 'update_staff.html', {'staff': staff})


# ---------------------------
# Delete Staff
# ---------------------------
def delete_staff(request, id):
    staff = get_object_or_404(Staff, id=id)
    staff.delete()
    messages.success(request, "Staff deleted successfully!")
    return redirect('view_staff')

def logout(request):
    logout(request)
    return redirect('login')