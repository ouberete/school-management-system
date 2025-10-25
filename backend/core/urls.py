"""
URL routing for the core application.

Exposes the user endpoints at /users/. Uses a router for automatic
registration of viewsets.
"""
from rest_framework import routers

from .views import UserViewSet


router = routers.DefaultRouter()
router.register(r'users', UserViewSet, basename='user')


# The URLs for this app consist solely of the router-generated routes.
urlpatterns = router.urls