from django.db import models
from django.conf import settings
from resumes.models import Resume

class ResumeAnalysis(models.Model):
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE, related_name='analysis')
    ats_score = models.IntegerField(default=0)
    predicted_role = models.CharField(max_length=150, default='General Professional')
    matched_skills = models.JSONField(default=list, blank=True)
    missing_skills = models.JSONField(default=list, blank=True)
    strengths = models.JSONField(default=list, blank=True)
    weaknesses = models.JSONField(default=list, blank=True)
    recommendations = models.TextField(blank=True, default='')
    role_scores = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.resume.user.email} - {self.predicted_role} ({self.ats_score}%)"


class MockInterviewSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mock_interviews')
    role = models.CharField(max_length=150)
    questions = models.JSONField(default=list)  # list of {id, question, category, key_keywords, ideal_answer}
    answers = models.JSONField(default=dict, blank=True)  # {q_id: answer_text}
    evaluations = models.JSONField(default=dict, blank=True)  # {q_id: {score: int, feedback: str, key_points: list}}
    overall_score = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.email} - {self.role} Interview ({self.overall_score}%)"
