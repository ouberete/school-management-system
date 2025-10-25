"""
ViewSets for the core application.
"""
from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import viewsets, permissions

from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """CRUD operations for users.

    Access is restricted to admin users by default. Adjust permission
    classes as needed to grant different roles access to user
    management.
    """

    queryset = get_user_model().objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]