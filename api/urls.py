from django.urls import path
from .views import TextbookUploadView

urlpatterns = [
    path(
        "textbooks/upload/",
        TextbookUploadView.as_view(),
        name="textbook_upload"
    ),
]
