"""
ViewSets and stats for dividend distributions.
"""
from __future__ import annotations

from typing import Dict

from django.db.models import Sum
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import DividendDistribution
from .serializers import DividendDistributionSerializer


class DividendDistributionViewSet(viewsets.ModelViewSet):
    queryset = DividendDistribution.objects.all()
    serializer_class = DividendDistributionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['staff__username', 'academic_year__name']

    @action(detail=False, methods=['get'], url_path='stats/distribution')
    def distribution_stats(self, request):
        """Return dividend distribution statistics for a given academic year."""
        year = request.query_params.get('year')
        queryset = self.get_queryset()
        if year:
            queryset = queryset.filter(academic_year__name=year)
        # Sum bonus amounts per staff
        bonuses = queryset.values('staff').annotate(total_bonus=Sum('bonus_amount'))
        result: Dict[str, float] = {str(entry['staff']): float(entry['total_bonus']) for entry in bonuses}
        return Response({'bonus_distribution': result})