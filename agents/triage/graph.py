"""Denial triage: finds the reason of a claim denial and the team that should handle it."""

from langgraph.graph import END, START, MessagesState, StateGraph

from .nodes import classify, route_case

builder = StateGraph(MessagesState)
builder.add_node("classify", classify)
builder.add_node("route", route_case)
builder.add_edge(START, "classify")
builder.add_edge("classify", "route")
builder.add_edge("route", END)
#test
triage_graph = builder.compile()
