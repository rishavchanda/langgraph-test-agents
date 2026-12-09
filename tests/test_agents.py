from agents.appeals.drafter import drafter_graph


def reply(agent, text: str) -> str:
    return agent.invoke({"messages": [{"role": "user", "content": text}]})["messages"][-1].content


def test_drafter_quotes_the_request():
    assert "Claim 4471" in reply(drafter_graph, "Claim 4471, denied for medical necessity.")
