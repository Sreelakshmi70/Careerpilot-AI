from django.db import models
from django.conf import settings
# Create your models here.

class RecruiterProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=150)
    company_website = models.URLField(blank=True, null=True)
    company_location = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.company_name
class Job(models.Model):
    JOB_TYPES = [
        ('Full Time', 'Full Time'),
        ('Part Time', 'Part Time'),
        ('Internship', 'Internship'),
        ('Remote', 'Remote'),
        ('Hybrid','Hybrid')
    ]
    EXPERIENCE_CHOICES = [
    ('Fresher', 'Fresher'),
    ('1-2 Years', '1-2 Years'),
    ('2-5 Years', '2-5 Years'),
    ('5+ Years', '5+ Years'),
]

    recruiter = models.ForeignKey(
        RecruiterProfile,
        on_delete=models.CASCADE,
        related_name='jobs'
    )
 
    title = models.CharField(max_length=200)
    

    location = models.CharField(max_length=200)
    job_type = models.CharField(max_length=100,choices=JOB_TYPES)

    experience = models.CharField(max_length=100,choices= EXPERIENCE_CHOICES)
    qualification = models.CharField(max_length=200)

    salary = models.CharField(max_length=100)

    skills = models.TextField()

    description = models.TextField()

    vacancies = models.PositiveIntegerField(default=1)

    deadline = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.title