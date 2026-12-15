# Contributing

```bash
pip install -e . -r requirements-dev.txt
ruff check . && PYTHONPATH=src python -m pytest -q
PYTHONPATH=src python -m multi_agent.cli --offline --topic "AI assistants"
# live: pip install -r requirements-ml.txt && PYTHONPATH=src python -m multi_agent.cli --llm ollama
```

Rules: CrewAI/model imports stay lazy inside builders; never commit `.env`; keep `allow_code_execution` off by default. GPL-3.0-or-later.
