import datetime
from django.test import TestCase
from accounts.models import CustomUser
from recruiters.models import RecruiterProfile, Job
from jobs.models import JobApplication


class JobApplicationModelTests(TestCase):

    def test_job_application_creation_and_str(self):
        student = CustomUser.objects.create_user(
            username='jobstudent',
            email='jobstudent@test.com',
            password='Password123!',
            role='student'
        )
        recruiter_user = CustomUser.objects.create_user(
            username='jobrecruiter',
            email='jobrecruiter@test.com',
            password='Password123!',
            role='recruiter'
        )
        recruiter = RecruiterProfile.objects.create(
            user=recruiter_user,
            company_name='Acme Labs',
            company_location='Kochi',
            designation='HR'
        )
        job = Job.objects.create(
            recruiter=recruiter,
            title='Django Engineer',
            location='Remote',
            job_type='Remote',
            experience='Fresher',
            qualification='B.Tech',
            salary='5 LPA',
            skills='Python, Django',
            description='Build backend APIs.',
            vacancies=1,
            deadline=datetime.date.today() + datetime.timedelta(days=10)
        )
        app = JobApplication.objects.create(
            student=student,
            job=job,
            match_score=88,
            matched_skills=['python', 'django'],
            missing_skills=[],
            status='applied'
        )
        self.assertEqual(str(app), 'jobstudent@test.com - Django Engineer (88%)')
