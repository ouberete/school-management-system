"""
Management command to populate the database with demo data.

Run this command after migrations to create a baseline set of users,
academic structure, people and finance records for testing and demonstration
purposes. This command is idempotent; running it multiple times will not
create duplicate records.
"""
from __future__ import annotations

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

from school.models import AcademicYear, Level, Classroom, Subject, Course
from people.models import Guardian, Teacher, Student
from finance.models import PaymentType, Payment


class Command(BaseCommand):
    help = 'Seeds the database with initial demo data.'

    @transaction.atomic
    def handle(self, *args, **options):
        User = get_user_model()
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            self.stdout.write('Creating admin user...')
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='adminpassword',
                role=User.Roles.ADMIN,
            )
        else:
            admin = User.objects.get(username='admin')
        # Create academic year
        ay, created = AcademicYear.objects.get_or_create(
            name='2025-2026',
            defaults={
                'is_active': True,
                'start_date': '2025-09-01',
                'end_date': '2026-06-30',
            }
        )
        if created:
            self.stdout.write(f'Created academic year {ay}')
        # Create level and classroom
        level, _ = Level.objects.get_or_create(name='Primary', code='PRI')
        classroom, _ = Classroom.objects.get_or_create(name='1A', level=level, capacity=30)
        # Create guardian
        guardian, _ = Guardian.objects.get_or_create(
            father_name='Doe', father_first_name='John', father_phone='1234567890',
            mother_maiden_name='Smith', mother_first_name='Jane', mother_phone='0987654321',
            emergency_contact_name='Alice', emergency_contact_phone='1112223333',
            address='123 Main St'
        )
        # Create teacher
        teacher_user, _ = User.objects.get_or_create(
            username='teacher1',
            defaults={
                'email': 'teacher1@example.com',
                'role': User.Roles.TEACHER,
                'password': 'teacherpassword',
            }
        )
        teacher, _ = Teacher.objects.get_or_create(
            first_name='Emily', last_name='Rose', email='teacher1@example.com', phone='2223334444',
            address='456 Secondary Rd', subject_specialty='Mathematics', salary=3000.00,
        )
        # Create subject
        math_subject, _ = Subject.objects.get_or_create(name='Mathematics', code='MATH', coefficient=4, teacher=teacher)
        # Create course
        Course.objects.get_or_create(
            subject=math_subject,
            teacher=teacher,
            classroom=classroom,
            day_of_week=Course.DayOfWeek.MONDAY,
            start_time='09:00',
            end_time='10:00',
            academic_year=ay,
        )
        # Create student
        student_user, _ = User.objects.get_or_create(
            username='student1',
            defaults={
                'email': 'student1@example.com',
                'role': User.Roles.STUDENT,
                'password': 'studentpassword',
            }
        )
        student, _ = Student.objects.get_or_create(
            matricule='2025-001', first_name='Peter', last_name='Parker', gender=Student.Gender.MALE,
            birth_date='2010-05-15', birth_place='Cityville', address='789 Third St', guardian=guardian,
            classroom=classroom, academic_year=ay
        )
        # Create payment type and payment
        tuition, _ = PaymentType.objects.get_or_create(name='Tuition', description='Tuition fee')
        Payment.objects.get_or_create(
            student=student, payment_type=tuition, amount_due=500.00, amount_paid=250.00,
            payment_date='2025-09-10', payment_method=Payment.Method.CASH, academic_year=ay,
        )
        self.stdout.write(self.style.SUCCESS('Demo data created successfully.'))