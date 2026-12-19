import streamlit as st
import json

from agent import assess_scenario
from tools import get_requirements
from report import generate_pdf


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

requirements = get_requirements()

policy = {
    item["id"]: item for item in requirements
}


# Sidebar
with st.sidebar:

    st.header("Assessment Framework")

    st.write("8 AI Compliance Requirements")
    st.write("AI-powered assessment")
    st.write("Risk evaluation")
    st.write("Security guardrails")

    with st.expander("View Compliance Requirements"):

        for item in requirements:

            st.write(
                "**" + item["id"] + "**",
                item["requirement"]
            )

    st.divider()

    st.warning(
        "Use fictional or sanitized data only. "
        "Do not submit confidential information."
    )


# Use Case A
case_a = """
Acme Financial Services uses an LLM-powered assistant
to summarize customer conversations and suggest responses.

The system processes customer names, account information,
support tickets and conversation history.

A human customer support agent reviews the suggested
responses before sending them.

The system uses a third-party hosted LLM API.
"""


# Use Case B
case_b = """
Acme Financial Services uses an AI-powered internal
security assistant to analyze security alerts and
recommend investigation steps.

The system has access to internal security logs
and selected threat intelligence.

Security analysts review the AI-generated
recommendations before taking action.

The solution is deployed in the organization's
cloud environment.
"""


# Scenario selection
selected_case = st.selectbox(
    "Select an AI use case",
    [
        "Customer Support Assistant",
        "Internal Security Assistant",
        "Custom Scenario"
    ]
)

if selected_case == "Customer Support Assistant":
    default_scenario = case_a

elif selected_case == "Internal Security Assistant":
    default_scenario = case_b

else:
    default_scenario = ""


scenario = st.text_area(
    "Scenario Description",
    value=default_scenario,
    height=220,
    key=selected_case
)


# Clear previous assessment when scenario changes
scenario_key = (selected_case, scenario)

if st.session_state.get("last_scenario") != scenario_key:

    st.session_state.pop("assessment", None)
    st.session_state["last_scenario"] = scenario_key


# Run assessment
if st.button("Run AI Assessment", type="primary"):

    with st.spinner(
        "Analyzing security and compliance risks..."
    ):

        st.session_state["assessment"] = assess_scenario(
            scenario
        )


# Display assessment
if "assessment" in st.session_state:

    result = st.session_state["assessment"]

    if "error" in result:

        st.error(result["error"])

    else:

        findings = result["findings"]

        st.divider()
        st.header("Assessment Results")
        st.caption(selected_case)

        met = sum(
            1 for f in findings
            if f["status"] == "Met"
        )

        gaps = sum(
            1 for f in findings
            if f["status"] in [
                "Not Met",
                "Partially Met"
            ]
        )

        unknown = sum(
            1 for f in findings
            if f["status"] == "Insufficient Evidence"
        )

        high_risks = sum(
            1 for f in findings
            if f["risk_level"] in [
                "High",
                "Critical"
            ]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Requirements Met", met)
        col2.metric("Compliance Gaps", gaps)
        col3.metric("Missing Evidence", unknown)
        col4.metric("High / Critical Risks", high_risks)


        # Executive summary
        st.subheader("Executive Summary")

        st.write(result["summary"])


        # Agent execution trace
        st.subheader("Agent Execution Trace")

        with st.expander(
            "View Agent Actions",
            expanded=True
        ):

            trace = result.get("execution_trace", [])

            if trace:

                for index, action in enumerate(trace, 1):

                    st.write(f"{index}. {action}")

            else:

                st.warning("Execution trace unavailable.")


        # Compliance findings
        st.subheader("Compliance Findings")

        for finding in findings:

            requirement_id = finding["id"]

            category = policy[requirement_id]["category"]

            with st.expander(
                requirement_id + " | " +
                category + " | " +
                finding["status"]
            ):

                st.write(
                    "**Policy Requirement:**",
                    policy[requirement_id]["requirement"]
                )

                st.write(
                    "**Compliance Status:**",
                    finding["status"]
                )

                st.write(
                    "**Evidence:**",
                    finding["evidence"]
                )

                st.write(
                    "**Justification:**",
                    finding["justification"]
                )

                st.write(
                    "**Identified Risk:**",
                    finding["risk"]
                )

                st.write(
                    "**Likelihood:**",
                    finding["likelihood"],
                    "/ 5"
                )

                st.write(
                    "**Impact:**",
                    finding["impact"],
                    "/ 5"
                )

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


        # Prioritized recommendations
        st.subheader("Prioritized Recommendations")

        sorted_findings = sorted(
            findings,
            key=lambda f: f["risk_score"],
            reverse=True
        )

        for finding in sorted_findings:

            if finding["status"] not in [
                "Met",
                "Not Applicable"
            ]:

                st.write(
                    "**" + finding["id"] + " | " +
                    finding["risk_level"] + "**"
                )

                st.write(finding["recommendation"])

                st.divider()


        # Report downloads
        st.subheader("Download Assessment Report")

        pdf_col, json_col = st.columns(2)

        with pdf_col:

            try:

                pdf_data = generate_pdf(
                    result,
                    selected_case
                )

                st.download_button(
                    label="Download PDF Report",
                    data=pdf_data,
                    file_name="security_assessment.pdf",
                    mime="application/pdf",
                    type="primary"
                )

            except Exception:

                st.error("Unable to generate PDF report.")


        with json_col:

            report = {
                "use_case": selected_case,
                **result
            }

            st.download_button(
                label="Download JSON Report",
                data=json.dumps(report, indent=4),
                file_name="assessment_report.json",
                mime="application/json"
            )


        st.info(
            "This assessment is AI-assisted and requires "
            "human verification before business decisions."
        )