"""CrewAI market-analysis workflow (researcher -> writer), hardened.
CrewAI/Ollama imports are lazy (inside builders) so importing this package,
running tests, or `--help` never downloads models or needs a local LLM server.
"""
__version__="1.0.0"
