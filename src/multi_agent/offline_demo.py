"""Offline pipeline demo (no CrewAI/Ollama): research (injected search) -> template report.
Used for tests, benchmarking, and users without a local LLM."""
from .file_logger import SharedDataLogger
from .tools.search_tool import search_ddg


def run_offline(topic: str, search_backend=None, logger: SharedDataLogger | None = None) -> dict:
    research = search_ddg(topic, backend=search_backend)
    report = (f"# Market Analysis: {topic}\n\n"
              f"## Key findings (from search)\n{research}\n\n"
              "## Conclusion on future outlook\n"
              "Synthesis is template-based in offline mode; run with CrewAI + a live LLM "
              "(`--llm ollama|openrouter`) for a fully written report.\n")
    if logger:
        logger.log({"agent_role": "Senior Market Researcher", "task_description": "research", "output": research})
        logger.log({"agent_role": "Professional Content Writer", "task_description": "writing", "output": report})
        logger.save_json_log()
    return {"topic": topic, "research": research, "report": report,
            "log_file": logger.filepath if logger else None}
