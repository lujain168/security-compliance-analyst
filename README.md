# CyberAnalyst AI

CyberAnalyst AI is an AI-powered security and compliance assessment tool designed to analyze organizational AI use cases, identify potential risks, evaluate compliance requirements and provide practical security recommendations.

## About the Project

The idea behind this project is to simplify the initial security and compliance assessment of AI applications.

Rather than building a traditional chatbot that simply responds to questions, I wanted to develop an application that can retrieve relevant compliance requirements, analyze a scenario, identify missing information and produce a structured assessment.

The application combines the analytical capabilities of a large language model with traditional Python programming, knowledge retrieval and security controls.

## Main Features

- AI-powered security and compliance assessments.
- Dynamic retrieval of compliance requirements from a local knowledge base.
- Support for predefined and custom scenarios.
- Evidence-based findings and justifications.
- Identification of compliance gaps and potential risks.
- Risk scoring and classification.
- Prioritized security recommendations.
- Visible agent execution trace.
- Input validation and sensitive data screening.
- Downloadable PDF and JSON assessment reports.

## Supported Use Cases

### Use Case A — Customer Support Assistant

An AI-powered assistant that summarizes customer conversations and suggests responses using a third-party hosted language model.

The assessment considers customer data protection, human oversight, third-party security and other relevant compliance requirements.

### Use Case B — Internal Security Assistant

An AI-powered assistant that analyzes security alerts and recommends investigation steps using internal security logs and threat intelligence.

The assessment considers sensitive information, access controls, monitoring, deployment security and human oversight.

### Custom Scenario

Users can enter their own AI use case and assess it against the same compliance framework without modifying the application.

## How the Agent Works

The application follows a structured assessment workflow:

1. The user selects or enters an AI use case.
2. The input is validated and screened for supported sensitive data patterns.
3. The AI agent identifies the purpose of the application, the data involved, the deployment environment and relevant security considerations.
4. The agent invokes a policy retrieval tool to access the compliance requirements.
5. The scenario is evaluated against all eight requirements.
6. The agent generates findings, evidence, justifications and recommendations.
7. Python calculates the risk scores locally.
8. The assessment output is validated before being displayed.
9. The user reviews the results and downloads the assessment report.

The execution trace allows users to see the actions performed during the assessment, including policy retrieval, risk calculation and output validation.

## Application Architecture

```text
                  User
                    |
                    v
            Streamlit Interface
                    |
                    v
             Security Guardrails
                    |
                    v
              Gemini AI Agent
                    |
                    +------> Policy Retrieval Tool
                    |                  |
                    |                  v
                    |           JSON Knowledge Base
                    v
            Structured Assessment
                    |
                    v
            Local Risk Calculation
                    |
                    v
              Output Validation
                    |
                    v
            Assessment Dashboard
                    |
             +------+------+
             |             |
             v             v
         PDF Report    JSON Report
```

I separated the user interface, AI logic, security controls, supporting tools and report generation into different files to make the application easier to understand, maintain and extend.

## Compliance Framework

The application uses eight organizational AI compliance requirements stored in a local JSON knowledge base.

| Requirement | Compliance Area        |
| ----------- | ---------------------- |
| AI-001      | Business Ownership     |
| AI-002      | Data Protection        |
| AI-003      | Human Oversight        |
| AI-004      | Logging and Monitoring |
| AI-005      | Access Control         |
| AI-006      | Third-Party Security   |
| AI-007      | Documentation          |
| AI-008      | Risk Management        |

Each requirement is assigned one of the following compliance statuses:

- Met
- Partially Met
- Not Met
- Insufficient Evidence
- Not Applicable

An important design decision was distinguishing between confirmed non-compliance and missing information.

For example, if a scenario does not mention access controls, the agent should identify the lack of evidence rather than automatically assume that access controls do not exist.

## Risk Assessment

I implemented a simple risk scoring approach based on likelihood and impact.

**Risk Score = Likelihood × Impact**

Both likelihood and impact are assigned values between 1 and 5.

| Risk Score | Risk Level |
| ---------- | ---------- |
| 1–4        | Low        |
| 5–11       | Medium     |
| 12–19      | High       |
| 20–25      | Critical   |

The AI estimates likelihood and impact based on the available scenario information. However, the actual calculation and risk classification are handled locally using Python.

This keeps the calculation consistent and avoids relying on the language model for arithmetic.

Recommendations are also prioritized according to their associated risk scores.

## Security Guardrails

Since the application itself uses AI, security was an important consideration during development.

The following controls were implemented:

| Security Control           | Purpose                                                     |
| -------------------------- | ----------------------------------------------------------- |
| Input Validation           | Rejects empty, invalid or excessively long inputs.          |
| Prompt Injection Detection | Detects selected attempts to manipulate agent instructions. |
| Sensitive Data Redaction   | Masks email addresses and potential payment card numbers.   |
| Restricted Tool Access     | Limits the agent to predefined capabilities.                |
| Credential Management      | Stores API keys in environment variables.                   |
| Output Validation          | Checks required findings and risk values.                   |
| Error Handling             | Prevents exposure of detailed technical errors.             |
| Human Oversight            | Encourages verification of AI-generated findings.           |

These controls provide a basic layer of protection but are not intended to prevent every possible security threat.

Only fictional or sanitized scenarios should be submitted to the application.

## Assessment Reports

After completing an assessment, users can download the results in two formats.

### PDF Report

The PDF report provides a readable document suitable for reviewing and sharing assessment findings.

It includes:

- Selected use case and generation date.
- Executive summary.
- Compliance assessment overview.
- Detailed findings for all eight requirements.
- Supporting evidence and justifications.
- Risk scores and classifications.
- Prioritized recommendations.
- Agent execution trace.
- Human verification disclaimer.

### JSON Report

The JSON report provides the assessment in a structured, machine-readable format that could support future integrations with other security and compliance systems.

Both reports are generated locally from the existing assessment without requiring additional AI API requests.

## Technologies Used

| Technology     | Purpose                                          |
| -------------- | ------------------------------------------------ |
| Python         | Application logic and supporting tools           |
| Streamlit      | Web application interface                        |
| Google Gemini  | AI analysis and agent tool calling               |
| JSON           | Compliance knowledge base and structured reports |
| ReportLab      | PDF report generation                            |
| python-dotenv  | Environment variable management                  |
| Git and GitHub | Version control                                  |

## Project Structure

```text
security-compliance-analyst/
├── app.py
├── agent.py
├── tools.py
├── guardrails.py
├── report.py
├── knowledge_base.json
├── requirements.txt
├── .env.example
├── .gitignore
├── screenshots/
└── README.md
```

| File                  | Description                                                          |
| --------------------- | -------------------------------------------------------------------- |
| `app.py`              | Handles the user interface and displays assessment results.          |
| `agent.py`            | Handles AI communication, tool calling and assessment validation.    |
| `tools.py`            | Retrieves compliance requirements and calculates risk scores.        |
| `guardrails.py`       | Handles input validation and sensitive data screening.               |
| `report.py`           | Generates PDF assessment reports.                                    |
| `knowledge_base.json` | Stores the eight compliance requirements.                            |
| `requirements.txt`    | Lists the required Python libraries.                                 |
| `.env.example`        | Provides a template for environment configuration.                   |
| `.gitignore`          | Prevents sensitive and unnecessary local files from being committed. |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/lujain168/security-compliance-analyst.git
cd security-compliance-analyst
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory using `.env.example` as a template.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

A valid Gemini API key with access to the configured model is required to generate assessments.

An API key can be obtained from [Google AI Studio](https://aistudio.google.com/).

The actual `.env` file should remain private and must not be committed to the repository.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501

## How to Use the Application

1. Select one of the predefined use cases or choose Custom Scenario.
2. Review or edit the scenario description.
3. Click **Run AI Assessment**.
4. Review the executive summary and compliance metrics.
5. Expand individual findings to view evidence, justifications and recommendations.
6. Review the agent execution trace.
7. Download the assessment as a PDF or JSON report.

## Application Screenshots

### Customer Support Assistant Assessment

![Customer Support Assistant](screenshots/case-a.png)

### Internal Security Assistant Assessment

![Internal Security Assistant](screenshots/case-b.png)

### Agent Execution Trace

![Agent Execution Trace](screenshots/agent-trace.png)

### Security Guardrails

![Security Guardrails](screenshots/guardrails.png)

### PDF Assessment Report

![PDF Assessment Report](screenshots/pdf-report.png)

## Challenges and Design Decisions

One of the main challenges during development was managing the Gemini API rate limits.

Initially, the agent used remote tool calls for both compliance policy retrieval and risk calculation. This resulted in unnecessary API requests during a single assessment.

To improve efficiency, I moved risk calculation entirely into Python while keeping dynamic policy retrieval as an agent capability.

Another challenge was ensuring that AI-generated responses followed a consistent structure. I addressed this by adding output validation that checks the compliance requirement IDs, assessment statuses, required fields and risk values before displaying the results.

I also added PDF reporting because a readable assessment document is more practical for security and compliance professionals, while keeping JSON available for potential system integrations.

## Limitations

- Assessment quality depends on the completeness and accuracy of the provided scenario.
- AI-generated findings may contain inaccuracies and require human verification.
- Prompt injection detection and sensitive data redaction are limited to selected patterns.
- The application relies on an external AI service and may be affected by API rate limits or temporary service outages.
- The risk scoring approach is simplified and is not a formal risk assessment standard.
- The application does not independently verify whether organizational security controls have actually been implemented.
- The application is a prototype intended to support preliminary assessments rather than provide formal compliance certification.

## Future Improvements

With more development time, I would like to extend the application with:

- Support for additional security and compliance frameworks.
- More advanced sensitive data detection.
- User authentication and role-based access control.
- Persistent assessment history.
- Automated security and integration testing.
- Integration with existing governance, risk and compliance platforms.
- Interactive risk visualization and analytics.

## Final Notes

Building this project helped me explore how AI agents can be applied to practical security, risk and compliance tasks.

It also demonstrated the importance of combining AI capabilities with traditional programming, structured validation and security controls rather than relying entirely on AI-generated responses.

The application is designed to assist security and compliance professionals, not replace their judgment.
