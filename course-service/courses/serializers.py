from rest_framework import serializers

from .models import (
    Course,
    Chapter,
    Enrollment,
    Progress,
)


class CourseSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Course

        fields = "__all__"

        read_only_fields = (
            "created_by",
            "created_at",
            "updated_at",
        )


class ChapterSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Chapter

        fields = "__all__"


class EnrollmentSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = (
            "student_id",
            "enrolled_at",
        )


class ProgressSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Progress

        fields = "__all__"

        read_only_fields = (
            "student_id",
            "completed_at",
        )
        
class InternalCourseSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Course

        fields = (
            "id",
            "title",
            "created_by",
            "status",
        )