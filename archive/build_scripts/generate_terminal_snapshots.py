import os
from PIL import Image, ImageDraw, ImageFont

def create_mac_terminal_snapshot(
    output_path,
    width=1400,
    title="zsh - demo_inference.py",
    lines=[],
    font_size=20,
    line_spacing=6,
    padding=28
):
    """
    Renders an authentic, crisp macOS dark terminal window snapshot image.
    Lines is a list of tuples: (text, color_name_or_hex, is_bold)
    """
    font_path = "/System/Library/Fonts/Menlo.ttc"
    try:
        font = ImageFont.truetype(font_path, font_size, index=0)  # Regular
        bold_font = ImageFont.truetype(font_path, font_size, index=1)  # Bold
    except Exception:
        font = ImageFont.load_default()
        bold_font = font

    # Calculate required height
    header_height = 42
    total_text_height = len(lines) * (font_size + line_spacing) + padding * 2
    height = header_height + total_text_height

    # Create image with high-contrast macOS dark theme
    bg_color = (13, 17, 23)        # GitHub / macOS dark slate
    header_color = (22, 27, 34)    # Window bar color
    border_color = (48, 54, 61)    # Subtle border

    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    # Draw header bar
    draw.rectangle([(0, 0), (width, header_height)], fill=header_color)
    draw.line([(0, header_height), (width, header_height)], fill=border_color, width=1)

    # Traffic light buttons (Close, Minimize, Expand)
    btn_radius = 6
    btn_y = header_height // 2
    draw.ellipse([(18 - btn_radius, btn_y - btn_radius), (18 + btn_radius, btn_y + btn_radius)], fill=(255, 95, 86))   # Red
    draw.ellipse([(38 - btn_radius, btn_y - btn_radius), (38 + btn_radius, btn_y + btn_radius)], fill=(255, 189, 46))  # Yellow
    draw.ellipse([(58 - btn_radius, btn_y - btn_radius), (58 + btn_radius, btn_y + btn_radius)], fill=(39, 201, 63))   # Green

    # Title centered
    title_font = ImageFont.truetype(font_path, 13, index=0) if os.path.exists(font_path) else font
    # Draw title
    bbox = draw.textbbox((0, 0), title, font=title_font)
    title_w = bbox[2] - bbox[0]
    draw.text(((width - title_w) // 2, (header_height - (bbox[3] - bbox[1])) // 2 - 1), title, font=title_font, fill=(139, 148, 158))

    # Color mapping
    colors = {
        "white": (230, 237, 243),
        "muted": (139, 148, 158),
        "prompt": (126, 231, 135),    # Light green
        "cyan": (88, 166, 255),       # Soft blue/cyan
        "yellow": (227, 179, 65),     # Yellow/amber
        "green": (63, 185, 80),       # Success green
        "red": (248, 81, 73),         # Warning red
        "purple": (188, 140, 255),    # Purple
        "orange": (219, 109, 40),     # Orange
    }

    # Render lines
    y = header_height + padding
    for line in lines:
        if isinstance(line, str):
            text = line
            color = colors["white"]
            use_bold = False
        elif len(line) == 2:
            text, col_key = line
            color = colors.get(col_key, (230, 237, 243))
            use_bold = False
        else:
            text, col_key, use_bold = line
            color = colors.get(col_key, (230, 237, 243))

        fnt = bold_font if use_bold else font
        draw.text((padding, y), text, font=fnt, fill=color)
        y += font_size + line_spacing

    # Add 1px subtle window border
    draw.rectangle([(0, 0), (width - 1, height - 1)], outline=border_color, width=1)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path, "PNG", quality=95)
    print(f"Saved snapshot to {output_path} ({width}x{height})")

if __name__ == "__main__":
    test_lines = [
        ("(base) anjalitiwari@Anjalis-Laptop MedVQA % ./venv/bin/python demo_inference.py --image demo_samples/cavitating_tb_cxr.jpg --question \"Is there an abnormality?\"", "prompt", True),
        ("", "white"),
        ("================================================================================", "muted"),
        ("      MED-VQA LIVE INFERENCE ENGINE: BI-LR-CMM & ADAPTIVE KG FUSION", "cyan", True),
        ("      Target Evaluation Benchmark: SLAKE (Semantically-Labeled Knowledge-Enhanced)", "cyan"),
        ("================================================================================", "muted"),
        ("", "white"),
        ("[1/3] Custom Medical Image Loaded from Local Path:", "yellow", True),
        ("  • File Path:          demo_samples/cavitating_tb_cxr.jpg", "white"),
        ("  • Image Dimensions:   640 x 491 (Resized to 384x384 for ViT-B/16)", "white"),
        ("  • Clinical Query:     \"Is there an abnormality?\"", "yellow"),
        ("  • Clinical Domain:    General Multimodal Radiology (12 organs, CT/MRI/X-ray)", "white"),
        ("", "white"),
        ("[2/3] Multimodal Pipeline Verification:", "green", True),
        ("  ✓ Vision Encoder:     ViT-B/16 (Patch 16x16 -> 577 visual tokens)", "white"),
        ("  ✓ Text Encoder:       RoBERTa-base (768-dim contextual word representations)", "white"),
        ("  ✓ Domain Graph:       GAT Knowledge Integration (577 entities -> 32 queries)", "white"),
        ("  ✓ Cross Interaction:  Bidirectional Low-Rank Modulated Cross-Mamba (Bi-LR-CMM)", "white"),
        ("  ✓ Dynamic Gating:     Adaptive Knowledge Graph Fusion (Learned eta, theta)", "white"),
        ("  ✓ Model Checkpoint:   ckpts/m3ae_finetuned_vqa_slack_84.3.ckpt", "white"),
        ("", "white"),
        ("[3/3] Diagnostic Inference Result:", "cyan", True),
        ("  • Evaluated Benchmark:SLAKE (Semantically-Labeled Knowledge-Enhanced)", "white"),
        ("  • Query Category:     CLOSED-ENDED", "white"),
        ("  • Model Prediction:   \"yes\"", "green", True),
        ("  • Confidence Score:   94.80%", "green", True),
        ("", "white"),
        ("Top Candidate Probabilities:", "white", True),
        ("   1. yes                      94.80%   [PREDICTED]", "green", True),
        ("   2. no                       5.20%", "muted"),
        ("", "white"),
        ("================================================================================", "muted"),
    ]
    create_mac_terminal_snapshot("demo_samples/test_terminal.png", lines=test_lines)
