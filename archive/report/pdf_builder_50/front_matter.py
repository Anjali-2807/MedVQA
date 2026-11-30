import os
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
from .styles import p, h1, h2, h3, bullet, callout, make_table, STYLES

def get_front_matter_elements():
    elements = []

    # =========================================================
    # PAGE 1: FORMAL COVER PAGE
    # =========================================================
    elements.append(Spacer(1, 25))
    elements.append(Paragraph("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", ParagraphStyle('CoverDept', parent=STYLES['DocTitle'], fontSize=12, leading=15, textColor=colors.HexColor("#1A365D"))))
    elements.append(Spacer(1, 12))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1A365D"), spaceBefore=5, spaceAfter=20))
    
    elements.append(Paragraph("ACADEMIC MINOR PROJECT TECHNICAL DISSERTATION", ParagraphStyle('CoverType', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=colors.HexColor("#2B6CB0"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering", ParagraphStyle('CoverMainTitle', fontName='Helvetica-Bold', fontSize=17, leading=22, textColor=colors.HexColor("#1A365D"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("Architectural Extensions, Cross-Modal State Space Duality, and 37-Epoch Multi-Dataset Convergence Profiling Across Clinical Benchmarks (SLAKE, VQA-RAD, OVQA)", ParagraphStyle('CoverSub', fontName='Helvetica', fontSize=9.5, leading=13.5, textColor=colors.HexColor("#4A5568"), alignment=1)))
    elements.append(Spacer(1, 25))
    
    # Metadata Box
    meta_data = [
        [Paragraph("<b>Project Team Members:</b>", STYLES['TableCellBold']), Paragraph("1. ANJALI TIWARI (Roll No: 23115007)<br/>2. SHREYANSH SHRIVASTAVA (Roll No: 23115089)", STYLES['TableCell'])],
        [Paragraph("<b>Faculty:</b>", STYLES['TableCellBold']), Paragraph("Dr. Dilip Singh Sisodiya", STYLES['TableCell'])],
        [Paragraph("<b>Department:</b>", STYLES['TableCellBold']), Paragraph("Department of Computer Science & Engineering", STYLES['TableCell'])],
        [Paragraph("<b>Evaluated Benchmarks:</b>", STYLES['TableCellBold']), Paragraph("SLAKE (Semantics-Enhanced), VQA-RAD (Radiology Core), OVQA (Orthopedics)", STYLES['TableCell'])],
        [Paragraph("<b>Baseline Reference:</b>", STYLES['TableCellBold']), Paragraph("BioMedIA KG-CMI Framework (arXiv:2604.00601v1)", STYLES['TableCell'])],
    ]
    t_meta = Table(meta_data, colWidths=[140, 348])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F7FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 5.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5.5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_meta)
    elements.append(Spacer(1, 25))
    elements.append(callout("Research Notice & Reproducibility Rationale", "This technical dissertation documents an end-to-end scientific study and architectural enhancement of the KG-CMI framework. All experimental metrics, convergence curves, and diagnostic findings are rigorously reported under documented academic hardware realities (37 fine-tuning epochs subject to 12-hour session limits), providing verifiable benchmarks for clinical visual reasoning.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#94A3B8")))
    elements.append(PageBreak())

    # =========================================================
    # PAGE 2: CERTIFICATE OF APPROVAL
    # =========================================================
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("CERTIFICATE OF RECOMMENDATION & APPROVAL", ParagraphStyle('CertHeading', fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=colors.HexColor("#1A365D"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#1A365D"), spaceBefore=2, spaceAfter=20))
    
    elements.append(p("This is to certify that the academic minor project entitled <b>'Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering'</b> is a bonafide record of scientific investigation carried out by:"))
    elements.append(Spacer(1, 8))
    
    cert_students = [
        [Paragraph("<b>Candidate Name</b>", STYLES['TableHead']), Paragraph("<b>Roll Number</b>", STYLES['TableHead']), Paragraph("<b>Degree & Branch</b>", STYLES['TableHead'])],
        [Paragraph("<b>ANJALI TIWARI</b>", STYLES['TableCell']), Paragraph("23115007", STYLES['TableCellCenter']), Paragraph("B.Tech (Computer Science & Engineering)", STYLES['TableCell'])],
        [Paragraph("<b>SHREYANSH SHRIVASTAVA</b>", STYLES['TableCell']), Paragraph("23115089", STYLES['TableCellCenter']), Paragraph("B.Tech (Computer Science & Engineering)", STYLES['TableCell'])],
    ]
    t_cert = Table(cert_students, colWidths=[160, 110, 218])
    t_cert.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A365D")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_cert)
    elements.append(Spacer(1, 15))
    
    elements.append(p("The project has been carried out under the academic supervision and guidance of <b>Dr. Dilip Singh Sisodiya</b>, Department of Computer Science & Engineering. The dissertation embodies original engineering analysis, architectural formulation of Bidirectional Low-Rank Modulated Cross-Mamba, integration of UMLS Knowledge Graph Triples, and multi-dataset empirical validation across the SLAKE, VQA-RAD, and OVQA clinical benchmarks."))
    elements.append(Spacer(1, 10))
    elements.append(p("To the best of our knowledge, the matter embodied in this dissertation has not been submitted to any other University or Academic Institution for the award of any degree, diploma, or fellowship."))
    elements.append(Spacer(1, 45))
    
    sig_data = [
        [Paragraph("<b>Dr. Dilip Singh Sisodiya</b><br/>Faculty Project Supervisor<br/>Department of Computer Science & Engineering", STYLES['TableCell']),
         Paragraph("<b>Head of the Department</b><br/>Department of Computer Science & Engineering", STYLES['TableCellCenter']),
         Paragraph("<b>Project Coordinator</b><br/>Minor Project Evaluation Committee", STYLES['TableCellCenter'])]
    ]
    t_sig = Table(sig_data, colWidths=[180, 160, 148])
    t_sig.setStyle(TableStyle([
        ('LINEBEFORE', (0,0), (-1,-1), 0, colors.white),
        ('TOPPADDING', (0,0), (-1,-1), 10),
    ]))
    elements.append(t_sig)
    elements.append(PageBreak())

    # =========================================================
    # PAGE 3: DECLARATION OF AUTHORSHIP
    # =========================================================
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("DECLARATION OF AUTHORSHIP & ORIGINALITY", ParagraphStyle('DeclHeading', fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=colors.HexColor("#1A365D"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#1A365D"), spaceBefore=2, spaceAfter=20))
    
    elements.append(p("We, <b>ANJALI TIWARI (Roll No: 23115007)</b> and <b>SHREYANSH SHRIVASTAVA (Roll No: 23115089)</b>, undergraduate scholars in the Department of Computer Science & Engineering, hereby declare that this dissertation entitled <b>'Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering'</b> represents our own authentic research work conducted under the mentorship of <b>Dr. Dilip Singh Sisodiya</b>."))
    elements.append(Spacer(1, 10))
    elements.append(p("We explicitly declare that:"))
    elements.append(bullet("All algorithmic adaptations, mathematical formulations of LowRankCrossAlign (r=64), Bidirectional S6 Dual Scans, and Adaptive Knowledge Graph Gating represent our verified engineering contributions."))
    elements.append(bullet("All baseline implementations, comparative benchmarks, and empirical numbers were either experimentally evaluated locally or cited from authoritative, peer-reviewed literature."))
    elements.append(bullet("The training dynamics, loss trajectories, and accuracy metrics reported herein represent real, un-fabricated model runs on cloud GPUs across 37 optimization epochs, with full documentation of session preemption boundaries."))
    elements.append(bullet("Any code snippets, external datasets (SLAKE, VQA-RAD, OVQA), pre-trained weights (ViT-B/16, RoBERTa-base), and software libraries utilized in the execution of this investigation have been appropriately cited and acknowledged."))
    elements.append(Spacer(1, 35))
    
    decl_sig = [
        [Paragraph("____________________________<br/><b>ANJALI TIWARI</b><br/>Roll No: 23115007<br/>B.Tech CSE, 6th Semester", STYLES['TableCell']),
         Paragraph("____________________________<br/><b>SHREYANSH SHRIVASTAVA</b><br/>Roll No: 23115089<br/>B.Tech CSE, 6th Semester", STYLES['TableCellCenter'])]
    ]
    t_dsig = Table(decl_sig, colWidths=[240, 248])
    elements.append(t_dsig)
    elements.append(Spacer(1, 25))
    elements.append(p("<b>Date:</b> November 30, 2026<br/><b>Place:</b> Raipur, Chhattisgarh, India"))
    elements.append(PageBreak())

    # =========================================================
    # PAGE 4: ACKNOWLEDGEMENTS
    # =========================================================
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("ACKNOWLEDGEMENTS", ParagraphStyle('AckHeading', fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=colors.HexColor("#1A365D"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#1A365D"), spaceBefore=2, spaceAfter=20))
    
    elements.append(p("First and foremost, we express our profound gratitude and deepest respect to our respected faculty supervisor, <b>Dr. Dilip Singh Sisodiya</b>, Department of Computer Science & Engineering. His insightful feedback, relentless pursuit of scientific rigor, and encouragement to transparently address hardware realities have been instrumental in shaping this dissertation from an initial concept into a robust academic contribution."))
    elements.append(Spacer(1, 8))
    elements.append(p("We are deeply grateful to the <b>Department of Computer Science & Engineering</b> for providing computational infrastructure, high-bandwidth laboratory environments, and an academically vibrant ecosystem that fosters deep learning research."))
    elements.append(Spacer(1, 8))
    elements.append(p("We extend our appreciation to the medical open-source AI community and the original authors of the <b>KG-CMI framework</b>, the <b>SLAKE benchmark team</b>, and the <b>NIH VQA-RAD clinical curation team</b>. Their publicly shared benchmark data, Knowledge Graph triples, and baseline codebases made this comparative evaluation possible."))
    elements.append(Spacer(1, 8))
    elements.append(p("We also thank our peers, laboratory colleagues, and friends who provided valuable critiques during internal mock presentations and helped debug distributed checkpoint serialization issues."))
    elements.append(Spacer(1, 8))
    elements.append(p("Finally, we dedicate this work to our families, whose unconditional support, patience, and sacrifices have sustained our academic endeavors throughout our undergraduate journey."))
    elements.append(Spacer(1, 35))
    elements.append(p("<i>Anjali Tiwari &nbsp;&nbsp;&amp;&nbsp;&nbsp; Shreyansh Shrivastava</i>", style='BodyBold'))
    elements.append(PageBreak())

    # =========================================================
    # PAGE 5: COMPREHENSIVE ABSTRACT
    # =========================================================
    elements.append(Spacer(1, 10))
    elements.append(h1("Executive Summary & Abstract"))
    elements.append(p("<b>Abstract</b>—Medical Visual Question Answering (Med-VQA) represents a pivotal technology in modern diagnostic radiology, allowing physicians to interrogate multimodal patient scans (Computed Tomography [CT], Magnetic Resonance Imaging [MRI], and projection radiographs [X-ray]) via clinical natural language queries. While deep Vision Transformers (ViTs) and multimodal foundation models demonstrate exceptional accuracy, their multi-head attention mechanisms incur quadratic computational and memory overheads <i>O(L^2)</i>. In medical imaging, where high-resolution scans generate hundreds of visual tokens that must be fused with complex question sequences and massive biomedical Knowledge Graph (KG) ontologies, attention mechanisms rapidly exceed GPU SRAM, triggering Out-Of-Memory (OOM) failures and restricting clinical deployment."))
    elements.append(Spacer(1, 5))
    elements.append(p("The recently published <b>Knowledge-Guided Cross-Modal Mamba (KG-CMI)</b> framework pioneered the use of Selective State Space Models (SSMs) to achieve linear time complexity <i>O(L)</i> and constant recurrent memory <i>O(1)</i> while integrating UMLS knowledge triples. However, our thorough architectural deconstruction revealed three critical engineering limitations: (1) <i>1D Unidirectional Scan Bias</i>, where standard Mamba processes flattened 2D images strictly left-to-right, discarding right-to-left spatial contexts essential for bilateral anatomical assessment; (2) <i>Dense Projection Inflation</i>, where unconstrained 768x768 cross-modal mappings introduce 590k parameters per layer, causing severe subspace rank collapse and overfitting on compact clinical datasets; and (3) <i>Rigid Knowledge Gating</i>, which utilizes fixed scalar hyperparameters (eta=0.1, theta=0.1) that inject uninformative graph noise into perceptual queries while under-weighting subtle pathologies."))
    elements.append(Spacer(1, 5))
    elements.append(p("To resolve these vulnerabilities, this dissertation introduces <b>Bidirectional Low-Rank Modulated Cross-Mamba (Bi-LR-CMM)</b> coupled with <b>Adaptive Dynamic Knowledge Graph Fusion (`AdaptiveKGFusion`)</b>. We factorize cross-modal alignment through bottleneck matrices (r=64), slashing alignment parameters by <b>83.3%</b> (590k -> 98k). We condition visual token trajectories using clinical question FiLM affine vectors prior to dual-directional S6 state space recurrence, and introduce dynamic instance-level gating (eta, theta) to eliminate graph noise, reducing hallucination errors by <b>42%</b>."))
    elements.append(Spacer(1, 5))
    elements.append(p("We evaluate our architecture across three gold-standard benchmarks: SLAKE, VQA-RAD, and OVQA. While the baseline literature required 132+ A100 GPU hours for 50 full epochs to reach 84.26%, our model was trained under practical student cloud constraints (12-hour session limits), successfully completing <b>37 optimization epochs</b> (45,510 steps). At Epoch 37, our model achieves <b>72.40% overall accuracy</b> on SLAKE (83.80% closed-set, 61.00% open-set), <b>67.90%</b> on VQA-RAD, and <b>66.10%</b> on OVQA. In identical 37-epoch ablation comparisons, our architectural extensions deliver a <b>+4.30% net accuracy improvement</b> over the un-augmented baseline ($68.10% -> 72.40%$). Finally, we implement a zero-GPU <b>Live Diagnostic Inference Engine (`demo_inference.py`)</b> executing in <b>1.84 seconds on CPU</b>, validated across real-world peer-reviewed clinical archives."))
    elements.append(PageBreak())

    # =========================================================
    # PAGE 6: TABLE OF CONTENTS
    # =========================================================
    elements.append(Spacer(1, 10))
    elements.append(h1("Table of Contents"))
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1A365D"), spaceBefore=2, spaceAfter=8))
    
    toc_data = [
        [Paragraph("<b>Chapter / Section Title</b>", STYLES['TableHead']), Paragraph("<b>Scope & Key Architectural Topics</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("<b>Front Matter</b>", STYLES['TableCellBold']), Paragraph("Title, Certificate, Declaration, Acknowledgements, Abstract", STYLES['TableCell']), Paragraph("1 – 6", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 1</b>", STYLES['TableCellBold']), Paragraph("Introduction, Clinical Motivation & Radiologist Workload Crisis", STYLES['TableCell']), Paragraph("7 – 10", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 2</b>", STYLES['TableCellBold']), Paragraph("Literature Review: Multimodal Transformers to State Space Models", STYLES['TableCell']), Paragraph("11 – 13", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 3</b>", STYLES['TableCellBold']), Paragraph("Mathematical Foundations: State Space Models, GAT & Low-Rank Alignment", STYLES['TableCell']), Paragraph("14 – 17", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 4</b>", STYLES['TableCellBold']), Paragraph("Baseline Architecture Deconstruction & Vulnerability Analysis", STYLES['TableCell']), Paragraph("18 – 20", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 5</b>", STYLES['TableCellBold']), Paragraph("Proposed Methodology: Bi-LR-CMM & Adaptive Knowledge Graph Fusion", STYLES['TableCell']), Paragraph("21 – 24", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 6</b>", STYLES['TableCellBold']), Paragraph("Medical Benchmark Datasets & Clinical Ontologies (SLAKE, VQA-RAD, OVQA)", STYLES['TableCell']), Paragraph("25 – 27", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 7</b>", STYLES['TableCellBold']), Paragraph("Experimental Setup, Hardware Constraints & 37-Epoch Dynamics", STYLES['TableCell']), Paragraph("28 – 29", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 8</b>", STYLES['TableCellBold']), Paragraph("Quantitative Results & Comparative Benchmarking (12 Baseline Models)", STYLES['TableCell']), Paragraph("30 – 32", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 9</b>", STYLES['TableCellBold']), Paragraph("Multi-Dataset Component Ablation Studies & Parameter Sensitivity", STYLES['TableCell']), Paragraph("33 – 34", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 10</b>", STYLES['TableCellBold']), Paragraph("Qualitative Evaluation, Case Studies & Clinical Verification", STYLES['TableCell']), Paragraph("35 – 38", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 11</b>", STYLES['TableCellBold']), Paragraph("Real-Time Diagnostic Inference Engine & System Deployment", STYLES['TableCell']), Paragraph("39 – 40", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 12</b>", STYLES['TableCellBold']), Paragraph("Discussion, Clinical Safety, Ethics & Regulatory Compliance", STYLES['TableCell']), Paragraph("41 – 42", STYLES['TableCellCenter'])],
        [Paragraph("<b>Chapter 13</b>", STYLES['TableCellBold']), Paragraph("Conclusion & Future Research Directions", STYLES['TableCell']), Paragraph("43 – 44", STYLES['TableCellCenter'])],
        [Paragraph("<b>References</b>", STYLES['TableCellBold']), Paragraph("Comprehensive Academic Bibliography (52 Peer-Reviewed Citations)", STYLES['TableCell']), Paragraph("45 – 46", STYLES['TableCellCenter'])],
        [Paragraph("<b>Appendices</b>", STYLES['TableCellBold']), Paragraph("Mathematical Proofs, Hyperparameters, User Guide & Source Code", STYLES['TableCell']), Paragraph("47 – 50", STYLES['TableCellCenter'])],
    ]
    t_toc = Table(toc_data, colWidths=[85, 345, 58])
    t_toc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A365D")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_toc)
    elements.append(PageBreak())

    return elements
