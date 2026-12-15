# Security & OWASP checklist

Report via GitHub Security Advisories. **Rotate the previously committed Tavily key** (see AUDIT.md) — it remains in git history.

| OWASP 2021 | Control |
|---|---|
| A02 Secrets | `.env` untracked + gitignored; `.env.example` placeholders only; keys read lazily from env in builders. |
| A03 Prompt injection / tool abuse | Search tool returns formatted text data only; query length/emptiness checked; no shell/eval tools registered. |
| A05 Dangerous capability defaults | CrewAI `allow_code_execution` **off by default** (env opt-in with warning) — code execution by agents was the original setting. |
| A06 Components | Core deps minimal (dotenv, ddg-search); CrewAI stack ranged in `requirements-ml.txt`; Dependabot weekly. |
| Output integrity | Handoff logging (md/json) preserved — every writer claim traces to logged research output. |
