from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from accounts.models import CustomUser
from resumes.models import Resume

class ResumeUploadValidationTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.student = CustomUser.objects.create_user(
            username='student_resume',
            email='resume_student@test.com',
            password='password123',
            role='student'
        )
        self.recruiter = CustomUser.objects.create_user(
            username='recruiter_resume',
            email='resume_recruiter@test.com',
            password='password123',
            role='recruiter'
        )

    def test_upload_valid_pdf_resume(self):
        self.client.login(email='resume_student@test.com', password='password123')
        # Valid PDF starting with %PDF-1.4 header
        pdf_content = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF"
        uploaded_file = SimpleUploadedFile("my_resume.pdf", pdf_content, content_type="application/pdf")

        response = self.client.post(reverse('upload_resume'), {
            'title': 'Senior Software Engineer CV',
            'resume_file': uploaded_file
        })
        self.assertRedirects(response, reverse('resume_list'))
        self.assertTrue(Resume.objects.filter(user=self.student, title='Senior Software Engineer CV').exists())

    def test_reject_non_pdf_file(self):
        self.client.login(email='resume_student@test.com', password='password123')
        text_file = SimpleUploadedFile("malicious.exe", b"MZThis is not a PDF", content_type="application/octet-stream")

        response = self.client.post(reverse('upload_resume'), {
            'title': 'Test File',
            'resume_file': text_file
        })
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'resume_file', 'Invalid file format. Only PDF files are supported.')

    def test_reject_oversized_pdf_file(self):
        self.client.login(email='resume_student@test.com', password='password123')
        # Generate 6MB file
        oversized_content = b"%PDF" + (b"0" * (6 * 1024 * 1024))
        oversized_file = SimpleUploadedFile("huge_resume.pdf", oversized_content, content_type="application/pdf")

        response = self.client.post(reverse('upload_resume'), {
            'title': 'Huge File',
            'resume_file': oversized_file
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)

    def test_recruiter_blocked_from_uploading_resume(self):
        self.client.login(email='resume_recruiter@test.com', password='password123')
        response = self.client.get(reverse('upload_resume'))
        self.assertRedirects(response, reverse('recruiter_dashboard'))
