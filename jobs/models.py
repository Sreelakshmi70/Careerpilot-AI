from django.db import models
from django.conf import settings


class Job(models.Model):

    JOB_TYPE_CHOICES = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('internship', 'Internship'),
        ('Remote', 'Remote'),
        ('Hybrid', 'Hybrid')
    )

    title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=150)
    location = models.CharField(max_length=100)
    qualification = models.CharField(max_length=200,default='')
    skills = models.TextField(default='')
    vacancies = models.IntegerField( default=1)
    job_type = models.CharField(max_length=20,choices=JOB_TYPE_CHOICES,default='full_time')
    experience = models.CharField(max_length=100,default='Fresher')
    salary = models.CharField(max_length=100,default='Not Mentioned')
    description = models.TextField()
    deadline = models.DateField(null=True,blank=True)

    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class JobApplication(models.Model):

    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('screening', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('interview', 'Interview Scheduled'),
        ('hired', 'Hired'),
        ('rejected', 'Rejected'),
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='job_applications'
    )

    job = models.ForeignKey(
        'recruiters.Job',
        on_delete=models.CASCADE,
        related_name='applications'
    )

    match_score = models.IntegerField(default=0)
    matched_skills = models.JSONField(default=list, blank=True)
    missing_skills = models.JSONField(default=list, blank=True)
    ai_summary = models.TextField(blank=True, default='')

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='applied'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.email} - {self.job.title} ({self.match_score}%)"
