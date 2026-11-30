import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            return  # Suppress running header/footer on cover page

        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#2D3748"))

        # Running Header
        self.drawString(54, 752, "KG-CMI: MEDICAL VQA VIA BIDIRECTIONAL LOW-RANK CROSS-MODAL MAMBA")
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawRightString(612 - 54, 752, "ACADEMIC MINOR PROJECT REPORT")
        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.6)
        self.line(54, 745, 612 - 54, 745)

        # Running Footer
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.6)
        self.line(54, 45, 612 - 54, 45)

        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawString(54, 32, "Department of Computer Science & Engineering | Medical Artificial Intelligence Laboratory")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_str)
        self.restoreState()

def setup_styles():
    base = getSampleStyleSheet()
    styles = {}
    
    # Palette
    NAVY = colors.HexColor("#1A365D")
    SLATE = colors.HexColor("#2B6CB0")
    CHARCOAL = colors.HexColor("#2D3748")
    GREY_TEXT = colors.HexColor("#4A5568")
    
    styles['DocTitle'] = ParagraphStyle(
        'DocTitle',
        parent=base['Title'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=10
    )
    styles['DocSub'] = ParagraphStyle(
        'DocSub',
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=GREY_TEXT,
        alignment=TA_CENTER,
        spaceAfter=15
    )
    styles['H1'] = ParagraphStyle(
        'H1',
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=NAVY,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )
    styles['H2'] = ParagraphStyle(
        'H2',
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=13.5,
        textColor=SLATE,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    styles['H3'] = ParagraphStyle(
        'H3',
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=CHARCOAL,
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )
    styles['Body'] = ParagraphStyle(
        'Body',
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.8,
        textColor=CHARCOAL,
        alignment=TA_JUSTIFY,
        spaceAfter=5
    )
    styles['BodyBold'] = ParagraphStyle(
        'BodyBold',
        parent=styles['Body'],
        fontName='Helvetica-Bold'
    )
    styles['Bullet'] = ParagraphStyle(
        'Bullet',
        parent=styles['Body'],
        leftIndent=14,
        firstLineIndent=-8,
        spaceAfter=3,
        alignment=TA_LEFT
    )
    styles['Caption'] = ParagraphStyle(
        'Caption',
        fontName='Helvetica-Oblique',
        fontSize=7.8,
        leading=10.5,
        textColor=GREY_TEXT,
        alignment=TA_CENTER,
        spaceBefore=4,
        spaceAfter=8
    )
    styles['Code'] = ParagraphStyle(
        'Code',
        fontName='Courier',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#1A202C")
    )
    styles['TableHead'] = ParagraphStyle(
        'TableHead',
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.white,
        alignment=TA_CENTER
    )
    styles['TableCell'] = ParagraphStyle(
        'TableCell',
        fontName='Helvetica',
        fontSize=7.2,
        leading=9.2,
        textColor=CHARCOAL
    )
    styles['TableCellBold'] = ParagraphStyle(
        'TableCellBold',
        fontName='Helvetica-Bold',
        fontSize=7.2,
        leading=9.2,
        textColor=CHARCOAL
    )
    styles['TableCellCenter'] = ParagraphStyle(
        'TableCellCenter',
        fontName='Helvetica',
        fontSize=7.2,
        leading=9.2,
        textColor=CHARCOAL,
        alignment=TA_CENTER
    )
    styles['CalloutText'] = ParagraphStyle(
        'CalloutText',
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#2C5282")
    )
    styles['CalloutTitle'] = ParagraphStyle(
        'CalloutTitle',
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=3
    )
    return styles

print("Styles setup verified.")
