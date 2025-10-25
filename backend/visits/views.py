"""
ViewSets and custom views for the visits app.
"""
from __future__ import annotations

from typing import Dict

from django.db.models import Count
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Visitor
from .serializers import VisitorSerializer


class VisitorViewSet(viewsets.ModelViewSet):
    queryset = Visitor.objects.all()
    serializer_class = VisitorSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['full_name', 'phone', 'email']

    @action(detail=False, methods=['get'], url_path='stats/satisfaction')
    def satisfaction_stats(self, request):
        """Return satisfaction statistics for visitors.

        Calculates the count and percentage of each satisfaction level among
        all visitors.
        """
        queryset = self.get_queryset()
        total = queryset.count()
        counts = queryset.values('satisfaction_level').annotate(count=Count('id'))
        stats: Dict[str, float] = {}
        for entry in counts:
            level = entry['satisfaction_level']
            count = entry['count']
            stats[level] = (count / total * 100.0) if total else 0.0
        return Response({
            'total_visits': total,
            'satisfaction_percentage': stats,
        })