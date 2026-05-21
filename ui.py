import streamlit as st

from config import REPORT_PATH
from workflow import app

INITIAL_STATE = {
    "topic": "",
    "research_data": [],
    "analysis": "",
    "gaps_found": False,
    "final_report": "",
    "research_rounds": 0,
}


st.set_page_config(
    page_title="RAR Agent",
    page_icon="📄",
    layout="centered",
)

if "result" not in st.session_state:
    st.session_state.result = None
if "error" not in st.session_state:
    st.session_state.error = None

st.title("Research · Analysis · Report")
st.caption("Enter a topic and the agent will research, analyze gaps, and generate a report.")

topic = st.text_input(
    "Topic",
    placeholder="e.g. Agentic AI, quantum computing, sustainable energy",
)

run = st.button("Generate report", type="primary", disabled=not topic.strip())

if run:
    st.session_state.result = None
    st.session_state.error = None
    with st.spinner("Running workflow (research → analysis → report). This may take 2–5 minutes…"):
        try:
            st.session_state.result = app.invoke(
                {**INITIAL_STATE, "topic": topic.strip()},
                config={"recursion_limit": 15},
            )
        except Exception as e:
            st.session_state.error = str(e)

if st.session_state.error:
    st.error("Report generation failed")
    st.code(st.session_state.error)
    if "429" in st.session_state.error or "RESOURCE_EXHAUSTED" in st.session_state.error:
        st.info(
            "Gemini free tier allows ~20 requests per day **per model**. "
            "Wait 1–2 minutes and retry, or add `GEMINI_MODEL=gemini-2.0-flash` "
            "(or `gemini-2.0-flash-lite`) in your `.env` file."
        )

if st.session_state.result:
    report = st.session_state.result.get("final_report") or ""

    if not report.strip() and REPORT_PATH.is_file():
        report = REPORT_PATH.read_text(encoding="utf-8")

    if report.strip():
        st.subheader("Final report")
        st.markdown(report)

        if REPORT_PATH.is_file():
            st.download_button(
                label="Download report (.md)",
                data=report,
                file_name="final_report.md",
                mime="text/markdown",
            )
    else:
        st.warning("Workflow finished but the report was empty. Check API keys and try again.")

with st.sidebar:
    st.header("How it works")
    st.markdown(
        """
        1. **Research** — web search + synthesis  
        2. **Analysis** — find gaps (max 2 research rounds)  
        3. **Report** — markdown saved to `outputs/`
        """
    )
    st.divider()
    st.markdown("**Run from terminal:**")
    st.code("streamlit run ui.py", language="bash")
