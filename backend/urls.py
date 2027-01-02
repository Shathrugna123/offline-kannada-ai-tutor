from django.contrib import admin
from django.urls import path, include

from api.views import teacher_dashboard, student_dashboard

urlpatterns = [
    path("admin/", admin.site.urls),

    # API endpoints
    path("api/", include("api.urls")),

    # Dashboard pages
    path("teacher/", teacher_dashboard, name="teacher_dashboard"),
    path("student/", student_dashboard, name="student_dashboard"),
]
