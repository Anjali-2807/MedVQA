import os
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx_helpers import (
    create_deck, add_header, add_footer,
    NAVY, SLATE, CHARCOAL, LIGHT_BG, CARD_BORDER, TEAL, WHITE, MUTED_GREY, LIGHT_BLUE_BG
)

# Semantic Colors
GREEN_ACCENT = RGBColor(16, 185, 129)
RED_ACCENT = RGBColor(239, 68, 68)
AMBER_ACCENT = RGBColor(245, 158, 11)
TERM_BG = RGBColor(15, 23, 42)
TERM_BORDER = RGBColor(51, 65, 85)

def add_clean_card(slide, left, top, width, height, bg_color=WHITE, border_color=CARD_BORDER, radius=0.02):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.adjustments[0] = radius # subtle 2% corner radius: zero clipping, modern high-tech finish
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_feature_card(slide, left, top, width, height, title, text, icon="•", bg=WHITE, border=CARD_BORDER, title_col=NAVY, title_size=10.5, text_size=9.2, center_v=True):
    add_clean_card(slide, left, top, width, height, bg_color=bg, border_color=border, radius=0.02)
    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.08), Inches(width - 0.44), Inches(height - 0.16))
    tf = tb.text_frame
    tf.word_wrap = True
    if center_v:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.space_after = Pt(2)
    
    if icon:
        r0 = p.add_run()
        r0.text = icon + " "
        r0.font.bold = True
        r0.font.size = Pt(title_size)
        r0.font.color.rgb = title_col
        
    r1 = p.add_run()
    r1.text = title + (": " if title else "")
    r1.font.bold = True
    r1.font.size = Pt(title_size)
    r1.font.color.rgb = title_col
    
    r2 = p.add_run()
    r2.text = text
    r2.font.size = Pt(text_size)
    r2.font.color.rgb = CHARCOAL
    return tb

def add_picture_centered(slide, img_path, card_left, card_top, card_width, max_h=2.85, top_offset=0.12):
    if not os.path.exists(img_path):
        return None
    im = Image.open(img_path)
    w, h = im.size
    aspect = w / float(h)
    max_w = card_width - 0.4
    if aspect >= (max_w / float(max_h)):
        fit_w = max_w
        fit_h = max_w / aspect
    else:
        fit_h = max_h
        fit_w = max_h * aspect
    pic_left = card_left + (card_width - fit_w) / 2.0
    pic_top = card_top + top_offset + (max_h - fit_h) / 2.0
    return slide.shapes.add_picture(img_path, Inches(pic_left), Inches(pic_top), Inches(fit_w), Inches(fit_h))

def add_terminal_snapshot(slide, left, top, width, height, title, prompt_cmd, output_lines):
    bg = add_clean_card(slide, left, top, width, height, bg_color=TERM_BG, border_color=TERM_BORDER, radius=0.02)
    
    # macOS window controls
    dots = [RED_ACCENT, AMBER_ACCENT, GREEN_ACCENT]
    for i, col in enumerate(dots):
        d = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left + 0.18 + i * 0.20), Inches(top + 0.12), Inches(0.11), Inches(0.11))
        d.fill.solid()
        d.fill.fore_color.rgb = col
        d.line.fill.background()

    t_box = slide.shapes.add_textbox(Inches(left + 0.9), Inches(top + 0.06), Inches(width - 1.1), Inches(0.24))
    tf_t = t_box.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Menlo"
    p_t.font.size = Pt(8.0)
    p_t.font.color.rgb = RGBColor(148, 163, 184)

    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.32), Inches(width), Inches(0.015))
    sep.fill.solid()
    sep.fill.fore_color.rgb = TERM_BORDER
    sep.line.fill.background()

    c_box = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.36), Inches(width - 0.36), Inches(height - 0.42))
    tf_c = c_box.text_frame
    tf_c.word_wrap = True

    p0 = tf_c.paragraphs[0]
    p0.space_after = Pt(1.5)
    r_prompt = p0.add_run()
    r_prompt.text = "(base) anjalitiwari@Anjalis-Laptop MedVQA % "
    r_prompt.font.name = "Menlo"
    r_prompt.font.size = Pt(7.8)
    r_prompt.font.bold = True
    r_prompt.font.color.rgb = RGBColor(52, 211, 153)

    r_cmd = p0.add_run()
    r_cmd.text = prompt_cmd
    r_cmd.font.name = "Menlo"
    r_cmd.font.size = Pt(7.8)
    r_cmd.font.bold = True
    r_cmd.font.color.rgb = RGBColor(255, 255, 255)

    for line_text, color_type in output_lines:
        p = tf_c.add_paragraph()
        p.space_after = Pt(1.2)
        r = p.add_run()
        r.text = line_text
        r.font.name = "Menlo"
        r.font.size = Pt(7.3)
        if color_type == "cyan":
            r.font.color.rgb = RGBColor(56, 189, 248)
            r.font.bold = True
        elif color_type == "green":
            r.font.color.rgb = RGBColor(74, 222, 128)
            r.font.bold = True
        elif color_type == "yellow":
            r.font.color.rgb = RGBColor(250, 204, 21)
            r.font.bold = True
        elif color_type == "muted":
            r.font.color.rgb = RGBColor(148, 163, 184)
        else:
            r.font.color.rgb = RGBColor(226, 232, 240)

def add_full_callout(slide, left, top, width, height, title, text, bg=LIGHT_BG, border=CARD_BORDER, title_col=NAVY, center_v=True):
    add_clean_card(slide, left, top, width, height, bg_color=bg, border_color=border, radius=0.02)
    tb = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.08), Inches(width - 0.50), Inches(height - 0.16))
    tf = tb.text_frame
    tf.word_wrap = True
    if center_v:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = title + " "
    r1.font.bold = True
    r1.font.size = Pt(10.0)
    r1.font.color.rgb = title_col
    r2 = p.add_run()
    r2.text = text
    r2.font.size = Pt(9.2)
    r2.font.color.rgb = CHARCOAL

def add_custom_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=Pt(8.5), hdr_font_size=Pt(9.0)):
    num_rows = len(rows) + 1
    num_cols = len(headers)
    table_shape = slide.shapes.add_table(num_rows, num_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table

    if col_widths and len(col_widths) == num_cols:
        for idx, w in enumerate(col_widths):
            table.columns[idx].width = Inches(w)

    # Style Header
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Pt(5)
        cell.margin_right = Pt(5)
        cell.margin_top = Pt(3)
        cell.margin_bottom = Pt(3)
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.bold = True
        p.font.size = hdr_font_size
        p.font.color.rgb = WHITE
        if c_idx > 1:
            p.alignment = PP_ALIGN.CENTER

    # Style Data Rows
    for r_idx, row in enumerate(rows):
        bg = LIGHT_BG if r_idx % 2 == 0 else WHITE
        is_ours = ("Ours" in row[0] or "Bi-LR-CMM" in row[0] or "Epoch 37" in row[0] or "Full" in row[0])
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            if is_ours:
                cell.fill.fore_color.rgb = LIGHT_BLUE_BG
            else:
                cell.fill.fore_color.rgb = bg
            cell.margin_left = Pt(5)
            cell.margin_right = Pt(5)
            cell.margin_top = Pt(3)
            cell.margin_bottom = Pt(3)
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.size = font_size
            if is_ours:
                p.font.bold = True
                p.font.color.rgb = NAVY
            else:
                p.font.color.rgb = CHARCOAL
            if c_idx > 1:
                p.alignment = PP_ALIGN.CENTER
    return table_shape
