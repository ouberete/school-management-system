"""
Models for employee evaluation and criteria definitions.
"""
from __future__ import annotations

from django.db import models


class EvaluationCriteria(models.Model):
    """Represents a criterion used to evaluate staff performance."""

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    max_score = models.IntegerField()
    weight = models.FloatField(help_text='Weight of the criterion in overall score calculation')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class StaffEvaluation(models.Model):
    """Represents an evaluation of a staff member for a given period."""

    staff = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='evaluations')
    criteria = models.ForeignKey(EvaluationCriteria, on_delete=models.CASCADE, related_name='evaluations')
    score = models.DecimalField(max_digits=5, decimal_places=2)
    evaluation_period = models.CharField(max_length=50)
    evaluator = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='given_evaluations')
    comments = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.staff} - {self.criteria} ({self.evaluation_period})"