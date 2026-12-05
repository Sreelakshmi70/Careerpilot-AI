from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Avg, Q
from django.contrib import messages
from django.urls import reverse

from accounts.decorators import admin_required
from accounts.models import CustomUser
from recruiters.models import RecruiterProfile, Job
from jobs.models import JobApplication
from resumes.models import Resume
from ai_engine.models import ResumeAnalysis, MockInterviewSession


def home(request):
    context = {}

    if request.user.is_authenticated:
        if request.user.role == 'student':
            resumes = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
            applications = JobApplication.objects.filter(student=request.user)

            context['resume_count'] = resumes.count()
            context['applied_count'] = applications.count()
            context['latest_resume'] = resumes.first()

        elif request.user.role == 'recruiter':
            try:
                recruiter = RecruiterProfile.objects.get(user=request.user)
                jobs = Job.objects.filter(recruiter=recruiter)
                context['job_count'] = jobs.count()
                context['active_job_count'] = jobs.filter(is_active=True).count()
            except RecruiterProfile.DoesNotExist:
                context['job_count'] = 0
                context['active_job_count'] = 0

        elif request.user.role == 'admin' or request.user.is_superuser or request.user.is_staff:
            context['total_users'] = CustomUser.objects.count()
            context['total_jobs'] = Job.objects.count()
            context['total_applications'] = JobApplication.objects.count()

    return render(request, 'dashboard/home.html', context)


@admin_required
def admin_dashboard(request):
    """Comprehensive platform admin dashboard for managing users, jobs, applications, and AI analytics."""
    user_q = request.GET.get('user_q', '').strip()
    role_filter = request.GET.get('role', 'all').strip()
    job_q = request.GET.get('job_q', '').strip()
    active_tab = request.GET.get('tab', 'overview').strip()

    # Platform KPIs
    total_users = CustomUser.objects.count()
    student_count = CustomUser.objects.filter(role='student').count()
    recruiter_count = CustomUser.objects.filter(role='recruiter').count()
    admin_count = CustomUser.objects.filter(Q(role='admin') | Q(is_superuser=True) | Q(is_staff=True)).distinct().count()
    active_users_count = CustomUser.objects.filter(is_active=True).count()

    total_jobs = Job.objects.count()
    active_jobs = Job.objects.filter(is_active=True).count()
    inactive_jobs = total_jobs - active_jobs

    total_applications = JobApplication.objects.count()
    shortlisted_applications = JobApplication.objects.filter(status='shortlisted').count()
    hired_applications = JobApplication.objects.filter(status='hired').count()
    avg_match_raw = JobApplication.objects.aggregate(avg=Avg('match_score'))['avg']
    avg_match_score = round(avg_match_raw, 1) if avg_match_raw is not None else 0

    total_resumes = Resume.objects.count()
    total_analyses = ResumeAnalysis.objects.count()
    avg_ats_raw = ResumeAnalysis.objects.aggregate(avg=Avg('ats_score'))['avg']
    avg_ats_score = round(avg_ats_raw, 1) if avg_ats_raw is not None else 0
    total_interviews = MockInterviewSession.objects.filter(is_completed=True).count()

    # Users queryset with filtering
    users_qs = CustomUser.objects.all().order_by('-date_joined')
    if role_filter and role_filter != 'all':
        if role_filter == 'admin':
            users_qs = users_qs.filter(Q(role='admin') | Q(is_superuser=True) | Q(is_staff=True)).distinct()
        else:
            users_qs = users_qs.filter(role=role_filter)
    if user_q:
        users_qs = users_qs.filter(
            Q(username__icontains=user_q) |
            Q(email__icontains=user_q)
        )

    # Jobs queryset with filtering
    jobs_qs = Job.objects.select_related('recruiter', 'recruiter__user').annotate(
        applicant_count=Count('applications')
    ).order_by('-created_at')
    if job_q:
        jobs_qs = jobs_qs.filter(
            Q(title__icontains=job_q) |
            Q(location__icontains=job_q) |
            Q(recruiter__company_name__icontains=job_q)
        )

    # Recent Applications
    recent_applications = JobApplication.objects.select_related(
        'student', 'job', 'job__recruiter'
    ).order_by('-applied_at')[:30]

    # Recent AI Analyses & Mock Interviews
    recent_analyses = ResumeAnalysis.objects.select_related(
        'resume', 'resume__user'
    ).order_by('-updated_at')[:20]
    recent_interviews = MockInterviewSession.objects.select_related(
        'user'
    ).order_by('-created_at')[:20]

    # Role distribution in Resume Analyses
    top_predicted_roles = ResumeAnalysis.objects.values('predicted_role').annotate(
        total=Count('id')
    ).order_by('-total')[:5]

    return render(request, 'dashboard/admin_dashboard.html', {
        'active_tab': active_tab,
        'user_q': user_q,
        'role_filter': role_filter,
        'job_q': job_q,
        'total_users': total_users,
        'student_count': student_count,
        'recruiter_count': recruiter_count,
        'admin_count': admin_count,
        'active_users_count': active_users_count,
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'inactive_jobs': inactive_jobs,
        'total_applications': total_applications,
        'shortlisted_applications': shortlisted_applications,
        'hired_applications': hired_applications,
        'avg_match_score': avg_match_score,
        'total_resumes': total_resumes,
        'total_analyses': total_analyses,
        'avg_ats_score': avg_ats_score,
        'total_interviews': total_interviews,
        'users_list': users_qs,
        'jobs_list': jobs_qs,
        'recent_applications': recent_applications,
        'recent_analyses': recent_analyses,
        'recent_interviews': recent_interviews,
        'top_predicted_roles': top_predicted_roles,
        'role_choices': CustomUser.ROLE_CHOICES,
    })


@admin_required
def admin_toggle_user_status(request, user_id):
    if request.method == 'POST':
        target_user = get_object_or_404(CustomUser, id=user_id)
        if target_user.id == request.user.id:
            messages.error(request, "You cannot deactivate your own administrator account.")
        else:
            target_user.is_active = not target_user.is_active
            target_user.save(update_fields=['is_active'])
            state = "activated" if target_user.is_active else "deactivated"
            messages.success(request, f"Account '{target_user.email}' has been {state}.")

    return redirect(f"{reverse('admin_dashboard')}?tab=users")


@admin_required
def admin_update_user_role(request, user_id):
    if request.method == 'POST':
        target_user = get_object_or_404(CustomUser, id=user_id)
        new_role = request.POST.get('role', '').strip()
        if target_user.id == request.user.id:
            messages.error(request, "You cannot change your own role from the dashboard.")
        elif new_role in dict(CustomUser.ROLE_CHOICES):
            target_user.role = new_role
            target_user.save(update_fields=['role'])
            messages.success(request, f"Updated role for '{target_user.email}' to {target_user.get_role_display()}.")
        else:
            messages.error(request, "Invalid role selected.")

    return redirect(f"{reverse('admin_dashboard')}?tab=users")


@admin_required
def admin_toggle_job_status(request, job_id):
    if request.method == 'POST':
        job = get_object_or_404(Job, id=job_id)
        job.is_active = not job.is_active
        job.save(update_fields=['is_active'])
        state = "activated" if job.is_active else "closed"
        messages.success(request, f"Job '{job.title}' has been {state}.")

    return redirect(f"{reverse('admin_dashboard')}?tab=jobs")


@admin_required
def admin_delete_job(request, job_id):
    if request.method == 'POST':
        job = get_object_or_404(Job, id=job_id)
        title = job.title
        job.delete()
        messages.success(request, f"Job '{title}' has been permanently deleted.")

    return redirect(f"{reverse('admin_dashboard')}?tab=jobs")
