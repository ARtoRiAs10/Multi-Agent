# Changelog

## 1.1.0
- Secret hygiene: untracked committed `.env` (Tavily key — rotation required, see SECURITY.md); placeholders + gitignore.
- Refactored import-time CrewAI construction into lazy builders (`build_llm` ollama/openrouter, `build_agents`, task specs); `allow_code_execution` off by default.
- Fixed JSON logger crash (`encoding='utf-f'` → utf-8) with regression test; search tool injectable backend + graceful ERROR degradation.
- Offline demo pipeline (`--offline`) for tests/CI without Ollama. Tests: 7. Bench: 0.06 ms/offline run.

## 1.0.0
- Original CrewAI researcher→writer workflow with DuckDuckGo search tool and handoff logger.
