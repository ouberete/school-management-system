"""
ViewSets for notifications.
"""
from __future__ import annotations

from rest_framework import viewsets, permissions, filters

from .models import Notification
from .serializers import NotificationSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'message']
    ordering = ['-created_at']

    def get_queryset(self):
        # Users should only see their own notifications unless they are admins
        qs = super().get_queryset()
        user = self.request.user
        if not user.is_superuser:
            qs = qs.filter(recipient=user)
        return qs