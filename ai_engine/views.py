from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from accounts.decorators import student_required
from .models import MockInterviewSession, ResumeAnalysis
from .utils import (
    get_mock_questions_for_role,
    evaluate_interview_answer,
    generate_skill_roadmap,
    ROLE_SKILLS
)
from resumes.models import Resume


@student_required
def start_mock_interview(request):
    latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
    suggested_role = 'Python Developer'
    if latest_resume and hasattr(latest_resume, 'analysis'):
        suggested_role = latest_resume.analysis.predicted_role

    if request.method == 'POST':
        role = request.POST.get('role', suggested_role).strip() or suggested_role
        questions = get_mock_questions_for_role(role)

        session = MockInterviewSession.objects.create(
            user=request.user,
            role=role,
            questions=questions,
            answers={},
            evaluations={},
            overall_score=0,
            is_completed=False
        )
        return redirect('take_mock_interview', session_id=session.id)

    # Top popular career roles
    available_roles = [
        'Python Developer',
        'Frontend Developer',
        'Full Stack Developer',
        'Software Engineer',
        'Backend Developer',
        'React Developer',
        'Java Developer'
    ]

    recent_sessions = MockInterviewSession.objects.filter(
        user=request.user,
        is_completed=True
    ).order_by('-completed_at')[:5]

    return render(request, 'ai_engine/interview_start.html', {
        'suggested_role': suggested_role,
        'available_roles': available_roles,
        'recent_sessions': recent_sessions
    })


@student_required
def take_mock_interview(request, session_id):
    session = get_object_or_404(MockInterviewSession, id=session_id, user=request.user)

    if session.is_completed:
        return redirect('interview_report', session_id=session.id)

    if request.method == 'POST':
        user_answers = {}
        evaluations = {}
        scores = []

        for q in session.questions:
            q_id = q['id']
            answer_text = request.POST.get(f"answer_{q_id}", "").strip()
            user_answers[q_id] = answer_text

            evaluation = evaluate_interview_answer(q, answer_text)
            evaluations[q_id] = evaluation
            scores.append(evaluation['score'])

        overall_score = int(sum(scores) / len(scores)) if scores else 0

        session.answers = user_answers
        session.evaluations = evaluations
        session.overall_score = overall_score
        session.is_completed = True
        session.completed_at = timezone.now()
        session.save()

        messages.success(request, f"Mock Interview completed! Your Score: {overall_score}/100")
        return redirect('interview_report', session_id=session.id)

    return render(request, 'ai_engine/interview_session.html', {
        'session': session
    })


@student_required
def interview_report(request, session_id):
    session = get_object_or_404(MockInterviewSession, id=session_id, user=request.user)

    # Attach evaluations with questions for easy template rendering
    reviewed_questions = []
    for q in session.questions:
        q_id = q['id']
        reviewed_questions.append({
            'question': q,
            'user_answer': session.answers.get(q_id, 'No answer provided'),
            'evaluation': session.evaluations.get(q_id, {})
        })

    return render(request, 'ai_engine/interview_report.html', {
        'session': session,
        'reviewed_questions': reviewed_questions
    })


@student_required
def interview_history(request):
    sessions = MockInterviewSession.objects.filter(
        user=request.user,
        is_completed=True
    ).order_by('-completed_at')

    return render(request, 'ai_engine/interview_history.html', {
        'sessions': sessions
    })


@student_required
def career_roadmap(request):
    latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
    missing_skills = []
    role = 'Software Developer'

    if latest_resume and hasattr(latest_resume, 'analysis'):
        missing_skills = latest_resume.analysis.missing_skills
        role = latest_resume.analysis.predicted_role

    roadmap = generate_skill_roadmap(missing_skills, role)

    return render(request, 'ai_engine/roadmap.html', {
        'roadmap': roadmap,
        'role': role,
        'missing_skills': missing_skills,
        'has_resume': latest_resume is not None
    })
