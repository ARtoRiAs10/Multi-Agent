from pathlib import Path

"""BDD scenarios mirroring tests/bdd/multi_agent.feature."""
import pytest
from pytest_bdd import given, parsers, scenario, then, when

from multi_agent.file_logger import SharedDataLogger
from multi_agent.offline_demo import run_offline


@pytest.fixture()
def state(tmp_path):
    return {"tmp": tmp_path, "logger": SharedDataLogger("bdd", file_format="md", output_dir=str(tmp_path))}


@scenario("multi_agent.feature", "Offline pipeline produces a sourced report")
def test_offline(): pass


@scenario("multi_agent.feature", "Search failure degrades gracefully")
def test_failure(): pass


@given("a fake search backend returning two results")
def given_backend(state):
    state["backend"] = lambda q: [{"title": "T1", "href": "https://x/1", "body": "B1"}]


@given("a search backend that raises")
def given_boom(state):
    def boom(q): raise RuntimeError("down")
    state["backend"] = boom


@when(parsers.parse('I run the offline workflow on "{topic}"'))
def when_run(state, topic):
    state["result"] = run_offline(topic, search_backend=state["backend"], logger=state["logger"])


@when("I run the offline workflow")
def when_run2(state):
    state["result"] = run_offline("anything", search_backend=state["backend"], logger=state["logger"])


@then("the report contains the search findings")
def then_findings(state):
    assert "T1" in state["result"]["report"]


@then("both agent handoffs are logged")
def then_logged(state):
    text = Path(state["logger"].filepath).read_text(encoding="utf-8")
    assert text.count("Task Completed") == 2


@then("the report contains an ERROR note instead of crashing")
def then_error(state):
    assert "ERROR: search failed" in state["result"]["report"]
