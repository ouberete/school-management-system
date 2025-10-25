"""
Tests for the AcademicYear model business logic.
"""
import pytest
from django.db import IntegrityError

from school.models import AcademicYear


@pytest.mark.django_db
def test_only_one_active_academic_year():
    """Ensure that when a year is set active, others become inactive."""
    year1 = AcademicYear.objects.create(name='2024-2025', is_active=True, start_date='2024-09-01', end_date='2025-06-30')
    year2 = AcademicYear.objects.create(name='2025-2026', is_active=True, start_date='2025-09-01', end_date='2026-06-30')
    year1.refresh_from_db()
    year2.refresh_from_db()
    assert year2.is_active
    assert not year1.is_active