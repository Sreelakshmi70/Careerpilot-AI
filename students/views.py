from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from jobs.models import Job


# Create your views here.
@login_required
def student_dashboard(request):
    return render(request, 'students/dashboard.html')


@login_required
def job_list(request):
    jobs = Job.objects.all()

    return render(request,'students/job_list.html',{'jobs': jobs})

from jobs.models import Job, JobApplication


from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from jobs.models import Job, JobApplication

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    
    if not JobApplication.objects.filter(student=request.user, job=job).exists():
        JobApplication.objects.create(student=request.user,job=job)

    return redirect('job_list')