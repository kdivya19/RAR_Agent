from typing import TypedDict, List


class AgentState(TypedDict):
    topic: str
    research_data: List[str]
    analysis: str
    gaps_found: bool
    final_report: str
    research_rounds: int