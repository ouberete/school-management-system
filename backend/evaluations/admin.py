"""
Admin registration for evaluation models.
"""
from __future__ import annotations

from django.contrib import admin

from .models import EvaluationCriteria, StaffEvaluation


@admin.register(EvaluationCriteria)
class EvaluationCriteriaAdmin(admin.ModelAdmin):
    list_display = ('name', 'max_score', 'weight')
    search_fields = ('name',)


@admin.register(StaffEvaluation)
class StaffEvaluationAdmin(admin.ModelAdmin):
    list_display = ('staff', 'criteria', 'score', 'evaluation_period', 'evaluator')
    list_filter = ('evaluation_period', 'criteria')
    search_fields = ('staff__username', 'evaluator__username')