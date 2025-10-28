from rest_framework import serializers
from .models import Expense
from users.serializers import UserSerializer
from households.serializers import HouseholdSerializer

class ExpenseSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    household = HouseholdSerializer(read_only=True)

    class Meta:
        model = Expense
        fields = '__all__'

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)