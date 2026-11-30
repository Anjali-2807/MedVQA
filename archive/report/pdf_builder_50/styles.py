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
        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#2D3748"))

        # Running Header
        self.drawString(54, 752, "KG-CMI: MEDICAL VQA VIA BIDIRECTIONAL LOW-RANK CROSS-MODAL MAMBA")
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawRightString(612 - 54, 752, "ACADEMIC MINOR PROJECT REPORT")
        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.6)
        self.line(54, 745, 612 - 54, 745)

        # Running Footer
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.6)
        self.line(54, 45, 612 - 54, 45)

        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawString(54, 32, "Department of Computer Science & Engineering | Faculty: Dr. Dilip Singh Sisodiya")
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
    styles['ChapterNum'] = ParagraphStyle(
        'ChapterNum',
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=SLATE,
        spaceBefore=8,
        spaceAfter=2,
        keepWithNext=True
    )
    styles['ChapterTitle'] = ParagraphStyle(
        'ChapterTitle',
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=NAVY,
        spaceBefore=2,
        spaceAfter=10,
        keepWithNext=True
    )
    styles['H1'] = ParagraphStyle(
        'H1',
        fontName='Helvetica-Bold',
        fontSize=12.5,
        leading=15.5,
        textColor=NAVY,
        spaceBefore=12,
        spaceAfter=5,
        keepWithNext=True
    )
    styles['H2'] = ParagraphStyle(
        'H2',
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=13.5,
        textColor=SLATE,
        spaceBefore=9,
        spaceAfter=4,
        keepWithNext=True
    )
    styles['H3'] = ParagraphStyle(
        'H3',
        fontName='Helvetica-Bold',
        fontSize=9.0,
        leading=12.0,
        textColor=CHARCOAL,
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )
    styles['Body'] = ParagraphStyle(
        'Body',
        fontName='Helvetica',
        fontSize=9.0,
        leading=12.2,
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
        leading=10.2,
        textColor=GREY_TEXT,
        alignment=TA_CENTER,
        spaceBefore=4,
        spaceAfter=7
    )
    styles['Code'] = ParagraphStyle(
        'Code',
        fontName='Courier',
        fontSize=7.2,
        leading=9.4,
        textColor=colors.HexColor("#1A202C")
    )
    styles['TableHead'] = ParagraphStyle(
        'TableHead',
        fontName='Helvetica-Bold',
        fontSize=7.4,
        leading=9.6,
        textColor=colors.white,
        alignment=TA_CENTER
    )
    styles['TableCell'] = ParagraphStyle(
        'TableCell',
        fontName='Helvetica',
        fontSize=7.2,
        leading=9.4,
        textColor=CHARCOAL
    )
    styles['TableCellBold'] = ParagraphStyle(
        'TableCellBold',
        fontName='Helvetica-Bold',
        fontSize=7.2,
        leading=9.4,
        textColor=CHARCOAL
    )
    styles['TableCellCenter'] = ParagraphStyle(
        'TableCellCenter',
        fontName='Helvetica',
        fontSize=7.2,
        leading=9.4,
        textColor=CHARCOAL,
        alignment=TA_CENTER
    )
    styles['CalloutText'] = ParagraphStyle(
        'CalloutText',
        fontName='Helvetica',
        fontSize=8.2,
        leading=11.2,
        textColor=colors.HexColor("#2C5282")
    )
    styles['CalloutTitle'] = ParagraphStyle(
        'CalloutTitle',
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=11.8,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=2
    )
    return styles

STYLES = get_report_styles()

def p(text, style='Body'):
    return Paragraph(text, STYLES[style])

def h1(text):
    return Paragraph(text, STYLES['H1'])

def h2(text):
    return Paragraph(text, STYLES['H2'])

def h3(text):
    return Paragraph(text, STYLES['H3'])

def bullet(text):
    return Paragraph(f"• &nbsp; {text}", STYLES['Bullet'])

def chapter_header(chap_num, chap_title):
    res = []
    res.append(Paragraph(f"CHAPTER {chap_num}", STYLES['ChapterNum']))
    res.append(Paragraph(chap_title, STYLES['ChapterTitle']))
    res.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#1A365D"), spaceBefore=0, spaceAfter=8))
    return res

def callout(title, text, bg=colors.HexColor("#EBF8FF"), border=colors.HexColor("#2B6CB0")):
    content = [
        Paragraph(title, STYLES['CalloutTitle']),
        Paragraph(text, STYLES['CalloutText'])
    ]
    t = Table([[content]], colWidths=[488])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('BOX', (0,0), (-1,-1), 1, border),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def make_table(headers, data, col_widths, align_center_cols=[]):
    table_data = []
    header_row = []
    for h in headers:
        if isinstance(h, Paragraph):
            header_row.append(h)
        else:
            header_row.append(Paragraph(f"<b>{h}</b>", STYLES['TableHead']))
    table_data.append(header_row)
    
    for row in data:
        row_cells = []
        for idx, cell in enumerate(row):
            if isinstance(cell, Paragraph):
                row_cells.append(cell)
            elif idx in align_center_cols:
                row_cells.append(Paragraph(str(cell), STYLES['TableCellCenter']))
            else:
                row_cells.append(Paragraph(str(cell), STYLES['TableCell']))
        table_data.append(row_cells)
        
    t = Table(table_data, colWidths=col_widths)
    t_style = [
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1A365D")),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4.5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E0")),
    ]
    for r in range(1, len(table_data)):
        if r % 2 == 1:
            t_style.append(('BACKGROUND', (0, r), (-1, r), colors.HexColor("#F7FAFC")))
        else:
            t_style.append(('BACKGROUND', (0, r), (-1, r), colors.white))
    t.setStyle(TableStyle(t_style))
    return t

def make_fig(img_path, caption, width=440, max_h=190):
    if not os.path.exists(img_path):
        return Paragraph(f"[Image Missing: {img_path}]", STYLES['Caption'])
    try:
        from PIL import Image as PILImage
        with PILImage.open(img_path) as im:
            orig_w, orig_h = im.size
        aspect = orig_h / orig_w
        disp_w = width
        disp_h = width * aspect
        if disp_h > max_h:
            disp_h = max_h
            disp_w = max_h / aspect
        flowables = [
            Spacer(1, 3),
            Image(img_path, width=disp_w, height=disp_h),
            Paragraph(f"<b>Figure:</b> {caption}", STYLES['Caption']),
            Spacer(1, 3)
        ]
        return KeepTogether(flowables)
    except Exception as e:
        return Paragraph(f"[Error Loading Image: {e}]", STYLES['Caption'])

def code_block(code_text):
    content = Paragraph(code_text.replace('\n', '<br/>').replace(' ', '&nbsp;'), STYLES['Code'])
    t = Table([[content]], colWidths=[488])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F1F5F9")),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor("#94A3B8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    return t
