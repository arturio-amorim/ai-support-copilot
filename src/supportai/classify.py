"""Heuristic intent / sentiment / urgency classifiers (pure, no API key).

Deliberately simple and transparent — a strong, testable baseline. Swap in an
LLM classifier later for fuzzier inputs; the interface stays the same.
"""
from __future__ import annotations

INTENT_KEYWORDS = {
    "order_status": ["where is my order", "track", "tracking", "delivery", "arrive", "when will", "shipped"],
    "refund": ["refund", "money back", "return", "cancel my order", "cancel the order"],
    "shipping": ["shipping cost", "ship to", "delivery cost", "freight", "shipping option"],
    "account": ["login", "log in", "password", "sign in", "can't access", "account locked", "reset"],
    "technical": ["not working", "error", "bug", "broken", "doesn't work", "crash", "glitch"],
    "billing": ["charged twice", "double charge", "invoice", "payment failed", "billed", "overcharged"],
    "complaint": ["terrible", "awful", "worst", "unacceptable", "furious", "ridiculous", "scam"],
}

NEGATIVE_WORDS = {
    "angry", "terrible", "awful", "worst", "furious", "unacceptable", "disappointed",
    "frustrated", "ridiculous", "horrible", "useless", "scam", "never", "hate",
}
POSITIVE_WORDS = {"thanks", "thank", "great", "love", "awesome", "excellent", "happy", "perfect"}
URGENT_WORDS = {"urgent", "asap", "immediately", "right now", "emergency", "now"}


def classify_intent(text: str) -> str:
    t = text.lower()
    scores = {
        intent: sum(1 for kw in kws if kw in t)
        for intent, kws in INTENT_KEYWORDS.items()
    }
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"


def detect_sentiment(text: str) -> str:
    t = text.lower()
    neg = sum(1 for w in NEGATIVE_WORDS if w in t)
    pos = sum(1 for w in POSITIVE_WORDS if w in t)
    if neg > pos:
        return "negative"
    if pos > neg:
        return "positive"
    return "neutral"


def detect_urgency(text: str, sentiment: str = "neutral") -> str:
    t = text.lower()
    if any(w in t for w in URGENT_WORDS):
        return "high"
    if sentiment == "negative":
        return "medium"
    return "low"
