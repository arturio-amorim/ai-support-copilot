"""Domain models (pure dataclasses)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Tuple


@dataclass
class KBArticle:
    id: str
    title: str
    body: str
    tags: List[str] = field(default_factory=list)

    def text(self) -> str:
        return f"{self.title} {self.body} {' '.join(self.tags)}"


@dataclass
class Triage:
    intent: str
    sentiment: str           # negative | neutral | positive
    urgency: str             # low | medium | high
    escalate: bool
    kb_hits: List[Tuple[KBArticle, float]] = field(default_factory=list)
    reason: str = ""


@dataclass
class SupportResult:
    message: str
    triage: Triage
    suggested_reply: Optional[str] = None
