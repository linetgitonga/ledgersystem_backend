from rest_framework import serializers
from .models import Notification
from utils import analyze_text_sentiment, get_sentiment_summary

class NotificationSerializer(serializers.ModelSerializer):
    # Sentiment analysis fields (read-only)
    message_sentiment = serializers.SerializerMethodField()
    message_sentiment_summary = serializers.SerializerMethodField()

    class Meta:
        model = Notification
        fields = '__all__'
        
    def get_message_sentiment(self, obj):
        """Add full sentiment analysis for message field."""
        if obj.message:
            return analyze_text_sentiment(obj.message)
        return None
    
    def get_message_sentiment_summary(self, obj):
        """Add simplified sentiment summary for message field."""
        if obj.message:
            return get_sentiment_summary(obj.message)
        return None