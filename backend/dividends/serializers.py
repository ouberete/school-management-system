"""
Serializers for dividend distribution models.
"""
from __future__ import annotations

from rest_framework import serializers

from .models import DividendDistribution


class DividendDistributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DividendDistribution
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')