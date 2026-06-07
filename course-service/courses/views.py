from rest_framework import viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.exceptions import (
    PermissionDenied
)
from .models import (
    Course,
    Chapter,
    Enrollment,
    Progress,
)

from .serializers import (
    CourseSerializer,
    ChapterSerializer,
    EnrollmentSerializer,
    ProgressSerializer,
    InternalCourseSerializer,
)

from .permissions import (
    is_admin,
    is_instructor,
    is_course_service
)

class CourseViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Course.objects.all()
    )

    serializer_class = (
        CourseSerializer
    )

    def perform_create(
        self,
        serializer
    ):

        if not (
            is_admin(self.request)
            or
            is_instructor(
                self.request
            )
        ):

            raise PermissionDenied(
                "Only instructors can create courses"
            )

        serializer.save(
            created_by=
            self.request.user_id
        )
        
class ChapterViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Chapter.objects.all()
    )

    serializer_class = (
        ChapterSerializer
    )

    def perform_create(
        self,
        serializer
    ):

        if not (
            is_admin(self.request)
            or
            is_instructor(
                self.request
            )
        ):

            raise PermissionDenied(
                "Only instructors can create chapters"
            )

        serializer.save()
        
        
class EnrollmentViewSet(
    viewsets.ModelViewSet
):

    serializer_class = (
        EnrollmentSerializer
    )

    def get_queryset(
        self
    ):

        return (
            Enrollment.objects.filter(
                student_id=
                self.request.user_id
            )
        )

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            student_id=
            self.request.user_id
        )
        
class ProgressViewSet(
    viewsets.ModelViewSet
):

    serializer_class = (
        ProgressSerializer
    )

    def get_queryset(
        self
    ):

        return (
            Progress.objects.filter(
                student_id=
                self.request.user_id
            )
        )

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            student_id=
            self.request.user_id
        )
        
class InternalCourseView(
    APIView
):

    authentication_classes = []
    permission_classes = []

    def get(
        self,
        request,
        course_id
    ):
        if not is_course_service(
            request
        ):

            return Response(
                {
                    "error":
                    "Forbidden"
                },
                status=403
            )

        course = get_object_or_404(
            Course,
            id=course_id
        )

        serializer = (
            InternalCourseSerializer(
                course
            )
        )

        return Response(
            serializer.data
        )