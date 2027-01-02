from rest_framework import serializers


class TextbookUploadSerializer(serializers.Serializer):

    file = serializers.FileField()

    book_name = serializers.CharField(max_length=200, required=False)
    class_name = serializers.CharField(max_length=20, required=False)
    subject = serializers.CharField(max_length=100, required=False)

    def validate_file(self, uploaded_file):

        if not uploaded_file.name.lower().endswith(".pdf"):
            raise serializers.ValidationError("Only PDF files are allowed.")

        if uploaded_file.size > 50 * 1024 * 1024:
            raise serializers.ValidationError("File size cannot exceed 50 MB.")

        header = uploaded_file.read(5)
        uploaded_file.seek(0)

        if header != b"%PDF-":
            raise serializers.ValidationError("Invalid PDF file.")

        return uploaded_file


class StudentQuestionSerializer(serializers.Serializer):

    student_id = serializers.IntegerField()

    question = serializers.CharField(
        min_length=2,
        max_length=2000
    )
