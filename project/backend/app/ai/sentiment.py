from app.models import SentimentLabel

def analyze_sentiment(transcript_text: str) -> dict:
    """
    Analyzes candidate response transcript for Sentiment & Communication score.
    Penalizes off-topic greetings (e.g. 'hello iam sasi kumar').
    """
    if not transcript_text or not transcript_text.strip():
        return {
            "sentiment_label": SentimentLabel.NEUTRAL,
            "sentiment_score": 0.0,
            "confidence_score": 0.0,
            "communication_score": 0.0
        }

    text = transcript_text.strip().lower()
    words = [w.strip(",.!?:;").lower() for w in text.split()]
    total_words = len(words)

    conversational_phrases = {"hello", "hi", "iam", "i am", "my name is", "testing", "sasi", "kumar"}
    non_tech_words = [w for w in words if w in conversational_phrases]

    # If answer is just a short greeting or off-topic introduction
    if total_words <= 6 and len(non_tech_words) >= 2:
        return {
            "sentiment_label": SentimentLabel.NEUTRAL,
            "sentiment_score": 50.0,
            "confidence_score": 30.0,
            "communication_score": 20.0
        }

    positive_keywords = {"optimize", "efficient", "architecture", "scaled", "secure", "best practice", "leverage", "solution", "reliable", "confident", "memo", "state", "rendering", "cache"}
    negative_keywords = {"unclear", "failed", "bug", "confused", "slow", "error", "broken", "difficult", "struggle", "don't know"}

    pos_count = sum(1 for w in words if w in positive_keywords)
    neg_count = sum(1 for w in words if w in negative_keywords)

    if pos_count > neg_count:
        label = SentimentLabel.POSITIVE
        sentiment_score = min(98.0, 70.0 + pos_count * 5.0)
    elif neg_count > pos_count:
        label = SentimentLabel.NEGATIVE
        sentiment_score = max(20.0, 45.0 - neg_count * 5.0)
    else:
        label = SentimentLabel.NEUTRAL
        sentiment_score = 60.0

    communication_score = min(95.0, max(25.0, 50.0 + (total_words * 1.2) + (pos_count * 4.0)))
    confidence_score = min(95.0, max(30.0, sentiment_score * 0.8 + 10.0))

    return {
        "sentiment_label": label,
        "sentiment_score": round(sentiment_score, 1),
        "confidence_score": round(confidence_score, 1),
        "communication_score": round(communication_score, 1)
    }
