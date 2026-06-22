# Architecture

```mermaid
flowchart TD
    M["Incoming message / ticket"] --> CL["Classify<br/>intent · sentiment · urgency"]
    M --> KB["KB retrieval<br/>(keyword scoring)"]
    CL --> TR["Triage + routing rules"]
    KB --> TR
    TR -->|escalate?| H["Human agent"]
    TR -->|auto| RP["Draft reply (LLM)<br/>grounded in KB articles"]
    RP --> O["Suggested reply + citations"]
```

## Routing rules (transparent on purpose)

A message is **escalated to a human** when any of these hold:

- urgency is **high** (contains "urgent", "asap", ...), or
- sentiment is **negative** AND intent is sensitive (`complaint`, `billing`,
  `refund`), or
- KB retrieval **confidence is low** (top score below threshold) — i.e. we don't
  have a good answer.

Otherwise the copilot drafts a reply grounded in the retrieved help-center
articles.

## Design choices

- **Triage is pure-Python and fully tested.** Intent, sentiment, urgency, KB
  retrieval, and routing run with **no API key** — fast, cheap, auditable. This
  is the part that has to be reliable.
- **The LLM only drafts the final reply**, grounded strictly in retrieved
  articles (no hallucinated policies).
- **Swappable everything.** The heuristic classifier can be replaced by an LLM
  classifier, and keyword KB search by embeddings, without touching the routing
  logic.
