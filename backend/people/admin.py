"""
Admin registration for the People app models.
"""
from __future__ import annotations

from django.contrib import admin

from .models import Guardian, Teacher, Student


@admin.register(Guardian)
class GuardianAdmin(admin.ModelAdmin):
    list_display = ('father_name', 'mother_maiden_name', 'emergency_contact_name')
    search_fields = ('father_name', 'mother_maiden_name', 'emergency_contact_name')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'subject_specialty', 'email', 'phone', 'is_active')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('is_active',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'first_name', 'last_name', 'gender', 'classroom', 'academic_year')
    search_fields = ('matricule', 'first_name', 'last_name')
    list_filter = ('gender', 'academic_year', 'classroom')