from rest_framework import serializers
from .models import Household
from users.serializers import UserSerializer

class HouseholdSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    members = UserSerializer(many=True, read_only=True)

    class Meta:
        model = Household
        fields = '__all__'