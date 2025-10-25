"""
Core models including a custom User with role support.
"""
from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model with role-based access support.

    Extends Django's built-in AbstractUser to add a ``role`` field and
    timestamps for auditing. The available roles are defined as a nested
    ``TextChoices`` class for clarity and validation.
    """

    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        ACCOUNTANT = 'ACCOUNTANT', 'Accountant'
        AGENT = 'AGENT', 'Agent'
        TEACHER = 'TEACHER', 'Teacher'
        STUDENT = 'STUDENT', 'Student'
        GUARDIAN = 'GUARDIAN', 'Guardian'

    role: models.CharField = models.CharField(
        max_length=20,
        choices=Roles.choices,
        default=Roles.STUDENT,
        help_text="User's role within the system",
    )
    is_active: models.BooleanField = models.BooleanField(default=True)
    created_at: models.DateTimeField = models.DateTimeField(auto_now_add=True)
    updated_at: models.DateTimeField = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.username