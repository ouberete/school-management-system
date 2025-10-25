"""
Admin registration for dividend distributions.
"""
from __future__ import annotations

from django.contrib import admin

from .models import DividendDistribution


@admin.register(DividendDistribution)
class DividendDistributionAdmin(admin.ModelAdmin):
    list_display = ('staff', 'academic_year', 'final_score', 'bonus_amount', 'distribution_date')
    list_filter = ('academic_year',)
    search_fields = ('staff__username',)