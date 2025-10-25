"""
Serializers for evaluation models.
"""
from __future__ import annotations

from rest_framework import serializers

from .models import EvaluationCriteria, StaffEvaluation


class EvaluationCriteriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EvaluationCriteria
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')


class StaffEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffEvaluation
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')