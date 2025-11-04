"""
Sentiment Analysis Utility Module

This module provides sentiment analysis functionality for text content
in API responses. It uses both TextBlob and VADER sentiment analyzers
to provide comprehensive sentiment scoring.
"""

from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import logging

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """
    A class to analyze sentiment of text using multiple algorithms.
    """
    
    def __init__(self):
        self.vader_analyzer = SentimentIntensityAnalyzer()
    
    def analyze_sentiment(self, text):
        """
        Analyze sentiment of given text using both TextBlob and VADER.
        
        Args:
            text (str): The text to analyze
            
        Returns:
            dict: Dictionary containing sentiment scores from both analyzers
        """
        if not text or not isinstance(text, str):
            return self._get_neutral_sentiment()
        
        try:
            # TextBlob analysis
            blob = TextBlob(text)
            textblob_polarity = blob.sentiment.polarity
            textblob_subjectivity = blob.sentiment.subjectivity
            
            # VADER analysis
            vader_scores = self.vader_analyzer.polarity_scores(text)
            
            # Combined analysis
            sentiment_data = {
                'textblob': {
                    'polarity': round(textblob_polarity, 3),  # -1 (negative) to 1 (positive)
                    'subjectivity': round(textblob_subjectivity, 3),  # 0 (objective) to 1 (subjective)
                    'sentiment_label': self._get_textblob_label(textblob_polarity)
                },
                'vader': {
                    'compound': round(vader_scores['compound'], 3),  # -1 (negative) to 1 (positive)
                    'positive': round(vader_scores['pos'], 3),
                    'neutral': round(vader_scores['neu'], 3),
                    'negative': round(vader_scores['neg'], 3),
                    'sentiment_label': self._get_vader_label(vader_scores['compound'])
                },
                'overall': {
                    'sentiment_label': self._get_overall_label(textblob_polarity, vader_scores['compound']),
                    'confidence': self._calculate_confidence(textblob_polarity, vader_scores['compound'])
                }
            }
            
            return sentiment_data
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment for text: {str(e)}")
            return self._get_neutral_sentiment()
    
    def _get_textblob_label(self, polarity):
        """Get sentiment label from TextBlob polarity score."""
        if polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    
    def _get_vader_label(self, compound):
        """Get sentiment label from VADER compound score."""
        if compound >= 0.05:
            return 'positive'
        elif compound <= -0.05:
            return 'negative'
        else:
            return 'neutral'
    
    def _get_overall_label(self, textblob_polarity, vader_compound):
        """Get overall sentiment label by combining both analyzers."""
        # If both agree, use that label
        textblob_label = self._get_textblob_label(textblob_polarity)
        vader_label = self._get_vader_label(vader_compound)
        
        if textblob_label == vader_label:
            return textblob_label
        
        # If they disagree, use the stronger signal
        avg_score = (textblob_polarity + vader_compound) / 2
        if avg_score > 0.05:
            return 'positive'
        elif avg_score < -0.05:
            return 'negative'
        else:
            return 'neutral'
    
    def _calculate_confidence(self, textblob_polarity, vader_compound):
        """Calculate confidence based on agreement between analyzers."""
        # High confidence if both analyzers agree strongly
        textblob_abs = abs(textblob_polarity)
        vader_abs = abs(vader_compound)
        
        # Check if signs match (both positive or both negative)
        signs_match = (textblob_polarity >= 0) == (vader_compound >= 0)
        
        if signs_match:
            # Average of absolute values when they agree
            confidence = (textblob_abs + vader_abs) / 2
        else:
            # Lower confidence when they disagree
            confidence = abs(textblob_abs - vader_abs) / 2
        
        return round(min(confidence, 1.0), 3)
    
    def _get_neutral_sentiment(self):
        """Return neutral sentiment scores for error cases or empty text."""
        return {
            'textblob': {
                'polarity': 0.0,
                'subjectivity': 0.0,
                'sentiment_label': 'neutral'
            },
            'vader': {
                'compound': 0.0,
                'positive': 0.0,
                'neutral': 1.0,
                'negative': 0.0,
                'sentiment_label': 'neutral'
            },
            'overall': {
                'sentiment_label': 'neutral',
                'confidence': 0.0
            }
        }


# Singleton instance for reuse
sentiment_analyzer = SentimentAnalyzer()


def analyze_text_sentiment(text):
    """
    Convenience function to analyze sentiment of text.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        dict: Sentiment analysis results
    """
    return sentiment_analyzer.analyze_sentiment(text)


def get_sentiment_summary(text):
    """
    Get a simplified sentiment summary for display purposes.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        dict: Simplified sentiment summary
    """
    full_analysis = analyze_text_sentiment(text)
    
    return {
        'sentiment': full_analysis['overall']['sentiment_label'],
        'confidence': full_analysis['overall']['confidence'],
        'polarity': full_analysis['textblob']['polarity']
    }