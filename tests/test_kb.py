"""Tests for the KB keyword retriever (pure, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supportai.kb import KnowledgeBase  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KB = KnowledgeBase.from_json(str(ROOT / "data" / "kb.json"))


def test_refund_query_hits_refund_article():
    hits = KB.search("how do I get a refund for my purchase")
    assert hits
    assert "refund" in hits[0][0].text().lower()


def test_password_query_hits_password_article():
    hits = KB.search("reset my password, account locked")
    assert hits
    assert "password" in hits[0][0].text().lower()


def test_scores_are_descending():
    hits = KB.search("track my order delivery")
    scores = [s for _, s in hits]
    assert scores == sorted(scores, reverse=True)


def test_empty_query_returns_nothing():
    assert KB.search("") == []
    assert KB.search("the a to of") == []  # only stopwords
