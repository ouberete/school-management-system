"""
Models representing the academic structure of the school.

Defines academic years, levels, classrooms, subjects and courses. Business
rules like ensuring only one active academic year are enforced at the
model level.
"""
from __future__ import annotations

from django.db import models


class AcademicYear(models.Model):
    """Represents an academic year (e.g. 2024-2025).

    Only one academic year can be active at a time. When a new year
    is marked as active, all others are deactivated automatically.
    """

    name = models.CharField(max_length=20, unique=True)
    is_active = models.BooleanField(default=False)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def save(self, *args, **kwargs) -> None:
        super().save(*args, **kwargs)
        if self.is_active:
            # Deactivate all other academic years
            AcademicYear.objects.exclude(id=self.id).update(is_active=False)

    def __str__(self) -> str:
        return self.name


class Level(models.Model):
    """Represents a school level (e.g. Kindergarten, Primary)."""

    name = models.CharField(max_length=50)
    code = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class Classroom(models.Model):
    """Represents a classroom within a level."""

    name = models.CharField(max_length=50)
    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name='classrooms')
    capacity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.level})"


class Teacher(models.Model):
    """
    Placeholder model for import resolution.

    The actual Teacher model is defined in the people app. This stub is
    required to satisfy migrations when using string references. It is not
    used at runtime and should not be registered.
    """

    class Meta:
        abstract = True


class Subject(models.Model):
    """Represents a subject taught at the school."""

    name = models.CharField(max_length=255)
    code = models.CharField(max_length=20, unique=True)
    coefficient = models.IntegerField()
    teacher = models.ForeignKey('people.Teacher', null=True, blank=True, on_delete=models.SET_NULL, related_name='subjects')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class Course(models.Model):
    """Represents a scheduled course/lesson for a class."""

    class DayOfWeek(models.TextChoices):
        MONDAY = 'MONDAY', 'Monday'
        TUESDAY = 'TUESDAY', 'Tuesday'
        WEDNESDAY = 'WEDNESDAY', 'Wednesday'
        THURSDAY = 'THURSDAY', 'Thursday'
        FRIDAY = 'FRIDAY', 'Friday'
        SATURDAY = 'SATURDAY', 'Saturday'

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='courses')
    teacher = models.ForeignKey('people.Teacher', on_delete=models.CASCADE, related_name='courses')
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='courses')
    day_of_week = models.CharField(max_length=10, choices=DayOfWeek.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.subject} - {self.classroom} ({self.day_of_week})"