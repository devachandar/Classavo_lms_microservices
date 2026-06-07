from django.db import models


class Course(models.Model):

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("PUBLISHED", "Published"),
    ]

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    created_by = models.CharField(
        max_length=255
    )  # Keycloak User ID

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="DRAFT"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    
class Chapter(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="chapters"
    )

    title = models.CharField(
        max_length=255
    )

    content = models.TextField()

    order = models.PositiveIntegerField()
    
class Enrollment(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    user_id = models.CharField(
        max_length=255
    )

    enrolled_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            "course",
            "user_id"
        )
        

from django.utils import timezone


class Progress(models.Model):

    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE
    )

    student_id = models.CharField(
        max_length=255
    )

    completed_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        unique_together = (
            "chapter",
            "student_id"
        )