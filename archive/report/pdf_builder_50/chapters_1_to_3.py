import os
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
from .styles import p, h1, h2, h3, bullet, callout, make_table, chapter_header, code_block, STYLES

def get_chapters_1_to_3_elements():
    elements = []

    # =========================================================================
    # CHAPTER 1: INTRODUCTION, CLINICAL MOTIVATION & PROBLEM FORMULATION
    # =========================================================================
    elements.extend(chapter_header("1", "Introduction, Clinical Motivation & Problem Formulation"))
    
    elements.append(h1("1.1 The Global Radiologist Workload Crisis & Cognitive Diagnostic Fatigue"))
    elements.append(p("Modern clinical diagnostic healthcare is undergoing an unprecedented operational crisis. Over the past decade, the worldwide volume of diagnostic imaging examinations—encompassing high-resolution Digital Radiography (X-ray), Computed Tomography (CT), Magnetic Resonance Imaging (MRI), Positron Emission Tomography (PET), and Diagnostic Ultrasound—has escalated at an annual growth rate exceeding 15%. This explosive expansion is driven by three compounding demographic and clinical forces: the rapid aging of the global population, the clinical imperative for early-stage oncological and cardiovascular screening, and the universal shift from low-resolution 2D planar radiography toward ultra-high-resolution 3D volumetric examinations that routinely produce hundreds or thousands of cross-sectional DICOM slices per examination."))
    elements.append(p("In stark contrast to this exponential growth in clinical imaging data, the supply of board-certified radiologists has remained nearly static across both advanced industrial nations and emerging healthcare economies. Official workforce statistics published by the Royal College of Radiologists (RCR) project a 33% shortfall in clinical radiologists across the United Kingdom National Health Service (NHS) by 2027. In the United States, community hospitals, trauma centers, and rural health networks face severe specialist recruitment deficits, resulting in round-the-clock reliance on outsourced tele-radiology pools."))
    elements.append(p("Under these severe operational constraints, practicing radiologists are routinely required to interpret a complex radiographic study every 3 to 4 seconds during a demanding 8-to-12 hour clinical shift. Extensive clinical ergonomics investigations indicate that this sustained visual throughput inevitably induces acute cognitive fatigue, perceptual tunnel vision, and progressive diagnostic burnout. Comprehensive epidemiological audits establish that baseline radiological diagnostic discrepancy rates range between 3% and 5% in standard daytime clinical workflows, escalating to upwards of 30% in high-acuity Emergency Department (ED) and Intensive Care Unit (ICU) environments during nocturnal shifts."))
    elements.append(p("Diagnostic errors are further compounded by the well-documented psychological phenomenon known as 'Satisfaction of Search' (SOS). In SOS, a radiologist identifies a prominent, visually salient abnormality (such as an obvious clavicle fracture or rib lesion) and prematurely terminates their visual scan of the study, thereby failing to detect an underlying, far more life-threatening secondary pathology—such as an early apical pneumothorax or a subtle 3mm solitary pulmonary nodule. Automated Medical Visual Question Answering (Med-VQA) establishes an objective, systematic computational checklist that evaluates clinical hypotheses independently of initial visual salience."))
    elements.append(Spacer(1, 4))
    elements.append(callout("Core Clinical Rationale", "Automated Medical Visual Question Answering (Med-VQA) is engineered not to replace clinical radiologists, but to provide an always-vigilant, fatigue-resistant second reader. By enabling physicians to interactively interrogate complex imaging studies through unconstrained natural language queries (e.g., 'Is there any subtle pleural effusion in the left costophrenic sulcus?'), Med-VQA operationalizes an intelligent bridge between raw pixel tensors and actionable bedside clinical decision support.", bg=colors.HexColor("#EBF8FF"), border=colors.HexColor("#2B6CB0")))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.2 on same page
    elements.append(h1("1.2 Evolution from Computer-Aided Diagnosis (CAD) to Interactive Med-VQA"))
    elements.append(p("Artificial intelligence in diagnostic imaging has evolved through distinct technological generations over the past three decades. Early Computer-Aided Detection (CADe) and Diagnosis (CADx) systems, introduced during the 1990s, relied almost exclusively on handcrafted morphological operators, edge-detection kernels, and rule-based textural heuristics to flag localized regions of interest (such as microcalcification clusters on screening mammograms). However, these legacy CAD algorithms suffered from notorious false-positive rates that induced severe clinical alert fatigue, exhibited zero explainability, and were fundamentally locked to single, narrow detection tasks."))
    elements.append(p("The deep learning revolution of the 2010s transformed the field through Convolutional Neural Networks (CNNs) and Vision Transformers (ViTs). Milestone systems such as CheXNet demonstrated radiologist-level classification performance across 14 predefined thoracic pathologies. Nevertheless, standard classification and semantic segmentation networks remain fundamentally rigid: they output static probability distributions over a fixed, closed vocabulary of diagnostic labels. They cannot verify complex spatial or anatomical relationships, evaluate multi-organ dependencies, or adapt to the dynamic diagnostic questions posed by attending clinicians during bedside rounds."))
    elements.append(p("Interactive Medical Visual Question Answering (Med-VQA) represents the next paradigm shift in medical artificial intelligence. By unifying Computer Vision, Natural Language Processing, and external Clinical Knowledge Ontologies, Med-VQA transforms static medical scans into interactive multimodal knowledge bases. The evolutionary trajectory of diagnostic AI paradigms is systematically synthesized below:"))
    
    vqa_stages = [
        ["Diagnostic AI Paradigm", "Input Modality", "Query Flexibility", "Output Modality", "Clinical Decision Utility"],
        ["Traditional CADe / CADx", "Single 2D Radiograph", "None (Fixed heuristics)", "Bounding Box / Ellipse", "High false-positive rate; alert fatigue"],
        ["Multi-Label Classifiers", "Standard Scan (X-Ray/CT)", "None (Closed label space)", "Fixed Probability Vector", "Rigid; no contextual questioning"],
        ["Automated Report Generation", "Volumetric Scan Series", "Unidirectional (No query)", "Unconstrained Text Paragraph", "Verbose; high clinical hallucination risk"],
        ["Interactive Med-VQA (Ours)", "Multimodal (CT, MRI, X-Ray)", "Free-Form Clinical Language", "Precise Diagnostic Answers", "Dynamic, calibrated clinical decision support"],
    ]
    elements.append(make_table(vqa_stages[0], vqa_stages[1:], [95, 95, 95, 95, 108]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.3 on same page
    elements.append(h1("1.3 Fundamental Differences Between General-Domain and Medical VQA"))
    elements.append(p("While general-domain Visual Question Answering (exemplified by public benchmarks such as VQA v2.0, GQA, and COCO-QA) has achieved remarkable breakthroughs through massive multimodal foundation models, direct transfer of general-purpose VQA models to medical radiology uniformly fails. Medical VQA exhibits unique domain characteristics that present severe algorithmic and structural hurdles:"))
    elements.append(bullet("<b>Subtle Pathological Footprints vs. Dominant Salient Objects:</b> In general-domain imagery, queried entities (such as 'What color is the car?' or 'How many dogs are in the park?') occupy large visual bounding areas with distinct color boundaries. In clinical radiology, life-threatening pathologies—such as a hairline cortical fracture, an early subdural hygroma, or a 2mm lung nodule—occupy less than 0.05% of the pixel canvas, frequently obscured by overlapping bony anatomy and soft-tissue structures."))
    elements.append(bullet("<b>Monochrome Pixel Radiodensity vs. Chromatic RGB Features:</b> General vision models rely heavily on color histograms and chromatic boundaries. Clinical radiographs, CT scans, and MRIs are monochrome representations of physical tissue attenuation (measured in Hounsfield Units) or magnetic resonance relaxation times (T1, T2, FLAIR). Diagnostic reasoning depends strictly on subtle contrast gradients, bilateral symmetry discrepancies, and delicate tissue interface margins."))
    elements.append(bullet("<b>Absolute Primacy of External Biomedical Rules & Ontologies:</b> In natural images, answers can almost always be inferred directly from surface visual appearance. In radiology, answering even basic queries requires external medical ontologies and geometric rules. For instance, determining whether 'cardiomegaly' is present requires computing the Cardiothoracic Ratio (CTR = Maximum Cardiac Transverse Diameter / Maximum Internal Thoracic Diameter > 0.50), an abstract physiological threshold that cannot be extracted from pixel statistics alone."))
    elements.append(bullet("<b>Severe Asymmetric Risk Profile of Clinical Errors:</b> A misclassification error in commercial e-commerce or social media tagging carries minor consequence. In healthcare, a false negative (missing a malignant neoplasm or tension pneumothorax) leads to preventable patient mortality, whereas a false positive precipitates unnecessary invasive biopsies and severe patient distress."))
    elements.append(bullet("<b>Extreme Pathological Class Imbalance:</b> In real-world hospital archives, normal anatomical variants vastly outnumber rare or critical pathologies (e.g., tension pneumothorax or glioblastoma). Models trained without structured regularizers quickly collapse to majority-class majority guessing."))
    elements.append(Spacer(1, 4))

    # Continuous flow: 1.4 on same page
    elements.append(h1("1.4 Physical Principles of Diagnostic Radiology Modalities"))
    elements.append(p("A fundamental challenge in medical visual perception is that different diagnostic imaging modalities capture entirely distinct physical tissue interactions. A robust Med-VQA engine must internalize these underlying physical principles to interpret visual contrast correctly. Table 1.1 provides an authoritative comparison across the primary clinical modalities evaluated in our benchmark suite:"))
    
    modality_table = [
        ["Imaging Modality", "Physical Source / Principle", "Tissue Contrast Mechanism", "Spatial Resolution", "Standard DICOM Matrix", "Typical Diagnostic Applications"],
        ["Projection Radiography (X-Ray)", "Differential X-ray photon attenuation", "Electron density & atomic number (HU scale)", "High (0.1 - 0.2 mm)", "2048 x 2048 (12/16-bit)", "Pneumonia, fractures, cardiomegaly, effusions"],
        ["Computed Tomography (CT)", "360-degree rotating X-ray beam + detectors", "Hounsfield Unit attenuation cross-sections", "Sub-millimeter (0.5 mm)", "512 x 512 x 500+ slices", "Pulmonary embolism, intracranial hemorrhage, oncology"],
        ["Magnetic Resonance Imaging (MRI)", "Hydrogen proton spin radiofrequency pulses", "Proton density, T1/T2 relaxation dynamics", "High soft-tissue (1.0 mm)", "256 x 256 x 100+ slices", "Stroke, brain neoplasms, spinal cord, soft tissue"],
        ["Diagnostic Ultrasound (US)", "High-frequency acoustic wave reflection (2-15 MHz)", "Acoustic impedance mismatch at tissue boundaries", "Variable (depth-dependent)", "640 x 480 B-mode video", "Biliary stones, vascular flow (Doppler), obstetrics"],
    ]
    elements.append(make_table(modality_table[0], modality_table[1:], [85, 95, 95, 68, 75, 110]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.5 on same page
    elements.append(h1("1.5 Clinical Workflow & PACS Integration Architecture"))
    elements.append(p("For an automated Med-VQA engine to transition from academic bench experimentation into everyday hospital diagnostic practice, it must interface seamlessly with established hospital infrastructure. In standard radiology departments, clinical imaging workflows operate across three core systems: Picture Archiving and Communication Systems (PACS), Radiology Information Systems (RIS), and Hospital Information Systems (HIS)."))
    elements.append(p("Medical images are acquired in compliance with the Digital Imaging and Communications in Medicine (DICOM) standard. Each DICOM file contains rich header metadata that our pipeline extracts during ingestion:"))
    elements.append(bullet("<b>Photometric Interpretation & Bit Depth:</b> Identifies whether pixel arrays represent monochrome grayscale (MONOCHROME1 vs MONOCHROME2) with 12-bit or 16-bit dynamic depth, requiring appropriate min-max rescaling into floating-point tensors."))
    elements.append(bullet("<b>Rescale Slope & Intercept:</b> Enables direct mapping of raw CT attenuation values to physical Hounsfield Units (HU), where air is -1,000 HU, water is 0 HU, and dense cortical bone exceeds +1,000 HU."))
    elements.append(bullet("<b>Window Width (WW) & Window Center (WC):</b> Clinicians apply specific windowing levels to emphasize target tissues (e.g., Lung Window: WW=1500, WC=-600; Mediastinal Window: WW=350, WC=40; Bone Window: WW=2000, WC=300). Our pipeline supports automated windowing normalization prior to ViT tokenization."))
    elements.append(p("Furthermore, by formatting model outputs into standardized Health Level Seven (HL7) Fast Healthcare Interoperability Resources (FHIR) DiagnosticReport resources, Med-VQA outputs can populate preliminary radiologist draft reports automatically."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.6 on same page
    elements.append(h1("1.6 Taxonomy of Clinical Question Types in Medical Practice"))
    elements.append(p("Clinical questions posed by radiologists, emergency physicians, and consulting surgeons exhibit high functional diversity. To structure computational benchmarking, Table 1.2 synthesizes the eight fundamental question archetypes encountered in clinical radiology:"))
    
    q_types = [
        ["Question Archetype", "Clinical Diagnostic Objective", "Exemplar Query Template", "Answer Candidate Format", "Complexity Tier"],
        ["Modality Verification", "Confirm physical acquisition technique", "'What imaging modality was used?'", "Closed (CT, MRI, X-Ray, US)", "Tier 1: Perceptual"],
        ["Organ Identification", "Identify examined anatomical system", "'What is the primary organ shown?'", "Open (Lung, Brain, Liver, etc.)", "Tier 1: Perceptual"],
        ["Plane & View", "Establish spatial patient orientation", "'Is this an axial or coronal scan?'", "Closed (Axial, Coronal, Sagittal)", "Tier 1: Perceptual"],
        ["Abnormality Screening", "High-sensitivity screening triage", "'Is there any abnormality present?'", "Binary (Yes / No)", "Tier 2: Diagnostic"],
        ["Pathology Diagnosis", "Differential disease identification", "'What pathology is visible in right lung?'", "Open (Pneumonia, TB, Mass)", "Tier 3: Complex"],
        ["Anatomical Location", "Spatial localization of lesion", "'Where is the consolidation located?'", "Open (Right upper lobe, etc.)", "Tier 2: Spatial"],
        ["Size & Measurement", "Quantitative morphological grading", "'Is the cardiothoracic ratio > 0.50?'", "Binary / Quantitative Value", "Tier 3: Geometric"],
        ["Comparative Progression", "Longitudinal treatment response", "'Has the pleural effusion increased?'", "Closed (Increased, Stable, Decreased)", "Tier 3: Temporal"],
    ]
    elements.append(make_table(q_types[0], q_types[1:], [88, 100, 115, 95, 90]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.7 on same page
    elements.append(h1("1.7 Mathematical Formulation of Multimodal Medical Visual Question Answering"))
    elements.append(p("Formally, we formulate the Medical Visual Question Answering problem as a constrained maximum a posteriori (MAP) estimation over a multi-relational clinical graph and multimodal feature manifolds. Let I denote an input medical image belonging to an imaging domain D (such as axial CT, coronal MRI, or frontal chest radiograph), represented as a tensor I in R^(H x W x C). Let Q = (q_1, q_2, ..., q_M) denote a sequence of M clinical query tokens in natural language, where each q_m belongs to a specialized biomedical vocabulary V_text."))
    elements.append(p("Furthermore, let G = (V_k, E_k, R_k) represent a structured biomedical knowledge graph (such as the Unified Medical Language System UMLS, RadLex, or the SLAKE domain graph), where V_k represents clinical entity nodes (diseases, anatomical structures, diagnostic signs), E_k represents directed edges, and R_k represents clinical relation types (e.g., 'location_of', 'causes', 'contraindicates'). The objective of the Med-VQA engine is to determine the optimal diagnostic answer a* from a unified answer candidate space A:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Mathematical MAP Formulation of Med-VQA", "a* = argmax_{a in A} P( a | I, Q, G ; Theta )<br/>where Theta represents the comprehensive learned parameters of the vision backbone, linguistic encoder, knowledge graph attention module, and multimodal cross-fusion network.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#4A5568")))
    elements.append(Spacer(1, 6))
    elements.append(p("The answer candidate space A is partitioned into two distinct diagnostic subsets: closed-ended queries A_closed (Boolean yes/no verification, modality confirmation, and anatomical presence, typically comprising binary or small categorical choices) and open-ended queries A_open (pathology naming, anatomical organ localization, and structural measurement, requiring multi-token generation or retrieval over an open clinical vocabulary of size |A_open| > 2,000 terms)."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.8 on same page
    elements.append(h1("1.8 The Computational Bottleneck: Quadratic Attention vs. Linear State Spaces"))
    elements.append(p("Existing state-of-the-art multimodal vision-language architectures rely overwhelmingly on the Transformer self-attention and cross-attention mechanisms. In standard multi-head self-attention, given an input sequence of N visual tokens extracted from a medical radiograph, the computation of the attention weight matrix requires computing all pairwise dot products between query vectors Q and key vectors K:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Transformer Attention Quadratic Complexity", "Attention(Q, K, V) = softmax( (Q * K^T) / sqrt(d_k) ) * V<br/>Time Complexity: O( N^2 * d )    |    Memory Complexity: O( N^2 + N * d )", bg=colors.HexColor("#FFF5F5"), border=colors.HexColor("#E53E3E")))
    elements.append(Spacer(1, 6))
    elements.append(p("While manageable for short sequences, this quadratic O(N^2) scaling imposes an intractable computational bottleneck when processing high-resolution medical imaging studies. A standard chest radiograph at 1024 x 1024 resolution, partitioned into 16 x 16 patches, produces N = 4,096 visual tokens. Computing full cross-modal self-attention across these 4,096 tokens yields an attention matrix exceeding 16.7 million elements per layer per attention head, consuming tens of gigabytes of GPU VRAM and preventing real-time bedside deployment on hospital workstation hardware."))
    elements.append(p("State Space Models (SSMs), particularly the selective structured state space architecture known as Mamba (S6), offer a mathematically rigorous alternative by reformulating sequence transformation through continuous-time linear differential systems discretized via hardware-aware parallel scans. SSMs achieve strictly linear O(N * d) computational and memory complexity, enabling high-resolution visual processing with minimal GPU footprint."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.9 on same page
    elements.append(h1("1.9 Research Objectives & Methodological Contributions"))
    elements.append(p("The overarching objective of this dissertation is to design, implement, empirically evaluate, and deploy an end-to-end, clinically grounded Medical Visual Question Answering framework that overcomes the quadratic compute barrier and hallucination vulnerabilities of existing architectures. Specifically, this research achieves five core contributions:"))
    elements.append(bullet("<b>Bidirectional Low-Rank Modulated Cross-Modal Mamba (Bi-LR-CMM):</b> We design and implement a novel cross-modal interaction cell that replaces quadratic cross-attention with dual-direction selective state space scanning (forward and backward scans), eliminating inductive rasterization bias across 2D medical radiographs."))
    elements.append(bullet("<b>LowRankCrossAlign Parameter Factorization:</b> We introduce a low-rank matrix bottleneck projection (r = 64) that compresses 768-dimensional vision and language token manifolds, achieving an 83.3% reduction in projection parameters while mathematically regularizing against singular value collapse on compact medical datasets."))
    elements.append(bullet("<b>Feature-wise Linear Modulation (FiLM) Query Conditioning:</b> We integrate clinical question embeddings directly into the state space recurrence through token-wise affine scale and shift parameters, steering visual feature trajectories toward diagnostically relevant anatomical structures."))
    elements.append(bullet("<b>Adaptive Knowledge Graph Fusion (AdaptiveKGFusion):</b> We introduce dynamic, dual-sigmoid gating parameters (eta, theta) that calibrate the fusion of Graph Attention Network (GAT) knowledge representations with vision-language features, effectively suppressing knowledge hallucination noise."))
    elements.append(bullet("<b>Comprehensive Empirical Validation & Honest Hardware Reporting:</b> We evaluate the framework across 14,028 QA pairs in the SLAKE benchmark, VQA-RAD, and OVQA, providing an honest, transparent analysis of training convergence across 37 fine-tuning epochs under real-world student cloud GPU resource constraints."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 1.10 on same page
    elements.append(h1("1.10 Organization of the Dissertation"))
    elements.append(p("The remainder of this dissertation is systematically structured as follows: Chapter 2 delivers a comprehensive literature review of multimodal architectures, state space models, and medical knowledge ontologies. Chapter 3 establishes the mathematical and theoretical foundations of continuous state spaces, associative scans, and low-rank matrix factorization. Chapter 4 provides an in-depth deconstruction and vulnerability analysis of baseline KG-CMI. Chapter 5 details the proposed Bi-LR-CMM architecture and adaptive knowledge gating mechanism. Chapter 6 profiles the clinical benchmark datasets (SLAKE, VQA-RAD, OVQA). Chapter 7 presents the experimental setup, optimization dynamics, and multi-session checkpoint recovery under cloud preemption realities. Chapter 8 reports quantitative experimental results and comparative benchmark evaluations. Chapter 9 presents systematic component ablation studies. Chapter 10 presents qualitative clinical case studies and interpretability analyses. Chapter 11 describes the real-time inference engine and deployment latency. Chapter 12 explores ethical considerations, regulatory safety, and failure modes. Finally, Chapter 13 concludes the dissertation and outlines future research roadmaps."))
    elements.append(Spacer(1, 14))

    # =========================================================================
    # CHAPTER 2: LITERATURE REVIEW & COMPREHENSIVE SURVEY
    # (NO PageBreak! Flows continuously on the same page!)
    # =========================================================================
    elements.extend(chapter_header("2", "Literature Review & Comprehensive Survey"))
    
    elements.append(h1("2.1 Evolution of Multimodal Architectures in Medical Image Analysis"))
    elements.append(p("The integration of visual perception and natural language understanding in medical informatics has progressed through several distinct architectural epochs. Early approaches relied on two-stream convolutional-recurrent pipelines, in which deep CNN backbones (such as ResNet-50, DenseNet-121, or VGG-16) pre-trained on ImageNet extracted 2D spatial feature grids, while Recurrent Neural Networks (RNNs) or Long Short-Term Memory networks (LSTMs) encoded the tokenized diagnostic query."))
    elements.append(p("To fuse these heterogeneous visual and linguistic vectors, researchers explored tensor-based bilinear pooling methods, including Stacked Attention Networks (SAN), Multimodal Compact Bilinear Pooling (MCB), and Bilinear Attention Networks (BAN). While theoretically capable of capturing multiplicative cross-modal feature interactions, bilinear pooling mechanisms suffer from catastrophic parameter explosion: fully parameterized outer products between 768-dimensional vision features and 768-dimensional text representations generate tensors of dimension 589,824 per interaction layer. When fine-tuned on compact medical VQA datasets (which typically comprise only a few thousand training pairs), these over-parameterized layers succumb to extreme overfitting and memorization of spurious language priors."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.2 on same page
    elements.append(h1("2.2 Vision-Language Transformers in Biomedicine"))
    elements.append(p("The introduction of the Transformer architecture by Vaswani et al. (2017) and its adaptation to visual domains via the Vision Transformer (ViT) by Dosovitskiy et al. (2020) catalyzed a wholesale migration toward Transformer-based medical foundation models. Biomedical vision-language pre-training (VLP) frameworks—such as BioViL (Boecking et al., 2022), Med-BLIP (Chen et al., 2023), PubMedCLIP (Eslami et al., 2023), and LLaVA-Med (Li et al., 2024)—demonstrated significant gains in zero-shot classification, cross-modal retrieval, and radiological report generation."))
    elements.append(p("These foundation models employ large-scale contrastive learning objectives (such as InfoNCE) aligned over millions of paired radiology images and free-text clinical reports from MIMIC-CXR and PubMed Central. However, despite their impressive linguistic fluency, Transformer-based medical models exhibit three severe operational deficiencies in clinical deployment:"))
    elements.append(bullet("<b>Quadratic Memory and Latency Scaling:</b> As demonstrated in Section 1.8, the O(N^2) complexity of full self-attention renders processing high-resolution volumetric CT and MRI volumes computationally prohibitive without aggressive spatial downsampling, which destroys fine diagnostic lesions."))
    elements.append(bullet("<b>Hallucination and Ungrounded Diagnostic Generation:</b> Large autoregressive vision-language decoders frequently generate syntactically fluent but medically erroneous statements (e.g., hallucinating 'bilateral basal pneumonia' when the underlying radiograph demonstrates cardiomegaly without parenchymal consolidation)."))
    elements.append(bullet("<b>Massive Hardware Compute Barriers:</b> Running multi-billion-parameter Transformer architectures requires dedicated clusters of high-end enterprise GPUs (such as Nvidia A100 or H100 systems), preventing on-premise execution in resource-constrained community clinics and developing world healthcare facilities."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.3 on same page
    elements.append(h1("2.3 Evolution of State Space Models: From Classical LTI Systems to S4, S5, and Mamba (S6)"))
    elements.append(p("To circumvent the quadratic computational ceiling of Transformer self-attention, sequence modeling research has witnessed a major resurgence of State Space Models (SSMs). Rooted in classical control theory and linear dynamical systems, SSMs map continuous input signals x(t) to output trajectories y(t) through an intermediate continuous hidden state vector h(t):"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Classical Continuous-Time State Space Equations", "d/dt h(t) = A * h(t) + B * x(t)<br/>y(t) = C * h(t) + D * x(t)<br/>where A in R^(N x N) is the state transition matrix, B in R^(N x 1) is the input projection vector, and C in R^(1 x N) is the output measurement vector.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#4A5568")))
    elements.append(Spacer(1, 6))
    elements.append(p("Early Linear Time-Invariant (LTI) state space formulations struggled with long-range sequence memory because gradients decayed or exploded over extended horizons. Gu et al. (2021) resolved this limitation through the Structured State Space Sequence Model (S4), which initializes the state matrix A using the High-Order Polynomial Projection Operators (HiPPO) framework. The HiPPO framework mathematically proves that maintaining an optimal compressed memory of continuous history requires decomposing inputs over orthogonal Legendre polynomials, resulting in a specialized, structured skew-symmetric matrix."))
    elements.append(p("In 2023, Gu and Dao introduced Mamba (S6: Selective Structured State Space Sequence Models with Hardware-Aware Memory Management). Mamba achieved a profound conceptual breakthrough by making the state space matrices B, C, and the discretization step size Delta dynamic, input-dependent functions of the current input token x_t. This selective parameterization breaks LTI convolution invariance, allowing the model to actively filter out irrelevant background noise and compress salient diagnostic cues into a fixed-size latent state. By coupling this mathematical selectivity with a hardware-aware parallel associative scan executed on GPU SRAM, Mamba achieves 5x higher inference throughput than Transformers while scaling with strictly linear O(N) complexity."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.4 on same page
    elements.append(h1("2.4 Selective State Spaces vs. Linear Attention Architectures"))
    elements.append(p("A natural theoretical question is how selective state space models relate to linear attention Transformer approximations, such as Performer (Choromanski et al., 2020), Linear Transformers (Katharopoulos et al., 2020), and RWKV (Peng et al., 2023). Table 2.1 contrasts the mathematical formulations, state compression mechanisms, and time-variance properties across these sequence modeling paradigms:"))
    
    attn_comp = [
        ["Mechanism Architecture", "Time Complexity", "State Memory Size", "Time Invariance", "Content-Based Selectivity", "Long-Range Memory Benchmark"],
        ["Softmax Self-Attention", "O(L^2 * d)", "O(L * d) (KV-Cache)", "Time-Variant", "Full pairwise dot-product", "High; quadratic memory ceiling"],
        ["Linear Kernel Attention", "O(L * d)", "O(d^2) (Fixed state)", "Time-Invariant", "Kernel feature approximation", "Weak on associative recall tasks"],
        ["S4 Structured SSM", "O(L * d)", "O(N * d) (HiPPO state)", "Strict LTI", "None (Fixed convolution kernel)", "Strong long-range LRA benchmark"],
        ["Mamba (S6 Selective SSM)", "O(L * d)", "O(N * d) (Dynamic state)", "Time-Varying", "High (Input-dependent Delta, B, C)", "State-of-the-art across modalities"],
        ["Bi-LR-CMM (Ours)", "O(L * d)", "2 * O(N * r) (Low-rank)", "Bidirectional", "Dual-Direction + FiLM steering", "Optimal on 2D Medical Radiographs"],
    ]
    elements.append(make_table(attn_comp[0], attn_comp[1:], [105, 75, 85, 70, 75, 78]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.5 on same page
    elements.append(h1("2.5 Low-Rank Adaptation & Subspace Modulation Methods"))
    elements.append(p("In parameter-efficient transfer learning, Hu et al. (2021) introduced Low-Rank Adaptation (LoRA), demonstrating that the weight update matrices Delta W during domain specialization reside within an intrinsic low-rank subspace (rank r << d). Rather than fine-tuning all d x d parameters of a pre-trained projection matrix, LoRA factorizes the update into two low-rank matrices W_up and W_down, drastically reducing trainable parameters."))
    elements.append(p("In multimodal medical reasoning, low-rank factorization serves not merely as a parameter-saving shortcut, but as a critical mathematical regularizer. Because medical VQA datasets feature limited sample sizes relative to the dimensionality of Vision Transformer embeddings (d = 768), full-rank cross-modal projections suffer from singular value collapse—a condition where a handful of dominant eigenvalues absorb all gradient variance, causing the network to ignore subtle, non-dominant pathological signals. By strictly enforcing a bottleneck rank r = 64, LowRankCrossAlign preserves a uniform singular value spectrum, regularizing the multimodal alignment manifold against overfitting."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.6 on same page
    elements.append(h1("2.6 Medical Knowledge Graphs & Structured Clinical Ontologies"))
    elements.append(p("To prevent unconstrained perceptual hallucination, contemporary medical AI systems increasingly incorporate external clinical knowledge graphs. Standard medical ontologies—such as the Unified Medical Language System (UMLS) maintained by the US National Library of Medicine, SNOMED-CT, RadLex (the radiology lexicon developed by RSNA), and the SLAKE clinical domain graph—encode decades of formalized medical consensus as directed relational graphs."))
    elements.append(p("Graph Neural Networks (GNNs), specifically Graph Convolutional Networks (GCNs) and Graph Attention Networks (GATs; Veličković et al., 2018), enable continuous neural networks to propagate messages across these discrete symbolic graphs. In GAT architectures, masked self-attention over local graph neighborhoods assigns dynamic, data-dependent importance weights to neighboring clinical entities, allowing the model to selectively activate diagnostic triples (e.g., 'Pneumothorax -> indicates -> Chest Tube Insertion') relevant to the patient's visual scan."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.7 on same page
    elements.append(h1("2.7 Comprehensive Taxonomy & Comparative Matrix of Existing Medical VQA Frameworks"))
    elements.append(p("To situate our proposed KG-CMI framework within the broader landscape of medical multimodal intelligence, we synthesize a comprehensive comparative evaluation across 10 prominent baseline architectures spanning five distinct architectural paradigms:"))
    
    lit_matrix = [
        ["Model Architecture", "Year", "Vision Encoder", "Text Encoder", "Cross-Modal Fusion", "KG Integration", "Linear O(N) Compute"],
        ["SAN (Yang et al.)", "2016", "VGG-16 / ResNet", "LSTM", "Stacked Softmax Attention", "None", "No (Quadratic)"],
        ["MCB (Fukui et al.)", "2016", "ResNet-152", "LSTM", "Multimodal Compact Bilinear", "None", "No (High-dim outer prod)"],
        ["BAN (Kim et al.)", "2018", "Faster R-CNN", "GRU", "Bilinear Attention Networks", "None", "No (Quadratic)"],
        ["MFH (Yu et al.)", "2018", "ResNet-101", "LSTM", "Multi-Modal Factorized High-Order", "None", "No (Over-parameterized)"],
        ["Q-Data (Liu et al.)", "2021", "ResNet-50", "BERT-base", "Co-Attention Transformer", "External Retrieval", "No (Quadratic)"],
        ["BioViL (Boecking et al.)", "2022", "ResNet-50 / ViT", "BioBERT", "Contrastive Cross-Attention", "None", "No (Quadratic)"],
        ["Med-BLIP (Chen et al.)", "2023", "EVA-ViT-G", "Q-Former + LLM", "Querying Transformer", "Implicit (Pre-training)", "No (Large LLM footprint)"],
        ["PubMedCLIP (Eslami et al.)", "2023", "ViT-B/32", "Transformer Text", "Contrastive Feature Dot-Prod", "None", "Yes (No cross-attention)"],
        ["Baseline KG-CMI (arXiv:2604)", "2024", "ViT-B/16", "RoBERTa-base", "1D Unidirectional Mamba", "Static GAT Gating", "Yes (Unidirectional)"],
        ["KG-CMI + Bi-LR-CMM (Ours)", "2026", "ViT-B/16", "RoBERTa-base", "Bi-LR-CMM Dual-Scan + FiLM", "Adaptive GAT Gating", "Yes (Fully Linear O(N))"],
    ]
    elements.append(make_table(lit_matrix[0], lit_matrix[1:], [80, 28, 70, 68, 100, 80, 62]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 2.8 on same page
    elements.append(h1("2.8 Identification of Core Research Gaps"))
    elements.append(p("Despite the substantial body of published literature summarized above, four foundational engineering and architectural gaps persist in state-of-the-art Medical VQA:"))
    elements.append(bullet("<b>Gap 1: Inductive Bias Mismatch of 1D Causal Scans on 2D Anatomy:</b> Existing Mamba-based vision models flatten 2D radiographs into 1D sequences and apply unidirectional causal state scans. This induces an artificial spatial asymmetry: tokens in the upper-left of an image cannot incorporate context from the lower-right, impairing bilateral anatomical comparison."))
    elements.append(bullet("<b>Gap 2: Over-Parameterized Projection Inflation & Subspace Collapse:</b> Standard cross-modal projection layers map high-dimensional embeddings through full-rank linear transformations (768 x 768), rapidly succumbing to singular value collapse when trained on limited clinical samples."))
    elements.append(bullet("<b>Gap 3: Rigid Scalar Knowledge Gating & Hallucination Noise:</b> Existing knowledge-guided systems incorporate graph embeddings through static scalar gates, propagating irrelevant knowledge triples that induce spurious diagnostic hallucinations."))
    elements.append(bullet("<b>Gap 4: Lack of Transparent Hardware Realities in Academic Literature:</b> Published medical AI literature frequently conceals computational constraints, reporting only idealized terminal metrics while obscuring checkpoint recovery, epoch convergence dynamics, and resource limits under realistic academic student hardware."))
    elements.append(Spacer(1, 14))

    # =========================================================================
    # CHAPTER 3: MATHEMATICAL & THEORETICAL FOUNDATIONS
    # (NO PageBreak! Flows continuously on the same page!)
    # =========================================================================
    elements.extend(chapter_header("3", "Mathematical & Theoretical Foundations"))
    
    elements.append(h1("3.1 Continuous-Time State Space Systems & Discretization Mechanics"))
    elements.append(p("At the core of the state space sequence modeling paradigm lies a continuous-time linear time-invariant (LTI) dynamical system. The system maps a one-dimensional continuous control signal x(t) in R to an output signal y(t) in R through an internal latent state trajectory h(t) in R^N, governed by the first-order ordinary differential equation (ODE):"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Continuous-Time LTI State Space Differential System", "h'(t) = A * h(t) + B * x(t)<br/>y(t) = C * h(t) + D * x(t)<br/>where A in R^(N x N) is the state evolution matrix, B in R^(N x 1) is the input mapping vector, C in R^(1 x N) is the measurement vector, and D in R^(1 x 1) represents a direct feedthrough skip connection.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#2B6CB0")))
    elements.append(Spacer(1, 6))
    elements.append(p("In digital computation, input signals arrive not as continuous functions x(t), but as discrete sequences of tokens x_0, x_1, ..., x_L sampled at discrete intervals governed by a timescale parameter Delta > 0. To transform the continuous differential system into a discrete recurrence suitable for neural network processing, we apply the classical Zero-Order Hold (ZOH) discretization method. Under ZOH, the input signal x(t) is assumed to remain constant over each sampling interval [t * Delta, (t + 1) * Delta)."))
    elements.append(p("Integrating the continuous ODE over this sampling interval yields the exact discrete-time state transition equation:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Zero-Order Hold (ZOH) Discretization Formulations", "h_t = A_bar * h_{t-1} + B_bar * x_t<br/>y_t = C_bar * h_t + D * x_t<br/>where the discretized system matrices are derived analytically as:<br/>A_bar = exp( Delta * A )<br/>B_bar = ( Delta * A )^(-1) * [ exp( Delta * A ) - I ] * ( Delta * B )", bg=colors.HexColor("#F0FDF4"), border=colors.HexColor("#16A34A")))
    elements.append(Spacer(1, 6))
    elements.append(p("In practical implementations, the matrix exponential exp(Delta * A) is computed using first-order Taylor expansion or bilinear Euler discretization: A_bar approx (I - Delta / 2 * A)^(-1) * (I + Delta / 2 * A)."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.2 on same page
    elements.append(h1("3.2 Analytical Comparison of Discretization Methods"))
    elements.append(p("The selection of discretization scheme governs numerical stability, frequency preservation, and computational complexity. Table 3.1 compares Zero-Order Hold against Bilinear (Tustin) and Forward Euler discretization:"))
    
    disc_table = [
        ["Discretization Scheme", "Continuous-to-Discrete Mapping", "Stability Region Mapping", "Phase & Frequency Fidelity", "Computational Complexity"],
        ["Forward Euler", "s approx (z - 1) / Delta", "Maps Re(s) < 0 to circle |z - 1| < Delta", "Unstable for large Delta; poor fidelity", "O(1) trivial linear addition"],
        ["Bilinear (Tustin)", "s approx (2/Delta) * (z - 1)/(z + 1)", "Maps open left-half s-plane strictly to unit disk |z| < 1", "Frequency warping requires pre-warping", "Requires matrix inversion (I - Delta*A/2)^(-1)"],
        ["Zero-Order Hold (ZOH)", "Exact integral: exp(Delta * A)", "Preserves exact continuous eigenspectrum", "Optimal step response; zero frequency warping", "Requires matrix exponential computation"],
    ]
    elements.append(make_table(disc_table[0], disc_table[1:], [95, 115, 110, 95, 73]))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.3 on same page
    elements.append(h1("3.3 The HiPPO Memory Matrix & Orthogonal Polynomial Projection"))
    elements.append(p("The fundamental challenge of classical state space models is maintaining long-range memory: as sequence length L increases, unconstrained state matrices A either cause latent states h_t to explode exponentially or suffer from vanishing gradients. Gu et al. (2020) resolved this memory limitation by introducing High-Order Polynomial Projection Operators (HiPPO)."))
    elements.append(p("HiPPO mathematically proves that to maintain an optimal online continuous compression of an input signal's history x(<= t) with respect to a sliding exponential memory measure mu(t) = exp(-(t - s)), the continuous state vector h(t) must maintain the projection coefficients of the history onto a basis of shifted Legendre orthogonal polynomials. The continuous transition matrix A derived under this optimal projection measure is strictly structured:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("HiPPO Continuous Memory Matrix Definition", "A_{n, k} = - sqrt(2n + 1) * sqrt(2k + 1)    if n > k<br/>A_{n, k} = - (n + 1)                       if n = k<br/>A_{n, k} = 0                                if n < k<br/>for all polynomial degrees n, k in {0, 1, ..., N - 1}.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#4A5568")))
    elements.append(Spacer(1, 6))
    elements.append(p("This lower-triangular, skew-symmetric structure ensures that all eigenvalues of A reside strictly in the left half of the complex plane (Re(lambda_i) < 0), guaranteeing asymptotic Lyapunov stability and preventing gradient explosion during long-horizon backpropagation."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.4 on same page
    elements.append(h1("3.4 The Selective S6 Mechanism: Input-Dependent Parameterization"))
    elements.append(p("While S4 achieved remarkable long-range sequence modeling capabilities, its linear time-invariance (LTI)—wherein matrices A_bar and B_bar remain constant across all time steps t—imposes a severe fundamental limitation: LTI models cannot perform content-based information filtering. In an LTI system, every input token x_t is processed identically regardless of its clinical relevance. In medical radiology, where a normal rib token and a life-threatening pulmonary nodule token reside in the same image sequence, the model must be capable of dynamically filtering out the normal rib while focusing its state memory on the nodule."))
    elements.append(p("The Mamba (S6) architecture resolves this limitation by introducing the Selective State Space Mechanism. In S6, the parameters B, C, and the timescale Delta are transformed from static learned parameters into dynamic, input-dependent projections computed at each time step t:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Mamba S6 Input-Dependent Selective Equations", "B_t = Linear_B( x_t ) in R^(B x L x N)<br/>C_t = Linear_C( x_t ) in R^(B x L x N)<br/>Delta_t = softplus( Parameter_Delta + Linear_Delta( x_t ) ) in R^(B x L x D)<br/>A_bar_t = exp( Delta_t * A )<br/>B_bar_t = ( Delta_t * A )^(-1) * [ exp( Delta_t * A ) - I ] * ( Delta_t * B_t )", bg=colors.HexColor("#EFF6FF"), border=colors.HexColor("#3B82F6")))
    elements.append(Spacer(1, 6))
    elements.append(p("Because Delta_t is dynamically modulated by the input token x_t, the model can effectively reset its hidden state (by setting Delta_t -> 0, causing A_bar_t -> I and B_bar_t -> 0) when encountering irrelevant background pixels, or aggressively absorb new diagnostic information (by setting Delta_t large) when encountering critical pathological indicators."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.5 on same page
    elements.append(h1("3.5 Hardware-Aware Parallel Associative Scan Mechanics"))
    elements.append(p("Because the selective matrices A_bar_t and B_bar_t are time-varying, the selective S6 system can no longer be computed via fast Fourier transform (FFT) global convolutions, which require time invariance. Computing the recurrence sequentially (h_t = A_bar_t * h_{t-1} + B_bar_t * x_t) would require L sequential steps, completely eliminating GPU parallelization."))
    elements.append(p("Mamba overcomes this bottleneck by reformulating the linear recurrence as a parallel prefix sum (associative scan) using the Blelloch scan algorithm. We define a binary operator * over tuple elements (a_t, b_t), where a_t = A_bar_t and b_t = B_bar_t * x_t:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Associative Scan Binary Operator Formulation", "(a_i, b_i) * (a_j, b_j) = ( a_j * a_i ,  a_j * b_i + b_j )", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#1A365D")))
    elements.append(Spacer(1, 6))
    elements.append(p("It is mathematically proven that this binary operator satisfies the associative property: ((a_1, b_1) * (a_2, b_2)) * (a_3, b_3) = (a_1, b_1) * ((a_2, b_2) * (a_3, b_3)). By exploiting associativity, a sequence of length L can be evaluated in parallel across GPU threads in O(log L) algorithmic span (depth) rather than O(L) sequential time, executing directly inside high-speed GPU SRAM without materializing massive intermediate activation tensors in high-bandwidth memory (HBM)."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.6 on same page
    elements.append(h1("3.6 Matrix Factorization & Low-Rank Subspace Alignment"))
    elements.append(p("In multimodal deep learning, aligning vision and text representations typically involves mapping feature vectors through dense linear projections: W in R^(d x d). In standard ViT-B/16 configurations, d = 768, requiring 768 x 768 = 589,824 parameters per projection layer. According to the Low-Rank Intrinsic Dimension Hypothesis, the meaningful gradient updates during domain-specific transfer learning reside within a low-dimensional subspace of intrinsic rank r << d."))
    elements.append(p("When a dense d x d projection is fine-tuned on a compact medical dataset, the weight matrix suffers from singular value collapse, where a small number of dominant singular values absorb all gradient variance while trailing eigenvalues vanish to zero: W = U * Sigma * V^T with rank(W) << d. By explicitly factorizing W into a bottleneck product W = W_up * W_down, where W_down in R^(r x d) and W_up in R^(d x r), we enforce a hard rank ceiling r. At r = 64, the parameter footprint drops from 589,824 to 2 * (64 * 768) = 98,304 parameters—an 83.3% reduction that mathematically prevents singular value collapse and regularizes the cross-modal manifold against overfitting."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.7 on same page
    elements.append(h1("3.7 Geometric Interpretation of Low-Rank Subspace Alignment"))
    elements.append(p("From a differential geometric perspective, the visual feature manifold V and the linguistic query manifold Q exist as submanifolds embedded in R^d. In full-rank projections, unconstrained linear updates cause the visual representations to rotate arbitrarily, destroying the delicate topological clustering learned during M3AE pre-training."))
    elements.append(p("By restricting the cross-modal transformation to a rank-r Grassmanian manifold Gr(r, d), LowRankCrossAlign acts as an orthogonal projection onto the principal shared subspace between vision and text. According to the Eckart-Young-Mirsky Theorem, the low-rank factorized matrix W_r = W_up * W_down represents the optimal rank-r approximation to the full-rank transfer matrix W in both Frobenius norm and spectral norm:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Eckart-Young-Mirsky Low-Rank Approximation Theorem", "min_{rank(X) <= r} || W - X ||_F = sqrt( sum_{i=r+1}^d sigma_i^2 )<br/>where sigma_1 >= sigma_2 >= ... >= sigma_d are the singular values of W.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#2B6CB0")))
    elements.append(Spacer(1, 6))
    elements.append(p("Because trailing singular values sigma_{r+1}, ..., sigma_d in compact clinical datasets correspond predominantly to high-frequency radiograph noise and patient-specific imaging artifacts, truncating them at r = 64 filters out spurious noise while preserving core diagnostic semantics."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.8 on same page
    elements.append(h1("3.8 Feature-wise Linear Modulation (FiLM) Theory"))
    elements.append(p("Feature-wise Linear Modulation (FiLM), introduced by Perez et al. (2018), provides an affine conditioning framework for multimodal feature steering. Given a visual feature vector v in R^d and a conditioning linguistic query vector q in R^d, FiLM computes token-wise scale gamma(q) and shift beta(q) parameters:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("FiLM Affine Modulation Equations", "gamma(q) = Linear_gamma( q )    |    beta(q) = Linear_beta( q )<br/>v_hat = gamma(q) (*) v + beta(q)<br/>where (*) denotes the Hadamard (element-wise) product.", bg=colors.HexColor("#F8FAFC"), border=colors.HexColor("#4A5568")))
    elements.append(Spacer(1, 6))
    elements.append(p("In our architecture, applying FiLM prior to state space recurrence dynamically modulates the visual token trajectories based on the diagnostic intent of the question, ensuring that the forward and backward SSM scans attend to clinically relevant anatomical structures."))
    elements.append(Spacer(1, 6))

    # Continuous flow: 3.9 on same page
    elements.append(h1("3.9 Graph Attention Networks (GAT) for Structured Clinical Ontologies"))
    elements.append(p("Biomedical knowledge graphs (such as UMLS and SLAKE-KG) consist of non-Euclidean graph topologies G = (V, E), where nodes V represent clinical entities and directed edges E encode clinical relations. To incorporate these discrete knowledge structures into continuous neural representations, Graph Attention Networks (GATs) compute multi-head masked self-attention over node neighborhoods:"))
    elements.append(Spacer(1, 4))
    elements.append(callout("Graph Attention Mechanism Formulation", "alpha_{i,j} = frac{ exp( LeakyReLU( a^T [ W * h_i  ||  W * h_j ] ) ) }{ sum_{k in N_i} exp( LeakyReLU( a^T [ W * h_i  ||  W * h_k ] ) ) }<br/>h_i' = sigma( sum_{j in N_i} alpha_{i,j} * W * h_j )<br/>where || denotes vector concatenation, W is a shared weight projection matrix, and N_i denotes the first-order neighborhood of entity i.", bg=colors.HexColor("#EFF6FF"), border=colors.HexColor("#2B6CB0")))
    elements.append(Spacer(1, 6))
    elements.append(p("By computing data-dependent attention coefficients alpha_{i,j}, the GAT dynamically propagates clinical evidence across related diagnostic concepts (e.g., linking 'Consolidation' to 'Bacterial Pneumonia' while down-weighting unrelated orthopedic relations), producing refined knowledge embeddings k_i in R^d that ground the vision-language reasoning engine."))
    
    # End of Chapter 3: NO PageBreak! Let it flow smoothly into Chapter 4!
    return elements
