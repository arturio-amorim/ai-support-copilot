"""Tests for triage + escalation routing (pure, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supportai.kb import KnowledgeBase  # noqa: E402
from supportai.triage import triage  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KB = KnowledgeBase.from_json(str(ROOT / "data" / "kb.json"))


def test_normal_order_status_not_escalated():
    t = triage("Where is my order? Tracking please.", KB)
    assert t.intent == "order_status"
    assert t.escalate is False


def test_urgent_billing_escalates():
    t = triage("URGENT: I was charged twice for one order", KB)
    assert t.urgency == "high"
    assert t.escalate is True


def test_negative_refund_escalates():
    t = triage("I want a refund, this is unacceptable", KB)
    assert t.sentiment == "negative"
    assert t.escalate is True


def test_kb_hit_attached():
    t = triage("how to reset my password", KB)
    assert t.kb_hits
    assert "password" in t.kb_hits[0][0].text().lower()
