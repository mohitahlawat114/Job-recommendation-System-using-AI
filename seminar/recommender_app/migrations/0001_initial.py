from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="CandidateProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("cv_file", models.FileField(upload_to="cvs/")),
                ("cv_text", models.TextField(blank=True)),
                ("skills", models.TextField(blank=True, help_text="Comma separated skills.")),
                ("preferred_roles", models.CharField(blank=True, max_length=200)),
                ("preferred_location", models.CharField(blank=True, max_length=120)),
                ("years_experience", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="JobPosting",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150)),
                ("company", models.CharField(max_length=150)),
                ("description", models.TextField()),
                ("required_skills", models.TextField(blank=True)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("employment_type", models.CharField(blank=True, max_length=60)),
                ("min_experience", models.PositiveIntegerField(default=0)),
                ("salary_range", models.CharField(blank=True, max_length=80)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
        migrations.CreateModel(
            name="RecommendationLog",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("score", models.FloatField()),
                ("reason", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("candidate", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="recommender_app.candidateprofile")),
                ("job", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="recommender_app.jobposting")),
            ],
            options={"ordering": ["-score", "-created_at"]},
        ),
    ]
