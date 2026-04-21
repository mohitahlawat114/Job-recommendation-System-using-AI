from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from .ai_engine import generate_recommendations
from .cv_parser import parse_cv_text
from .forms import CandidateUploadForm
from .models import CandidateProfile, JobPosting


@require_http_methods(["GET", "POST"])
def home(request):
    form = CandidateUploadForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        candidate = form.save(commit=False)
        candidate.save()

        parsed_text = parse_cv_text(candidate.cv_file.path)
        candidate.cv_text = parsed_text[:15000]
        candidate.save(update_fields=["cv_text"])

        messages.success(request, "CV uploaded successfully. Generating AI recommendations.")
        return redirect("recommendations", candidate_id=candidate.id)

    candidates = CandidateProfile.objects.order_by("-created_at")[:8]
    latest_jobs = JobPosting.objects.filter(is_active=True).order_by("-created_at")[:8]
    return render(
        request,
        "recommender/home.html",
        {"form": form, "candidates": candidates, "latest_jobs": latest_jobs},
    )


@require_GET
def recommendations_page(request, candidate_id):
    candidate = get_object_or_404(CandidateProfile, pk=candidate_id)
    recommendations = generate_recommendations(candidate, top_n=8)
    return render(
        request,
        "recommender/recommendations.html",
        {"candidate": candidate, "recommendations": recommendations},
    )


@require_GET
def jobs_page(request):
    jobs = JobPosting.objects.filter(is_active=True).order_by("-created_at")
    return render(request, "recommender/jobs.html", {"jobs": jobs})


@require_GET
def recommendations_api(request, candidate_id):
    top_n = int(request.GET.get("top_n", 5))
    candidate = get_object_or_404(CandidateProfile, pk=candidate_id)
    recommendations = generate_recommendations(candidate, top_n=top_n)
    payload = [
        {
            "job_id": rec["job"].id,
            "title": rec["job"].title,
            "company": rec["job"].company,
            "location": rec["job"].location,
            "score": rec["score"],
            "reason": rec["reason"],
        }
        for rec in recommendations
    ]
    return JsonResponse({"candidate_id": candidate.id, "recommendations": payload})
