from django.test import TestCase, Client
from django.urls import reverse
from django.core import mail
from accounts.models import CustomUser
from recruiters.models import RecruiterProfile, Job
from jobs.models import JobApplication
from resumes.models import Resume
import datetime

class RecruiterATSTests(TestCase):

    def setUp(self):
        self.client = Client()

        # Create Recruiter
        self.recruiter_user = CustomUser.objects.create_user(
            username='recruiter1',
            email='recruiter@company.com',
            password='password123',
            role='recruiter'
        )
        self.recruiter_profile = RecruiterProfile.objects.create(
            user=self.recruiter_user,
            company_name='TechNova Inc',
            company_location='Kochi',
            designation='Talent Acquisition'
        )

        # Create a Job
        self.job = Job.objects.create(
            recruiter=self.recruiter_profile,
            title='Senior Python Developer',
            location='Kochi, Kerala',
            job_type='Full Time',
            experience='2-5 Years',
            qualification='B.Tech / MCA',
            salary='8-12 LPA',
            skills='Python, Django, PostgreSQL, Docker',
            description='We are seeking an experienced Python developer.',
            vacancies=2,
            deadline=datetime.date.today() + datetime.timedelta(days=30)
        )

        # Create Student 1 (High match)
        self.student1 = CustomUser.objects.create_user(
            username='dev1',
            email='alice@test.com',
            password='password123',
            role='student'
        )
        self.app1 = JobApplication.objects.create(
            student=self.student1,
            job=self.job,
            match_score=90,
            matched_skills=['python', 'django', 'postgresql'],
            missing_skills=['docker'],
            ai_summary='Excellent fit for Senior Python Developer.',
            status='applied'
        )

        # Create Student 2 (Lower match)
        self.student2 = CustomUser.objects.create_user(
            username='dev2',
            email='bob@test.com',
            password='password123',
            role='student'
        )
        self.app2 = JobApplication.objects.create(
            student=self.student2,
            job=self.job,
            match_score=45,
            matched_skills=['python'],
            missing_skills=['django', 'postgresql', 'docker'],
            ai_summary='Missing several key backend frameworks.',
            status='applied'
        )

    def test_job_applicants_ranking(self):
        self.client.login(email='recruiter@company.com', password='password123')
        response = self.client.get(reverse('job_applicants', kwargs={'job_id': self.job.id}))
        self.assertEqual(response.status_code, 200)

        # Candidate 1 with score 90 should be listed first before Candidate 2 with score 45
        apps = list(response.context['applications'])
        self.assertEqual(apps[0].student.email, 'alice@test.com')
        self.assertEqual(apps[1].student.email, 'bob@test.com')

    def test_update_application_status_and_email(self):
        self.client.login(email='recruiter@company.com', password='password123')
        mail.outbox = []
        response = self.client.post(
            reverse('update_application_status', kwargs={'app_id': self.app1.id}),
            {'status': 'shortlisted'}
        )
        self.assertEqual(response.status_code, 302)
        self.app1.refresh_from_db()
        self.assertEqual(self.app1.status, 'shortlisted')

        # Check that email notification was sent to student
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('alice@test.com', mail.outbox[0].to)
        self.assertIn('Shortlisted', mail.outbox[0].body)

    def test_student_blocked_from_recruiter_dashboard(self):
        self.client.login(email='alice@test.com', password='password123')
        response = self.client.get(reverse('recruiter_dashboard'))
        self.assertRedirects(response, reverse('student_dashboard'))

    def test_recruiter_profile_update(self):
        self.client.login(email='recruiter@company.com', password='password123')
        response = self.client.post(reverse('recruiter_profile'), {
            'company_name': 'TechNova Global Corp',
            'company_location': 'Bangalore, India',
            'company_website': 'https://technovaglobal.com',
            'designation': 'VP of Talent Acquisition'
        })
        self.assertRedirects(response, reverse('recruiter_profile'))
        self.recruiter_profile.refresh_from_db()
        self.assertEqual(self.recruiter_profile.company_name, 'TechNova Global Corp')
        self.assertEqual(self.recruiter_profile.company_location, 'Bangalore, India')
