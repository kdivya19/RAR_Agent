from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from config import GOOGLE_API_KEY, GEMINI_MODEL
from llm_utils import invoke_llm, needs_more_research
from prompts import ANALYSIS_PROMPT

llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    temperature=0,
)


def analysis_agent(state):

    research = "\n".join(state["research_data"])

    prompt = f"""
{ANALYSIS_PROMPT}

RESEARCH FINDINGS:
{research}
"""

    analysis_text = invoke_llm(llm, [HumanMessage(content=prompt)])

    gaps_found = needs_more_research(analysis_text)

    return {
        "analysis": analysis_text,
        "gaps_found": gaps_found
    }