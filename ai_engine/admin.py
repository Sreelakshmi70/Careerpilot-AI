from django.contrib import admin
from .models import ResumeAnalysis

@admin.register(ResumeAnalysis)
class ResumeAnalysisAdmin(admin.ModelAdmin):
    list_display = ('resume', 'predicted_role', 'ats_score', 'created_at')
    search_fields = ('resume__user__email', 'predicted_role')
    list_filter = ('predicted_role', 'created_at')
