from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from accounts.decorators import recruiter_required
from .forms import JobForm, RecruiterProfileForm
from .models import RecruiterProfile, Job
from jobs.models import JobApplication
from resumes.models import Resume


@recruiter_required
def recruiter_dashboard(request):
    recruiter, created = RecruiterProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'company_name': f"{request.user.username.capitalize()} Technologies",
            'company_location': 'Not Set',
            'designation': 'Recruiter / Hiring Manager'
        }
    )

    jobs = Job.objects.filter(recruiter=recruiter).annotate(
        applicant_count=Count('applications')
    ).order_by('-created_at')

    # Aggregated metrics for recruiter
    total_jobs = jobs.count()
    total_applicants = JobApplication.objects.filter(job__recruiter=recruiter).count()
    shortlisted_count = JobApplication.objects.filter(job__recruiter=recruiter, status='shortlisted').count()

    return render(request, 'recruiters/dashboard.html', {
        'jobs': jobs,
        'recruiter': recruiter,
        'total_jobs': total_jobs,
        'total_applicants': total_applicants,
        'shortlisted_count': shortlisted_count,
    })


@recruiter_required
def recruiter_profile_view(request):
    recruiter, created = RecruiterProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'company_name': f"{request.user.username.capitalize()} Technologies",
            'company_location': 'Not Set',
            'designation': 'Recruiter / Hiring Manager'
        }
    )

    if request.method == 'POST':
        form = RecruiterProfileForm(request.POST, instance=recruiter)
        if form.is_valid():
            form.save()
            messages.success(request, "Company profile updated successfully!")
            return redirect('recruiter_profile')
    else:
        form = RecruiterProfileForm(instance=recruiter)

    return render(request, 'recruiters/profile.html', {
        'form': form,
        'recruiter': recruiter
    })


@recruiter_required
def post_job(request):
    recruiter, created = RecruiterProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'company_name': f"{request.user.username.capitalize()} Technologies",
            'company_location': 'Not Set',
            'designation': 'Recruiter'
        }
    )

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = recruiter
            job.save()
            messages.success(request, f"Job '{job.title}' posted successfully!")
            return redirect('recruiter_dashboard')
    else:
        form = JobForm()

    return render(request, 'recruiters/post_job.html', {
        'form': form
    })


@recruiter_required
def job_applicants(request, job_id):
    recruiter = get_object_or_404(RecruiterProfile, user=request.user)
    job = get_object_or_404(Job, id=job_id, recruiter=recruiter)

    # Filter by status if provided in GET query parameter
    status_filter = request.GET.get('status', 'all')
    applications = JobApplication.objects.filter(job=job).select_related('student')

    if status_filter != 'all':
        applications = applications.filter(status=status_filter)

    # Crucial AI ATS feature: Order applicants strictly by match_score DESCENDING
    applications = applications.order_by('-match_score', '-applied_at')

    # Attach each applicant's latest resume to view
    for app in applications:
        app.latest_resume = Resume.objects.filter(user=app.student).order_by('-uploaded_at').first()

    return render(request, 'recruiters/job_applicants.html', {
        'job': job,
        'applications': applications,
        'status_filter': status_filter,
        'total_count': JobApplication.objects.filter(job=job).count(),
        'shortlisted_count': JobApplication.objects.filter(job=job, status='shortlisted').count(),
    })


@recruiter_required
def update_application_status(request, app_id):
    application = get_object_or_404(JobApplication, id=app_id, job__recruiter__user=request.user)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(JobApplication.STATUS_CHOICES):
            application.status = new_status
            application.save()
            messages.success(request, f"Status for {application.student.email} updated to {application.get_status_display()}!")

            # Send Email Notification to Candidate
            try:
                subject = f"CareerPilot: Application Status Update for {application.job.title}"
                message = (
                    f"Dear {application.student.username},\n\n"
                    f"Your application status for the position '{application.job.title}' at "
                    f"{application.job.recruiter.company_name} has been updated to: {application.get_status_display()}.\n\n"
                    f"Please log in to your CareerPilot dashboard to review details.\n\n"
                    f"Warm regards,\n"
                    f"CareerPilot AI Team"
                )
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [application.student.email],
                    fail_silently=True
                )
            except Exception:
                pass

    return redirect('job_applicants', job_id=application.job.id)
