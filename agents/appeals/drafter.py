"""Appeal drafter: writes a short appeal letter for a denied claim."""

from langchain_core.messages import AIMessage
from langgraph.graph import END, START, MessagesState, StateGraph

LETTER = """Dear Appeals Department,

We ask you to reconsider the denial described below:

{request}

The attached clinical notes show the service was medically necessary. Please review them and reprocess the claim.

Sincerely,
Revenue Cycle Team"""


def draft(state: MessagesState) -> dict:
    request = str(state["messages"][-1].content).strip()
    return {"messages": [AIMessage(content=LETTER.format(request=request))]}


builder = StateGraph(MessagesState)
builder.add_node("draft", draft)
builder.add_edge(START, "draft")
builder.add_edge("draft", END)

drafter_graph = builder.compile()
