from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from config import GOOGLE_API_KEY, GEMINI_MODEL
from llm_utils import invoke_llm
from prompts import RESEARCH_PROMPT
from Search_toll import search_web

llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    temperature=0,
)


def research_agent(state):

    topic = state["topic"]
    rounds = state.get("research_rounds", 0) + 1

    web_results = search_web(topic)

    combined_results = "\n\n".join(web_results)

    prompt = f"""
{RESEARCH_PROMPT}

TOPIC:
{topic}

SEARCH RESULTS:
{combined_results}
"""

    text = invoke_llm(llm, [HumanMessage(content=prompt)])

    return {
        "research_data": [text],
        "research_rounds": rounds,
    }