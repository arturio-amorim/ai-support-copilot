"""Draft a grounded support reply with an LLM (needs an API key)."""
from __future__ import annotations

from .config import Settings
from .models import Triage

SYSTEM_PROMPT = (
    "You are a friendly, empathetic customer-support agent. Answer using ONLY the "
    "provided help-center articles. Be concise (2-4 sentences). If the articles do "
    "not cover the question, say a human teammate will follow up. Reference the "
    "article titles you used."
)


def draft_reply(message: str, triage: Triage, settings: Settings) -> str:
    context = "\n\n".join(f"[{a.title}] {a.body}" for a, _ in triage.kb_hits) or "(no relevant articles)"
    prompt = (
        f"Customer message:\n{message}\n\n"
        f"Detected intent: {triage.intent} | sentiment: {triage.sentiment}\n\n"
        f"Help-center articles:\n{context}\n\n"
        "Write the reply."
    )
    return _call(prompt, settings)


def _call(prompt: str, settings: Settings) -> str:
    if settings.llm_provider == "anthropic":
        import anthropic

        client = anthropic.Anthropic()
        msg = client.messages.create(
            model=settings.gen_model,
            max_tokens=400,
            temperature=0.3,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(b.text for b in msg.content if b.type == "text").strip()

    from openai import OpenAI

    if settings.llm_provider == "ollama":
        client = OpenAI(base_url=settings.ollama_base_url, api_key="ollama")  # local, free
        model = settings.ollama_model
    else:
        client = OpenAI()
        model = settings.openai_model
    resp = client.chat.completions.create(
        model=model,
        temperature=0.3,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return (resp.choices[0].message.content or "").strip()
