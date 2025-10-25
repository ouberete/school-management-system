"""
Router definitions for the people app.

Registers Guardian, Teacher, and Student viewsets.
"""
from rest_framework import routers

from .views import GuardianViewSet, TeacherViewSet, StudentViewSet


router = routers.DefaultRouter()
router.register(r'guardians', GuardianViewSet, basename='guardian')
router.register(r'teachers', TeacherViewSet, basename='teacher')
router.register(r'students', StudentViewSet, basename='student')

urlpatterns = router.urls