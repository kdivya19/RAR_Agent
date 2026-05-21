from langgraph.graph import StateGraph, END

from config import MAX_RESEARCH_ROUNDS
from state import AgentState

from research_agent import research_agent
from analysis_agent import analysis_agent
from report_agent import report_agent


workflow = StateGraph(AgentState)

workflow.add_node("research", research_agent)
workflow.add_node("analysis", analysis_agent)
workflow.add_node("report", report_agent)


workflow.set_entry_point("research")

workflow.add_edge("research", "analysis")


def route_decision(state):
    if state.get("research_rounds", 0) >= MAX_RESEARCH_ROUNDS:
        return "report"
    if state["gaps_found"]:
        return "research"
    return "report"


workflow.add_conditional_edges(
    "analysis",
    route_decision,
    {
        "research": "research",
        "report": "report"
    }
)

workflow.add_edge("report", END)

app = workflow.compile()