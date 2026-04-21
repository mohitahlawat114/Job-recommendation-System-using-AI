from django import forms

from .models import CandidateProfile


class CandidateUploadForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = [
            "full_name",
            "email",
            "cv_file",
            "skills",
            "preferred_roles",
            "preferred_location",
            "years_experience",
        ]
        widgets = {
            "skills": forms.Textarea(attrs={"rows": 2}),
        }
