import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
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
        self.drawString(54, 32, "Department of Computer Science & Engineering")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_str)
        self.restoreState()

def get_report_styles():
    base = getSampleStyleSheet()
    styles = {}
    
    NAVY = colors.HexColor("#1A365D")
    SLATE = colors.HexColor("#2B6CB0")
    CHARCOAL = colors.HexColor("#2D3748")
    GREY_TEXT = colors.HexColor("#4A5568")
    
    styles['DocTitle'] = ParagraphStyle(
        'DocTitle',
        parent=base['Title'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=8
    )
    styles['DocSub'] = ParagraphStyle(
        'DocSub',
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=GREY_TEXT,
        alignment=TA_CENTER,
        spaceAfter=12
    )
    styles['H1'] = ParagraphStyle(
        'H1',
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=NAVY,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )
    styles['H2'] = ParagraphStyle(
        'H2',
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=SLATE,
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )
    styles['H3'] = ParagraphStyle(
        'H3',
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=CHARCOAL,
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )
    styles['Body'] = ParagraphStyle(
        'Body',
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=CHARCOAL,
        alignment=TA_JUSTIFY,
        spaceAfter=4
    )
    styles['BodyBold'] = ParagraphStyle(
        'BodyBold',
        parent=styles['Body'],
        fontName='Helvetica-Bold'
    )
    styles['Bullet'] = ParagraphStyle(
        'Bullet',
        parent=styles['Body'],
        leftIndent=12,
        firstLineIndent=-7,
        spaceAfter=2,
        alignment=TA_LEFT
    )
    styles['Caption'] = ParagraphStyle(
        'Caption',
        fontName='Helvetica-Oblique',
        fontSize=7.5,
        leading=10,
        textColor=GREY_TEXT,
        alignment=TA_CENTER,
        spaceBefore=3,
        spaceAfter=6
    )
    styles['Code'] = ParagraphStyle(
        'Code',
        fontName='Courier',
        fontSize=6.8,
        leading=8.8,
        textColor=colors.HexColor("#1A202C")
    )
    styles['TableHead'] = ParagraphStyle(
        'TableHead',
        fontName='Helvetica-Bold',
        fontSize=7.2,
        leading=9.2,
        textColor=colors.white,
        alignment=TA_CENTER
    )
    styles['TableCell'] = ParagraphStyle(
        'TableCell',
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=CHARCOAL
    )
    styles['TableCellBold'] = ParagraphStyle(
        'TableCellBold',
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        textColor=CHARCOAL
    )
    styles['TableCellCenter'] = ParagraphStyle(
        'TableCellCenter',
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=CHARCOAL,
        alignment=TA_CENTER
    )
    styles['CalloutText'] = ParagraphStyle(
        'CalloutText',
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.5,
        textColor=colors.HexColor("#2C5282")
    )
    styles['CalloutTitle'] = ParagraphStyle(
        'CalloutTitle',
        fontName='Helvetica-Bold',
        fontSize=8.2,
        leading=11,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=2
    )
    return styles

STYLES = get_report_styles()

def p(text, style_name="Body"):
    return Paragraph(text, STYLES[style_name])

def h1(text):
    return Paragraph(text, STYLES['H1'])

def h2(text):
    return Paragraph(text, STYLES['H2'])

def h3(text):
    return Paragraph(text, STYLES['H3'])

def callout(title, text, kind="info"):
    bg = colors.HexColor("#EBF8FF") if kind == "info" else colors.HexColor("#FFF5F5")
    border = colors.HexColor("#3182CE") if kind == "info" else colors.HexColor("#E53E3E")
    content = [
        Paragraph(title, STYLES['CalloutTitle']),
        Paragraph(text, STYLES['CalloutText'])
    ]
    t = Table([[content]], colWidths=[504])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('BOX', (0,0), (-1,-1), 1, border),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def code_block(code_text):
    lines = code_text.strip().split('\n')
    paras = [Paragraph(line.replace(' ', '&nbsp;'), STYLES['Code']) for line in lines]
    t = Table([[paras]], colWidths=[504])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F7FAFC")),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    return t

def make_table(data, widths, is_header=True):
    table_data = []
    for row_idx, row in enumerate(data):
        row_cells = []
        for col_idx, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                row_cells.append(cell)
            else:
                s_cell = str(cell)
                if row_idx == 0 and is_header:
                    style = STYLES['TableHead']
                elif s_cell.startswith("<b>"):
                    style = STYLES['TableCellBold']
                else:
                    style = STYLES['TableCell']
                row_cells.append(Paragraph(s_cell, style))
        table_data.append(row_cells)
    
    t = Table(table_data, colWidths=widths)
    t_style = [
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
    ]
    if is_header:
        t_style.extend([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A365D")),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ])
    for r in range(1 if is_header else 0, len(data)):
        if r % 2 == 1:
            t_style.append(('BACKGROUND', (0, r), (-1, r), colors.HexColor("#F7FAFC")))
    t.setStyle(TableStyle(t_style))
    return t

def make_fig(path, width, height, caption):
    return KeepTogether([
        Image(path, width=width, height=height),
        Spacer(1, 2),
        Paragraph(caption, STYLES['Caption']),
        Spacer(1, 4)
    ])
