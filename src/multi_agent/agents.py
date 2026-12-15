"""Agent builders (lazy CrewAI imports). LLM is injectable:
- build_llm('ollama') -> langchain_community Ollama(phi3:mini) [local, default offline-friendly]
- build_llm('openrouter') -> langchain_openai ChatOpenAI pointed at free-tier OpenRouter
- tests/demos pass any fake llm object.
allow_code_execution defaults False (CrewAI code-exec is an RCE surface); opt in via env.
"""
import os


def build_llm(kind="ollama", model=None):
    kind = (kind or "ollama").lower()
    if kind == "openrouter":
        from langchain_openai import ChatOpenAI

        key = os.getenv("OPENROUTER_API_KEY", "")
        if not key:
            raise RuntimeError("OPENROUTER_API_KEY not set (free key: https://openrouter.ai/keys)")
        return ChatOpenAI(model=model or os.getenv("AI_MODEL", "openrouter/free"), api_key=key,
                          base_url="https://openrouter.ai/api/v1")
    from langchain_community.llms import Ollama

    return Ollama(model=model or os.getenv("OLLAMA_MODEL", "phi3:mini"))


def build_agents(llm, search_func):
    from crewai import Agent
    from crewai_tools import Tool

    allow_code = os.getenv("ALLOW_CODE_EXECUTION", "").strip() == "1"
    search_tool = Tool(
        name="Web Search Tool",
        description="A tool to perform a web search and get the most relevant, up-to-date information. Use this for any external research.",
        func=search_func,
    )
    researcher = Agent(
        role="Senior Market Researcher",
        goal="Find and analyze the latest trends and data for the {topic}",
        backstory="You are a world-class market researcher known for finding the most relevant, up-to-date information.",
        verbose=False, allow_delegation=False, tools=[search_tool], llm=llm,
        allow_code_execution=allow_code,
    )
    writer = Agent(
        role="Professional Content Writer",
        goal="Craft a compelling and insightful report on the {topic}",
        backstory="You are a renowned content writer producing structured, evidence-based reports.",
        verbose=False, allow_delegation=False, llm=llm, allow_code_execution=False,
    )
    return researcher, writer
