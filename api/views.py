import json
import os
from pathlib import Path

from rest_framework.generics import GenericAPIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render

from .serializers import (
    TextbookUploadSerializer,
    StudentQuestionSerializer
)

from .models import Student, QuestionHistory

from src.document_processor.process_textbook import process_textbook
from src.embeddings.generate_embeddings import generate_embeddings
from src.rag.rag_pipeline import ask_tutor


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

        book_name = serializer.validated_data.get(
            "book_name"
        ) or Path(uploaded_file.name).stem

        book_class = serializer.validated_data.get("class_name")
        subject = serializer.validated_data.get("subject")

        upload_dir = Path("data/textbooks/uploads")
        processed_dir = Path("data/processed")

        upload_dir.mkdir(parents=True, exist_ok=True)
        processed_dir.mkdir(parents=True, exist_ok=True)

        temp_pdf = upload_dir / "upload_temp.pdf"
        temp_chunks = processed_dir / "active_book_chunks_temp.json"
        temp_embeddings = processed_dir / "embedded_chunks_temp.json"

        active_pdf = upload_dir / "active_book.pdf"
        active_chunks = processed_dir / "active_book_chunks.json"
        active_embeddings = processed_dir / "embedded_chunks.json"

        try:

            with open(temp_pdf, "wb") as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)

            process_textbook(
                pdf_path=temp_pdf,
                output_path=temp_chunks,
                book_name=book_name,
                book_class=book_class,
                subject=subject
            )

            embedded_chunks = generate_embeddings(
                input_path=str(temp_chunks)
            )

            with open(temp_embeddings, "w", encoding="utf-8") as file:
                json.dump(
                    embedded_chunks,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            os.replace(temp_pdf, active_pdf)
            os.replace(temp_chunks, active_chunks)
            os.replace(temp_embeddings, active_embeddings)

            return Response(
                {
                    "message": "Textbook processed and embeddings generated successfully.",
                    "book_name": book_name,
                    "class_name": book_class,
                    "subject": subject,
                    "total_chunks": len(embedded_chunks),
                    "embedding_dimensions": len(
                        embedded_chunks[0]["embedding"]
                    )
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as error:

            for temp_file in [
                temp_pdf,
                temp_chunks,
                temp_embeddings
            ]:
                if temp_file.exists():
                    temp_file.unlink()

            return Response(
                {
                    "error": "Textbook processing failed.",
                    "details": str(error)
                },
                status=status.HTTP_400_BAD_REQUEST
            )


class StudentQuestionView(GenericAPIView):

    serializer_class = StudentQuestionSerializer

    def post(self, request):

        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        student_id = serializer.validated_data["student_id"]
        question = serializer.validated_data["question"]

        try:
            student = Student.objects.get(id=student_id)

        except Student.DoesNotExist:
            return Response(
                {"error": "Student not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        try:

            result = ask_tutor(question)

            answer = result["answer"]
            sources = result["sources"]

            history = QuestionHistory.objects.create(
                student=student,
                question=question,
                answer=answer,
                sources=sources
            )

            return Response(
                {
                    "history_id": history.id,
                    "student": student.name,
                    "question": question,
                    "answer": answer,
                    "sources": sources
                },
                status=status.HTTP_200_OK
            )

        except Exception as error:

            return Response(
                {
                    "error": "Could not generate answer.",
                    "details": str(error)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
def teacher_dashboard(request):
    return render(request, "teacher/dashboard.html")

def student_dashboard(request):

    student_id = request.GET.get("student_id", 1)

    try:
        student = Student.objects.get(id=student_id)

        history = QuestionHistory.objects.filter(
            student=student
        ).order_by("-created_at")

    except (Student.DoesNotExist, ValueError):
        history = []

    return render(
        request,
        "student/dashboard.html",
        {
            "history": history
        }
    )