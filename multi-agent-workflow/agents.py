from crewai import Agent
from langchain_community.llms import Ollama
from crewai_tools import Tool

# Correctly import your new, API-free search function
from tools.custom_search_tool import search_ddg 

# Wrap the custom function in a CrewAI Tool object
# The description is CRITICAL for the agent to know when to use it.
custom_search_tool = Tool(
    name='Web Search Tool',
    description='A tool to perform a web search and get the most relevant, up-to-date information. Use this for any external research.',
    # IMPORTANT: Change the function here to your new one
    func=search_ddg 
)

# Initialize the Ollama LLM
ollama_llm = Ollama(model="phi3:mini")

# Create the researcher agent with the new tool
researcher = Agent(
    role='Senior Market Researcher',
    goal='Find and analyze the latest trends and data for the {topic}',
    backstory=(
        "You are a world-class market researcher known for your ability to "
        "dig up the most relevant and up-to-date information."
    ),
    verbose=True,
    allow_delegation=False,
    tools=[custom_search_tool],
    llm=ollama_llm,
    allow_code_execution=True
)

# ... (writer agent remains the same) ...
writer = Agent(
    role='Professional Content Writer',
    goal='Craft a compelling and insightful report on the {topic}',
    backstory=(
        "You are a renowned content writer..."
    ),
    verbose=True,
    allow_delegation=False,
    llm=ollama_llm
)