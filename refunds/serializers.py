from rest_framework import serializers
from .models import Refund
from users.serializers import UserSerializer
from expenses.serializers import ExpenseSerializer
from utils import analyze_text_sentiment, get_sentiment_summary

class RefundSerializer(serializers.ModelSerializer):
    requester = UserSerializer(read_only=True)
    approver = UserSerializer(read_only=True)
    expenses = ExpenseSerializer(many=True, read_only=True)
    
    # Sentiment analysis fields (read-only)
    notes_sentiment = serializers.SerializerMethodField()
    notes_sentiment_summary = serializers.SerializerMethodField()

    class Meta:
        model = Refund
        fields = '__all__'
        
    def get_notes_sentiment(self, obj):
        """Add full sentiment analysis for notes field."""
        if obj.notes:
            return analyze_text_sentiment(obj.notes)
        return None
    
    def get_notes_sentiment_summary(self, obj):
        """Add simplified sentiment summary for notes field."""
        if obj.notes:
            return get_sentiment_summary(obj.notes)
        return None

    def create(self, validated_data):
        validated_data['requester'] = self.context['request'].user
        return super().create(validated_data)