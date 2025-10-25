"""
Models for system notifications.
"""
from __future__ import annotations

from django.db import models


class Notification(models.Model):
    """Represents a notification sent to a user."""

    class Status(models.TextChoices):
        READ = 'READ', 'Read'
        UNREAD = 'UNREAD', 'Unread'

    title = models.CharField(max_length=255)
    message = models.TextField()
    recipient = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='notifications')
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.UNREAD)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Notification to {self.recipient}: {self.title}"