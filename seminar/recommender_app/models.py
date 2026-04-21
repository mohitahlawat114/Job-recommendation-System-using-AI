from django.db import models


class CandidateProfile(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    cv_file = models.FileField(upload_to="cvs/")
    cv_text = models.TextField(blank=True)
    skills = models.TextField(blank=True, help_text="Comma separated skills.")
    preferred_roles = models.CharField(max_length=200, blank=True)
    preferred_location = models.CharField(max_length=120, blank=True)
    years_experience = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.email})"


class JobPosting(models.Model):
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    description = models.TextField()
    required_skills = models.TextField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    employment_type = models.CharField(max_length=60, blank=True)
    min_experience = models.PositiveIntegerField(default=0)
    salary_range = models.CharField(max_length=80, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.company}"


class RecommendationLog(models.Model):
    candidate = models.ForeignKey(CandidateProfile, on_delete=models.CASCADE)
    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE)
    score = models.FloatField()
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-score", "-created_at"]
