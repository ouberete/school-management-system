"""
Admin registration for school models.
"""
from __future__ import annotations

from django.contrib import admin

from .models import AcademicYear, Level, Classroom, Subject, Course


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'start_date', 'end_date')
    list_filter = ('is_active',)


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'capacity')
    list_filter = ('level',)
    search_fields = ('name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'coefficient', 'teacher')
    search_fields = ('name', 'code')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('subject', 'teacher', 'classroom', 'day_of_week', 'start_time', 'end_time', 'academic_year')
    list_filter = ('day_of_week', 'academic_year', 'classroom')