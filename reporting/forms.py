from django import forms
from .models import CaseReport, Evidence

class CaseReportForm(forms.ModelForm):
    class Meta:
        model = CaseReport
        fields = [
            'incident_description',
            'violence_type',
            'location',
            'date_of_incident',
            'anonymous',
        ]
        widgets = {
            'date_of_incident': forms.DateInput(attrs={'type': 'date'}),
            'incident_description': forms.Textarea(attrs={'rows': 4}),
        }

class EvidenceForm(forms.ModelForm):
    class Meta:
        model = Evidence
        fields = ['file']
