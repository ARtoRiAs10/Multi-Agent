"""Benchmarks — offline pipeline + logger throughput (no LLM/network).
Run: PYTHONPATH=src python benchmarks/bench.py"""
import sys
import tempfile
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from multi_agent.file_logger import SharedDataLogger
from multi_agent.offline_demo import run_offline

tmp = tempfile.mkdtemp()
def fake(q):
    return [{"title": f"Result {i}", "href": "https://x", "body": "snippet"} for i in range(5)]

logger = SharedDataLogger("bench", file_format="md", output_dir=tmp)
n = 100
dt = timeit.timeit(lambda: run_offline("AI assistants", search_backend=fake, logger=logger), number=n)
print(f"offline pipeline (search-format + 2 log writes): {dt/n*1000:.2f} ms/run")
