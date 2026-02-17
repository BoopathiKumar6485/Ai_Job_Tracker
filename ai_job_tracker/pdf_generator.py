from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import Table
from database import get_all_candidates

def generate_pdf():
    file_path = "candidates_report.pdf"
    doc = SimpleDocTemplate(file_path)

    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("<b>Candidate Report</b>", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    data = get_all_candidates()

    # Table Header
    table_data = [[
        "ID", "Name", "Age", "Qualification",
        "Level", "Status", "Rejection Reason"
    ]]

    # Table Rows
    for row in data:
        table_data.append([
            row[0], row[1], row[2],
            row[3], row[4], row[5], row[6]
        ])

    table = Table(table_data, repeatRows=1)

    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BACKGROUND',(0,1),(-1,-1),colors.beige),
    ])

    table.setStyle(style)

    elements.append(table)

    doc.build(elements)

    return file_path