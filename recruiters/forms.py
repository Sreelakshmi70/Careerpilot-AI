from django import forms
from .models import Job


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        exclude = ['recruiter', 'created_at']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'qualification': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'skills': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'vacancies': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'job_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'experience': forms.TextInput(attrs={
                'class': 'form-select'
            }),

            'salary': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),

            'deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }