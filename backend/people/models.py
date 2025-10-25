"""
Models for the People app.

Defines models representing guardians, teachers, and students. These
entities form the core human actors within the school and link to
academic and financial records in other apps.
"""
from __future__ import annotations

from django.db import models


class Guardian(models.Model):
    """Represents a student's guardian or parents.

    Stores contact and address details for both mother and father as well
    as an emergency contact.
    """

    father_name = models.CharField(max_length=255)
    father_first_name = models.CharField(max_length=255)
    father_phone = models.CharField(max_length=20)
    mother_maiden_name = models.CharField(max_length=255)
    mother_first_name = models.CharField(max_length=255)
    mother_phone = models.CharField(max_length=20)
    emergency_contact_name = models.CharField(max_length=255)
    emergency_contact_phone = models.CharField(max_length=20)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.father_name} & {self.mother_maiden_name}"


class Teacher(models.Model):
    """Represents a teacher in the school.

    Contains personal information, contact details, subject speciality
    and salary information. Active flag denotes whether the teacher is
    currently employed.
    """

    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    subject_specialty = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    """Represents a student enrolled in the school.

    Each student is linked to a guardian, classroom and academic year.
    The ``photo`` field stores an image of the student. Gender is
    represented as a choice field with male and female options.
    """

    class Gender(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'

    matricule = models.CharField(max_length=100, unique=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    gender = models.CharField(max_length=1, choices=Gender.choices)
    birth_date = models.DateField()
    birth_place = models.CharField(max_length=255)
    address = models.TextField()
    photo = models.ImageField(upload_to='students/photos/', null=True, blank=True)
    guardian = models.ForeignKey(Guardian, on_delete=models.CASCADE, related_name='students')
    # Use string references to avoid circular import issues. These will be
    # resolved at runtime by Django.
    classroom = models.ForeignKey('school.Classroom', on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    academic_year = models.ForeignKey('school.AcademicYear', on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.matricule} - {self.first_name} {self.last_name}"