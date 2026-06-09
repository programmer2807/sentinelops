"""Day 1 exercise — a typed CLI that calls one LLM and prints the answer + token usage.

Usage:
    uv run python ask.py "Why might a Node service OOM under load?"
"""
from __future__ import annotations

import sys

from rich.console import Console

from sentinelops.llm.client import ask

console = Console()


def main() -> None:
    if len(sys.argv) < 2:
        console.print("[yellow]Usage:[/] uv run python ask.py \"your question\"")
        raise SystemExit(1)

    prompt = " ".join(sys.argv[1:])
    result = ask(prompt)

    console.print(f"\n[bold green]Answer[/]\n{result.text}\n")
    console.print(
        f"[dim]model={result.model}  "
        f"in={result.input_tokens}  out={result.output_tokens} tokens[/]"
    )


if __name__ == "__main__":
    main()
