from django import forms
from .models import Job, RecruiterProfile


class RecruiterProfileForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfile
        fields = ['company_name', 'company_website', 'company_location', 'designation']
        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Acme Innovations Inc.'
            }),
            'company_website': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://company.com'
            }),
            'company_location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Bengaluru / Remote'
            }),
            'designation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Head of Talent Acquisition'
            }),
        }


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        exclude = ['recruiter', 'created_at']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Senior Python / Django Developer'
            }),

            'qualification': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. B.Tech / BCA / MCA or equivalent'
            }),

            'skills': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'e.g. Python, Django, REST API, PostgreSQL, Docker'
            }),

            'vacancies': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Kochi / Remote'
            }),

            'job_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'experience': forms.Select(attrs={
                'class': 'form-select'
            }),

            'salary': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. ₹6,00,000 - ₹9,00,000 PA'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe job roles, responsibilities, and team expectations...'
            }),

            'deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
