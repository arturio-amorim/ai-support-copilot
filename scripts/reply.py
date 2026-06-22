#!/usr/bin/env python
"""Triage a message and draft a grounded reply (needs an API key).

    python scripts/reply.py "I was charged twice, please help"
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supportai.kb import KnowledgeBase  # noqa: E402
from supportai.pipeline import SupportCopilot  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser(description="Triage + draft a support reply.")
    ap.add_argument("message", nargs="+")
    args = ap.parse_args()

    kb = KnowledgeBase.from_json(str(ROOT / "data" / "kb.json"))
    result = SupportCopilot(kb).handle(" ".join(args.message), draft=True)
    t = result.triage

    print(f"intent={t.intent}  sentiment={t.sentiment}  urgency={t.urgency}  escalate={t.escalate}")
    print("KB:", ", ".join(a.title for a, _ in t.kb_hits) or "—")
    print("\nSuggested reply:\n" + (result.suggested_reply or ""))


if __name__ == "__main__":
    main()
