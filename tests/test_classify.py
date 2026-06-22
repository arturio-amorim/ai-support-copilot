"""Tests for the heuristic classifiers (pure, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supportai.classify import classify_intent, detect_sentiment, detect_urgency  # noqa: E402


def test_intent_order_status():
    assert classify_intent("Where is my order? I need the tracking.") == "order_status"


def test_intent_refund():
    assert classify_intent("Please give me a refund") == "refund"


def test_intent_technical():
    assert classify_intent("The app is not working, I get an error") == "technical"


def test_intent_general_fallback():
    assert classify_intent("Hello, just saying hi") == "general"


def test_sentiment_negative():
    assert detect_sentiment("This is terrible and I am furious") == "negative"


def test_sentiment_positive():
    assert detect_sentiment("Thanks, great and excellent service") == "positive"


def test_sentiment_neutral():
    assert detect_sentiment("Where is my order") == "neutral"


def test_urgency_high_from_keyword():
    assert detect_urgency("URGENT please respond", "neutral") == "high"


def test_urgency_medium_from_negative():
    assert detect_urgency("this is awful", "negative") == "medium"


def test_urgency_low_default():
    assert detect_urgency("just a question", "neutral") == "low"
