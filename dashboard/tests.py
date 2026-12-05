import datetime
from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import CustomUser
from recruiters.models import RecruiterProfile, Job
from jobs.models import JobApplication


class AdminDashboardTests(TestCase):

    def setUp(self):
        self.client = Client()

        self.admin_user = CustomUser.objects.create_user(
            username='platform_admin',
            email='admin_user@test.com',
            password='Password123!',
            role='admin'
        )
        self.superuser = CustomUser.objects.create_superuser(
            username='superadmin',
            email='super@test.com',
            password='Password123!'
        )
        self.student = CustomUser.objects.create_user(
            username='student_one',
            email='student_one@test.com',
            password='Password123!',
            role='student'
        )
        self.recruiter = CustomUser.objects.create_user(
            username='recruiter_one',
            email='recruiter_one@test.com',
            password='Password123!',
            role='recruiter'
        )
        self.recruiter_profile = RecruiterProfile.objects.create(
            user=self.recruiter,
            company_name='Alpha Corp',
            company_location='Kochi',
            designation='HR Lead'
        )
        self.job = Job.objects.create(
            recruiter=self.recruiter_profile,
            title='Backend Django Engineer',
            location='Kochi',
            job_type='Full Time',
            experience='1-2 Years',
            qualification='B.Tech',
            salary='6 LPA',
            skills='Python, Django',
            description='Build scalable APIs.',
            vacancies=1,
            deadline=datetime.date.today() + datetime.timedelta(days=15),
            is_active=True
        )
        self.application = JobApplication.objects.create(
            student=self.student,
            job=self.job,
            match_score=85,
            status='applied'
        )

    def test_admin_login_redirects_to_admin_dashboard(self):
        response = self.client.post(reverse('login'), {
            'email': 'admin_user@test.com',
            'password': 'Password123!'
        })
        self.assertRedirects(response, reverse('admin_dashboard'))

    def test_superuser_login_redirects_to_admin_dashboard(self):
        response = self.client.post(reverse('login'), {
            'email': 'super@test.com',
            'password': 'Password123!'
        })
        self.assertRedirects(response, reverse('admin_dashboard'))

    def test_admin_dashboard_access_and_metrics(self):
        self.client.login(email='admin_user@test.com', password='Password123!')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard/admin_dashboard.html')
        self.assertEqual(response.context['total_users'], 4)
        self.assertEqual(response.context['student_count'], 1)
        self.assertEqual(response.context['recruiter_count'], 1)
        self.assertEqual(response.context['total_jobs'], 1)
        self.assertEqual(response.context['total_applications'], 1)

    def test_student_and_recruiter_blocked_from_admin_dashboard(self):
        self.client.login(email='student_one@test.com', password='Password123!')
        res_student = self.client.get(reverse('admin_dashboard'))
        self.assertRedirects(res_student, reverse('student_dashboard'))

        self.client.logout()
        self.client.login(email='recruiter_one@test.com', password='Password123!')
        res_recruiter = self.client.get(reverse('admin_dashboard'))
        self.assertRedirects(res_recruiter, reverse('recruiter_dashboard'))

    def test_admin_filter_users_and_jobs(self):
        self.client.login(email='admin_user@test.com', password='Password123!')
        res_users = self.client.get(reverse('admin_dashboard'), {'role': 'student', 'user_q': 'student_one'})
        self.assertEqual(res_users.status_code, 200)
        self.assertEqual(list(res_users.context['users_list']), [self.student])

        res_jobs = self.client.get(reverse('admin_dashboard'), {'job_q': 'Django'})
        self.assertEqual(list(res_jobs.context['jobs_list']), [self.job])

    def test_admin_toggle_user_status_and_prevent_self_deactivation(self):
        self.client.login(email='admin_user@test.com', password='Password123!')

        # Deactivate student
        response = self.client.post(reverse('admin_toggle_user_status', args=[self.student.id]))
        self.assertEqual(response.status_code, 302)
        self.student.refresh_from_db()
        self.assertFalse(self.student.is_active)

        # Cannot deactivate self
        self.client.post(reverse('admin_toggle_user_status', args=[self.admin_user.id]))
        self.admin_user.refresh_from_db()
        self.assertTrue(self.admin_user.is_active)

    def test_admin_update_user_role(self):
        self.client.login(email='admin_user@test.com', password='Password123!')
        self.client.post(reverse('admin_update_user_role', args=[self.student.id]), {'role': 'recruiter'})
        self.student.refresh_from_db()
        self.assertEqual(self.student.role, 'recruiter')

    def test_admin_toggle_and_delete_job(self):
        self.client.login(email='admin_user@test.com', password='Password123!')

        self.client.post(reverse('admin_toggle_job_status', args=[self.job.id]))
        self.job.refresh_from_db()
        self.assertFalse(self.job.is_active)

        self.client.post(reverse('admin_delete_job', args=[self.job.id]))
        self.assertFalse(Job.objects.filter(id=self.job.id).exists())
