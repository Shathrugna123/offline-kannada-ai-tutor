from django.urls import path

from .views import (
    TextbookUploadView,
    StudentQuestionView
)

urlpatterns = [
    path(
        "textbooks/upload/",
        TextbookUploadView.as_view(),
        name="textbook_upload"
    ),

    path(
        "ask/",
        StudentQuestionView.as_view(),
        name="student_question"
    ),
]
