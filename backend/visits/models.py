"""
Models for managing visitors.
"""
from __future__ import annotations

from django.db import models


class Visitor(models.Model):
    """Represents a visitor to the school."""

    class SatisfactionLevel(models.TextChoices):
        VERY_SATISFIED = 'VERY_SATISFIED', 'Very Satisfied'
        SATISFIED = 'SATISFIED', 'Satisfied'
        NEUTRAL = 'NEUTRAL', 'Neutral'
        UNSATISFIED = 'UNSATISFIED', 'Unsatisfied'
        VERY_UNSATISFIED = 'VERY_UNSATISFIED', 'Very Unsatisfied'

    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField(blank=True)
    visit_date = models.DateTimeField()
    reason = models.TextField(blank=True)
    host = models.ForeignKey('core.User', on_delete=models.SET_NULL, null=True, related_name='visitors')
    satisfaction_level = models.CharField(max_length=20, choices=SatisfactionLevel.choices, default=SatisfactionLevel.NEUTRAL)
    comments = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.full_name} ({self.visit_date:%Y-%m-%d})"