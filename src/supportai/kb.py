"""A tiny help-center knowledge base with keyword retrieval (pure Python)."""
from __future__ import annotations

import json
import re
from typing import List, Tuple

from .models import KBArticle

_TOKEN = re.compile(r"[a-z0-9]+")
_STOP = {"the", "a", "an", "is", "i", "my", "to", "of", "and", "for", "in", "it", "you", "me", "on"}


def tokenize(text: str) -> List[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in _STOP]


class KnowledgeBase:
    def __init__(self, articles: List[KBArticle]):
        self.articles = articles
        self._tokens = {a.id: set(tokenize(a.text())) for a in articles}

    @classmethod
    def from_json(cls, path: str) -> "KnowledgeBase":
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return cls([KBArticle(id=str(d["id"]), title=d["title"], body=d["body"], tags=d.get("tags", [])) for d in data])

    def search(self, query: str, k: int = 3) -> List[Tuple[KBArticle, float]]:
        q = set(tokenize(query))
        if not q:
            return []
        scored: List[Tuple[KBArticle, float]] = []
        for article in self.articles:
            overlap = len(q & self._tokens[article.id])
            score = overlap / len(q)  # fraction of query terms covered (0..1)
            if score > 0:
                scored.append((article, round(score, 3)))
        scored.sort(key=lambda t: t[1], reverse=True)
        return scored[:k]
