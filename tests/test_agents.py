import os

import pytest

from agents.appeals.drafter import drafter_graph

needs_gemini = pytest.mark.skipif(not os.environ.get("GOOGLE_API_KEY"), reason="the triage agent calls Gemini")


def reply(agent, text: str) -> str:
    return agent.invoke({"messages": [{"role": "user", "content": text}]})["messages"][-1].content


@needs_gemini
def test_triage_routes_a_medical_necessity_denial():
    from agents.triage.graph import graph

    assert "Appeal drafter" in reply(graph, "Claim 4471 was denied for medical necessity.")


@needs_gemini
def test_triage_sends_an_unknown_reason_to_a_specialist():
    from agents.triage.graph import graph

    assert "billing specialist" in reply(graph, "Claim 9 was denied.")


def test_drafter_quotes_the_request():
    assert "Claim 4471" in reply(drafter_graph, "Claim 4471, denied for medical necessity.")


@needs_gemini
def test_triage_routes_a_coding_denial():
    from agents.triage.graph import graph

    assert "Coding validation agent" in reply(graph, "Denied for a coding error.")

def test():
    return "some"