"""Render the rehearsal script to a readable, paginated PDF."""
from pathlib import Path
import html
import re
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Presentation_Script.md"
OUT = ROOT / "Presentation_Script.pdf"
ink = colors.HexColor("#342840")
violet = colors.HexColor("#6836bd")
muted = colors.HexColor("#6c6278")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Times-Bold", fontSize=22, leading=27, textColor=ink, spaceAfter=14, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="HeadingCustom", parent=styles["Heading1"], fontName="Times-Bold", fontSize=17, leading=21, textColor=ink, spaceBefore=12, spaceAfter=12))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=10.6, leading=15.3, textColor=ink, spaceAfter=10))
styles.add(ParagraphStyle(name="CueCustom", parent=styles["BodyText"], fontName="Helvetica-Oblique", fontSize=9.6, leading=14, textColor=muted, spaceAfter=9))
styles.add(ParagraphStyle(name="MetaCustom", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=violet, spaceAfter=10))
styles.add(ParagraphStyle(name="QAQuestion", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=10.7, leading=15, textColor=violet, spaceBefore=9, spaceAfter=4))

def marked(text):
    text = html.escape(text)
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`(.*?)`", r"<font name='Courier'>\1</font>", text)
    return text

content = SOURCE.read_text().splitlines()
story = []
first_section = True
for raw in content:
    line = raw.strip()
    if not line:
        continue
    if line.startswith("# "):
        story.append(Paragraph(marked(line[2:]), styles["TitleCustom"]))
    elif line.startswith("## "):
        if not first_section:
            story.append(PageBreak())
        first_section = False
        story.append(Paragraph(marked(line[3:]), styles["HeadingCustom"]))
    elif line.startswith("["):
        story.append(Paragraph(marked(line), styles["CueCustom"]))
    elif line.startswith("**Speakers:") or line.startswith("**Speaker:") or line.startswith("**Target:"):
        story.append(Paragraph(marked(line.replace("  ", " ")), styles["MetaCustom"]))
    elif line.startswith("**") and "**" in line[2:]:
        match = re.match(r"\*\*(.*?)\*\*\s*(.*)", line)
        if match:
            story.append(Paragraph(marked(match.group(1)), styles["QAQuestion"]))
            if match.group(2): story.append(Paragraph(marked(match.group(2)), styles["BodyCustom"]))
    else:
        story.append(Paragraph(marked(line.replace("  ", " ")), styles["BodyCustom"]))

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#ded6e9")); canvas.line(48, 44, 564, 44)
    canvas.setFont("Helvetica", 8); canvas.setFillColor(muted)
    canvas.drawString(48, 31, "Team 08  ·  Score Companion  ·  rehearsal script")
    canvas.drawRightString(564, 31, str(doc.page))
    canvas.restoreState()

doc = SimpleDocTemplate(str(OUT), pagesize=letter, rightMargin=.72*inch, leftMargin=.72*inch,
                        topMargin=.68*inch, bottomMargin=.72*inch,
                        title="Score Companion presentation script", author="Team 08")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
