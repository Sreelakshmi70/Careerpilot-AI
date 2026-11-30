from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import CustomUser
from recruiters.models import RecruiterProfile, Job
from students.models import StudentProfile
from jobs.models import JobApplication
import datetime

class StudentPortalTests(TestCase):

    def setUp(self):
        self.client = Client()

        # Create Recruiter and jobs
        self.recruiter_user = CustomUser.objects.create_user(
            username='recruiter_hr',
            email='hr@techfirm.com',
            password='password123',
            role='recruiter'
        )
        self.recruiter_profile = RecruiterProfile.objects.create(
            user=self.recruiter_user,
            company_name='TechFirm Solutions',
            company_location='Kochi'
        )

        self.job_python = Job.objects.create(
            recruiter=self.recruiter_profile,
            title='Python Full Stack Engineer',
            location='Kochi, Kerala',
            job_type='Full Time',
            experience='1-2 Years',
            skills='Python, Django, React',
            description='Build full stack web apps.',
            salary='6 LPA',
            deadline=datetime.date.today() + datetime.timedelta(days=20),
            is_active=True
        )

        self.job_react = Job.objects.create(
            recruiter=self.recruiter_profile,
            title='React Frontend Specialist',
            location='Remote',
            job_type='Remote',
            experience='Fresher',
            skills='React, JavaScript, CSS',
            description='Build interactive UI.',
            salary='4 LPA',
            deadline=datetime.date.today() + datetime.timedelta(days=20),
            is_active=True
        )

        # Create Student
        self.student = CustomUser.objects.create_user(
            username='student_raj',
            email='raj@example.com',
            password='password123',
            role='student'
        )

    def test_student_dashboard_access(self):
        self.client.login(email='raj@example.com', password='password123')
        response = self.client.get(reverse('student_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/dashboard.html')

    def test_recruiter_blocked_from_student_dashboard(self):
        self.client.login(email='hr@techfirm.com', password='password123')
        response = self.client.get(reverse('student_dashboard'))
        self.assertRedirects(response, reverse('recruiter_dashboard'))

    def test_student_profile_update(self):
        self.client.login(email='raj@example.com', password='password123')
        response = self.client.post(reverse('student_profile'), {
            'phone': '+919988776655',
            'location': 'Trivandrum, Kerala',
            'skills': 'Python, Django, AWS, Git',
            'github': 'https://github.com/rajdev',
            'linkedin': 'https://linkedin.com/in/rajdev'
        })
        self.assertRedirects(response, reverse('student_profile'))
        profile = StudentProfile.objects.get(user=self.student)
        self.assertEqual(profile.phone, '+919988776655')
        self.assertEqual(profile.location, 'Trivandrum, Kerala')
        self.assertIn('AWS', profile.skills)

    def test_job_search_by_keyword(self):
        self.client.login(email='raj@example.com', password='password123')
        response = self.client.get(reverse('job_list'), {'q': 'Python'})
        self.assertEqual(response.status_code, 200)
        jobs = list(response.context['jobs'])
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0].title, 'Python Full Stack Engineer')

    def test_job_search_by_type_and_location(self):
        self.client.login(email='raj@example.com', password='password123')
        response = self.client.get(reverse('job_list'), {'job_type': 'Remote', 'location': 'Remote'})
        self.assertEqual(response.status_code, 200)
        jobs = list(response.context['jobs'])
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0].title, 'React Frontend Specialist')
