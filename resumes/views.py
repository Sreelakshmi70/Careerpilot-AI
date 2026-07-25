
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ResumeUploadForm
from .models import Resume
from django.contrib import messages
from ai_engine.utils import analyze_resume


@login_required
def upload_resume(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)

        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            messages.success(request, 'Resume uploaded successfully!')
            return redirect('resume_list')
    else:
        form = ResumeUploadForm()

    return render(request, 'resumes/upload.html', {'form': form})


@login_required
def resume_list(request):
    resumes = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
    return render(request, 'resumes/list.html', {'resumes': resumes})


@login_required
def delete_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    # file um delete aakum
    resume.resume_file.delete()
    resume.delete()

    messages.success(request, 'Resume deleted successfully!')
    return redirect('resume_list')
@login_required
def analyze_latest_resume(request):
    resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()

    if not resume:
        messages.warning(request, 'Please upload a resume first.')
        return redirect('upload_resume')

    result = analyze_resume(resume.resume_file.path)

    return render(request, 'resumes/analysis.html', {'result': result})
