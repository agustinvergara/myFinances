from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IncomeViewSet, ExpenseViewSet, DebtViewSet, SavingsGoalViewSet

router = DefaultRouter()
router.register(r'incomes', IncomeViewSet)
router.register(r'expenses', ExpenseViewSet)
router.register(r'debts', DebtViewSet)
router.register(r'savings', SavingsGoalViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
