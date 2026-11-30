from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import student_required
from .forms import ResumeUploadForm
from .models import Resume
from ai_engine.utils import analyze_resume
from ai_engine.models import ResumeAnalysis


@student_required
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


@student_required
def resume_list(request):
    resumes = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
    return render(request, 'resumes/list.html', {'resumes': resumes})


@student_required
def delete_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    if resume.resume_file:
        resume.resume_file.delete(save=False)
    resume.delete()

    messages.success(request, 'Resume deleted successfully!')
    return redirect('resume_list')


@student_required
def analyze_latest_resume(request, resume_id=None):
    if resume_id:
        resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    else:
        resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()

    if not resume:
        messages.warning(request, 'Please upload a resume first to run AI ATS Analysis.')
        return redirect('upload_resume')

    reanalyze = request.GET.get('reanalyze', 'false') == 'true'
    analysis_obj = getattr(resume, 'analysis', None)

    if not analysis_obj or reanalyze:
        raw_result = analyze_resume(resume.resume_file.path)
        analysis_obj, created = ResumeAnalysis.objects.update_or_create(
            resume=resume,
            defaults={
                'ats_score': raw_result['score'],
                'predicted_role': raw_result['role'],
                'matched_skills': raw_result['matched'],
                'missing_skills': raw_result['missing'],
                'strengths': raw_result['strengths'],
                'weaknesses': raw_result['weaknesses'],
                'recommendations': raw_result['recommendations'],
                'role_scores': raw_result['role_scores'],
            }
        )
        result = raw_result
    else:
        result = {
            'score': analysis_obj.ats_score,
            'role': analysis_obj.predicted_role,
            'matched': analysis_obj.matched_skills,
            'missing': analysis_obj.missing_skills,
            'strengths': analysis_obj.strengths,
            'weaknesses': analysis_obj.weaknesses,
            'recommendations': analysis_obj.recommendations,
            'role_scores': analysis_obj.role_scores,
            'breakdown': {
                'skills': int(analysis_obj.ats_score * 0.45),
                'sections': 20,
                'contact': 10,
                'impact': int(analysis_obj.ats_score * 0.25)
            }
        }

    return render(request, 'resumes/analysis.html', {'result': result, 'resume': resume})
