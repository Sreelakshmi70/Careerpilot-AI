from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from accounts.decorators import student_required
from recruiters.models import Job
from jobs.models import JobApplication
from resumes.models import Resume
from ai_engine.utils import calculate_job_match
from .models import StudentProfile
from .forms import StudentProfileForm


@student_required
def student_dashboard(request):
    resumes = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
    applications = JobApplication.objects.filter(student=request.user).order_by('-applied_at')
    profile, _ = StudentProfile.objects.get_or_create(
        user=request.user,
        defaults={'phone': '', 'location': 'Not Set', 'skills': ''}
    )

    return render(request, 'students/dashboard.html', {
        'resumes': resumes,
        'applications': applications,
        'profile': profile
    })


@student_required
def student_profile_view(request):
    profile, _ = StudentProfile.objects.get_or_create(
        user=request.user,
        defaults={'phone': '', 'location': 'Not Set', 'skills': ''}
    )

    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your student profile has been updated successfully!")
            return redirect('student_profile')
    else:
        form = StudentProfileForm(instance=profile)

    return render(request, 'students/profile.html', {
        'form': form,
        'profile': profile
    })


@student_required
def job_list(request):
    jobs = Job.objects.filter(is_active=True).select_related('recruiter')

    query = request.GET.get('q', '').strip()
    job_type = request.GET.get('job_type', '').strip()
    experience = request.GET.get('experience', '').strip()
    location = request.GET.get('location', '').strip()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(skills__icontains=query) |
            Q(description__icontains=query) |
            Q(recruiter__company_name__icontains=query)
        )

    if job_type:
        jobs = jobs.filter(job_type=job_type)

    if experience:
        jobs = jobs.filter(experience=experience)

    if location:
        jobs = jobs.filter(location__icontains=location)

    jobs = jobs.order_by('-created_at')

    applied_jobs = JobApplication.objects.filter(
        student=request.user
    ).values_list('job_id', flat=True)

    return render(request, 'students/job_list.html', {
        'jobs': jobs,
        'applied_jobs': applied_jobs,
        'query': query,
        'selected_job_type': job_type,
        'selected_experience': experience,
        'selected_location': location,
        'job_types': Job.JOB_TYPES,
        'experience_choices': Job.EXPERIENCE_CHOICES,
    })


@student_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    # Check if student has uploaded a resume
    latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
    if not latest_resume:
        messages.warning(request, 'Please upload your resume before applying for this job.')
        return redirect('upload_resume')

    existing_app = JobApplication.objects.filter(student=request.user, job=job).first()
    if not existing_app:
        # Run AI Job Match Scoring
        match_info = calculate_job_match(
            pdf_path=latest_resume.resume_file.path,
            job_title=job.title,
            job_skills_text=job.skills,
            job_description=job.description
        )

        JobApplication.objects.create(
            student=request.user,
            job=job,
            match_score=match_info['match_score'],
            matched_skills=match_info['matched_skills'],
            missing_skills=match_info['missing_skills'],
            ai_summary=match_info['ai_summary'],
            status='applied'
        )
        messages.success(request, f"Successfully applied for {job.title}! Your AI Match Score: {match_info['match_score']}%")
    else:
        messages.info(request, f"You have already applied for {job.title}.")

    return redirect('applied_jobs')


@student_required
def applied_jobs(request):
    applications = JobApplication.objects.filter(
        student=request.user
    ).select_related('job', 'job__recruiter').order_by('-applied_at')

    return render(
        request,
        'students/applied_jobs.html',
        {
            'applications': applications
        }
    )
