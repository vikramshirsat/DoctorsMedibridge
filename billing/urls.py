from django.urls import path
from . import views

urlpatterns = [
    path('billing/pharmacy_dashboard', views.home, name='billing_dashboard'),
    path('pharmacy_home/',views.home,name='pharmacy_home'),
    path('create-bill/', views.create_bill, name='create_bill'),
    path('view-bills/', views.view_all_bills, name='view_all_bills'),
    path('update-bill/<int:id>/', views.update_bill, name='update_bill'),
    path('delete-bill/<int:id>/', views.delete_bill, name='delete_bill'),
    path('bill-summary/<int:id>/', views.bill_summary, name='bill_summary'),
    
    
    path('create-payment/<int:id>/', views.create_payment, name='create_payment'),
    path('payment-success/<int:id>/', views.payment_success, name='payment_success'),
    path("cash-payment/<int:id>/", views.mark_cash_payment, name="cash_payment"),
]
