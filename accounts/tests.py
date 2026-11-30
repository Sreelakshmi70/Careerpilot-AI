from django.test import TestCase, Client
from django.urls import reverse
from django.core import mail
from accounts.models import CustomUser

class AccountsAuthTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.student = CustomUser.objects.create_user(
            username='student1',
            email='student1@test.com',
            password='TestPassword123!',
            role='student'
        )
        self.recruiter = CustomUser.objects.create_user(
            username='recruiter1',
            email='recruiter1@test.com',
            password='TestPassword123!',
            role='recruiter'
        )

    def test_login_page_renders_careerpilot_elements(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/login.html')
        content = response.content.decode()
        self.assertIn('Welcome back', content)
        self.assertIn('Sign In to CareerPilot', content)
        self.assertIn('Keep me signed in', content)
        self.assertIn('auth.css', content)

    def test_student_login_redirect(self):
        response = self.client.post(reverse('login'), {
            'email': 'student1@test.com',
            'password': 'TestPassword123!'
        })
        self.assertRedirects(response, reverse('student_dashboard'))

    def test_recruiter_login_redirect(self):
        response = self.client.post(reverse('login'), {
            'email': 'recruiter1@test.com',
            'password': 'TestPassword123!'
        })
        self.assertRedirects(response, reverse('recruiter_dashboard'))

    def test_invalid_login(self):
        response = self.client.post(reverse('login'), {
            'email': 'student1@test.com',
            'password': 'WrongPassword!'
        })
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/login.html')

    def test_logout(self):
        self.client.login(email='student1@test.com', password='TestPassword123!')
        response = self.client.get(reverse('logout'))
        self.assertRedirects(response, reverse('login'))

    def test_register_page_renders_careerpilot_elements(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/register.html')
        content = response.content.decode()
        self.assertIn('Create your account', content)
        self.assertIn('Candidate / Student', content)
        self.assertIn('Recruiter / Employer', content)
        self.assertIn('Create CareerPilot Account', content)

    def test_register_new_student_account(self):
        response = self.client.post(reverse('register'), {
            'username': 'newstudent',
            'email': 'newstudent@example.com',
            'role': 'student',
            'password1': 'StrongPass123!@#',
            'password2': 'StrongPass123!@#'
        })
        self.assertRedirects(response, reverse('login'))
        self.assertTrue(CustomUser.objects.filter(email='newstudent@example.com', role='student').exists())

    def test_register_new_recruiter_account(self):
        response = self.client.post(reverse('register'), {
            'username': 'newrecruiter',
            'email': 'newrecruiter@example.com',
            'role': 'recruiter',
            'password1': 'StrongPass123!@#',
            'password2': 'StrongPass123!@#'
        })
        self.assertRedirects(response, reverse('login'))
        self.assertTrue(CustomUser.objects.filter(email='newrecruiter@example.com', role='recruiter').exists())

    def test_password_reset_page_and_email(self):
        mail.outbox = []
        response = self.client.get(reverse('password_reset'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'accounts/password_reset.html')

        post_response = self.client.post(reverse('password_reset'), {
            'email': 'student1@test.com'
        })
        self.assertRedirects(post_response, reverse('password_reset_done'))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('student1@test.com', mail.outbox[0].to)
        self.assertIn('CareerPilot', mail.outbox[0].subject)
