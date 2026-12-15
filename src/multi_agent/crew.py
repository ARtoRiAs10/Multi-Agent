"""Crew assembly (lazy CrewAI import; only imported for live runs)."""
from .agents import build_agents
from .tasks import create_research_task, create_writing_task
from .tools.search_tool import search_ddg


def run_crew(topic: str, llm, logger):
    from crewai import Crew, Process

    researcher, writer = build_agents(llm, search_ddg)
    research_task = create_research_task(logger.log, researcher)
    writing_task = create_writing_task(logger.log, research_task, writer)
    crew = Crew(agents=[researcher, writer], tasks=[research_task, writing_task],
                process=Process.sequential, verbose=False)
    result = crew.kickoff(inputs={"topic": topic})
    logger.save_json_log()
    return result
