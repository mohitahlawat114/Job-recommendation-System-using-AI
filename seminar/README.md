# AI Job Recommendation System (Django)

This project is a complete Django-based AI job recommendation portal where candidates upload their CVs and receive context-based job recommendations.

## Core Features

- Candidate CV upload (`.pdf`, `.docx`, `.txt`)
- CV text extraction and profile enrichment
- AI recommendation engine based on:
  - TF-IDF context vectorization
  - Cosine similarity matching between CV/profile and jobs
  - Heuristic personalization (location and experience fit)
- Ranked job recommendations with match reasons
- Django admin support for candidate/job/recommendation management
- JSON API for fetching recommendations

## Tech Stack

- Python
- Django
- SQLite (default)
- scikit-learn + numpy
- PyPDF2 + python-docx

## Project Structure

- `job_ai_recommender/` - Django project settings and root URLs
- `recommender_app/` - Main app (models, AI engine, views, forms, parser)
- `templates/recommender/` - Frontend templates
- `static/` - CSS styles

## Setup and Run

1. Create and activate virtual environment
2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Create admin user:

```bash
python manage.py createsuperuser
```

5. Seed sample jobs:

```bash
python manage.py seed_jobs
```

6. Run server:

```bash
python manage.py runserver
```

7. Open browser:

- Home: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Recommendation Flow

1. Candidate uploads CV + profile details
2. CV parser extracts text content
3. AI engine builds context vectors for candidate and jobs
4. Similarity + fit bonuses produce final ranking score
5. Top job matches are displayed with reason keywords

## API Endpoint

- `GET /api/recommendations/<candidate_id>/?top_n=5`
