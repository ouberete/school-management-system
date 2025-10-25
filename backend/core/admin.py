"""
Django admin customisations for the core app.
"""
from __future__ import annotations

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    """Admin configuration for the custom User model.

    Extends Django's default ``UserAdmin`` to display additional
    fields (role, created_at, updated_at) in the list and detail views.
    """

    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'created_at', 'updated_at')}),
    )
    list_display = ('username', 'email', 'role', 'is_active', 'is_staff', 'created_at', 'updated_at')
    list_filter = ('role', 'is_active', 'is_staff', 'is_superuser')