from rest_framework import serializers
from .models import Expense
from users.serializers import UserSerializer
from households.serializers import HouseholdSerializer
from utils import analyze_text_sentiment, get_sentiment_summary


class ExpenseSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    household = HouseholdSerializer(read_only=True)
    household_id = serializers.IntegerField(write_only=True)  # Add this field for writing
    
    # Sentiment analysis fields (read-only)
    item_details_sentiment = serializers.SerializerMethodField()
    item_details_sentiment_summary = serializers.SerializerMethodField()

    class Meta:
        model = Expense
        fields = '__all__'
        
    def get_item_details_sentiment(self, obj):
        """Add full sentiment analysis for item_details field."""
        if obj.item_details:
            return analyze_text_sentiment(obj.item_details)
        return None
    
    def get_item_details_sentiment_summary(self, obj):
        """Add simplified sentiment summary for item_details field."""
        if obj.item_details:
            return get_sentiment_summary(obj.item_details)
        return None

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        # household_id will be automatically handled by Django
        return super().create(validated_data)
    
    

# class ExpenseSerializer(serializers.ModelSerializer):
#     user = UserSerializer(read_only=True)
#     household = HouseholdSerializer(read_only=True)

#     class Meta:
#         model = Expense
#         fields = '__all__'

#     def create(self, validated_data):
#         validated_data['user'] = self.context['request'].user
#         return super().create(validated_data)