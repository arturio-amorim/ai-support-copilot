"""supportai — a customer-support copilot.

Triage (intent, sentiment, urgency, KB retrieval, escalation) is pure-Python and
fully tested; only reply drafting calls an LLM.
"""
from .classify import classify_intent, detect_sentiment, detect_urgency
from .kb import KnowledgeBase
from .models import KBArticle, SupportResult, Triage
from .triage import triage

__version__ = "0.1.0"
__all__ = [
    "classify_intent", "detect_sentiment", "detect_urgency",
    "KnowledgeBase", "KBArticle", "Triage", "SupportResult", "triage",
    "__version__",
]
