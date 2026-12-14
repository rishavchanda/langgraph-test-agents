"""The steps of the triage agent: Gemini reads the denial, then the case goes to the team that should handle it."""

from langchain.agents import create_agent
from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import MessagesState

from .prompts import SYSTEM_PROMPT

ROUTES = {
    "medical necessity": "Appeal drafter",
    "prior authorization": "Prior authorization checker",
    "eligibility": "Eligibility and benefits assistant",
    "coding": "Coding validation agent",
    "timely filing": "Appeal prioritizer",
}

# Reads GOOGLE_API_KEY, which the Google integration of GGX provides
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0)

classifier = create_agent(llm, tools=[], system_prompt=SYSTEM_PROMPT, name="classifier")


def route_case(state: MessagesState) -> dict:
    reason = str(state["messages"][-1].text).strip().lower()
    if reason not in ROUTES:
        reason = "unknown"
    team = ROUTES.get(reason, "a billing specialist")
    return {"messages": [AIMessage(content=f"Denial reason: {reason}. Send this case to {team}.")]}
