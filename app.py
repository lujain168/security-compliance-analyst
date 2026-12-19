import streamlit as st
import json
from agent import assess_scenario

st.set_page_config(
    page_title="CyberAnalyst AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CyberAnalyst AI")
st.subheader("AI Security & Compliance Analyst")

st.write(
    "Assess AI use cases against organizational "
    "security and compliance requirements."
)

# Sidebar
with st.sidebar:
    st.header("Assessment Framework")
    st.write("8 AI Compliance Requirements")
    st.write("AI-powered assessment")
    st.write("Risk evaluation")
    st.write("Security guardrails")

    st.divider()

    st.warning(
        "Use fictional or sanitized data only. "
        "Do not submit confidential information."
    )

# Case A
case_a = """
Acme Financial Services uses an LLM-powered assistant
to summarize customer conversations and suggest responses.

The system processes customer names, account information,
support tickets and conversation history.

A human customer support agent reviews the suggested
responses before sending them.

The system uses a third-party hosted LLM API.
"""

# Scenario selection
selected_case = st.selectbox(
    "Select an AI use case",
    [
        "Customer Support Assistant",
        "Custom Scenario"
    ]
)

if selected_case == "Customer Support Assistant":
    default_scenario = case_a
else:
    default_scenario = ""

scenario = st.text_area(
    "Scenario Description",
    value=default_scenario,
    height=220,
    key=selected_case
)

# Run assessment
if st.button("Run AI Assessment", type="primary"):

    with st.spinner("Analyzing security and compliance risks..."):
        st.session_state["assessment"] = assess_scenario(
            scenario
        )

# Display results
if "assessment" in st.session_state:

    result = st.session_state["assessment"]

    if "error" in result:
        st.error(result["error"])

    else:
        findings = result["findings"]

        st.divider()
        st.header("Assessment Results")

        met = sum(
            1 for f in findings
            if f["status"] == "Met"
        )

        gaps = sum(
            1 for f in findings
            if f["status"] in ["Not Met", "Partially Met"]
        )

        unknown = sum(
            1 for f in findings
            if f["status"] == "Insufficient Evidence"
        )

        high_risks = sum(
            1 for f in findings
            if f["risk_level"] in ["High", "Critical"]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Requirements Met", met)
        col2.metric("Compliance Gaps", gaps)
        col3.metric("Missing Evidence", unknown)
        col4.metric("High / Critical Risks", high_risks)

        st.subheader("Executive Summary")
        st.write(result["summary"])

        st.subheader("Compliance Findings")

        for finding in findings:

            with st.expander(
                finding["id"] + " | " + finding["status"]
            ):

                st.write("**Evidence:**", finding["evidence"])

                st.write(
                    "**Justification:**",
                    finding["justification"]
                )

                st.write("**Risk:**", finding["risk"])

                st.write(
                    "**Risk Score:**",
                    finding["risk_score"],
                    "/ 25"
                )

                st.write(
                    "**Risk Level:**",
                    finding["risk_level"]
                )

                st.write(
                    "**Recommendation:**",
                    finding["recommendation"]
                )

        st.download_button(
            label="Download Assessment Report",
            data=json.dumps(result, indent=4),
            file_name="assessment_report.json",
            mime="application/json"
        )

        st.info(
            "This assessment is AI-assisted and requires "
            "human verification before business decisions."
        )