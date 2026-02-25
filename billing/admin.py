from django.contrib import admin
from .models import Bill, BillItem

# Register your models here.

class BillItemInline(admin.TabularInline):
    model = BillItem
    extra = 0

@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ('invoice_no', 'patient_name', 'invoice_date', 'total_amount')
    inlines = [BillItemInline]