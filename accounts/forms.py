from django import forms
from .models import Admission, Bed, Patient

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = Admission
        fields = ['patient', 'bed', 'reason']

    def __init__(self, *args, **kwargs):
        super(AdmissionForm, self).__init__(*args, **kwargs)
        # Filter: Only show beds that are NOT occupied
        self.fields['bed'].queryset = Bed.objects.filter(is_occupied=False)
        
        # Styling: Add Bootstrap classes for better UI
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})