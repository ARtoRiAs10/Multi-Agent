import json
from pathlib import Path

import pytest

from multi_agent.file_logger import SharedDataLogger
from multi_agent.offline_demo import run_offline
from multi_agent.tasks import RESEARCH_SPEC, WRITING_SPEC
from multi_agent.tools.search_tool import format_results, search_ddg


def fake_backend(query):
    return [{"title": "AI assistants boom", "href": "https://example.com/a", "body": "Market growing fast."},
            {"title": "Chip supply", "href": "https://example.com/b", "body": "Supply easing."}]


def test_search_format_and_error_paths():
    out = search_ddg("anything", backend=fake_backend)
    assert "AI assistants boom" in out and "example.com/a" in out
    assert format_results([]).startswith("No good search results")
    assert search_ddg("   ").startswith("ERROR: empty")
    def boom(q): raise RuntimeError("network down")
    assert search_ddg("x", backend=boom).startswith("ERROR: search failed")


def test_logger_json_regression_utf8_bug(tmp_path):
    # Regression: save_json_log used encoding='utf-f' and crashed every JSON run.
    log = SharedDataLogger("handoffs", file_format="json", output_dir=str(tmp_path))
    log.log({"agent_role": "Researcher", "task_description": "t1", "output": "found things"})
    path = log.save_json_log()
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    assert data[0]["output"] == "found things"


def test_logger_md_and_bad_format(tmp_path):
    log = SharedDataLogger("h", file_format="md", output_dir=str(tmp_path))
    class FakeOut:  # duck-typed CrewAI TaskOutput
        agent = type("A", (), {"role": "Writer"})()
        description = "write report"
        raw_output = "# Report"
    log.log(FakeOut())
    assert "Writer" in Path(log.filepath).read_text(encoding="utf-8")
    with pytest.raises(ValueError):
        SharedDataLogger("h", file_format="yaml", output_dir=str(tmp_path))


def test_task_specs_are_well_formed():
    assert "{topic}" in RESEARCH_SPEC["description"] and "{topic}" in WRITING_SPEC["description"]
    assert "bullet" in RESEARCH_SPEC["expected_output"].lower()


def test_offline_demo_end_to_end(tmp_path):
    logger = SharedDataLogger("demo", file_format="md", output_dir=str(tmp_path))
    result = run_offline("AI assistants", search_backend=fake_backend, logger=logger)
    assert "AI assistants boom" in result["report"]
    assert "AI assistants" in result["report"]
    assert Path(logger.filepath).read_text(encoding="utf-8").count("Task Completed") == 2
