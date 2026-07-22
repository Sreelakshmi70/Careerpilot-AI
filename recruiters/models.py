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