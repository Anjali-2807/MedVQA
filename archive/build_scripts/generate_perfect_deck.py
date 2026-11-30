import os
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx_helpers import (
    create_deck, add_header, add_footer, add_card, add_bullets, add_table,
    NAVY, SLATE, CHARCOAL, LIGHT_BG, CARD_BORDER, TEAL, WHITE, MUTED_GREY, LIGHT_BLUE_BG
)

def add_picture_centered(slide, img_path, card_left, card_top, card_width, max_h=2.9):
    """
    Computes true native aspect ratio using PIL so images are never squished or stretched.
    Centers the picture inside the designated card width and max height.
    """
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
    pic_top = card_top + 0.15 + (max_h - fit_h) / 2.0
    return slide.shapes.add_picture(img_path, Inches(pic_left), Inches(pic_top), Inches(fit_w), Inches(fit_h))

def add_terminal_snapshot(slide, left, top, width, height, title, prompt_cmd, output_lines):
    bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(17, 24, 39)
    bg.line.color.rgb = RGBColor(55, 65, 81)
    bg.line.width = Pt(1)

    dots = [RGBColor(239, 68, 68), RGBColor(245, 158, 11), RGBColor(16, 185, 129)]
    for i, col in enumerate(dots):
        d = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left + 0.2 + i * 0.22), Inches(top + 0.16), Inches(0.12), Inches(0.12))
        d.fill.solid()
        d.fill.fore_color.rgb = col
        d.line.fill.background()

    t_box = slide.shapes.add_textbox(Inches(left + 1.0), Inches(top + 0.1), Inches(width - 1.2), Inches(0.28))
    tf_t = t_box.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Menlo"
    p_t.font.size = Pt(8.5)
    p_t.font.color.rgb = RGBColor(156, 163, 175)

    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.38), Inches(width), Inches(0.015))
    sep.fill.solid()
    sep.fill.fore_color.rgb = RGBColor(55, 65, 81)
    sep.line.fill.background()

    c_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.45), Inches(width - 0.4), Inches(height - 0.55))
    tf_c = c_box.text_frame
    tf_c.word_wrap = True

    p0 = tf_c.paragraphs[0]
    p0.space_after = Pt(2)
    r_prompt = p0.add_run()
    r_prompt.text = "(base) anjalitiwari@Anjalis-Laptop MedVQA % "
    r_prompt.font.name = "Menlo"
    r_prompt.font.size = Pt(8.0)
    r_prompt.font.bold = True
    r_prompt.font.color.rgb = RGBColor(52, 211, 153)

    r_cmd = p0.add_run()
    r_cmd.text = prompt_cmd
    r_cmd.font.name = "Menlo"
    r_cmd.font.size = Pt(8.0)
    r_cmd.font.bold = True
    r_cmd.font.color.rgb = RGBColor(255, 255, 255)

    for line_text, color_type in output_lines:
        p = tf_c.add_paragraph()
        p.space_after = Pt(1.5)
        r = p.add_run()
        r.text = line_text
        r.font.name = "Menlo"
        r.font.size = Pt(7.5)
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
            r.font.color.rgb = RGBColor(156, 163, 175)
        else:
            r.font.color.rgb = RGBColor(229, 231, 235)

def add_bottom_callout(slide, left, top, width, height, title, text, bg_color=LIGHT_BG, border_color=CARD_BORDER, title_color=NAVY):
    add_card(slide, left, top, width, height, bg_color=bg_color, border_color=border_color)
    box = slide.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.1), Inches(width - 0.3), Inches(height - 0.2))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = title + " "
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = title_color
    r2 = p.add_run()
    r2.text = text
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = CHARCOAL
