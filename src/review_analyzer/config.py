"""Domain configuration for Customer Review Sentiment Analyzer."""

TITLE = 'Customer Review Sentiment Analyzer'
PROBLEM = 'Owners receive reviews but struggle to identify recurring customer complaints.'
TARGET_CUSTOMERS = 'Restaurants, hotels, local services, online shops, and agencies.'
FIELDS = {'review_id': 'str', 'source': 'str', 'rating': 'float', 'text': 'str', 'sentiment_score': 'float', 'responded': 'float'}
DERIVED_FIELDS = []
KPI_DEFINITIONS = [{'label': 'Reviews', 'op': 'count'}, {'label': 'Average rating', 'op': 'avg', 'field': 'rating'}, {'label': 'Sentiment score', 'op': 'avg', 'field': 'sentiment_score'}]
ALERT_RULES = [{'field': 'rating', 'op': 'lt', 'value': 3, 'message': 'Negative review needs a response'}]
SAMPLE_RECORDS = [{'review_id': 'R001', 'source': 'Google', 'rating': 5, 'text': 'Excellent service and friendly staff', 'sentiment_score': 2, 'responded': 1}, {'review_id': 'R002', 'source': 'Google', 'rating': 2, 'text': 'Slow delivery and poor communication', 'sentiment_score': -2, 'responded': 0}]
