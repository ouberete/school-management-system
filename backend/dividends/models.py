"""
Models for managing dividend/bonus distributions to staff.
"""
from __future__ import annotations

from django.db import models


class DividendDistribution(models.Model):
    """Represents a bonus distribution to a staff member for an academic year."""

    academic_year = models.ForeignKey('school.AcademicYear', on_delete=models.CASCADE, related_name='dividend_distributions')
    staff = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='dividends')
    final_score = models.FloatField()
    bonus_amount = models.DecimalField(max_digits=10, decimal_places=2)
    distribution_date = models.DateField()
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Dividend for {self.staff} ({self.academic_year})"