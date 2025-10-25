"""
Admin registration for notifications.
"""
from __future__ import annotations

from django.contrib import admin

from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'recipient', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('title', 'message', 'recipient__username')