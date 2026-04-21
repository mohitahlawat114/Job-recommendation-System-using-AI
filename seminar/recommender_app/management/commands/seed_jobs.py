from django.core.management.base import BaseCommand

from recommender_app.models import JobPosting


class Command(BaseCommand):
    help = "Seed sample job postings."

    def handle(self, *args, **options):
        jobs = [
            {
                "title": "AI Engineer",
                "company": "NextHire Labs",
                "description": "Build NLP systems, recommendation APIs, and ML deployment pipelines.",
                "required_skills": "python, machine learning, nlp, api, django, sql",
                "location": "Bangalore",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "10-16 LPA",
            },
            {
                "title": "Backend Developer",
                "company": "TalentBridge",
                "description": "Develop robust APIs, asynchronous workers, and data integrations.",
                "required_skills": "python, django, restful api, postgresql, redis, docker",
                "location": "Hyderabad",
                "employment_type": "Full-time",
                "min_experience": 1,
                "salary_range": "8-13 LPA",
            },
            {
                "title": "Data Analyst",
                "company": "Insight Grid",
                "description": "Analyze business data and build dashboards for hiring analytics.",
                "required_skills": "sql, python, power bi, tableau, statistics, excel",
                "location": "Pune",
                "employment_type": "Full-time",
                "min_experience": 1,
                "salary_range": "6-10 LPA",
            },
            {
                "title": "MLOps Engineer",
                "company": "CloudNeuron",
                "description": "Automate model deployments, CI/CD for ML, and monitoring pipelines.",
                "required_skills": "python, kubernetes, docker, mlflow, aws, ci/cd",
                "location": "Remote",
                "employment_type": "Full-time",
                "min_experience": 3,
                "salary_range": "14-20 LPA",
            },
            {
                "title": "LLM Engineer",
                "company": "PromptWorks",
                "description": "Build RAG systems, prompt pipelines, and fine-tuned language model workflows.",
                "required_skills": "python, llm, rag, vector database, fastapi, langchain",
                "location": "Bangalore",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "15-24 LPA",
            },
            {
                "title": "NLP Engineer",
                "company": "TextMind AI",
                "description": "Develop text classification, entity extraction, and semantic search pipelines.",
                "required_skills": "python, nlp, transformers, pytorch, spacy, elasticsearch",
                "location": "Delhi",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "12-18 LPA",
            },
            {
                "title": "Computer Vision Engineer",
                "company": "VisionPulse",
                "description": "Create object detection and image analysis solutions for industrial AI products.",
                "required_skills": "python, opencv, pytorch, cnn, deep learning, mlops",
                "location": "Chennai",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "11-17 LPA",
            },
            {
                "title": "AI Research Associate",
                "company": "DeepCore Labs",
                "description": "Run experiments on model optimization and publish internal research findings.",
                "required_skills": "python, machine learning, research, statistics, pytorch",
                "location": "Hyderabad",
                "employment_type": "Full-time",
                "min_experience": 1,
                "salary_range": "10-15 LPA",
            },
            {
                "title": "Data Scientist",
                "company": "Analytica Hub",
                "description": "Build predictive models for growth, retention, and marketplace intelligence.",
                "required_skills": "python, machine learning, sql, feature engineering, xgboost",
                "location": "Mumbai",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "12-19 LPA",
            },
            {
                "title": "Generative AI Developer",
                "company": "NovaGen",
                "description": "Integrate generative AI features into enterprise products and support chatbot workflows.",
                "required_skills": "python, generative ai, prompt engineering, llmops, django",
                "location": "Remote",
                "employment_type": "Contract",
                "min_experience": 2,
                "salary_range": "13-20 LPA",
            },
            {
                "title": "AI Product Engineer",
                "company": "HireSpark",
                "description": "Design production-ready AI modules for candidate scoring and recommendation systems.",
                "required_skills": "python, django, recommendation systems, nlp, postgresql",
                "location": "Pune",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "11-16 LPA",
            },
            {
                "title": "Machine Learning Engineer",
                "company": "ByteBrains",
                "description": "Develop and deploy end-to-end machine learning pipelines for business use-cases.",
                "required_skills": "python, scikit-learn, airflow, docker, aws, sql",
                "location": "Noida",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "11-17 LPA",
            },
            {
                "title": "Recommendation Systems Engineer",
                "company": "MatchIQ",
                "description": "Build ranking and personalization models for user-job matching.",
                "required_skills": "python, recommendation systems, embeddings, ranking models, ml",
                "location": "Bangalore",
                "employment_type": "Full-time",
                "min_experience": 3,
                "salary_range": "16-25 LPA",
            },
            {
                "title": "Data Engineer (AI Platform)",
                "company": "FlowData",
                "description": "Build reliable data pipelines and feature stores to support ML workflows.",
                "required_skills": "python, spark, airflow, etl, data warehouse, kafka",
                "location": "Hyderabad",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "12-18 LPA",
            },
            {
                "title": "Prompt Engineer",
                "company": "QueryCraft",
                "description": "Create robust prompt templates and evaluation strategies for AI assistants.",
                "required_skills": "prompt engineering, llm, evaluation, python, ai safety",
                "location": "Remote",
                "employment_type": "Part-time",
                "min_experience": 1,
                "salary_range": "8-13 LPA",
            },
            {
                "title": "AI QA Engineer",
                "company": "TestNeuron",
                "description": "Test model behavior, drift, and reliability in production AI systems.",
                "required_skills": "python, qa automation, ai testing, ml monitoring, selenium",
                "location": "Gurugram",
                "employment_type": "Full-time",
                "min_experience": 1,
                "salary_range": "7-12 LPA",
            },
            {
                "title": "Junior AI Developer",
                "company": "CodeOrbit",
                "description": "Support AI feature implementation, model integration, and backend APIs.",
                "required_skills": "python, django, sql, basic ml, rest api",
                "location": "Indore",
                "employment_type": "Full-time",
                "min_experience": 0,
                "salary_range": "5-8 LPA",
            },
            {
                "title": "Applied AI Engineer",
                "company": "SkillMatrix",
                "description": "Apply AI techniques for recruitment automation and talent intelligence.",
                "required_skills": "python, nlp, vector search, recommendation systems, fastapi",
                "location": "Ahmedabad",
                "employment_type": "Full-time",
                "min_experience": 2,
                "salary_range": "10-16 LPA",
            },
            {
                "title": "Senior ML Engineer",
                "company": "ModelForge",
                "description": "Lead ML architecture decisions and mentor teams building scalable AI services.",
                "required_skills": "python, mlops, distributed systems, model serving, cloud",
                "location": "Bangalore",
                "employment_type": "Full-time",
                "min_experience": 5,
                "salary_range": "22-35 LPA",
            },
        ]

        created = 0
        updated = 0
        for payload in jobs:
            _, did_create = JobPosting.objects.update_or_create(
                title=payload["title"],
                company=payload["company"],
                defaults={**payload, "is_active": True},
            )
            if did_create:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed completed. Added {created} job(s), updated {updated} job(s)."
            )
        )
