"""The support copilot: triage a message, optionally draft a grounded reply."""
from __future__ import annotations

from typing import Optional

from .config import Settings, get_settings
from .kb import KnowledgeBase
from .models import SupportResult
from .triage import triage


class SupportCopilot:
    def __init__(self, kb: KnowledgeBase, settings: Optional[Settings] = None):
        self.kb = kb
        self.settings = settings or get_settings()

    def handle(self, message: str, draft: bool = False) -> SupportResult:
        t = triage(message, self.kb)
        reply = None
        if draft:
            from .reply import draft_reply  # lazy: needs an SDK + key

            reply = draft_reply(message, t, self.settings)
        return SupportResult(message=message, triage=t, suggested_reply=reply)
