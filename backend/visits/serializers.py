"""
Serializers for visitor records.
"""
from __future__ import annotations

from rest_framework import serializers

from .models import Visitor


class VisitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Visitor
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')