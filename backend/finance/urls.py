"""
Router definitions for the finance app.
"""
from rest_framework import routers

from .views import PaymentTypeViewSet, PaymentViewSet, ExpenseViewSet, PayrollViewSet


router = routers.DefaultRouter()
router.register(r'payment-types', PaymentTypeViewSet, basename='payment-type')
router.register(r'payments', PaymentViewSet, basename='payment')
router.register(r'expenses', ExpenseViewSet, basename='expense')
router.register(r'payrolls', PayrollViewSet, basename='payroll')

urlpatterns = router.urls