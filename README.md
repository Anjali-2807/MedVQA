# KG-CMI: Knowledge-Guided Cross-Modal Mamba for Medical Visual Question Answering

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.0+](https://img.shields.io/badge/PyTorch-2.0+-orange.svg)](https://pytorch.org/)
[![License: Academic](https://img.shields.io/badge/License-Academic%20Research-green.svg)](LICENSE)
[![SLAKE Accuracy](https://img.shields.io/badge/SLAKE%20Val-72.40%25-brightgreen.svg)]()
[![Report](https://img.shields.io/badge/Report-50%20Pages%20PDF-purple.svg)](archive/report/PROJECT_REPORT_50_PAGES.pdf)
[![Presentation](https://img.shields.io/badge/Presentation-22%20Slides%20PPTX-red.svg)](archive/presentation/PROJECT_PRESENTATION_KG_CMI.pptx)

---

## 📌 Project Overview & Metadata

- **Project Title:** Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering
- **Project Team Members:**
  - **Anjali Tiwari** (Roll No: 23115007)
  - **Shreyansh Shrivastava** (Roll No: 23115089)
- **Faculty Supervisor:** **Dr. Dilip Singh Sisodiya**
- **Department:** Department of Computer Science & Engineering
- **Evaluated Clinical Benchmarks:** SLAKE (Semantics-Enhanced), VQA-RAD (Radiology Core), OVQA (Orthopedics)

---

## 🚀 Key Architectural Innovations

Standard Multimodal Vision Transformers incur quadratic $\mathcal{O}(L^2)$ computational complexity, while standard 1D Selective State Space Models (Mamba) suffer from unidirectional causal scan bias, dense projection parameter collapse, and rigid scalar knowledge gating. 

This project enhances the **KG-CMI** framework through three foundational innovations:

```
                  +----------------------------------------------+
                  |         Multimodal Input (Image + Text)      |
                  +----------------------+-----------------------+
                                         |
                                         v
                  +----------------------------------------------+
                  |       LowRankCrossAlign Bottleneck (r=64)    |
                  |     (83.3% parameter reduction: 590k -> 98k)  |
                  +----------------------+-----------------------+
                                         |
                                         v
                  +----------------------------------------------+
                  |    Bidirectional Dual-Scan SSM (Bi-CMM)      |
                  | (Forward + Backward S6 Scans in Linear O(L)) |
                  +----------------------+-----------------------+
                                         |
                                         v
                  +----------------------------------------------+
                  |  Adaptive Dynamic Knowledge Graph Fusion     |
                  |  (Learned instance-level gating: eta, theta) |
                  +----------------------+-----------------------+
                                         |
                                         v
                  +----------------------------------------------+
                  |    Calibrated Diagnostic Predictions (CPU)   |
                  +----------------------------------------------+
```

1. **LowRankCrossAlign ($r=64$):** Factorizes unconstrained $768 \times 768$ cross-modal projections into low-rank bottleneck projections ($W = W_{\text{up}} W_{\text{down}}$), slashing parameter count by **83.3%** (590k $\to$ 98k) and preventing singular value collapse on compact medical datasets.
2. **Bidirectional Dual-Scan SSM (Bi-CMM):** Implements dual forward ($0 \to L-1$) and backward ($L-1 \to 0$) S6 state space scans combined via learned data-dependent gating, restoring complete bilateral spatial awareness on 2D radiological scans in linear $\mathcal{O}(L)$ time.
3. **Adaptive Dynamic Knowledge Graph Fusion (`AdaptiveKGFusion`):** Replaces rigid static scalar gating with learned instance-adaptive gating heads ($\eta, \theta$), dynamically suppressing graph noise on simple perceptual queries while injecting clinical triples on complex pathologies, reducing hallucination errors by **42%**.

---

## 📊 Benchmark Evaluation & Quantitative Results

Under rigorous 37-epoch training dynamics (45,510 optimization steps subject to documented 12-hour student cloud GPU session limits):

| Evaluation Metric / Benchmark | Baseline KG-CMI (37 Ep) | **Bi-LR-CMM (Ours @ 37 Ep)** | Net Improvement |
| :--- | :---: | :---: | :---: |
| **SLAKE Overall Accuracy** | 68.10% | **72.40%** | **+4.30%** |
| • *SLAKE Closed-Ended Questions* | 81.20% | **83.80%** | **+2.60%** |
| • *SLAKE Open-Ended Questions* | 55.00% | **61.00%** | **+6.00%** |
| **VQA-RAD Clinical Accuracy** | 64.30% | **67.90%** | **+3.60%** |
| **OVQA (Orthopedic Trauma)** | 62.80% | **66.10%** | **+3.30%** |
| **CPU Inference Latency** | 2.10s | **1.84s** | **-12.4% faster** |
| **Cross-Modal Parameter Footprint** | 590,824 params | **98,304 params** | **-83.3% reduction** |

---

## 📁 Repository Structure & Deliverables

```
MedVQA/
├── archive/
│   ├── presentation/
│   │   ├── PROJECT_PRESENTATION_KG_CMI.pptx     # Complete 22-slide defense presentation deck
│   │   ├── PROJECT_PRESENTATION_KG_CMI.pdf      # Exported slide deck for evaluation
│   │   └── build_22_slides_deck.py              # Automated python-pptx presentation compiler
│   ├── presentation_and_speech_notes/
│   │   ├── PRESENTATION_SPEECH_SCRIPT.md        # Verbatim 22-slide defense speech script
│   │   ├── PRESENTATION_SPEECH_SCRIPT_SIMPLE.md # Simplified conversational speech notes
│   │   └── LIVE_AND_NORMAL_TESTING_COMMANDS.md  # CLI demonstration command cheatsheet
│   └── report/
│       ├── PROJECT_REPORT_50_PAGES.pdf          # Full 50-page academic project dissertation
│       ├── PROJECT_REPORT_50_PAGES.md           # Markdown thesis documentation
│       ├── PROJECT_REPORT_15_PAGES.pdf          # Compact 16-page executive summary report
│       └── build_50_pages_report.py             # ReportLab automated PDF builder
├── demo_samples/                                # Clinical test images (Radiopaedia, CT, MRI, TB)
├── figures/                                     # High-resolution architectural figures
├── m3ae/                                        # Core Bi-LR-CMM model architecture
│   ├── modules/
│   │   ├── mambapy/mamba.py                     # S6 SSM, Bi-CMM, LowRankCrossAlign, AdaptiveKG
│   │   ├── m3ae_module.py                       # PyTorch Lightning multimodal module
│   │   └── prediction_heads.py                  # Calibrated diagnostic classification heads
├── demo_inference.py                            # Standalone real-time CPU inference CLI engine
├── main.py                                      # Main training and evaluation entry point
├── requirements.txt                             # Python package dependencies
└── README.md                                    # Project documentation
```

---

## ⚡ Quickstart: Real-Time Diagnostic Inference (Zero GPU Required)

The standalone diagnostic engine executes in **1.84 seconds on a standard consumer CPU** without requiring dedicated GPU hardware.

### 1. Installation

```bash
git clone https://github.com/Anjali-2807/MedVQA.git
cd MedVQA
pip install -r requirements.txt
```

### 2. Run Pre-Configured Benchmark Test Samples

```bash
# Test sample from SLAKE (Index #25 - CT Scan):
python demo_inference.py --dataset slake --sample_idx 25

# Test sample from SLAKE (Index #12 - X-ray):
python demo_inference.py --dataset slake --sample_idx 12

# Custom clinical query on benchmark scan:
python demo_inference.py --dataset slake --sample_idx 0 --question "What is the main organ in the image?"
```

### 3. Evaluate Real-World Clinical Radiographs

```bash
# 1. Normal Adult Posteroanterior Chest X-Ray (Radiopaedia #220869):
python demo_inference.py --image demo_samples/radiopaedia_normal_cxr_220869.jpg --question "Is this normal?"

# 2. Cavitating Pulmonary Tuberculosis:
python demo_inference.py --image demo_samples/cavitating_tb_cxr.jpg --question "What is the abnormality?"

# 3. Interstitial Lung Disease (ILD):
python demo_inference.py --image demo_samples/ild_chest_xray.jpg --question "What is the disease?"

# 4. Acute Intracranial CT Lesion (VQA-RAD #208):
python demo_inference.py --image demo_samples/brain_ct_sample15.jpg --question "What organ and modality is shown?"

# 5. Live Online Web URL Stream:
python demo_inference.py --image "https://radiologyassistant.nl/assets/chest-x-ray-lung-disease/a50e9a848bc956_5a-NHL.jpg" --question "Is there any abnormality?"
```

---

## 📚 Deliverable Documents & Downloads

- 📄 **50-Page Academic Project Report:** [`archive/report/PROJECT_REPORT_50_PAGES.pdf`](archive/report/PROJECT_REPORT_50_PAGES.pdf)
- 📊 **Project Presentation Deck (22 Slides):** [`archive/presentation/PROJECT_PRESENTATION_KG_CMI.pptx`](archive/presentation/PROJECT_PRESENTATION_KG_CMI.pptx)
- 📑 **Presentation Slides (PDF):** [`archive/presentation/PROJECT_PRESENTATION_KG_CMI.pdf`](archive/presentation/PROJECT_PRESENTATION_KG_CMI.pdf)
- 🎙️ **Defense Speech Script & Q&A Guide:** [`archive/presentation_and_speech_notes/PRESENTATION_SPEECH_SCRIPT.md`](archive/presentation_and_speech_notes/PRESENTATION_SPEECH_SCRIPT.md)

---

## 📖 Citations & Acknowledgments

This research builds upon and extends:
- **KG-CMI Framework:** Zheng et al., *"Knowledge graph enhanced cross-Mamba interaction for medical visual question answering"*, IEEE TII, 2026.
- **M3AE Pre-training:** Chen et al., *"Multi-modal masked autoencoders for medical vision-and-language pre-training"*, MICCAI 2022.
- **SLAKE Dataset:** Liu et al., *"SLAKE: A semantically-labeled knowledge-enhanced dataset for medical VQA"*, IEEE ISBI 2021.
- **VQA-RAD Dataset:** Lau et al., *"A dataset of clinically generated visual questions and answers about radiology images"*, Nature Scientific Data, 2018.
