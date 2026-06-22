# 🎧 AI Customer Support Copilot

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![AI](https://img.shields.io/badge/AI-triage%20%2B%20grounded%20replies-orange)

A customer-support copilot that **triages** every incoming message — intent,
sentiment, urgency — **retrieves** the right help-center articles, **decides
whether to escalate** to a human, and **drafts a grounded reply**.

> Multi-domain AI portfolio piece (support). The triage + routing brain is
> **pure-Python and fully tested**; only the final reply uses an LLM — which is
> exactly how you'd ship this reliably.

## ✨ Features

- **Intent classification** (order status, refund, billing, technical, ...).
- **Sentiment + urgency detection** to prioritise unhappy/urgent customers.
- **KB retrieval** over a help center (keyword scoring, no vector DB).
- **Escalation routing** with transparent rules (negative + sensitive intent,
  high urgency, or low KB confidence → human).
- **Grounded reply drafting** (Claude/OpenAI) using only retrieved articles.

## 🏗️ Architecture

```mermaid
flowchart LR
    M[Message] --> T["Triage: intent · sentiment · urgency"]
    M --> K[KB retrieval]
    T --> R{Escalate?}
    K --> R
    R -->|yes| H[Human]
    R -->|no| D["LLM drafts grounded reply"]
```

Details + routing rules in [`docs/architecture.md`](docs/architecture.md).

## 🚀 Quickstart

```bash
pip install -e .

# 1. Triage the sample tickets — fully offline, no key
python scripts/triage.py
```

Output:

```
[auto    ] order_status  neutral  low    | Where is my order? It was supposed to arrive...
           KB: Track your order  ·  reason: handled by copilot
[ESCALATE] refund        negative medium | I want a refund for my broken item, this is...
           KB: Refund policy  ·  reason: negative sentiment + refund
[ESCALATE] billing       neutral  high   | URGENT: I was charged twice for the same order!
           KB: Payment and billing issues  ·  reason: high urgency
```

```bash
# 2. Draft a grounded reply (needs an API key)
cp .env.example .env       # add ANTHROPIC_API_KEY
python scripts/reply.py "I was charged twice, please help"
```

## 🗂️ Project structure

```
ai-support-copilot/
├── src/supportai/
│   ├── classify.py    # intent / sentiment / urgency (heuristic, tested)
│   ├── kb.py          # help-center + keyword retrieval
│   ├── triage.py      # routing + escalation rules
│   ├── reply.py       # LLM reply drafting (grounded)
│   └── pipeline.py    # SupportCopilot
├── data/              # kb.json, sample_tickets.jsonl
├── scripts/           # triage.py (offline), reply.py (LLM)
└── tests/             # classify, kb, triage — all offline
```

## ✅ Tests

```bash
pytest -q     # classifiers + KB retrieval + escalation logic, no key needed
```

## 🧭 Roadmap

- [x] Heuristic triage (intent / sentiment / urgency) + tests
- [x] KB keyword retrieval + escalation routing
- [x] Grounded LLM reply drafting
- [ ] Optional LLM classifier + embedding KB search (same interface)
- [ ] Confidence calibration + analytics on auto vs escalate rate
- [ ] Web demo + integration with a helpdesk (Zendesk/Intercom)

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Arturio Amorim Sobrinho** — AI/LLM Engineer.
[GitHub](https://github.com/arturio-amorim) · [LinkedIn](https://www.linkedin.com/in/arturio-amorim-33b60736/)
