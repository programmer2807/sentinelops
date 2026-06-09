# SentinelOps — Agentic SRE / DevOps Copilot

> Built in 30 days, backend-dev → AI engineer. Day 1 scaffold.

An AI on-call engineer: ingests logs/metrics/alerts, runs RAG over runbooks,
diagnoses incidents with a multi-agent pipeline, and proposes **human-approved**
fixes through **MCP tools** — fully traced, evaluated, and cost-controlled.

## Status
- [x] Day 1 — repo scaffold + typed LLM CLI (`v0.1` in progress)
- [ ] Week 1 — JWT FastAPI LLM service
- [ ] Week 2 — agentic RAG + RAGAS evals
- [ ] Week 3 — multi-agent core + MCP server
- [ ] Week 4 — guardrails, observability, deploy

## Quickstart
```bash
# 1. install uv:  https://docs.astral.sh/uv/
uv sync --extra dev
cp .env.example .env          # add your ANTHROPIC_API_KEY or OPENAI_API_KEY

# 2. run the Day 1 exercise
uv run python ask.py "Why might a Node service OOM under load?"

# 3. run tests (no API key needed)
uv run pytest -q
```

## Architecture
_Diagram lands here in Week 1 (docs/architecture.png)._

## Tech stack
Python · FastAPI · LangGraph · MCP · Qdrant · PostgreSQL · Redis · Kafka · Langfuse · Docker
