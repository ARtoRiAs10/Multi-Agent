# Benchmarks — Multi-Agent (CrewAI market-analysis workflow)

Reproduce: `PYTHONPATH=. python benchmarks/bench.py` (offline pipeline, fake search backend).

| Metric | Result |
|---|---|
| Offline pipeline (search-format + 2 handoff log writes) | **0.06 ms/run** (100 runs) |
| Tests | **7 passing** (search formatting/errors, logger md+json incl. utf-f regression, task specs, offline E2E, BDD) |

Live CrewAI/Ollama latency is model/hardware-bound and not benchmarked here.
Before: importing `main.py` constructed the crew at import time and the JSON logger
crashed on every run (`encoding='utf-f'`); after the refactor both are fixed and gated.
