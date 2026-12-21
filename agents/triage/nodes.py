"""The steps of the triage agent: read the denial, then name the team that should handle it."""

from langchain_core.messages import AIMessage
from langgraph.graph import MessagesState

ROUTES = {
    "medical necessity": "Appeal drafter",
    "prior authorization": "Prior authorization checker",
    "eligibility": "Eligibility and benefits assistant",
    "coding": "Coding validation agent",
    "timely filing": "Appeal prioritizer",
    "duplicate claim": "Claims correction agent",
}


def last_text(state: MessagesState) -> str:
    return str(state["messages"][-1].content).lower()


def classify(state: MessagesState) -> dict:
    text = last_text(state)
    reason = next((reason for reason in ROUTES if reason in text), None)
    return {"messages": [AIMessage(content=f"reason: {reason or 'unknown'}")]}


def route_case(state: MessagesState) -> dict:
    reason = str(state["messages"][-1].content).removeprefix("reason: ")
    team = ROUTES.get(reason, "the denials review team")
    return {"messages": [AIMessage(content=f"Denial reason: {reason}. Route to {team} within one business day.")]}
#change