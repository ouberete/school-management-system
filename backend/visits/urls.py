"""
Router definitions for the visits app.
"""
from rest_framework import routers

from .views import VisitorViewSet


router = routers.DefaultRouter()
router.register(r'visitors', VisitorViewSet, basename='visitor')

urlpatterns = router.urls