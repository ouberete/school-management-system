"""
ViewSets and custom stats views for evaluations.
"""
from __future__ import annotations

from typing import Any, Dict

from django.db.models import Sum, F, FloatField
from rest_framework import viewsets, permissions, filters, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import action

from .models import EvaluationCriteria, StaffEvaluation
from .serializers import EvaluationCriteriaSerializer, StaffEvaluationSerializer


class EvaluationCriteriaViewSet(viewsets.ModelViewSet):
    queryset = EvaluationCriteria.objects.all()
    serializer_class = EvaluationCriteriaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']


class StaffEvaluationViewSet(viewsets.ModelViewSet):
    queryset = StaffEvaluation.objects.all()
    serializer_class = StaffEvaluationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['staff__username', 'evaluator__username', 'evaluation_period']

    @action(detail=False, methods=['get'], url_path='stats/average')
    def average_scores(self, request):
        """Compute weighted average evaluation scores grouped by staff.

        Query parameter ``period`` filters evaluations to a given period.
        The returned dictionary maps each staff id to their weighted average
        score.
        """
        period = request.query_params.get('period')
        evaluations = self.get_queryset()
        if period:
            evaluations = evaluations.filter(evaluation_period=period)
        # Annotate each evaluation with weighted_score = (score / max_score) * weight
        evals = evaluations.annotate(
            weighted_score=F('score') / F('criteria__max_score') * F('criteria__weight')
        )
        # Sum weighted scores per staff
        results = evals.values('staff').annotate(total=Sum('weighted_score'))
        # Convert to dict {staff_id: total}
        avg_scores: Dict[int, float] = {entry['staff']: entry['total'] for entry in results}
        return Response({'average_scores': avg_scores})