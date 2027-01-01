from django.contrib import admin
from .models import Student, QuestionHistory


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "class_name", "created_at")
    search_fields = ("name",)
    list_filter = ("class_name",)


@admin.register(QuestionHistory)
class QuestionHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "question", "created_at")
    search_fields = ("question", "student__name")
    list_filter = ("created_at",)
