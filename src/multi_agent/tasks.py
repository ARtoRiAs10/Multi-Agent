"""Task specs (pure data, testable) + lazy CrewAI Task builders."""

RESEARCH_SPEC = {
    "description": ("Investigate the latest trends, key players, and future projections "
                    "in the {topic} market. Your final answer must be a detailed "
                    "summary of your findings, including at least 3-5 key bullet points."),
    "expected_output": "A comprehensive report summary with key bullet points.",
}
WRITING_SPEC = {
    "description": ("Using the research summary provided, write a final, polished market "
                    "analysis report on {topic}. The report should be well-structured, "
                    "with an introduction, key findings section, and a conclusion on future outlook."),
    "expected_output": "A full, well-written market analysis report in markdown format.",
}


def create_research_task(callback_function, researcher):
    from crewai import Task

    return Task(**RESEARCH_SPEC, agent=researcher, output_callback=callback_function)


def create_writing_task(callback_function, research_context_task, writer):
    from crewai import Task

    return Task(**WRITING_SPEC, agent=writer, context=[research_context_task], output_callback=callback_function)
