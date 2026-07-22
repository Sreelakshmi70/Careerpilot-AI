from django import forms
from .models import Resume

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['title', 'resume_file']

        widgets = {
    'title': forms.TextInput(attrs={
        'class': 'form-control form-control-lg rounded-4',
        'placeholder': 'Enter resume title'
    }),
    'resume_file': forms.FileInput(attrs={
        'class': 'form-control form-control-lg rounded-4',
        'accept': '.pdf'
    }),
}