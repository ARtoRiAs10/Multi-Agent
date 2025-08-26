from crewai import Task
from agents import researcher, writer

# --- No changes needed here, just showing for context ---
# research_task = Task(...)
# writing_task = Task(...)

# We will now create functions to instantiate tasks so we can pass the callback
def create_research_task(callback_function):
    return Task(
        description=(
            "Investigate the latest trends, key players, and future projections "
            "in the {topic} market. Your final answer must be a detailed "
            "summary of your findings, including at least 3-5 key bullet points."
        ),
        expected_output='A comprehensive report summary with key bullet points.',
        agent=researcher,
        # This is the key change!
        output_callback=callback_function
    )

def create_writing_task(callback_function, research_context_task):
    return Task(
        description=(
            "Using the research summary provided, write a final, polished market "
            "analysis report on {topic}. The report should be well-structured, "
            "with an introduction, key findings section, and a conclusion on future outlook."
        ),
        expected_output='A full, well-written market analysis report in markdown format.',
        agent=writer,
        # The task depends on the output of the research task
        context=[research_context_task],
        # Add the callback here as well
        output_callback=callback_function
    )