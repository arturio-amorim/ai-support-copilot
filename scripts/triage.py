#!/usr/bin/env python
"""Triage the sample tickets — fully offline, no API key.

    python scripts/triage.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from supportai.kb import KnowledgeBase  # noqa: E402
from supportai.triage import triage  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    kb = KnowledgeBase.from_json(str(ROOT / "data" / "kb.json"))
    with open(ROOT / "data" / "sample_tickets.jsonl", encoding="utf-8") as f:
        tickets = [json.loads(line) for line in f if line.strip()]

    for t in tickets:
        r = triage(t["message"], kb)
        route = "ESCALATE" if r.escalate else "auto    "
        top = r.kb_hits[0][0].title if r.kb_hits else "—"
        print(f"[{route}] {r.intent:<13} {r.sentiment:<8} {r.urgency:<6} | {t['message'][:48]}")
        print(f"           KB: {top}  ·  reason: {r.reason}")


if __name__ == "__main__":
    main()
