from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='staff_home'),
    # path('', views.home, name='staff_home'),
    path('add/', views.add_staff, name='add_staff'),
    # path('view/', views.view_staff, name='view_staff'),
    path('view/', views.view_staff, name='view_staff'),
    path('update/<int:id>/', views.update_staff, name='update_staff'),
    path('delete/<int:id>/', views.delete_staff, name='delete_staff'),
    # path('logout/', views.logout, name='logout'),
]
