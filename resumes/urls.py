from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_resume, name='upload_resume'),
    path('my-resumes/', views.resume_list, name='resume_list'),
    path('delete/<int:resume_id>/', views.delete_resume, name='delete_resume'),
    path('analysis/', views.analyze_latest_resume, name='resume_analysis'),
    path('analysis/<int:resume_id>/', views.analyze_latest_resume, name='analyze_resume_detail'),
]
