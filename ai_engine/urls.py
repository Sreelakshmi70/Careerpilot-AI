from django.urls import path
from . import views

urlpatterns = [
    path('interview/start/', views.start_mock_interview, name='start_mock_interview'),
    path('interview/<int:session_id>/', views.take_mock_interview, name='take_mock_interview'),
    path('interview/<int:session_id>/report/', views.interview_report, name='interview_report'),
    path('interview/history/', views.interview_history, name='interview_history'),
    path('roadmap/', views.career_roadmap, name='career_roadmap'),
]
