"""Generate the sanitized public CV served by the website."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (
    HRFlowable,
    KeepInFrame,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "src" / "portfolio" / "amirhossein-naeimi-cv.pdf"

INK = colors.HexColor("#111111")
MUTED = colors.HexColor("#666666")
RULE = colors.HexColor("#D8D8D8")
LINK = colors.HexColor("#333333")

styles = getSampleStyleSheet()
name_style = ParagraphStyle(
    "Name",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=23,
    leading=26,
    textColor=INK,
    spaceAfter=2,
)
role_style = ParagraphStyle(
    "Role",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=10.5,
    leading=14,
    textColor=MUTED,
)
contact_style = ParagraphStyle(
    "Contact",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8.2,
    leading=12.5,
    alignment=TA_RIGHT,
    textColor=LINK,
)
summary_style = ParagraphStyle(
    "Summary",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9.2,
    leading=13.2,
    textColor=INK,
    spaceAfter=2,
)
section_style = ParagraphStyle(
    "Section",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=8.2,
    leading=10,
    textColor=MUTED,
    spaceBefore=1,
    spaceAfter=7,
    uppercase=True,
)
item_title_style = ParagraphStyle(
    "ItemTitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=9.5,
    leading=12,
    textColor=INK,
    spaceAfter=1,
)
meta_style = ParagraphStyle(
    "Meta",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8.1,
    leading=11,
    textColor=MUTED,
    spaceAfter=4,
)
body_style = ParagraphStyle(
    "Body",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8.5,
    leading=11.6,
    textColor=INK,
)
bullet_style = ParagraphStyle(
    "Bullet",
    parent=body_style,
    leftIndent=9,
    firstLineIndent=-7,
    bulletIndent=1,
    spaceAfter=2.2,
)
small_style = ParagraphStyle(
    "Small",
    parent=body_style,
    fontSize=8.1,
    leading=11.1,
)


def link(label: str, href: str) -> str:
    return f'<link href="{href}" color="{LINK.hexval()}">{label}</link>'


def section(title: str):
    return [
        Paragraph(title.upper(), section_style),
        HRFlowable(width="100%", thickness=0.6, color=RULE, spaceAfter=7),
    ]


def item(title: str, meta: str, bullets: list[str], *, gap: float = 6):
    flowables = [Paragraph(title, item_title_style), Paragraph(meta, meta_style)]
    flowables.extend(Paragraph(f"• {bullet}", bullet_style) for bullet in bullets)
    flowables.append(Spacer(1, gap))
    return flowables


def draw_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 14 * mm, A4[0] - doc.rightMargin, 14 * mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, 9.5 * mm, "am1r.net")
    page_label = f"Public CV  ·  Page {doc.page}"
    canvas.drawString(
        A4[0] - doc.rightMargin - stringWidth(page_label, "Helvetica", 7.5),
        9.5 * mm,
        page_label,
    )
    canvas.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=15 * mm,
        bottomMargin=20 * mm,
        title="Amirhossein Naeimi - CV",
        author="Amirhossein Naeimi",
        subject="Computer Engineering and Machine Learning CV",
    )

    identity = [
        Paragraph("Amirhossein Naeimi", name_style),
        Paragraph("Computer Engineer · Machine Learning", role_style),
    ]
    contacts = Paragraph(
        "<br/>".join(
            [
                link("Naeimii.amirhossein@gmail.com", "mailto:Naeimii.amirhossein@gmail.com"),
                link("github.com/0xAm1r", "https://github.com/0xAm1r"),
                link("am1r.net", "https://am1r.net"),
                "Rasht, Iran",
            ]
        ),
        contact_style,
    )
    header = Table([[identity, contacts]], colWidths=[112 * mm, 66 * mm])
    header.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )

    left = []
    left += section("Experience")
    left += item(
        "English Instructor (Military Service) · IRI Navy",
        "January 2022 - January 2024  ·  Rasht, Iran",
        [
            "Taught English to new Navy recruits and designed the curriculum and materials.",
            "Ran large classes in a high-discipline environment and tracked progress through regular assessment.",
        ],
    )
    left += item(
        "Web Developer · Freelance",
        "April 2019 - December 2021  ·  Rasht, Iran",
        [
            "Built and maintained responsive web applications for freelance clients.",
            "Improved performance through architecture and caching changes.",
            "Managed deployment security, including SSL, firewall configuration, and vulnerability patching.",
        ],
        gap=10,
    )
    left += section("Projects")
    left += item(
        "Named-Entity Recognition Model",
        "November - December 2025  ·  "
        + link("View source", "https://github.com/0xAm1r/Transformer_NER"),
        [
            "Fine-tuned DistilBERT with TensorFlow for named-entity recognition on an annotated resume dataset.",
            "Built preprocessing to clean span annotations and align entity labels with subword tokens.",
            "Added inference and sequence-labeling evaluation with seqeval.",
        ],
    )
    left += item(
        "Image Segmentation with CNNs",
        "June 2025",
        [
            "Trained a U-Net model in TensorFlow for semantic segmentation of self-driving-car scenes.",
            "Used dropout and batch normalisation to control overfitting.",
        ],
    )

    right = []
    right += section("Education")
    right += item(
        "ACECR",
        "September 2014 - February 2019  ·  Rasht, Iran",
        [
            "B.Sc. Computer Engineering - Information Technology",
            "Final-two-year GPA: 16.92/20",
        ],
        gap=10,
    )
    right += section("Technical Skills")
    for label, value in [
        ("Machine learning", "TensorFlow / Keras, PyTorch, Scikit-learn"),
        ("Programming", "Python, JavaScript, SQL"),
        ("Engineering", "Docker, Linux, PostgreSQL, Django / Flask"),
    ]:
        right.append(Paragraph(f"<b>{label}</b><br/>{value}", small_style))
        right.append(Spacer(1, 5))
    right.append(Spacer(1, 5))
    right += section("Certification")
    right += item(
        "Deep Learning Specialization",
        "Coursera  ·  December 2025",
        [
            "Neural networks, hyperparameter tuning, ML project strategy, CNNs, and sequence models.",
            link("View certificate", "https://coursera.org/share/4ef3f49a798f7180a0a612c64165cdaa"),
        ],
        gap=10,
    )
    right += section("Languages")
    right.append(Paragraph("<b>Persian</b> · Mother tongue", small_style))
    right.append(Spacer(1, 4))
    right.append(Paragraph("<b>English</b> · C1 · TOEFL 95", small_style))

    columns = Table(
        [[KeepInFrame(111 * mm, 177 * mm, left, mode="shrink"), KeepInFrame(63 * mm, 177 * mm, right, mode="shrink")]],
        colWidths=[115 * mm, 63 * mm],
    )
    columns.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (0, 0), 0),
                ("RIGHTPADDING", (0, 0), (0, 0), 8 * mm),
                ("LEFTPADDING", (1, 0), (1, 0), 8 * mm),
                ("RIGHTPADDING", (1, 0), (1, 0), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("LINEBEFORE", (1, 0), (1, 0), 0.6, RULE),
            ]
        )
    )

    story = [
        header,
        Spacer(1, 9),
        HRFlowable(width="100%", thickness=0.8, color=INK, spaceAfter=10),
        Paragraph(
            "Computer engineer focused on machine learning - fine-tuning transformer models for "
            "entity recognition and building CNNs for image segmentation. Previously spent three "
            "years building and securing production web applications.",
            summary_style,
        ),
        Spacer(1, 11),
        columns,
    ]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.build(story, onFirstPage=draw_footer, onLaterPages=draw_footer)


if __name__ == "__main__":
    build_pdf()
