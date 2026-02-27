# from django.contrib import admin
from django.urls import path
from accounts import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    # path('django-admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('addopd/',views.addopd , name='addopd'),
    path('opd_dashboard',views.opd_dashboard,name='opd_dashboard'),
    # path('doctors/',views.doctors,name='doctors'),
    path('add-pharmacy-head/', views.add_pharmacy_head, name='add_pharmacy_head'),
    # path('pharmacy_dashboard/',views.pharmacy_dashboard , name='pharmacy_dashboard'),
    path('add_staff_head/',views.add_staff_head,name='add_staff_head'),
    # path('staff_dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('add_ward_manager/',views.add_ward_manager,name='add_ward_manager'),
    path('ward_manager_dashboard/', views.ward_manager_dashboard, name='ward_manager_dashboard'),
    path('showdoctors/',views.showdoctors , name = 'showdoctors'),
    path('doctors/', views.view_doctors, name='view_doctors'),
path('update-opd-doctor/<int:pk>/', views.update_opd_doctor, name='update_opd_doctor'),
path('delete-opd-doctor/<int:pk>/', views.delete_opd_doctor, name='delete_opd_doctor'),
    
    
    path('view-pharmacy-head/', views.view_pharmacy_head, name='view_pharmacy_head'),
    path('update-pharmacy-head/<int:id>/', views.update_pharmacy_head, name='update_pharmacy_head'),
path('delete-pharmacy-head/<int:id>/', views.delete_pharmacy_head, name='delete_pharmacy_head'),
path('view-staff-head/', views.view_staff_head, name='view_staff_head'),
path('update-staff-head/<int:id>/', views.update_staff_head, name='update_staff_head'),
path('delete-staff-head/<int:id>/', views.delete_staff_head, name='delete_staff_head'),
path('view-ward-manager/', views.view_ward_manager, name='view_ward_manager'),
path('update-ward-manager/<int:id>/', views.update_ward_manager, name='update_ward_manager'),
path('delete-ward-manager/<int:id>/', views.delete_ward_manager, name='delete_ward_manager'),
path('view-opd-doctors/', views.view_opd_doctors, name='view_opd_doctors'),

    
    
    
    # parth integration 
    # Dashboard
    path('ward_dashboard/', views.ward_dashboard, name='ward_dashboard'),

    # Ward & Bed View
    path('ward/<int:ward_id>/', views.ward_detail, name='ward_detail'),

    # Patient Admission & Discharge
    path('admit/', views.admit_patient, name='admit_patient'),
    path('discharge/<int:admission_id>/', views.discharge_patient, name='discharge_patient'),
    

    # Patient Pages
    path('patients/', views.patient_list, name='patient_list'),
    path('patient/<int:id>/', views.patient_detail, name='patient_detail'),


]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
