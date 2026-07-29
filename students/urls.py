from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('jobs/',views.job_list,name='job_list'),
    path('apply/<int:job_id>/',views.apply_job,name='apply_job')
]