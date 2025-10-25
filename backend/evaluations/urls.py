"""
Router definitions for the evaluations app.
"""
from rest_framework import routers

from .views import EvaluationCriteriaViewSet, StaffEvaluationViewSet


router = routers.DefaultRouter()
router.register(r'evaluation-criteria', EvaluationCriteriaViewSet, basename='evaluation-criteria')
router.register(r'staff-evaluations', StaffEvaluationViewSet, basename='staff-evaluation')

urlpatterns = router.urls