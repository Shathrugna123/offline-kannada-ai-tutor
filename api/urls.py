from django.urls import path

from .views import (
    TextbookUploadView,
    StudentQuestionView,
    teacher_dashboard,
    student_dashboard
)

urlpatterns = [
    path("textbooks/upload/", TextbookUploadView.as_view(), name="textbook_upload"),
    path("ask/", StudentQuestionView.as_view(), name="student_question"),

    path("teacher/", teacher_dashboard, name="teacher_dashboard"),
    path("student/", student_dashboard, name="student_dashboard"),
]
