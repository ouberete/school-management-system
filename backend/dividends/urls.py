"""
Router definitions for the dividends app.
"""
from rest_framework import routers

from .views import DividendDistributionViewSet


router = routers.DefaultRouter()
router.register(r'dividends', DividendDistributionViewSet, basename='dividend')

urlpatterns = router.urls