from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from xml.sax.saxutils import escape

def create_pdf(brand):
    buff = BytesIO()
    doc = SimpleDocTemplate(buff, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=17*mm, bottomMargin=17*mm)
    styles = getSampleStyleSheet()
    title = ParagraphStyle("BrandTitle", parent=styles["Title"], textColor=colors.HexColor("#312E81"), fontSize=25, leading=30, spaceAfter=8)
    h = ParagraphStyle("BrandH", parent=styles["Heading2"], textColor=colors.HexColor("#4338CA"), spaceBefore=12, spaceAfter=5)
    body = styles["BodyText"]
    story = [Paragraph("BRAND IDENTITY REPORT", styles["Normal"]), Paragraph(escape(brand["name"]), title),
             Paragraph(f"{escape(brand['sector'])} • Marka Kimliği ve Strateji Raporu", body), Spacer(1, 12)]
    a = brand["analysis"]
    sections = [
        ("Marka açıklaması", brand.get("description", "")),
        ("Marka konumlandırması", a["positioning"]),
        ("Marka hikâyesi", a["story"]),
        ("Vizyon", a["vision"]),
        ("Misyon", a["mission"]),
        ("Hedef kitle", a["audience"]),
        ("Marka değerleri", ", ".join(a["values"])),
        ("Logo konsepti", a["logo_concept"]),
        ("Tipografi", a["typography"]),
    ]
    for heading, content in sections:
        story += [Paragraph(escape(heading), h), Paragraph(escape(str(content)), body)]
    story.append(Paragraph("Renk paleti", h))
    data = [["Rol", "HEX", "Önizleme"]]
    for p in brand["palette"]:
        data.append([p["name"], p["hex"], ""])
    table = Table(data, colWidths=[55*mm, 35*mm, 45*mm], rowHeights=[9*mm] + [10*mm]*len(brand["palette"]))
    table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#312E81")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("GRID",(0,0),(-1,-1),.4,colors.HexColor("#D1D5DB")),
        ("BACKGROUND",(2,1),(2,-1),colors.HexColor("#F3F4F6")),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE")
    ]))
    story += [table, Paragraph("Slogan önerileri", h)]
    for slogan in a["slogans"]:
        story.append(Paragraph("• " + escape(slogan), body))
    story.append(Paragraph("Sosyal medya stratejisi", h))
    story.append(Paragraph(escape(brand["social"]["linkedin"]), body))
    story.append(Paragraph("İlk içerik fikirleri", h))
    for idea in brand["social"]["ideas"]:
        story.append(Paragraph("• " + escape(idea), body))
    doc.build(story)
    return buff.getvalue()
