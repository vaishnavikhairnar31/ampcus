from textblob import TextBlob

from app.ai.model_loader import ai_model


def normalize_category(raw: str) -> str:
    val = raw.lower()
    if "hardware" in val or "device" in val:
        return "Hardware"
    if "network" in val or "connectivity" in val:
        return "Network"
    if "software" in val or "application" in val:
        return "Software"
    if "security" in val:
        return "Security"
    return "Specialized"


def detect_sentiment(text: str) -> str:
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.2:
        return "Positive"
    if polarity < -0.2:
        return "Negative"
    return "Neutral"


def assign_priority(category: str, sentiment: str) -> str:
    if sentiment == "Negative" and category in {"Security", "Network"}:
        return "High"
    if sentiment == "Negative":
        return "Medium"
    if sentiment == "Neutral":
        return "Medium"
    return "Low"


def analyze_ticket(text: str) -> dict:
    category = normalize_category(ai_model.predict_category(text))
    sentiment = detect_sentiment(text)
    priority = assign_priority(category, sentiment)
    return {"category": category, "sentiment": sentiment, "priority": priority}
