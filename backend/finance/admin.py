"""
Admin registration for finance models.
"""
from __future__ import annotations

from django.contrib import admin

from .models import PaymentType, Payment, Expense, Payroll


@admin.register(PaymentType)
class PaymentTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student', 'payment_type', 'amount_due', 'amount_paid', 'remaining_amount', 'payment_date', 'payment_method', 'academic_year')
    list_filter = ('payment_method', 'academic_year', 'payment_type')
    search_fields = ('student__matricule', 'payment_type__name')


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('label', 'amount', 'category', 'date')
    list_filter = ('category',)
    search_fields = ('label',)


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'month', 'amount', 'is_paid', 'payment_date')
    list_filter = ('is_paid', 'month')
    search_fields = ('teacher__first_name', 'teacher__last_name')