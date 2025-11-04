#!/usr/bin/env python
"""
Test script for sentiment analysis functionality in the ledger system.

This script demonstrates how sentiment analysis is applied to various text fields
across the project and shows example API responses with sentiment data.
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ledger_system.settings')
django.setup()

from utils import analyze_text_sentiment, get_sentiment_summary

def test_sentiment_analysis():
    """Test sentiment analysis with various text examples."""
    
    print("🤖 Sentiment Analysis Test Results\n")
    print("=" * 50)
    
    # Test cases with different sentiment examples
    test_texts = [
        "I love the new expense tracking feature! It works great.",
        "The refund process is taking too long and it's frustrating.",
        "Bought groceries at the local market including vegetables and fruits.",
        "This is the worst app ever! Nothing works properly.",
        "The household budget management is okay, nothing special.",
        "Excellent service! Quick response and very helpful support team.",
        "The app crashed again when I tried to submit my expense.",
        "",  # Empty text test
        None,  # None test
    ]
    
    for i, text in enumerate(test_texts, 1):
        print(f"\n📝 Test {i}: {text if text else '[Empty/None]'}")
        print("-" * 40)
        
        # Get full sentiment analysis
        full_analysis = analyze_text_sentiment(text)
        
        # Get simplified summary
        summary = get_sentiment_summary(text)
        
        print(f"🎯 Overall Sentiment: {summary['sentiment'].upper()}")
        print(f"🔍 Confidence: {summary['confidence']}")
        print(f"📊 Polarity: {summary['polarity']} (-1=negative, +1=positive)")
        
        # Show detailed breakdown
        if full_analysis['textblob']['sentiment_label'] != 'neutral' or full_analysis['vader']['sentiment_label'] != 'neutral':
            print(f"\n📈 TextBlob: {full_analysis['textblob']['sentiment_label']} (polarity: {full_analysis['textblob']['polarity']})")
            print(f"📈 VADER: {full_analysis['vader']['sentiment_label']} (compound: {full_analysis['vader']['compound']})")

def demonstrate_api_response_format():
    """Show what API responses would look like with sentiment analysis."""
    
    print("\n\n🔄 API Response Examples with Sentiment Analysis")
    print("=" * 60)
    
    # Simulate expense API response
    expense_example = {
        "id": 1,
        "date": "2025-11-02",
        "category": "food",
        "item_details": "Bought fresh vegetables and fruits from the market. Great quality products!",
        "cost": "150.00",
        "item_details_sentiment_summary": get_sentiment_summary("Bought fresh vegetables and fruits from the market. Great quality products!"),
        "item_details_sentiment": analyze_text_sentiment("Bought fresh vegetables and fruits from the market. Great quality products!")
    }
    
    print("\n📦 Expense API Response:")
    print(f"Item Details: {expense_example['item_details']}")
    print(f"Sentiment Summary: {expense_example['item_details_sentiment_summary']}")
    
    # Simulate refund API response
    refund_example = {
        "id": 1,
        "status": "pending",
        "notes": "Request for urgent refund due to overcharging. Very disappointed with the service.",
        "notes_sentiment_summary": get_sentiment_summary("Request for urgent refund due to overcharging. Very disappointed with the service."),
        "notes_sentiment": analyze_text_sentiment("Request for urgent refund due to overcharging. Very disappointed with the service.")
    }
    
    print("\n💰 Refund API Response:")
    print(f"Notes: {refund_example['notes']}")
    print(f"Sentiment Summary: {refund_example['notes_sentiment_summary']}")
    
    # Simulate notification API response
    notification_example = {
        "id": 1,
        "message": "Your expense has been approved! Thank you for your patience.",
        "message_sentiment_summary": get_sentiment_summary("Your expense has been approved! Thank you for your patience."),
        "message_sentiment": analyze_text_sentiment("Your expense has been approved! Thank you for your patience.")
    }
    
    print("\n🔔 Notification API Response:")
    print(f"Message: {notification_example['message']}")
    print(f"Sentiment Summary: {notification_example['message_sentiment_summary']}")

def show_usage_recommendations():
    """Show recommendations for using sentiment analysis in the system."""
    
    print("\n\n💡 Usage Recommendations")
    print("=" * 40)
    
    recommendations = [
        "📊 Use sentiment scores to identify user satisfaction patterns",
        "🚨 Flag negative sentiment in refund requests for priority handling", 
        "📈 Track sentiment trends over time for UX improvements",
        "🎯 Customize notification responses based on message sentiment",
        "📝 Generate reports showing expense description sentiment analysis",
        "⚠️ Alert administrators about consistently negative feedback",
        "🔍 Use sentiment filtering in search and reporting features"
    ]
    
    for recommendation in recommendations:
        print(f"  {recommendation}")

if __name__ == "__main__":
    test_sentiment_analysis()
    demonstrate_api_response_format()
    show_usage_recommendations()
    
    print("\n\n✅ Sentiment analysis integration complete!")
    print("🚀 Your API responses now include sentiment data for text fields.")
    print("📚 Check the utils.py module for detailed implementation.")