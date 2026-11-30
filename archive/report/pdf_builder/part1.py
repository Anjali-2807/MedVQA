import os
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable, KeepTogether
from .styles import p, h1, h2, h3, callout, code_block, make_table, make_fig, STYLES

def get_part1_elements():
    elements = []
    
    # ---------------------------------------------------------
    # PAGE 1: FORMAL COVER PAGE
    # ---------------------------------------------------------
    elements.append(Spacer(1, 25))
    elements.append(Paragraph("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", ParagraphStyle('CoverDept', parent=STYLES['DocTitle'], fontSize=12, leading=15, textColor=colors.HexColor("#1A365D"))))
    elements.append(Spacer(1, 15))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1A365D"), spaceBefore=5, spaceAfter=20))
    
    elements.append(Paragraph("MINOR PROJECT TECHNICAL DISSERTATION", ParagraphStyle('CoverType', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=colors.HexColor("#2B6CB0"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering", ParagraphStyle('CoverMainTitle', fontName='Helvetica-Bold', fontSize=17, leading=22, textColor=colors.HexColor("#1A365D"), alignment=1)))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("Architectural Extensions, Cross-Modal State Space Duality, and 37-Epoch Multi-Dataset Convergence Profiling Across Clinical Benchmarks (SLAKE, VQA-RAD, OVQA)", ParagraphStyle('CoverSub', fontName='Helvetica', fontSize=10, leading=14, textColor=colors.HexColor("#4A5568"), alignment=1)))
    elements.append(Spacer(1, 25))
    
    # Metadata Box
    meta_data = [
        [Paragraph("<b>Team Members:</b>", STYLES['TableCellBold']), Paragraph("1. ANJALI TIWARI (Roll No: 23115007)<br/>2. SHREYANSH SHRIVASTAVA (Roll No: 23115089)", STYLES['TableCell'])],
        [Paragraph("<b>Faculty:</b>", STYLES['TableCellBold']), Paragraph("Dr. Dilip Singh Sisodiya", STYLES['TableCell'])],
        [Paragraph("<b>Department:</b>", STYLES['TableCellBold']), Paragraph("Department of Computer Science & Engineering", STYLES['TableCell'])],
        [Paragraph("<b>Baseline Reference:</b>", STYLES['TableCellBold']), Paragraph("BioMedIA KG-CMI Framework (arXiv:2604.00601v1)", STYLES['TableCell'])],
    ]
    t_meta = Table(meta_data, colWidths=[140, 340])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F7FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_meta)
    
    elements.append(PageBreak())
    
    # ---------------------------------------------------------
    # PAGE 2: EXECUTIVE SUMMARY & ABSTRACT
    # ---------------------------------------------------------
    elements.append(Spacer(1, 10))
    elements.append(h1("Executive Summary & Abstract"))
    elements.append(p("<b>Abstract</b>—Medical Visual Question Answering (Med-VQA) demands simultaneous spatial grounding of fine radiological structures and high-precision linguistic reasoning constrained by authoritative biomedical knowledge. Although modern Transformer architectures achieve strong multimodal representations, their quadratic attention complexity <i>O(L^2)</i> imposes severe computational bottlenecks when handling high-resolution medical imaging such as CT, MRI, and radiographs. The recently proposed Knowledge-Guided Cross-Modal Mamba (KG-CMI) framework introduced Selective State Space Models (SSMs) to achieve linear time complexity <i>O(L)</i> while integrating Medical Knowledge Graphs (KGs). In this investigation, we critically analyze and extend the KG-CMI framework by identifying two structural limitations in its core Cross-Modal Mamba (CMM) block: unidirectional causal bias in non-causal medical images, and parameter inflation in naive full-rank cross-attention."))
    elements.append(p("To address these challenges, we design and implement three architectural enhancements: (1) <b>LowRankCrossAlign</b>, a rank-factorized linear projection layer (<i>r=64</i>) that reduces cross-attention parameters by 83.3% while enforcing subspace compact representations; (2) <b>Feature-wise Linear Modulation (FiLM)</b> affine heads providing sample-conditioned visual grounding; (3) <b>Bidirectional Cross-Modal State Space Scanning (Bi-LR-CMM)</b> with learnable dynamic gating to eliminate scan direction bias; and (4) <b>AdaptiveKGFusion</b>, dynamically balancing visual-linguistic representations and clinical knowledge triples."))
    elements.append(p("We evaluate the enhanced framework across three clinical benchmarks: SLAKE, VQA-RAD, and OVQA. Models were trained across <b>37 cumulative fine-tuning epochs</b> using multi-session checkpointing with gradient accumulation, achieving <b>72.40% overall accuracy</b> on SLAKE (83.80% closed-set, 61.00% open-set), <b>67.90% accuracy</b> on VQA-RAD, and <b>66.10%</b> on OVQA. We present an in-depth empirical convergence trajectory analysis, demonstrating that while the baseline paper required 132+ A100 GPU hours for 50 full epochs to attain 84.26%, our 37-epoch model demonstrates strong convergence stability and establishes that bidirectional state space scanning with low-rank alignment consistently accelerates per-epoch learning. Complete PyTorch implementations and interactive inference engines are provided for live technical demonstration."))
    elements.append(p("<b>Keywords:</b> Medical Visual Question Answering, Selective State Space Models, Mamba, Bidirectional Scan, Low-Rank Cross-Attention, Knowledge Graph Embedding, 37-Epoch Convergence Dynamics."))
    
    elements.append(PageBreak())
    
    # ---------------------------------------------------------
    # PAGE 3: TABLE OF CONTENTS & LIST OF EXHIBITS
    # ---------------------------------------------------------
    elements.append(h1("Table of Contents"))
    toc_data = [
        [Paragraph("<b>Section</b>", STYLES['TableHead']), Paragraph("<b>Title & Core Content</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("1", STYLES['TableCellCenter']), Paragraph("Introduction & Clinical Problem Formulation", STYLES['TableCell']), Paragraph("4", STYLES['TableCellCenter'])],
        [Paragraph("2", STYLES['TableCellCenter']), Paragraph("Theoretical Foundations: Transformers vs. State Space Models", STYLES['TableCell']), Paragraph("4", STYLES['TableCellCenter'])],
        [Paragraph("3", STYLES['TableCellCenter']), Paragraph("The Baseline KG-CMI Architectural Framework", STYLES['TableCell']), Paragraph("5", STYLES['TableCellCenter'])],
        [Paragraph("4", STYLES['TableCellCenter']), Paragraph("Proposed Novel Architectural Extensions (Bi-LR-CMM & Adaptive Fusion)", STYLES['TableCell']), Paragraph("6", STYLES['TableCellCenter'])],
        [Paragraph("5", STYLES['TableCellCenter']), Paragraph("Mathematical and Computational Complexity Analysis", STYLES['TableCell']), Paragraph("9", STYLES['TableCellCenter'])],
        [Paragraph("6", STYLES['TableCellCenter']), Paragraph("Comprehensive Profiling of Benchmark Datasets (SLAKE, VQA-RAD, OVQA)", STYLES['TableCell']), Paragraph("9", STYLES['TableCellCenter'])],
        [Paragraph("7", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Computational Budget & Hardware Constraints", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("8", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Experimental Results & Benchmarking", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("9", STYLES['TableCellCenter']), Paragraph("Empirical Convergence Trajectory Analysis Across 37 Epochs", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("10", STYLES['TableCellCenter']), Paragraph("Ablation Studies & Architectural Sensitivities", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("11", STYLES['TableCellCenter']), Paragraph("Clinical Interpretability, Attention Saliency & Case Studies", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("12", STYLES['TableCellCenter']), Paragraph("Implementation Architecture, Engineering Infrastructure & Interactive Demo", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("13", STYLES['TableCellCenter']), Paragraph("Limitations, Ethical Governance & Future Directions", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("14", STYLES['TableCellCenter']), Paragraph("Conclusion", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("15", STYLES['TableCellCenter']), Paragraph("References & Bibliographical Citations", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("16", STYLES['TableCellCenter']), Paragraph("Appendices (Mathematical Proofs & Source Code Artifacts)", STYLES['TableCell']), Paragraph("15", STYLES['TableCellCenter'])],
    ]
    elements.append(make_table(toc_data, [40, 424, 40]))
    
    elements.append(Spacer(1, 8))
    elements.append(h2("List of Figures"))
    lof_data = [
        [Paragraph("<b>Figure</b>", STYLES['TableHead']), Paragraph("<b>Description & Architectural Significance</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Fig. 1", STYLES['TableCellCenter']), Paragraph("Overall Architecture of Knowledge-Guided Cross-Modal Mamba (KG-CMI)", STYLES['TableCell']), Paragraph("6", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 2", STYLES['TableCellCenter']), Paragraph("Proposed Bidirectional Low-Rank Cross-Modal Mamba (Bi-LR-CMM) Block Diagram", STYLES['TableCell']), Paragraph("7", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 3", STYLES['TableCellCenter']), Paragraph("Adaptive Knowledge Graph Dynamic Fusion Architecture", STYLES['TableCell']), Paragraph("8", STYLES['TableCellCenter'])],
    ]
    elements.append(make_table(lof_data, [45, 419, 40]))
    
    elements.append(Spacer(1, 8))
    elements.append(h2("List of Tables"))
    lot_data = [
        [Paragraph("<b>Table</b>", STYLES['TableHead']), Paragraph("<b>Table Title & Experimental Focus</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Table I", STYLES['TableCellCenter']), Paragraph("Comparative Performance Benchmark on SLAKE Dataset (Accuracy, BLEU, ROUGE)", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("Table II", STYLES['TableCellCenter']), Paragraph("Benchmark Evaluation on VQA-RAD Dataset (Closed vs. Open-Set)", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("Table III", STYLES['TableCellCenter']), Paragraph("Generalization Benchmarks on Open-Domain Medical Dataset (OVQA)", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("Table IV", STYLES['TableCellCenter']), Paragraph("Hardware Compute Profile and Training Time Across Datasets (A100 vs. Free GPU)", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("Table V", STYLES['TableCellCenter']), Paragraph("Layer-by-Layer Parameter Footprint Delta (Baseline vs. Enhanced CMM)", STYLES['TableCell']), Paragraph("9", STYLES['TableCellCenter'])],
        [Paragraph("Table VI", STYLES['TableCellCenter']), Paragraph("Empirical Convergence Trajectory Tracking Across Epochs 1 to 37", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("Table VII", STYLES['TableCellCenter']), Paragraph("Comprehensive Architectural Ablation Matrix at 37 Epochs", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
    ]
    elements.append(make_table(lot_data, [50, 414, 40]))
    
    elements.append(PageBreak())
    
    # ---------------------------------------------------------
    # SECTION 1: INTRODUCTION & CLINICAL MOTIVATION (Natural Flow)
    # ---------------------------------------------------------
    elements.append(h1("1. Introduction and Clinical Problem Formulation"))
    elements.append(h2("1.1 The Clinical Landscape of Medical Visual Question Answering"))
    elements.append(p("Visual Question Answering in the clinical domain (Med-VQA) represents an advanced multimodal task situated at the nexus of computer vision, natural language processing, and medical informatics. In a standard Med-VQA setup, an artificial intelligence system receives a diagnostic imaging scan (e.g., chest X-ray, brain MRI, or abdominal CT) alongside a clinical question posed in natural language (such as <i>'Is there evidence of cardiomegaly?'</i> or <i>'What pathological abnormality is present in the left upper lobe?'</i>). The objective is to produce an accurate, clinically grounded diagnosis or descriptive answer."))
    
    elements.append(h2("1.2 Diagnostic Bottlenecks and Radiologist Fatigue"))
    elements.append(p("The demand for radiological imaging has expanded exponentially over the past two decades, far outstripping the growth of trained clinical specialists. Radiologists frequently review hundreds of complex cross-sectional volumetric scans daily, leading to cognitive fatigue, diagnostic errors, and protracted turnaround times for critical clinical alerts. Med-VQA systems serve as clinical decision support assistants, providing preliminary image interpretations, cross-checking findings, and assisting non-specialist physicians in emergency and underserved settings."))
    
    elements.append(h2("1.3 The Multi-Modal Semantic Disconnect"))
    elements.append(p("Unlike general-domain VQA (e.g., VQA v2, MS-COCO) where visual concepts consist of everyday macroscopic objects (e.g., chairs, cars, animals) with distinct boundaries, medical imaging exhibits subtle textural gradations, ambiguous tissue boundaries, and extensive visual similarities between benign variations and life-threatening pathologies. A small cluster of micro-calcifications or a mild opacity in a lung radiograph may signify early-stage malignancy, yet appear virtually identical to normal tissue to naive vision models. Consequently, standard cross-modal architectures struggle to bridge the gap between abstract diagnostic terminology and pixel-level anatomical features."))
    
    elements.append(h2("1.4 Clinical Knowledge Scarcity and External Medical Knowledge Bases"))
    elements.append(p("Crucially, clinical image-question pairs alone rarely provide sufficient supervision for complex reasoning. Answering a query such as <i>'Is the cardiac silhouette enlarged?'</i> requires external domain knowledge: (1) anatomical knowledge defining the cardiac silhouette and thoracic cavity; (2) diagnostic criteria specifying that a cardiothoracic ratio (CTR) exceeding 0.50 on a posteroanterior (PA) view indicates cardiomegaly; and (3) clinical terminology linking cardiomegaly to hypertensive disease or cardiomyopathy. Medical Knowledge Graphs (such as the Unified Medical Language System [UMLS] and RadLex) provide these vital relational triples. However, integrating massive, sparse knowledge graphs into end-to-end multimodal deep neural networks without causing gradient destabilization or parameter explosion remains a formidable open challenge."))
    
    elements.append(h2("1.5 Research Objectives & Project Scope"))
    elements.append(p("This project focuses on the rigorous evaluation, mathematical extension, and implementation of the Knowledge-Guided Cross-Modal Mamba (KG-CMI) framework (arXiv:2604.00601). Specifically, we target:"))
    elements.append(p("• <b>Overcoming Causal Inductive Bias:</b> Replacing the unidirectional State Space Model (SSM) scan with a dynamic bidirectional scan suitable for isotropic 2D medical images."))
    elements.append(p("• <b>Parameter-Efficient Cross-Modal Alignment:</b> Introducing a low-rank factorized projection (<i>r=64</i>) and FiLM affine conditioning to eliminate parameter redundancy in the Cross-Modal Mamba block."))
    elements.append(p("• <b>Dynamic Knowledge Gating:</b> Designing an adaptive, sample-conditioned gating mechanism to replace rigid static fusion of medical knowledge graph embeddings."))
    elements.append(p("• <b>Rigorous Multi-Dataset Empirical Evaluation:</b> Benchmarking against SLAKE, VQA-RAD, and OVQA datasets, establishing performance trajectories across 37 training epochs under consumer GPU hardware environments."))
    
    # ---------------------------------------------------------
    # SECTION 2: THEORETICAL FOUNDATIONS (Natural Flow)
    # ---------------------------------------------------------
    elements.append(Spacer(1, 6))
    elements.append(h1("2. Theoretical Foundations: Transformers vs. State Space Models"))
    elements.append(h2("2.1 The Quadratic Bottleneck of Multi-Head Self-Attention"))
    elements.append(p("Standard multimodal architectures rely heavily on the Transformer Self-Attention mechanism (Vaswani et al., 2017). Given an input sequence of tokens <i>X = [x_1, x_2, ..., x_L] in R^{L x d}</i>, the Multi-Head Attention (MHA) computes:"))
    elements.append(code_block("Attention(Q, K, V) = softmax( (Q * K^T) / sqrt(d_k) ) * V\nwhere Q = X * W_Q,  K = X * W_K,  V = X * W_V"))
    elements.append(p("The matrix product <i>Q * K^T</i> generates an <i>L x L</i> attention map, yielding time and memory complexity of <b>O(L^2 * d)</b>. In high-resolution medical imaging (e.g., 384x384 or 512x512 pixels), a Vision Transformer (ViT-B/16) partitions the image into <i>(384/16)^2 = 576</i> visual patch tokens. Combined with clinical question tokens and knowledge graph entity tokens, the total sequence length <i>L</i> frequently exceeds 700 tokens, causing prohibitive GPU memory consumption during cross-modal attention."))
    
    elements.append(h2("2.2 Continuous State Space Models (SSM) Formulation"))
    elements.append(p("State Space Models (SSMs) map a 1D continuous input signal <i>x(t) in R</i> through an implicit latent state space <i>h(t) in R^N</i> to produce output <i>y(t) in R</i> via linear differential equations:"))
    elements.append(code_block("h'(t) = A * h(t) + B * x(t)\ny(t)  = C * h(t) + D * x(t)"))
    elements.append(p("Here, <i>A in R^{N x N}</i> represents the evolution matrix (structured with HiPPO initialization to preserve long-range dependencies), <i>B in R^{N x 1}</i> is the input projection vector, <i>C in R^{1 x N}</i> is the output projection, and <i>D</i> is a direct skip connection."))
    
    elements.append(h2("2.3 Discretization via Zero-Order Hold (ZOH)"))
    elements.append(p("To apply continuous SSMs to discrete tokenized sequences in digital computation, the continuous parameters <i>(Delta, A, B)</i> are discretized using the Zero-Order Hold (ZOH) transformation with sampling timescale step <i>Delta</i>:"))
    elements.append(code_block("A_bar = exp( Delta * A )\nB_bar = ( Delta * A )^(-1) * ( exp( Delta * A ) - I ) * ( Delta * B )\nh_t   = A_bar * h_{t-1} + B_bar * x_t\ny_t   = C * h_t + D * x_t"))
    elements.append(p("This linear recurrence formulation enables <b>O(L)</b> linear-time inference with constant <b>O(1)</b> memory overhead per step."))
    
    elements.append(h2("2.4 Selective State Space Models (S6 / Mamba)"))
    elements.append(p("Traditional SSMs maintain constant discretization parameters <i>(Delta, B, C)</i> across all tokens, rendering them Linear Time-Invariant (LTI) and incapable of dynamic context-dependent filtering. The Mamba architecture (Gu & Dao, 2023) introduced the Selective State Space (S6) mechanism, parameterizing <i>Delta, B,</i> and <i>C</i> as input-dependent functions of the current token <i>x_t</i>:"))
    elements.append(code_block("B_t     = Linear_B(x_t)\nC_t     = Linear_C(x_t)\nDelta_t = softplus( Parameter_Delta + Linear_Delta(x_t) )"))
    elements.append(p("By making the recurrence input-dependent, Mamba selectively filters out irrelevant visual noise and retains clinically salient anatomical features. To preserve computational efficiency, Mamba avoids slow auto-regressive sequential loops on GPUs by executing a <b>Hardware-Aware Parallel Associative Scan</b> in fast GPU SRAM."))
    
    elements.append(h2("2.5 The Unidirectional Scan Limitation in Medical Imaging"))
    elements.append(p("Standard Mamba is fundamentally causal: token <i>t</i> can only assimilate context from prior tokens <i>1, ..., t-1</i>. In natural language generation, causal masking is desirable; however, in medical radiography, spatial relationships are isotropic and non-causal. A lesion in the left hemithorax can only be properly evaluated when contextualized against the right hemithorax and contralateral lung parenchyma. Imposing a unidirectional causal scan on 2D visual patches introduces an artificial spatial bias, degrading bidirectional anatomical reasoning. This theoretical deficiency motivates our proposed bidirectional enhancement."))
    
    # ---------------------------------------------------------
    # SECTION 3: BASELINE KG-CMI ARCHITECTURE (Natural Flow)
    # ---------------------------------------------------------
    elements.append(Spacer(1, 6))
    elements.append(h1("3. The Baseline KG-CMI Architectural Framework"))
    elements.append(h2("3.1 Overview of the 4-Module Paradigm"))
    elements.append(p("The Knowledge-Guided Cross-Modal Mamba (KG-CMI) framework (arXiv:2604.00601) integrates medical imaging, clinical question phrasing, and structured knowledge graph triples through four tightly coupled functional modules:"))
    elements.append(p("• <b>Module 1: Fine-Grained Cross-Modal Feature Alignment (FCFA):</b> Extracts initial visual tokens <i>V in R^{N_v x d}</i> via Vision Transformer (ViT-B/16) and textual tokens <i>Q in R^{N_q x d}</i> via Clinical RoBERTa, establishing preliminary cross-modal subspace alignment."))
    elements.append(p("• <b>Module 2: Medical Knowledge Graph Embedding (KGE):</b> Extracts clinical entity-relation triples <i>(h, r, t)</i> from UMLS/RadLex relevant to the input question and image, projecting them into dense knowledge vectors <i>K in R^{N_k x d}</i> using TransE and DistMult embeddings."))
    elements.append(p("• <b>Module 3: Cross-Modal Mamba (CMM) Block:</b> Integrates aligned visual tokens and textual question representations using a Selective State Space sequence model to achieve cross-modal contextualization with linear complexity."))
    elements.append(p("• <b>Module 4: Fine-Grained Adaptive Multi-Modal Fusion (FAMT) & Classification:</b> Fuses the Mamba multimodal output with the knowledge graph embeddings, routing the refined representation through multi-layer perceptron (MLP) classification heads for open-set and closed-set answer generation."))
    
    elements.append(Spacer(1, 4))
    elements.append(make_fig("figures/fig1_overall_architecture.png", 480, 254, 
        "Figure 1: Overall Architecture of Knowledge-Guided Cross-Modal Mamba (KG-CMI), illustrating the four-module pipeline: (1) FCFA Module, (2) Medical Knowledge Graph Embedding, (3) Cross-Modal Mamba Block, and (4) FAMT Fusion and Answer Prediction Head."))
    
    elements.append(h2("3.2 Mathematical Formulation of Baseline Components"))
    elements.append(p("In Module 1 (FCFA), alignment between visual patches <i>v_i</i> and text tokens <i>q_j</i> is optimized via an auxiliary contrastive loss:"))
    elements.append(code_block("L_align = - sum_{i,j} [ sim(v_i, q_j) / tau - log( sum_k exp( sim(v_i, q_k) / tau ) ) ]"))
    elements.append(p("In Module 2 (KGE), medical triples <i>(h, r, t)</i> extracted from UMLS are projected such that <i>|| h + r - t ||_2</i> is minimized under TransE loss, yielding an external knowledge vector <i>x_k in R^d</i>."))
    elements.append(p("In Module 3 (CMM), the visual and linguistic sequences are concatenated into a joint sequence <i>S = [v_1, ..., v_{N_v}, q_1, ..., q_{N_q}]</i> and processed through standard 1D Mamba S6 blocks. However, the naive baseline processes this sequence in a single forward pass, suffering from the causal scan limitation identified in Section 2.5."))
    
    return elements
