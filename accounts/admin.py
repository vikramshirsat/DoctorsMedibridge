# from django.contrib import admin
# from .models import Ward, Bed, Admission, Patient

# class BedInline(admin.TabularInline):
#     model = Bed
#     extra = 1

# @admin.register(Ward)
# class WardAdmin(admin.ModelAdmin):
#     inlines = [BedInline]
#     list_display = ('name', 'ward_type', 'floor_number')

# @admin.register(Admission)
# class AdmissionAdmin(admin.ModelAdmin):
#     list_display = ('patient', 'bed', 'admission_date', 'is_active')
#     list_filter = ('is_active', 'admission_date')

# admin.site.register(Bed)
# admin.site.register(Patient)