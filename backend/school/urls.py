"""
Router definitions for the school app.
"""
from rest_framework import routers

from .views import (
    AcademicYearViewSet,
    LevelViewSet,
    ClassroomViewSet,
    SubjectViewSet,
    CourseViewSet,
)


router = routers.DefaultRouter()
router.register(r'academic-years', AcademicYearViewSet, basename='academic-year')
router.register(r'levels', LevelViewSet, basename='level')
router.register(r'classrooms', ClassroomViewSet, basename='classroom')
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = router.urls