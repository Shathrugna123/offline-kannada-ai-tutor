from django.db import models


class Student(models.Model):

    name = models.CharField(max_length=100)

    class_name = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class QuestionHistory(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question = models.TextField()

    answer = models.TextField()

    sources = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.question[:50]}"
