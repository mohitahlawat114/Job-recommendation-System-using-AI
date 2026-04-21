from typing import Dict, List

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .models import CandidateProfile, JobPosting, RecommendationLog


def _extract_keywords(text: str, max_tokens: int = 8) -> List[str]:
    if not text:
        return []
    tokens = [token.strip(" ,.;:!?()[]{}").lower() for token in text.split()]
    tokens = [token for token in tokens if len(token) > 3]
    unique = []
    seen = set()
    for token in tokens:
        if token not in seen:
            unique.append(token)
            seen.add(token)
        if len(unique) >= max_tokens:
            break
    return unique


def _candidate_context(candidate: CandidateProfile) -> str:
    parts = [
        candidate.cv_text or "",
        candidate.skills or "",
        candidate.preferred_roles or "",
        candidate.preferred_location or "",
        f"{candidate.years_experience} years experience",
    ]
    return " ".join(parts)


def _job_context(job: JobPosting) -> str:
    parts = [
        job.title,
        job.company,
        job.description,
        job.required_skills,
        job.location,
        job.employment_type,
        f"{job.min_experience} years required",
    ]
    return " ".join(parts)


def generate_recommendations(candidate: CandidateProfile, top_n: int = 5) -> List[Dict]:
    jobs = list(JobPosting.objects.filter(is_active=True))
    if not jobs:
        return []

    candidate_text = _candidate_context(candidate)
    job_texts = [_job_context(job) for job in jobs]

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([candidate_text] + job_texts)

    candidate_vector = matrix[0:1]
    job_vectors = matrix[1:]
    text_scores = cosine_similarity(candidate_vector, job_vectors).flatten()

    recommendations = []
    for idx, job in enumerate(jobs):
        location_bonus = 0.08 if candidate.preferred_location and candidate.preferred_location.lower() in job.location.lower() else 0.0
        experience_bonus = 0.12 if candidate.years_experience >= job.min_experience else -0.08
        final_score = float(np.clip((0.80 * text_scores[idx]) + location_bonus + experience_bonus, 0.0, 1.0))

        cv_keywords = set(_extract_keywords(candidate_text, max_tokens=25))
        jd_keywords = set(_extract_keywords(_job_context(job), max_tokens=25))
        overlap = list(cv_keywords.intersection(jd_keywords))[:6]
        reason = ", ".join(overlap) if overlap else "Strong overall profile context match"

        recommendations.append(
            {
                "job": job,
                "score": round(final_score, 4),
                "reason": reason,
            }
        )

    recommendations.sort(key=lambda item: item["score"], reverse=True)
    top_recommendations = recommendations[:top_n]

    RecommendationLog.objects.filter(candidate=candidate).delete()
    for rec in top_recommendations:
        RecommendationLog.objects.create(
            candidate=candidate,
            job=rec["job"],
            score=rec["score"],
            reason=rec["reason"],
        )

    return top_recommendations
