# AUDIT — Multi-Agent (SKILL.md Phase 0; Module D-adjacent)

Detected: **CrewAI two-agent market-analysis workflow** (researcher with DuckDuckGo search tool → writer), previously nested under `multi-agent-workflow/`.

## 🚨 Secret hygiene
`multi-agent-workflow/.env` contained a non-empty `TAVILY_API_KEY` **tracked in git**. This pass untracked and deleted it, added `.gitignore` + placeholder `.env.example` (the current code doesn't even use Tavily — DDG is keyless). **Rotate that Tavily key** — git history still contains it.

## Findings closed
- **P1 Import-time construction**: `agents.py`/`main.py` built LLM wrappers, agents, tasks, and the crew at import. Builders are now lazy functions (`build_llm`, `build_agents`, `create_*_task`); importing the package needs no CrewAI, Ollama, or network.
- **P1 JSON logger always crashed**: `open(..., encoding='utf-f')` in `save_json_log` → fixed to utf-8, regression-tested; format validated at construction.
- **P1 `allow_code_execution=True`** on the researcher (CrewAI code-exec = arbitrary local code execution surface): defaults to False now, env opt-in (`ALLOW_CODE_EXECUTION=1`) with the risk documented.
- **P2 Search tool fragility**: DDG import/call failures propagated; now injectable backend + `ERROR:` string degradation + pure `format_results` (tested without network).
- **P2 Old pins**: `crewai==0.28.8` exact + deprecated `langchain_community.llms.Ollama` path kept behind lazy builder with OpenRouter alternative; ML stack moved to `requirements-ml.txt` ranges so core tests stay light.

Gates: ruff ✓ | pytest 7 ✓ | bench ✓ | offline CLI ✓ (live CrewAI kickoff needs Ollama/OpenRouter — documented, not run here)
