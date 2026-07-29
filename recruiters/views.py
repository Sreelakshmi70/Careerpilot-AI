from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import JobForm
from .models import RecruiterProfile,Job
# Create your views here.

@login_required
@login_required
def recruiter_dashboard(request):
    recruiter = RecruiterProfile.objects.get(user=request.user)
    jobs = Job.objects.filter(recruiter=recruiter)

    return render(request, 'recruiters/dashboard.html', {
        'jobs': jobs
    })
@login_required

def post_job(request):
    recruiter, created = RecruiterProfile.objects.get_or_create(
    user=request.user,
    defaults={
        'company_name': 'My Company',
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
            return redirect('recruiter_dashboard')
    else:
        form = JobForm()

    return render(request, 'recruiters/post_job.html', {
        'form': form
    })