"""
Models representing financial transactions in the school.

Includes payment types, payments, expenses and teacher payroll. The
remaining amount on a payment is automatically calculated from the
amount due and amount paid.
"""
from __future__ import annotations

from django.db import models


class PaymentType(models.Model):
    """Represents a category of payment (e.g. tuition, registration)."""

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class Payment(models.Model):
    """Represents a student's payment record.

    Automatically computes the remaining amount owed when saved.
    """

    class Method(models.TextChoices):
        CASH = 'CASH', 'Cash'
        MOBILE_MONEY = 'MOBILE_MONEY', 'Mobile Money'
        BANK = 'BANK', 'Bank Transfer'

    student = models.ForeignKey('people.Student', on_delete=models.CASCADE, related_name='payments')
    payment_type = models.ForeignKey(PaymentType, on_delete=models.CASCADE, related_name='payments')
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    remaining_amount = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=20, choices=Method.choices)
    academic_year = models.ForeignKey('school.AcademicYear', on_delete=models.CASCADE, related_name='payments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs) -> None:
        # Compute remaining amount
        self.remaining_amount = (self.amount_due or 0) - (self.amount_paid or 0)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"Payment {self.student} - {self.payment_type}"


class Expense(models.Model):
    """Represents an expense incurred by the school."""

    label = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=255)
    date = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.label} ({self.category})"


class Payroll(models.Model):
    """Represents a teacher payroll entry."""

    teacher = models.ForeignKey('people.Teacher', on_delete=models.CASCADE, related_name='payrolls')
    month = models.CharField(max_length=7, help_text='YYYY-MM')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    payment_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Payroll {self.teacher} - {self.month}"