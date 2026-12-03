import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="Gemini Automation Risk Analyzer",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Gemini Automation Risk Analyzer")
st.caption("Explore automation feasibility, risks, and safeguards with Gemini.")

st.warning(
    "Educational demo only. Do not use it to diagnose, treat, or make patient-specific "
    "medical decisions. A qualified human must remain responsible for high-impact decisions."
)

api_key = os.getenv("GEMINI_API_KEY", "").strip()
model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()

with st.sidebar:
    st.header("Task settings")
    category = st.selectbox(
        "Choose a task",
        [
            "Task 1 — Medium criticality: E-commerce",
            "Task 2 — High criticality: Medical domain",
            "Task 3 — AI vs Quantum Computing",
        ],
    )
    task = st.text_area(
        "Describe your task",
        value="Automate e-commerce customer support message classification and draft replies, while sending refunds to staff for approval.",
        height=150,
    )
    analyze = st.button("Analyze with Gemini", type="primary", use_container_width=True)

def make_prompt(category, task):
    return f"""
You are a careful technology risk analyst helping a student hackathon team.
Selected task: {category}
User's task description: {task}

Write a clear, presentation-ready report using these headings:
1. Feasibility: possible, partly possible, or unsuitable for full automation
2. Recommended automation boundary
3. Pros: exactly 5 bullet points
4. Cons: exactly 5 bullet points
5. Risks: explain likely failure modes and possible impact
6. Risk mitigation: give specific controls that address the risks
7. Human oversight and fallback plan
8. AI vs Quantum Computing: exactly 5 comparison points for low, medium, and high criticality where relevant

Requirements:
- Use simple language, accurate and not overly technical.
- Distinguish AI assistance from fully autonomous action.
- For e-commerce, consider inaccurate answers, privacy, fraud, unfair outcomes, incorrect orders/refunds, and human approval for high-value actions.
- For medical tasks, discuss administrative/support uses only. Do not diagnose, prescribe, or provide patient-specific treatment. Emphasize qualified clinician oversight, validation, privacy, security, audit logs, and applicable regulatory review.
- Quantum computing is not a general-purpose replacement for AI or classical computers today. Discuss only task-specific potential and current limitations; do not claim guaranteed quantum advantage.
- Do not invent statistics, laws, sources, or guarantees.
- End with a short hackathon conclusion.
"""

if analyze:
    if not task.strip():
        st.error("Please describe your task.")
    elif not api_key or api_key == "your_api_key_here":
        st.error("Gemini API key not found. Add it to your .env file and restart the app.")
    else:
        try:
            client = genai.Client(api_key=api_key)
            with st.spinner("Gemini is analyzing your task..."):
                response = client.models.generate_content(
                    model=model_name,
                    contents=make_prompt(category, task),
                )
            output = response.text or "Gemini returned an empty response."
            st.subheader("Gemini analysis")
            st.markdown(output)
            st.download_button(
                "Download report as Markdown",
                data=output,
                file_name="automation_risk_report.md",
                mime="text/markdown",
            )
        except Exception as error:
            st.error("The request failed. Check your API key, model name, network, and API quota.")
            st.code(str(error))

with st.expander("AI and Quantum Computing — quick distinction"):
    st.markdown("""
    **AI** is already useful for language tasks, classification, prediction, and workflow assistance.
    **Quantum computing** is an emerging computing approach that may offer advantages for some
    specialized scientific or optimization problems. It is not currently a practical replacement
    for ordinary computers or AI across everyday business or medical workflows.
    """)
