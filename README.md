# Multi-Agent — CrewAI market-analysis workflow (researcher → writer)

Two specialised agents collaborate via CrewAI: a **Senior Market Researcher** (DuckDuckGo web-search tool) investigates a topic, then a **Professional Content Writer** turns the findings into a structured markdown report. Every handoff is logged (md/json). Runs locally on Ollama, or on free-tier OpenRouter; an offline demo mode needs neither.

> ⚠️ A Tavily API key was previously committed in `.env` — it's now untracked, but **rotate it** (see [SECURITY.md](SECURITY.md)).

## Quick start
```bash
pip install -e .
PYTHONPATH=src python -m multi_agent.cli --offline --topic "The Future of AI-Powered Personal Assistants"
# live: pip install -r requirements-ml.txt  (Ollama running, or OPENROUTER_API_KEY set)
PYTHONPATH=src python -m multi_agent.cli --llm ollama --topic "..."
OPENROUTER_API_KEY=<free key> PYTHONPATH=src python -m multi_agent.cli --llm openrouter --topic "..."
cp .env.example .env   # fresh keys only
```

## Tests & benchmarks
```bash
ruff check . && PYTHONPATH=src python -m pytest -q     # 7 tests
PYTHONPATH=. python benchmarks/bench.py                # offline pipeline 0.06 ms/run
```

## Benchmark results (measured — [BENCHMARKS.md](BENCHMARKS.md))
| Metric | Before | After |
|---|---|---|
| JSON handoff logger | **crashed every run** (`utf-f` encoding typo) | works, regression-tested |
| Import side effects | crew built at import | lazy builders; package imports instantly |
| Offline pipeline | — | **0.06 ms/run** |

## What improved — X improved Y by doing Z
| X (before) | Improved Y (after) | By doing Z |
|---|---|---|
| Tracked `.env` with a live Tavily key | Secrets out of git + rotation path | Untracked `.env`, placeholders, gitignore (rotate the key — SECURITY.md) |
| Agents/tasks/crew constructed at import (CrewAI+Ollama needed to import) | Importable, testable package | Lazy `build_llm`/`build_agents`/task builders; pure task specs |
| `allow_code_execution=True` by default | Safe-by-default | Off unless `ALLOW_CODE_EXECUTION=1` explicitly set |
| Search failures crashed the agent loop | Graceful degradation | Injectable backend; failures return `ERROR:` strings |

## Architecture
```mermaid
flowchart LR
  T["topic"] --> R["Researcher agent<br/>+ Web Search Tool (DDG)"]
  R -->|"research summary (logged)"| W["Writer agent"]
  W --> REP["markdown report"]
  LOG["SharedDataLogger<br/>md/json handoffs"] -.-> R & W
```

## Deployment
CLI/job tool — run it where your LLM lives: local Ollama (`phi3:mini` default) for privacy/offline, or OpenRouter free tier (`--llm openrouter`). The CrewAI stack is optional (`requirements-ml.txt`); the offline demo + tests need only the light core deps. Containerising the live path means bundling Ollama + model weights — do that on your GPU host, not by default.

## Docs & license
[AUDIT.md](AUDIT.md) (incl. secret-rotation note) · [BENCHMARKS.md](BENCHMARKS.md) · [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CHANGELOG.md](CHANGELOG.md)
License: **GPL-3.0-or-later** (see [LICENSE](LICENSE)).
