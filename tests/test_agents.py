from agents.appeals.drafter import drafter_graph
from agents.triage.graph import graph


def reply(agent, text: str) -> str:
    return agent.invoke({"messages": [{"role": "user", "content": text}]})["messages"][-1].content


def test_triage_routes_a_medical_necessity_denial():
    assert "Appeal drafter" in reply(graph, "Claim 4471 was denied for medical necessity.")


def test_triage_sends_an_unknown_reason_to_a_specialist():
    assert "billing specialist" in reply(graph, "Claim 9 was denied.")


def test_drafter_quotes_the_request():
    assert "Claim 4471" in reply(drafter_graph, "Claim 4471, denied for medical necessity.")


def test_triage_routes_a_coding_denial():
    assert "Coding validation agent" in reply(graph, "Denied for a coding error.")
#ffff