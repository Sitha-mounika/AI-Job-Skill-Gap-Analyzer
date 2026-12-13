
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


def create_pdf_report(
    job_title,
    match_percentage,
    candidate_skills,
    matched_skills,
    missing_skills,
    roadmap
):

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

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#2563EB"),
        fontSize=20,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1E40AF"),
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # Report title

    story.append(
        Paragraph(
            "AI-Powered Job Skill Gap Analysis Report",
            title_style
        )
    )

    story.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    story.append(HRFlowable(width="100%"))

    # Job information

    story.append(
        Paragraph("1. Job Information", heading_style)
    )

    story.append(
        Paragraph(f"<b>Job Role:</b> {job_title}", normal_style)
    )

    story.append(Spacer(1, 10))

    # Match percentage

    story.append(
        Paragraph("2. Skill Match Summary", heading_style)
    )

    match_table = Table(
        [
            ["Skill Match Percentage", "Matched Skills", "Missing Skills"],
            [
                f"{match_percentage}%",
                str(len(matched_skills)),
                str(len(missing_skills))
            ]
        ],
        colWidths=[2.2 * inch, 1.6 * inch, 1.6 * inch]
    )

    match_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DBEAFE")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")
    ]))

    story.append(match_table)

    story.append(Spacer(1, 15))

    # Candidate skills

    story.append(
        Paragraph("3. Candidate Skills", heading_style)
    )

    if candidate_skills:
        for skill in candidate_skills:
            story.append(
                Paragraph(f"• {skill}", normal_style)
            )
    else:
        story.append(
            Paragraph("No candidate skills available.", normal_style)
        )

    story.append(Spacer(1, 10))

    # Matched skills

    story.append(
        Paragraph("4. Matched Skills", heading_style)
    )

    if matched_skills:
        for skill in matched_skills:
            story.append(
                Paragraph(f"✓ {skill}", normal_style)
            )
    else:
        story.append(
            Paragraph("No matched skills found.", normal_style)
        )

    story.append(Spacer(1, 10))

    # Missing skills

    story.append(
        Paragraph("5. Missing Skills", heading_style)
    )

    if missing_skills:
        for skill in missing_skills:
            story.append(
                Paragraph(f"• {skill}", normal_style)
            )
    else:
        story.append(
            Paragraph("No missing skills found.", normal_style)
        )

    story.append(Spacer(1, 10))

    # Learning roadmap

    story.append(
        Paragraph("6. Personalized Learning Roadmap", heading_style)
    )

    if roadmap:

        for item in roadmap:

            story.append(
                Paragraph(
                    f"<b>Skill: {item.get('skill', 'Unknown')}</b>",
                    normal_style
                )
            )

            story.append(
                Paragraph(
                    item.get("why", ""),
                    normal_style
                )
            )

            story.append(Spacer(1, 5))

            for topic in item.get("topics", []):
                story.append(
                    Paragraph(f"• {topic}", normal_style)
                )

            story.append(
                Paragraph(
                    f"<b>Practice Project:</b> {item.get('project', '')}",
                    normal_style
                )
            )

            story.append(Spacer(1, 10))

    else:

        story.append(
            Paragraph(
                "No additional learning recommendations.",
                normal_style
            )
        )

    # Footer

    story.append(Spacer(1, 20))

    story.append(HRFlowable(width="100%"))

    story.append(
        Paragraph(
            "Generated by AI-Powered Job Skill Gap Analyzer. "
            "The skill match percentage is an estimated skill "
            "coverage score, not a hiring probability.",
            normal_style
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
