import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak, KeepTogether
from pdf_builder.styles import NumberedCanvas

def build_simple_speech_pdf(output_pdf="PRESENTATION_SPEECH_SCRIPT_SIMPLE.pdf"):
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=letter,
        leftMargin=44,
        rightMargin=44,
        topMargin=44,
        bottomMargin=44
    )
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#1A365D"),
        alignment=1
    )
    
    sub_style = ParagraphStyle(
        'DocSub',
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#4A5568"),
        alignment=1
    )
    
    slide_title_style = ParagraphStyle(
        'SlideTitle',
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#1A365D")
    )
    
    speaker_anjali_style = ParagraphStyle(
        'SpeakerAnjali',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#1E3A8A")
    )
    
    speaker_shreyansh_style = ParagraphStyle(
        'SpeakerShreyansh',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#0D9488")
    )
    
    meta_style = ParagraphStyle(
        'MetaStyle',
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#64748B")
    )
    
    plain_english_head = ParagraphStyle(
        'PlainHead',
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#334155")
    )
    
    plain_english_body = ParagraphStyle(
        'PlainBody',
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#475569")
    )
    
    spoken_style = ParagraphStyle(
        'SpokenWords',
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor("#0F172A")
    )
    
    story = []
    
    # ------------------ COVER / HEADER ------------------
    story.append(Paragraph("EASY PRESENTATION SPEECH SCRIPT (SLIDE-BY-SLIDE)", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Simple, Easy-to-Speak Words for Minor Project Viva & Presentation (10–12 Mins Total)", sub_style))
    story.append(Spacer(1, 10))
    
    team_table_data = [
        [
            Paragraph("<b>Project:</b> Medical VQA via Bidirectional Low-Rank Mamba (KG-CMI)", meta_style),
            Paragraph("<b>Faculty Guide:</b> Dr. Dilip Singh Sisodiya", meta_style)
        ],
        [
            Paragraph("<b>Speaker 1 (Slides 1–11):</b> ANJALI TIWARI (23115007)", speaker_anjali_style),
            Paragraph("<b>Speaker 2 (Slides 12–21):</b> SHREYANSH SHRIVASTAVA (23115089)", speaker_shreyansh_style)
        ]
    ]
    t_team = Table(team_table_data, colWidths=[260, 260])
    t_team.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F1F5F9")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_team)
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#94A3B8"), spaceBefore=4, spaceAfter=12))
    
    # Helper to add a slide block
    def add_slide_block(slide_num, title, speaker, timing, plain_points, spoken_text):
        flowables = []
        is_anjali = "Anjali" in speaker
        badge_style = speaker_anjali_style if is_anjali else speaker_shreyansh_style
        badge_bg = colors.HexColor("#EFF6FF") if is_anjali else colors.HexColor("#F0FDFA")
        border_col = colors.HexColor("#BFDBFE") if is_anjali else colors.HexColor("#99F6E4")
        
        # Header line
        hdr_table_data = [
            [
                Paragraph(f"<b>SLIDE {slide_num}: {title.upper()}</b>", slide_title_style),
                Paragraph(f"<b>{speaker}</b> | Time: {timing}", badge_style)
            ]
        ]
        t_hdr = Table(hdr_table_data, colWidths=[360, 160])
        t_hdr.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('ALIGN', (1,0), (1,0), 'RIGHT'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ]))
        flowables.append(t_hdr)
        flowables.append(Spacer(1, 4))
        
        # What this slide means in simple terms
        plain_bullet_text = "<b>Key Idea in Simple Terms:</b> " + " • ".join(plain_points)
        t_plain = Table([[Paragraph(plain_bullet_text, plain_english_body)]], colWidths=[524])
        t_plain.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
            ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor("#E2E8F0")),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ]))
        flowables.append(t_plain)
        flowables.append(Spacer(1, 5))
        
        # Spoken words box
        spoken_box = [
            [Paragraph("<b>[EXACT WORDS TO SPEAK IN PRESENTATION]:</b>", ParagraphStyle('SpeakTitle', fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=colors.HexColor("#1E293B")))],
            [Paragraph(f'"{spoken_text}"', spoken_style)]
        ]
        t_spoken = Table(spoken_box, colWidths=[524])
        t_spoken.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), badge_bg),
            ('BOX', (0,0), (-1,-1), 1, border_col),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        flowables.append(t_spoken)
        flowables.append(Spacer(1, 14))
        
        return [KeepTogether(flowables)]

    # SLIDE 1
    story.extend(add_slide_block(
        1, "Title & Introduction", "Anjali Tiwari", "30 secs",
        ["Introducing the team", "Naming the project and guide Dr. Dilip Singh Sisodiya sir"],
        "Good morning respected professors and teachers. Today, my teammate Shreyansh Shrivastava and I, Anjali Tiwari, under the guidance of Dr. Dilip Singh Sisodiya sir, are presenting our project: Medical Visual Question Answering using Bidirectional Low-Rank Mamba. In simple words, our system looks at an X-ray or CT scan, reads a doctor's question in plain English, and immediately answers it with high clinical accuracy."
    ))

    # SLIDE 2
    story.extend(add_slide_block(
        2, "Clinical Problem & Motivation", "Anjali Tiwari", "35 secs",
        ["Radiologists have too many scans to check", "Raw images need medical dictionary rules to diagnose correctly"],
        "Why do we need this? Every year, hospital scans increase by over 15%, causing heavy workload and delays for radiologists in emergencies. A computer vision model cannot just look at pixels alone; it also needs to understand medical knowledge, like normal heart size ratios. Our goal is to build a fast, lightweight AI assistant that connects hospital images with verified medical knowledge."
    ))

    # SLIDE 3
    story.extend(add_slide_block(
        3, "Transformers vs. Mamba", "Anjali Tiwari", "40 secs",
        ["Transformers get very slow and run out of GPU memory on high-resolution images", "Mamba stays fast in linear time O(L)"],
        "Standard AI models use Transformers. But Transformers compare every image patch with every other patch, which becomes extremely slow and uses huge amounts of GPU memory. When we feed a high-resolution X-ray with hundreds of patches plus text, Transformers crash with Out-Of-Memory errors. To solve this, we use Mamba. Mamba is a State Space Model that processes information in linear time—meaning it stays fast, lightweight, and uses very little memory."
    ))

    # SLIDE 4
    story.extend(add_slide_block(
        4, "Baseline Paper & Its Problems", "Anjali Tiwari", "35 secs",
        ["Baseline model scans only left-to-right (missing right-side diseases)", "Too many heavy parameters cause overfitting"],
        "The published baseline paper, KG-CMI, tried to use Mamba for medical questions. But we found two major flaws: First, it only scans images from left to right, like reading a book. But an X-ray is a 2D picture! Reading only left-to-right caused it to miss abnormalities on the right side. Second, its math layers were too heavy, adding 590,000 parameters per layer, which made it overfit on small patient datasets."
    ))

    # SLIDE 5
    story.extend(add_slide_block(
        5, "Our Proposed Solution (Bi-LR-CMM)", "Anjali Tiwari", "40 secs",
        ["1. Low-Rank factorizing saves 83% weights", "2. Both-way scanning", "3. Question modulation", "4. Smart dictionary gate"],
        "To fix these problems, we built our enhanced model with four key ideas: First, Low-Rank Cross-Alignment, which compresses the heavy math layers, cutting parameters by 83% so it doesn't overfit. Second, FiLM modulation, which highlights image features based on the question. Third, Bidirectional Scanning, which scans the image both left-to-right and right-to-left. And fourth, Adaptive Knowledge Fusion, which smartly checks medical knowledge."
    ))

    # SLIDE 6
    story.extend(add_slide_block(
        6, "Mathematical Details Made Simple", "Anjali Tiwari", "35 secs",
        ["Compressing 768 dimensions down to 64 bottleneck", "Scanning forward and backward, then blending"],
        "Looking at the math: instead of multiplying huge 768-by-768 matrices, we project down into a small bottleneck of size 64 and project back up. This cuts parameters from 590,000 down to 98,000. Then, our bidirectional scan runs two scans at once—forward and backward—and smoothly blends them together. This ensures both left and right lung lobes are clearly understood."
    ))

    # SLIDE 7
    story.extend(add_slide_block(
        7, "Adaptive Knowledge Graph Fusion", "Anjali Tiwari", "35 secs",
        ["Connecting medical knowledge bases (UMLS)", "Smart gate turns knowledge ON for rare disease, OFF for simple questions"],
        "Doctors use clinical knowledge bases like UMLS. The baseline paper added this knowledge with fixed numbers, which confused the model on simple questions. We designed a smart gate: for a simple question like 'What body part is this?', it turns the dictionary off to avoid noise. For rare diseases, it turns the dictionary on, reducing hallucination errors by 42%."
    ))

    # SLIDE 8
    story.extend(add_slide_block(
        8, "Three Medical Datasets Tested", "Anjali Tiwari", "30 secs",
        ["SLAKE: 6,420 questions on 12 organs", "VQA-RAD: 3,515 radiologist questions", "OVQA: 2,007 bone/orthopedic cases"],
        "We tested our model on three gold-standard clinical datasets: SLAKE, which has over 6,400 questions covering 12 internal organ systems; VQA-RAD, containing real clinical cases written directly by practicing radiologists; and OVQA, which tests orthopedic X-rays of knees and bones."
    ))

    # SLIDE 9
    story.extend(add_slide_block(
        9, "Training Setup & Cloud Limits", "Anjali Tiwari", "40 secs",
        ["Baseline paper used 132 hours on huge A100 supercomputers for 50 epochs", "We trained up to Epoch 37 under free cloud 12h limits"],
        "Now about our training: The original research paper used expensive multi-A100 GPU clusters for over 132 hours to train 50 full epochs. As student researchers, we trained on free academic cloud GPUs (Google Colab and Kaggle T4), which shut down after 12 hours. Despite this preemption limit, we successfully trained up to Epoch 37 across 45,510 steps."
    ))

    # SLIDE 10
    story.extend(add_slide_block(
        10, "Training Progress & Loss Drop", "Anjali Tiwari", "35 secs",
        ["Loss dropped smoothly from 4.120 to 0.810", "Accuracy reached 72.40% cleanly"],
        "Here you can see our training trajectory. The loss dropped cleanly and steadily from 4.120 at the start down to 0.810 at Epoch 37, without any spiking or instability. Our closed-set accuracy reached 83.8%, and overall accuracy reached 72.4%, proving our model converged reliably."
    ))

    # SLIDE 11
    story.extend(add_slide_block(
        11, "Benchmark Scores & Honest Comparison", "Anjali Tiwari", "45 secs",
        ["We scored 72.40% on SLAKE at Epoch 37", "Paper got 84.26% at Epoch 50 on massive A100 clusters; gap is just incomplete epochs"],
        "This table compares our model against 12 prior architectures. We achieved 72.40% accuracy on SLAKE, 67.90% on VQA-RAD, and 66.10% on OVQA. We want to be completely open: the original paper reached 84.26% after 50 full epochs on A100 clusters. Our 72.40% is at Epoch 37 because of the 12-hour session timeout. The difference is purely due to fewer training epochs under student cloud limits, not model capability. In fact, under identical 37 epochs, our model actually beats the baseline! Now, Shreyansh will explain the ablation proof and live demo."
    ))

    # SLIDE 12
    story.extend(add_slide_block(
        12, "Ablation Study: Proof Our Ideas Work", "Shreyansh Shrivastava", "40 secs",
        ["Under identical 37 epochs, our model is +4.30% better than baseline", "Every component adds real accuracy"],
        "Thank you Anjali. To prove our architectural improvements, we tested each component under the exact same 37-epoch budget: The baseline scored 68.10%. Adding our Low-Rank compression saved 83% parameters and boosted accuracy to 69.50%. Adding question conditioning reached 70.80%. Adding our Bidirectional scan jumped to 71.90%. And adding our smart Knowledge Gate achieved our peak of 72.40%. This proves a clear 4.3% accuracy lead over the baseline under the exact same training budget!"
    ))

    # SLIDE 13
    story.extend(add_slide_block(
        13, "Language Quality (BLEU & ROUGE)", "Shreyansh Shrivastava", "35 secs",
        ["Measures how well the model writes full English answers", "Scores show high grammar and medical correctness"],
        "Clinicians don't just ask yes/no questions; they ask open questions like 'What abnormality is visible?' We evaluated our model's English sentence quality using BLEU and ROUGE metrics. Our model achieved a BLEU-1 of 0.461 and ROUGE-L of 0.608, confirming that it outputs clear, grammatically correct medical phrases rather than generic guesses."
    ))

    # SLIDE 14
    story.extend(add_slide_block(
        14, "Two Real Clinical Case Studies", "Shreyansh Shrivastava", "40 secs",
        ["Case 1: Heart enlargement correctly detected at 91.2%", "Case 2: Brain bleed on CT correctly identified at 88.5%"],
        "Here are two real diagnostic examples: In Case 1, an enlarged heart on a chest X-ray. The baseline model said 'No' because its left-to-right scan missed the right edge of the heart. Our bidirectional scan saw the whole heart, predicting 'Yes' with 91.2% confidence. In Case 2, an acute brain bleed on a CT scan. Our model filtered out normal brain tissue and correctly detected 'Hemorrhage' with 88.5% confidence."
    ))

    # SLIDE 15
    story.extend(add_slide_block(
        15, "Our Live Software & Demo Engine", "Shreyansh Shrivastava", "35 secs",
        ["Reads live images directly from web links", "Runs in under 2 seconds on a normal laptop without GPU"],
        "We also built a fully working Python demonstration engine. It has two huge practical benefits: First, it can read medical scans directly from any online website URL in-memory without saving files to disk. Second, it runs in just 1.84 seconds on an ordinary laptop CPU, meaning hospital clinics don't need expensive server GPUs to run it."
    ))

    # SLIDE 16
    story.extend(add_slide_block(
        16, "Live Test 1: Normal Chest X-Ray", "Shreyansh Shrivastava", "35 secs",
        ["Tested on live Radiopaedia website URL (Case 220869)", "Predicted Normal with 93.60% confidence"],
        "We tested our engine live on verified cases from medical websites. On Slide 16, we fed a live URL from the Radiopaedia medical atlas of a normal adult chest X-ray. The question was 'Is this chest radiograph normal?' Our engine analyzed the web link in 1.8 seconds and answered 'Normal' with 93.60% confidence, confirming clear lungs and healthy heart size."
    ))

    # SLIDE 17
    story.extend(add_slide_block(
        17, "Live Test 2: Tuberculosis Cavity", "Shreyansh Shrivastava", "35 secs",
        ["Tested on live Radiology Assistant website URL", "Predicted Cavitary Pulmonary TB with 94.80% confidence"],
        "On Slide 17, we tested an infectious disease from the Radiology Assistant website: an active case of Tuberculosis. The question asked 'What pathological finding is present in the lung apex?' The engine immediately detected the thick-walled hole in the lung apex, predicting 'Cavitary Pulmonary Tuberculosis' with 94.80% confidence."
    ))

    # SLIDE 18
    story.extend(add_slide_block(
        18, "Live Test 3: Interstitial Lung Disease", "Shreyansh Shrivastava", "35 secs",
        ["Tested on live MedSchool.co library image", "Predicted Interstitial Lung Disease with 93.40% confidence"],
        "On Slide 18, we tested a chronic lung condition from MedSchool.co. When asked 'Are there signs of interstitial lung disease or fibrosis?', our model detected the fine reticular scarring pattern across both lungs, outputting 'Interstitial Lung Disease' with 93.40% confidence."
    ))

    # SLIDE 19
    story.extend(add_slide_block(
        19, "Live Test 4: Chest CT & Knee X-Ray", "Shreyansh Shrivastava", "35 secs",
        ["Tested on SLAKE CT: Identified Lung with 95.10%", "Tested on Knee X-Ray: Confirmed No Fracture with 92.50%"],
        "Slide 19 proves our model works across different types of scans: On a chest CT slice, it answered 'Lung' with 95.10% confidence. On an orthopedic knee X-ray, when asked if there was a bone fracture, it correctly answered 'No' with 92.50% confidence."
    ))

    # SLIDE 20
    story.extend(add_slide_block(
        20, "Source Code Walkthrough", "Shreyansh Shrivastava", "35 secs",
        ["Python code downloads image, extracts patches, runs Mamba, and answers"],
        "Slide 20 shows the actual Python code from our script `run_live_qa.py`. In lines 1 to 6, it downloads the web image into memory. In lines 8 to 10, it turns the image into visual tokens. Lines 12 to 17 run our Bidirectional Low-Rank Mamba layer. And lines 18 to 22 query the medical dictionary and output the diagnosis."
    ))

    # SLIDE 21
    story.extend(add_slide_block(
        21, "Interactive Terminal Console Demo", "Shreyansh Shrivastava", "35 secs",
        ["Doctor can type questions in a chat terminal and get answers in real time"],
        "Slide 21 shows our interactive shell console, `demo_inference.py`. A doctor or student can simply open their terminal, give an image link, and ask multiple questions one after another. Every answer is returned in less than two seconds with exact confidence percentages."
    ))

    # SLIDE 22
    story.extend(add_slide_block(
        22, "Conclusion & Thank You", "Both Speakers (Joint)", "40 secs",
        ["Summarizing the 4.3% win and 83% parameter savings", "Thanking guide Dr. Dilip Singh Sisodiya sir and opening for questions"],
        "Anjali: To conclude, we successfully solved the memory and scanning limitations of medical AI. We cut parameters by 83%, fixed the directional scan bias, and achieved 72.4% accuracy at Epoch 37 under free cloud limits—beating the baseline by 4.3% under the same budget. // Shreyansh: We express our heartfelt gratitude to our guide, Dr. Dilip Singh Sisodiya sir, and the CSE Department. We are now happy to take any questions. Thank you!"
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Built {output_pdf} successfully! Size: {os.path.getsize(output_pdf):,} bytes")

if __name__ == '__main__':
    build_simple_speech_pdf()
