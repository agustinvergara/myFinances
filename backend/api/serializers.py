from rest_framework import serializers
from .models import Income, Expense, Debt, SavingsGoal

class IncomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = ['id', 'source', 'amount', 'date', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['id', 'description', 'amount', 'category', 'date', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class DebtSerializer(serializers.ModelSerializer):
    class Meta:
        model = Debt
        fields = ['id', 'name', 'total_amount', 'paid_amount', 'monthly_payment', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class SavingsGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavingsGoal
        fields = ['id', 'name', 'target_amount', 'current_amount', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
