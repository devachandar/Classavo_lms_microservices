from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets

from rest_framework.exceptions import (
    ValidationError,
    PermissionDenied,
)

from .models import Quiz

from .serializers import (
    QuizSerializer
)

from .services.course_client import (
    get_course
)

class QuizViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Quiz.objects.all()
    )

    serializer_class = (
        QuizSerializer
    )

    def perform_create(
        self,
        serializer
    ):

        course_id = (
            self.request.data.get(
                "course_id"
            )
        )

        course = get_course(
            course_id
        )

        if not course:

            raise ValidationError(
                "Course not found"
            )

        if (
            course["created_by"]
            != self.request.user_id
        ):

            raise PermissionDenied(
                "You don't own this course"
            )

        serializer.save(
            created_by=
            self.request.user_id
        )