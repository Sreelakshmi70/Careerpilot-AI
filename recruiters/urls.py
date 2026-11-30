from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('profile/', views.recruiter_profile_view, name='recruiter_profile'),
    path('post-job/', views.post_job, name='post_job'),
    path('job/<int:job_id>/applicants/', views.job_applicants, name='job_applicants'),
    path('application/<int:app_id>/update-status/', views.update_application_status, name='update_application_status'),
]
