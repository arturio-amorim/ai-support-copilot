"""Triage: combine intent, sentiment, urgency, and KB retrieval into a routing
decision (handle automatically vs escalate to a human)."""
from __future__ import annotations

from .classify import classify_intent, detect_sentiment, detect_urgency
from .kb import KnowledgeBase
from .models import Triage

# intents where an unhappy customer should reach a human quickly
ESCALATE_INTENTS = {"complaint", "billing", "refund"}


def triage(message: str, kb: KnowledgeBase, low_confidence: float = 0.15) -> Triage:
    intent = classify_intent(message)
    sentiment = detect_sentiment(message)
    urgency = detect_urgency(message, sentiment)
    hits = kb.search(message, k=3)
    top_score = hits[0][1] if hits else 0.0

    reasons = []
    if urgency == "high":
        reasons.append("high urgency")
    if sentiment == "negative" and intent in ESCALATE_INTENTS:
        reasons.append(f"negative sentiment + {intent}")
    if top_score < low_confidence:
        reasons.append("low KB confidence")

    escalate = bool(reasons)
    return Triage(
        intent=intent,
        sentiment=sentiment,
        urgency=urgency,
        escalate=escalate,
        kb_hits=hits,
        reason="; ".join(reasons) if reasons else "handled by copilot",
    )
