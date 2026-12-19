from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4

from tools import get_requirements


def generate_pdf(result, use_case):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    elements = []

    policy = {
        item["id"]: item
        for item in get_requirements()
    }

    def add_text(label, value):

        elements.append(
            Paragraph(
                f"<b>{escape(str(label))}:</b> "
                f"{escape(str(value))}",
                styles["BodyText"]
            )
        )

        elements.append(Spacer(1, 6))

    # Report title
    elements.append(
        Paragraph("CyberAnalyst AI", styles["Title"])
    )

    elements.append(
        Paragraph(
            "Security &amp; Compliance Assessment Report",
            styles["Heading2"]
        )
    )

    add_text("Use Case", use_case)

    add_text(
        "Generated",
        datetime.now().strftime("%Y-%m-%d %H:%M")
    )

    # Executive summary
    elements.append(
        Paragraph("Executive Summary", styles["Heading1"])
    )

    elements.append(
        Paragraph(
            escape(result["summary"]),
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 15))

    findings = result["findings"]

    # Assessment overview
    elements.append(
        Paragraph("Assessment Overview", styles["Heading1"])
    )

    table_data = [
        ["Requirement", "Status", "Score", "Risk"]
    ]

    for finding in findings:

        table_data.append([
            finding["id"],
            finding["status"],
            str(finding["risk_score"]) + "/25",
            finding["risk_level"]
        ])

    table = Table(
        table_data,
        colWidths=[90, 180, 65, 80],
        repeatRows=1
    )

    table.setStyle(TableStyle([

        (
            "BACKGROUND",
            (0, 0), (-1, 0),
            colors.HexColor("#0B1224")
        ),

        (
            "TEXTCOLOR",
            (0, 0), (-1, 0),
            colors.white
        ),

        (
            "FONTNAME",
            (0, 0), (-1, 0),
            "Helvetica-Bold"
        ),

        (
            "ROWBACKGROUNDS",
            (0, 1), (-1, -1),
            [colors.whitesmoke, colors.white]
        ),

        (
            "GRID",
            (0, 0), (-1, -1),
            0.5, colors.lightgrey
        ),

        (
            "BOTTOMPADDING",
            (0, 0), (-1, -1),
            8
        )

    ]))

    elements.append(table)
    elements.append(Spacer(1, 15))

    # Detailed findings
    elements.append(
        Paragraph("Detailed Findings", styles["Heading1"])
    )

    for finding in findings:

        requirement_id = finding["id"]

        category = policy[requirement_id]["category"]

        elements.append(
            Paragraph(
                escape(requirement_id + " - " + category),
                styles["Heading2"]
            )
        )

        add_text(
            "Requirement",
            policy[requirement_id]["requirement"]
        )

        add_text("Status", finding["status"])
        add_text("Evidence", finding["evidence"])
        add_text("Justification", finding["justification"])
        add_text("Identified Risk", finding["risk"])
        add_text("Likelihood", finding["likelihood"])
        add_text("Impact", finding["impact"])
        add_text("Risk Score", finding["risk_score"])
        add_text("Risk Level", finding["risk_level"])
        add_text("Recommendation", finding["recommendation"])

        elements.append(Spacer(1, 12))

    # Prioritized recommendations
    elements.append(
        Paragraph(
            "Prioritized Recommendations",
            styles["Heading1"]
        )
    )

    sorted_findings = sorted(
        findings,
        key=lambda finding: finding["risk_score"],
        reverse=True
    )

    for finding in sorted_findings:

        if finding["status"] not in [
            "Met",
            "Not Applicable"
        ]:

            add_text(
                finding["id"] + " - " + finding["risk_level"],
                finding["recommendation"]
            )

    # Agent execution trace
    elements.append(
        Paragraph(
            "Agent Execution Trace",
            styles["Heading1"]
        )
    )

    for index, action in enumerate(
        result.get("execution_trace", []), 1
    ):

        elements.append(
            Paragraph(
                escape(f"{index}. {action}"),
                styles["BodyText"]
            )
        )

        elements.append(Spacer(1, 4))

    # Disclaimer
    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph("Disclaimer", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            "This report is AI-assisted and intended for "
            "preliminary security and compliance assessment. "
            "Risk estimates and findings require human "
            "verification before business decisions.",
            styles["BodyText"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()