from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/users/<int:user_id>/toggle-status/', views.admin_toggle_user_status, name='admin_toggle_user_status'),
    path('admin-dashboard/users/<int:user_id>/update-role/', views.admin_update_user_role, name='admin_update_user_role'),
    path('admin-dashboard/jobs/<int:job_id>/toggle-status/', views.admin_toggle_job_status, name='admin_toggle_job_status'),
    path('admin-dashboard/jobs/<int:job_id>/delete/', views.admin_delete_job, name='admin_delete_job'),
]
