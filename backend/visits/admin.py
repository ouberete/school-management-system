"""
Admin registration for visitor records.
"""
from __future__ import annotations

from django.contrib import admin

from .models import Visitor


@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'visit_date', 'host', 'satisfaction_level')
    list_filter = ('satisfaction_level',)
    search_fields = ('full_name', 'host__username')