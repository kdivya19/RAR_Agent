from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from config import GOOGLE_API_KEY, GEMINI_MODEL, OUTPUT_DIR, REPORT_PATH
from llm_utils import invoke_llm
from prompts import REPORT_PROMPT

llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    temperature=0,
)


def report_agent(state):

    topic = state["topic"]

    research = "\n".join(state["research_data"])

    analysis = state["analysis"]

    prompt = f"""
{REPORT_PROMPT}

TOPIC:
{topic}

RESEARCH:
{research}

ANALYSIS:
{analysis}
"""

    report = invoke_llm(llm, [HumanMessage(content=prompt)])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")

    return {
        "final_report": report
    }