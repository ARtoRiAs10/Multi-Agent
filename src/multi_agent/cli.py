"""CLI: python -m multi_agent.cli --topic "..." [--llm ollama|openrouter] [--offline]"""
import argparse

from .file_logger import SharedDataLogger


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--topic", default="The Future of AI-Powered Personal Assistants")
    ap.add_argument("--llm", choices=["ollama", "openrouter"], default="ollama")
    ap.add_argument("--offline", action="store_true", help="demo pipeline without CrewAI/LLM (injected search)")
    args = ap.parse_args(argv)
    logger = SharedDataLogger(base_filename="agent_handoffs", file_format="md")
    if args.offline:
        from .offline_demo import run_offline

        result = run_offline(args.topic, logger=logger)
        print(result["report"])
        return result
    from .agents import build_llm
    from .crew import run_crew

    crew_result = run_crew(args.topic, build_llm(args.llm), logger)
    print(crew_result)
    return crew_result


if __name__ == "__main__":
    main()
