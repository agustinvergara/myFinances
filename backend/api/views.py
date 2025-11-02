from rest_framework import viewsets
from .models import Income, Expense, Debt, SavingsGoal
from .serializers import IncomeSerializer, ExpenseSerializer, DebtSerializer, SavingsGoalSerializer

class IncomeViewSet(viewsets.ModelViewSet):
    queryset = Income.objects.all().order_by('-date')
    serializer_class = IncomeSerializer

class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all().order_by('-date')
    serializer_class = ExpenseSerializer

class DebtViewSet(viewsets.ModelViewSet):
    queryset = Debt.objects.all().order_by('name')
    serializer_class = DebtSerializer

class SavingsGoalViewSet(viewsets.ModelViewSet):
    queryset = SavingsGoal.objects.all().order_by('name')
    serializer_class = SavingsGoalSerializer
