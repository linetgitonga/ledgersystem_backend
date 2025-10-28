from rest_framework import serializers
from .models import Refund
from users.serializers import UserSerializer
from expenses.serializers import ExpenseSerializer

class RefundSerializer(serializers.ModelSerializer):
    requester = UserSerializer(read_only=True)
    approver = UserSerializer(read_only=True)
    expenses = ExpenseSerializer(many=True, read_only=True)

    class Meta:
        model = Refund
        fields = '__all__'

    def create(self, validated_data):
        validated_data['requester'] = self.context['request'].user
        return super().create(validated_data)