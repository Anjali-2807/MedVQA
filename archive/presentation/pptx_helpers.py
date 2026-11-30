from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Color Palette
NAVY = RGBColor(26, 54, 93)      # #1A365D - Primary Header
SLATE = RGBColor(43, 108, 176)   # #2B6CB0 - Subheading & Accent
CHARCOAL = RGBColor(45, 55, 72)  # #2D3748 - Body Text
LIGHT_BG = RGBColor(247, 250, 252) # #F7FAFC - Card Background
CARD_BORDER = RGBColor(203, 213, 224) # #CBD5E0 - Subtle border
TEAL = RGBColor(49, 151, 149)    # #319795 - Highlight Accent
WHITE = RGBColor(255, 255, 255)
MUTED_GREY = RGBColor(113, 128, 150) # #718096 - Footers / Subtitles
LIGHT_BLUE_BG = RGBColor(235, 248, 255) # #EBF8FF

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def add_header(slide, title, category="ACADEMIC MINOR PROJECT PRESENTATION"):
    # Category Tracker
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
    tf_c = cat_box.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = category.upper()
    p_c.font.size = Pt(10)
    p_c.font.bold = True
    p_c.font.color.rgb = SLATE

    # Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.7), Inches(0.65))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    # Header Divider Line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.color.rgb = CARD_BORDER

def add_footer(slide, current_page, total_pages=16):
    # Footer Divider Line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(6.95), Inches(11.733), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.color.rgb = CARD_BORDER

    # Left info
    box_l = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(8.0), Inches(0.35))
    tf_l = box_l.text_frame
    p_l = tf_l.paragraphs[0]
    p_l.text = "KG-CMI: Medical VQA via Bidirectional Low-Rank Cross-Modal Mamba | CSE Minor Project"
    p_l.font.size = Pt(9)
    p_l.font.color.rgb = MUTED_GREY

    # Right page
    box_r = slide.shapes.add_textbox(Inches(9.5), Inches(7.0), Inches(3.0), Inches(0.35))
    tf_r = box_r.text_frame
    p_r = tf_r.paragraphs[0]
    p_r.text = f"Slide {current_page} of {total_pages}"
    p_r.alignment = PP_ALIGN.RIGHT
    p_r.font.size = Pt(9)
    p_r.font.bold = True
    p_r.font.color.rgb = MUTED_GREY

def add_card(slide, left, top, width, height, bg_color=LIGHT_BG, border_color=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_bullets(slide, left, top, width, height, items, font_size=13, space_after=8):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            prefix, text = item
            run_p = p.add_run()
            run_p.text = prefix + " "
            run_p.font.bold = True
            run_p.font.size = Pt(font_size)
            run_p.font.color.rgb = NAVY
            
            run_t = p.add_run()
            run_t.text = text
            run_t.font.size = Pt(font_size)
            run_t.font.color.rgb = CHARCOAL
        else:
            run = p.add_run()
            run.text = item
            run.font.size = Pt(font_size)
            run.font.color.rgb = CHARCOAL

def add_table(slide, left, top, width, height, headers, rows, col_widths=None):
    num_rows = len(rows) + 1
    num_cols = len(headers)
    table_shape = slide.shapes.add_table(num_rows, num_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table
    
    if col_widths:
        for idx, w in enumerate(col_widths):
            table.columns[idx].width = Inches(w)
            
    # Headers
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.text_frame.word_wrap = True
        p = cell.text_frame.paragraphs[0]
        p.text = str(h_text)
        p.font.bold = True
        p.font.size = Pt(10)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        
    # Rows
    for r_idx, row in enumerate(rows):
        bg = LIGHT_BG if r_idx % 2 == 1 else WHITE
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.text_frame.word_wrap = True
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.size = Pt(9.5)
            p.font.color.rgb = CHARCOAL
            if c_idx == 0:
                p.font.bold = True
            else:
                p.alignment = PP_ALIGN.CENTER

print("pptx_helpers ready.")
