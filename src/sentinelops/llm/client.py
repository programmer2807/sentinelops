"""Minimal multi-provider LLM client. Day 1 version — you grow this on Day 2.

Supported LLM_PROVIDER values: anthropic | openai | google-gemini
"""
from __future__ import annotations

from pydantic import BaseModel

from sentinelops.core.config import settings


class LLMResult(BaseModel):
    text: str
    input_tokens: int = 0
    output_tokens: int = 0
    model: str = ""


def ask(prompt: str, system: str = "You are a concise SRE assistant.") -> LLMResult:
    """Single-shot completion. Returns typed result with token usage."""
    provider = settings.llm_provider

    if provider == "anthropic":
        import anthropic

        client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        msg = client.messages.create(
            model=settings.default_model,
            max_tokens=512,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        return LLMResult(
            text="".join(b.text for b in msg.content if b.type == "text"),
            input_tokens=msg.usage.input_tokens,
            output_tokens=msg.usage.output_tokens,
            model=msg.model,
        )

    if provider == "openai":
        from openai import OpenAI

        client = OpenAI(api_key=settings.openai_api_key)
        resp = client.chat.completions.create(
            model=settings.default_model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
        )
        u = resp.usage
        return LLMResult(
            text=resp.choices[0].message.content or "",
            input_tokens=u.prompt_tokens if u else 0,
            output_tokens=u.completion_tokens if u else 0,
            model=resp.model,
        )

    if provider == "google-gemini":
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=settings.google_api_key)
        resp = client.models.generate_content(
            model=settings.default_model,          # e.g. "gemini-2.5-flash"
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system),
        )
        usage = resp.usage_metadata
        return LLMResult(
            text=resp.text or "",
            input_tokens=getattr(usage, "prompt_token_count", 0) or 0,
            output_tokens=getattr(usage, "candidates_token_count", 0) or 0,
            model=settings.default_model,
        )

    raise ValueError(f"Unknown LLM_PROVIDER: {provider!r} (use anthropic | openai | google-gemini)")
