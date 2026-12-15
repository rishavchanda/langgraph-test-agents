"""Denial triage: finds the reason of a claim denial and the team that should handle it."""

from langgraph.graph import END, START, MessagesState, StateGraph

from .nodes import classifier, route_case
from .nodes import classify, route_case
#changes
#How we are doing the testing
builder = StateGraph(MessagesState)
builder.add_node("classify", classifier)
builder.add_node("route", route_case)
builder.add_edge(START, "classify")
builder.add_edge("classify", "route")
builder.add_edge("route", END)

graph = builder.compile()
