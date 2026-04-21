from django.contrib import admin

from .models import CandidateProfile, JobPosting, RecommendationLog


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "years_experience", "preferred_location", "created_at")
    search_fields = ("full_name", "email", "skills", "preferred_roles")


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location", "employment_type", "is_active", "created_at")
    list_filter = ("is_active", "employment_type")
    search_fields = ("title", "company", "description", "required_skills")


@admin.register(RecommendationLog)
class RecommendationLogAdmin(admin.ModelAdmin):
    list_display = ("candidate", "job", "score", "created_at")
    list_filter = ("created_at",)
