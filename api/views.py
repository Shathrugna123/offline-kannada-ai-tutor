import os
from pathlib import Path

from rest_framework.generics import GenericAPIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from .serializers import TextbookUploadSerializer


class TextbookUploadView(GenericAPIView):

    serializer_class = TextbookUploadSerializer
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):

        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        uploaded_file = serializer.validated_data["file"]

        upload_dir = Path("data/textbooks/uploads")
        upload_dir.mkdir(parents=True, exist_ok=True)

        active_pdf = upload_dir / "active_book.pdf"
        temp_pdf = upload_dir / "active_book.tmp"

        try:
            with open(temp_pdf, "wb") as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)

            os.replace(temp_pdf, active_pdf)

        except Exception as error:

            if temp_pdf.exists():
                temp_pdf.unlink()

            return Response(
                {"error": str(error)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(
            {
                "message": "Textbook uploaded successfully.",
                "filename": uploaded_file.name,
                "saved_as": str(active_pdf),
                "size": uploaded_file.size
            },
            status=status.HTTP_201_CREATED
        )
