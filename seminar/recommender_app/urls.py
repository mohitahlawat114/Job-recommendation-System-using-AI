from django.urls import path

from .views import home, jobs_page, recommendations_api, recommendations_page


urlpatterns = [
    path("", home, name="home"),
    path("jobs/", jobs_page, name="jobs"),
    path("recommendations/<int:candidate_id>/", recommendations_page, name="recommendations"),
    path("api/recommendations/<int:candidate_id>/", recommendations_api, name="recommendations_api"),
]
