from django.shortcuts import render


def home(request):
    context = {}

    if request.user.is_authenticated:
        if request.user.role == 'student':
            from resumes.models import Resume
            from jobs.models import JobApplication

            resumes = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
            applications = JobApplication.objects.filter(student=request.user)

            context['resume_count'] = resumes.count()
            context['applied_count'] = applications.count()
            context['latest_resume'] = resumes.first()

        elif request.user.role == 'recruiter':
            from recruiters.models import RecruiterProfile, Job
            try:
                recruiter = RecruiterProfile.objects.get(user=request.user)
                jobs = Job.objects.filter(recruiter=recruiter)
                context['job_count'] = jobs.count()
                context['active_job_count'] = jobs.filter(is_active=True).count()
            except RecruiterProfile.DoesNotExist:
                context['job_count'] = 0
                context['active_job_count'] = 0

    return render(request, 'dashboard/home.html', context)
