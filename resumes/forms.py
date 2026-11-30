from django import forms
from .models import Resume

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['title', 'resume_file']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control form-control-lg rounded-4',
                'placeholder': 'e.g. Software Engineer Resume (2026)'
            }),
            'resume_file': forms.FileInput(attrs={
                'class': 'form-control form-control-lg rounded-4',
                'accept': '.pdf'
            }),
        }

    def clean_resume_file(self):
        resume_file = self.cleaned_data.get('resume_file')
        if not resume_file:
            raise forms.ValidationError("Please upload a resume file.")

        # 1. File extension validation
        if not resume_file.name.lower().endswith('.pdf'):
            raise forms.ValidationError("Invalid file format. Only PDF files are supported.")

        # 2. Maximum file size validation (5 MB)
        max_size = 5 * 1024 * 1024  # 5 Megabytes
        if resume_file.size > max_size:
            raise forms.ValidationError(
                f"File size exceeds 5MB limit ({resume_file.size / (1024 * 1024):.1f}MB uploaded). Please upload a smaller PDF."
            )

        # 3. PDF Header Magic Bytes validation
        try:
            resume_file.seek(0)
            header = resume_file.read(4)
            resume_file.seek(0)
            if header != b'%PDF':
                raise forms.ValidationError("The uploaded file does not appear to be a valid PDF document.")
        except Exception:
            raise forms.ValidationError("Unable to verify the integrity of the uploaded PDF file.")

        return resume_file
