from django import forms
from .models import Bill, BillItem
from django.forms import inlineformset_factory

TIMING_CHOICES = [
    ('Morning', 'Morning'),
    ('Afternoon', 'Afternoon'),
    ('Evening', 'Evening'),
    ('Night', 'Night'),
]

class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = ['patient_name', 'patient_mobile_no']
        exclude = [
            'invoice_no',
            'invoice_date',
            'total_amount',
            'payment_status',          
            'razorpay_order_id',       
            'razorpay_payment_id',     
        ]
        widgets = {
            'patient_id': forms.TextInput(attrs={'class': 'form-control'}),
            'patient_name': forms.TextInput(attrs={'class': 'form-control'}),
            'patient_mobile_no': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_patient_id(self):
        patient_id = self.cleaned_data.get('patient_id')
        if Bill.objects.filter(patient_id=patient_id).exclude(id=self.instance.id).exists():
            raise forms.ValidationError("Patient ID already exists!")
        return patient_id

class BillItemForm(forms.ModelForm):
    timing = forms.MultipleChoiceField(
        choices=TIMING_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False   # ✅ VERY IMPORTANT
    )

    class Meta:
        model = BillItem
        fields = ['medicine_name', 'quantity', 'price', 'timing']
        widgets = {
            'medicine_name': forms.TextInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def clean_timing(self):
        timing_list = self.cleaned_data.get('timing')
        if timing_list:
            return ",".join(timing_list)
        return ""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk and self.instance.timing:
            self.initial['timing'] = self.instance.timing.split(',')

BillItemFormSet = inlineformset_factory(
    parent_model=Bill,
    model=BillItem,
    form=BillItemForm,
    extra=1,
    can_delete=True
)