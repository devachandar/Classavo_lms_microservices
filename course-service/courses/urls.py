from django.urls import path

from rest_framework.routers import (
    DefaultRouter
)

from .views import (
    CourseViewSet,
    ChapterViewSet,
    EnrollmentViewSet,
    InternalCourseView,
    ProgressViewSet,
)

router = DefaultRouter()

router.register(
    "courses",
    CourseViewSet
)

router.register(
    "chapters",
    ChapterViewSet
)

router.register(
    "enrollments",
    EnrollmentViewSet,
    basename="enrollments"
)

router.register(
    "progress",
    ProgressViewSet,
    basename="progress"
)

from rest_framework.routers import (
    DefaultRouter
)

from .views import (
    CourseViewSet,
    ChapterViewSet,
    EnrollmentViewSet,
    InternalCourseView,
    ProgressViewSet,
)

router = DefaultRouter()

router.register(
    "courses",
    CourseViewSet
)

router.register(
    "chapters",
    ChapterViewSet
)

router.register(
    "enrollments",
    EnrollmentViewSet,
    basename="enrollments"
)

router.register(
    "progress",
    ProgressViewSet,
    basename="progress"
)

urlpatterns = [

    path(
        "internal/courses/<int:course_id>/",
        InternalCourseView.as_view(),
    ),

] + router.urls