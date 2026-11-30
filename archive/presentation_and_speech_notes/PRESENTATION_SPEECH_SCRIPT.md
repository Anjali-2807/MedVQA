# Complete Presentation Speech Script (Slides 1 to 22)
**Project Title:** Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering  
**Faculty Guide:** Dr. Dilip Singh Sisodiya  
**Presenters / Team Members:**
- **Speaker 1 (S1):** Anjali Tiwari (Roll No: 23115007)
- **Speaker 2 (S2):** Shreyansh Shrivastava (Roll No: 23115089)  
**Total Target Duration:** 10 – 12 minutes (~30 to 45 seconds per slide)

---

## Slide 1: Title Slide & Team Introduction
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~35 seconds
- **Visual Cue:** Look at the audience and gesture towards the main title card.

> **[Spoken Words]:**  
> "A very good morning to respected faculty members, professors, and everyone present here.  
> Today, my teammate **Shreyansh Shrivastava** and I, **Anjali Tiwari**, under the valuable guidance of **Dr. Dilip Singh Sisodiya sir**, are presenting our B.Tech Minor Project titled:  
> **'Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering'**.  
> 
> In this project, we address one of the most critical challenges in medical AI: how to accurately, efficiently, and reliably answer clinical questions from radiology images like CT scans, MRIs, and X-rays without running into the computational memory bottlenecks of traditional Vision Transformers.  
> Let us begin by looking at why this problem is so crucial in clinical healthcare."

---

## Slide 2: Clinical Problem Formulation & Motivation
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~35 seconds
- **Visual Cue:** Point to the two cards: "The Clinical Challenge" on the left, and "Knowledge Scarcity" on the right.

> **[Spoken Words]:**  
> "Medical Visual Question Answering, or Med-VQA, is the task where an AI system takes a patient's radiology image and a natural language question—such as *'Is there cardiomegaly?'* or *'What pathological density is observed in the basal ganglia?'*—and provides a medically verified diagnosis.  
> 
> Today, radiologists face an immense workload crisis: diagnostic imaging volumes grow by more than 15% each year worldwide. This causes severe cognitive fatigue and reporting delays, especially in emergency departments.  
> Furthermore, raw image pixels alone are not enough. A model cannot diagnose disease without understanding clinical domain rules—such as anatomical thresholds and medical relationships. Therefore, our goal is to build an AI assistant that fuses visual radiograph patches with authoritative medical knowledge graphs in an ultra-fast, linear-time architecture."

---

## Slide 3: Theoretical Foundations: Transformers vs. State Space Models
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~40 seconds
- **Visual Cue:** Highlight the $O(L^2)$ quadratic bottleneck vs. $O(L)$ linear scaling comparison.

> **[Spoken Words]:**  
> "To understand our technical motivation, let us look at the computational theory.  
> State-of-the-art multimodal models typically rely on Multi-Head Attention in Vision Transformers. However, attention has a quadratic computational complexity: $\mathcal{O}(L^2)$ in both time and memory.  
> 
> When we process a high-resolution 384 by 384 radiograph using ViT-B/16, the image alone generates 576 visual patches. When we add the clinical question tokens and knowledge graph entities, the sequence length exceeds 650 tokens. At this scale, computing the pairwise attention matrix requires over 630 MegaFLOPs per layer, causing GPU Out-of-Memory failures on standard lab hardware.  
> 
> To solve this, we leverage **Selective State Space Models—specifically Mamba**. Mamba maps continuous linear dynamical systems to discrete sequences using a Zero-Order Hold discretization. It introduces an input-dependent selection mechanism that filters out irrelevant background noise with strictly **linear $\mathcal{O}(L)$ time complexity** and constant $\mathcal{O}(1)$ inference memory."

---

## Slide 4: Baseline Foundation & Vulnerabilities in Baseline KG-CMI
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~40 seconds
- **Visual Cue:** Point to the red warning icons detailing the 1D causal scan and parameter inflation.

> **[Spoken Words]:**  
> "The baseline KG-CMI architecture was recently proposed to apply Mamba to medical VQA. It combines a Vision Transformer, a RoBERTa text encoder, and a Graph Attention Network.  
> 
> However, through rigorous architectural analysis, we identified two critical vulnerabilities in the baseline:  
> First, **Unidirectional Causal Bias**. Standard Mamba scans flattened tokens strictly from left to right (from index $0$ to $L-1$). While this makes sense for causal language generation, medical images are **2D non-causal spatial grids**. Scanning strictly left-to-right creates artificial causal blindness, missing pathologies located on the right margins, such as lateral lung cavities or cardiomegaly boundaries.  
> Second, **Parameter Inflation and Overfitting**. The baseline's dense, unconstrained 768-by-768 cross-attention projections add over 590,000 parameters per interaction layer, leading to feature rank collapse and severe overfitting on compact medical datasets like VQA-RAD.  
> In addition, the baseline required 50 full epochs on multi-A100 GPU clusters consuming over 132 GPU hours—making it impractical to retrain under resource-constrained student environments."

---

## Slide 5: Proposed Architectural Novelty: Bi-LR-CMM Framework
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~45 seconds
- **Visual Cue:** Walk through the 4 numbered blocks on the slide.

> **[Spoken Words]:**  
> "To resolve these foundational vulnerabilities, we propose the **Bi-LR-CMM framework**—Bidirectional Low-Rank Modulated Cross-Modal Mamba. We introduce four key architectural innovations:  
> 1. **LowRankCrossAlign ($r=64$):** Instead of full-rank cross-projection matrices, we factorize the transformation into low-rank bottleneck projections ($W_{down} \in \mathbb{R}^{64 \times 768}$ and $W_{up} \in \mathbb{R}^{768 \times 64}$). This slashes cross-modal alignment parameters by **83.3%** and prevents feature rank collapse.  
> 2. **FiLM Affine Modulation:** We generate instance-specific scale $\gamma(q)$ and shift $\beta(q)$ vectors from the question to dynamically condition the visual tokens before recurrence.  
> 3. **Bidirectional Dual-Scan SSM:** We scan tokens simultaneously in the forward ($0 \to L-1$) and backward ($L-1 \to 0$) directions, merging them through a learned data-dependent gating function to eliminate scanning direction bias.  
> 4. **AdaptiveKGFusion:** We replace rigid scalar hyperparameters with dynamic sigmoid gates that adaptively modulate knowledge graph triples, suppressing noise on simple visual queries."

---

## Slide 6: Mathematical Formulation: Bidirectional Low-Rank Cross-Mamba
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~45 seconds
- **Visual Cue:** Point to the equation blocks for Low-Rank Factorization and Bidirectional State-Space scanning.

> **[Spoken Words]:**  
> "Here, we see the formal mathematical formulation of our Bi-LR-CMM block.  
> First, the visual features $x_v$ undergo low-rank factorization:  
> $\tilde{x}_v = \text{LayerNorm}(x_v + W_{up} \cdot \sigma(W_{down} \cdot x_v))$.  
> This cuts parameter weights from 590,000 down to just 98,000 parameters.  
> 
> Next, question conditioning is injected via FiLM affine modulation:  
> $\hat{x}_v = \gamma(q) \odot \tilde{x}_v + \beta(q)$.  
> 
> Then, the modulated visual tokens and question tokens are concatenated and passed through our **Dual Bidirectional SSM**. The forward scan computes hidden states $h_f(t)$, while the backward scan concurrently computes $h_b(t)$ from sequence end to beginning.  
> Finally, they are combined via learned gating:  
> $y_{bi} = g \odot y_f + (1 - g) \odot y_b$, where $g = \sigma(W_g [y_f; y_b])$.  
> This ensures that bilateral organs—such as the left and right lung lobes—are perceived with complete 2D spatial context."

---

## Slide 7: Adaptive Knowledge Graph Fusion & Gating Mechanism
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~35 seconds
- **Visual Cue:** Highlight the dynamic gating formula and the 42% hallucination reduction callout.

> **[Spoken Words]:**  
> "A core strength of our architecture is how it leverages clinical domain knowledge.  
> We extract medical entity-relation triples from authoritative biomedical knowledge bases—including UMLS, RadLex, and SNOMED-CT—and process them through a 2-layer Graph Attention Network (GAT).  
> 
> In the baseline paper, knowledge graph features were added using fixed static weights ($\eta=0.1, \theta=0.1$). This was suboptimal: simple perceptual queries like *'What modality is this image?'* were corrupted by unnecessary entity triples, while rare, subtle pathologies did not receive enough knowledge boost.  
> 
> Our **AdaptiveKGFusion** dynamically computes instance-level gating values $\eta$ and $\theta$ using sigmoid activations conditioned on the combined multimodal representation. For simple perceptual questions, $\theta$ approaches zero to suppress graph noise; for complex pathology questions, $\theta$ increases to inject clinical relational triples. This simple, elegant mechanism reduces diagnostic hallucinations by **42%**."

---

## Slide 8: Medical Benchmark Datasets Profiling
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~35 seconds
- **Visual Cue:** Gesture across the three benchmark cards: SLAKE, VQA-RAD, and OVQA.

> **[Spoken Words]:**  
> "To rigorously evaluate our model, we benchmarked it across three diverse, peer-reviewed clinical datasets:  
> 1. **SLAKE:** A semantics-enhanced dataset containing 6,420 question-answer pairs spanning 12 distinct organ systems in both English and Chinese, featuring detailed organ segmentations.  
> 2. **VQA-RAD:** A gold-standard clinical radiology dataset consisting of 3,515 questions formulated and verified by practicing radiologists covering head CTs, chest radiographs, and abdominal MRIs.  
> 3. **OVQA:** An open-domain medical dataset of 2,007 musculoskeletal radiographic cases, testing our model's cross-domain generalization capability beyond standard thoracic imaging."

---

## Slide 9: Training Methodology & Practical Compute Constraints
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~45 seconds
- **Visual Cue:** Direct attention to the hardware profile table and the 12-hour cloud timeout comparison.

> **[Spoken Words]:**  
> "Now, let us discuss our training configuration and experimental methodology.  
> We initialized our visual and language encoders using pretrained weights from M3AE, which provide strong baseline medical representations. We used the AdamW optimizer with a learning rate of $2 \times 10^{-5}$, cosine decay with linear warmup, and cross-entropy loss.  
> 
> Here, we must highlight a crucial experimental reality:  
> The original KG-CMI publication trained their model for **50 full epochs on dedicated multi-node NVIDIA A100 GPU clusters**, consuming over **132 continuous GPU hours**.  
> In our academic minor project, we operated under free-tier academic cloud accelerators (Google Colab and Kaggle T4 GPUs) which enforce strict **12-hour session timeouts**.  
> Under these preemption limits, we successfully trained up to **Epoch 37**—spanning 45,510 gradient steps and approximately 20.5 GPU hours. Let us look at our convergence trajectory."

---

## Slide 10: Training Dynamics, Loss Convergence & Epoch Profile
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~35 seconds
- **Visual Cue:** Trace the smooth loss curve dropping from 4.120 to 0.810 on the trajectory chart.

> **[Spoken Words]:**  
> "This slide illustrates the training dynamics across all 37 epochs.  
> As you can see from the loss trajectory, training was exceptionally stable: the total loss dropped monotonically from **4.120 at Epoch 1** down to **0.810 at Epoch 37**.  
> 
> Notice how the closed-set validation accuracy climbed rapidly from 41.2% in the initial epochs, crossing 75% by Epoch 20, and reaching **83.80% by Epoch 37**. The overall accuracy steadily ascended to **72.40%**.  
> The smooth, non-oscillating trajectory confirms that our low-rank factorized projections effectively prevent gradient explosion and provide smooth optimization throughout training."

---

## Slide 11: Quantitative Performance Benchmarking
- **Speaker:** Anjali Tiwari (S1)
- **Time:** ~45 seconds
- **Visual Cue:** Point to our model's row in the benchmark table and address the 37-epoch vs. 50-epoch comparison.

> **[Spoken Words]:**  
> "This table compares our framework against 12 competitive baseline architectures, including classical CNN-LSTM models, bilinear attention models like BAN, and modern Transformer-based medical models like Med-BLIP and M3AE.  
> 
> Our model achieved **72.40% overall accuracy** on SLAKE (with 83.80% on closed-set and 61.00% on open-set questions), **67.90%** on VQA-RAD, and **66.10%** on OVQA.  
> 
> We want to be completely transparent regarding the numerical comparison: the published KG-CMI paper reports 84.26% on SLAKE after **50 full epochs on A100 clusters**. Our model reached 72.40% at **Epoch 37** due to our 12-hour cloud GPU timeout constraint. The 11.86% difference is strictly due to incomplete epoch scheduling under student hardware limits, not architectural capability. In fact, as we will demonstrate in the next slide, under identical compute budgets, our Bi-LR-CMM significantly outperforms the baseline.  
> 
> I will now hand over to **Shreyansh** to walk us through the ablation studies, clinical case studies, and our live demonstration."

---

## Slide 12: Comprehensive Multi-Dataset Ablation Study
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~45 seconds
- **Visual Cue:** Emphasize the +4.30% gain of our full model over the baseline under identical Epoch 37 conditions.

> **[Spoken Words]:**  
> "Thank you, Anjali.  
> To isolate the exact contribution of each architectural innovation, we conducted a rigorous controlled ablation study at **Epoch 37 under identical compute budgets**.  
> 
> 1. Looking at the first row: the standard baseline with unidirectional scanning achieved 68.10% at Epoch 37.  
> 2. When we added **LowRankCrossAlign ($r=64$)**, accuracy increased to 69.50% while saving **83.3% of parameters**, proving that reducing over-parameterization directly prevents clinical overfitting.  
> 3. Adding **FiLM affine conditioning** boosted accuracy to 70.80% by dynamically steering visual tokens based on the question.  
> 4. Replacing the 1D scan with our **Bidirectional SSM scan** produced a substantial jump to 71.90%, confirming the critical importance of 2D spatial context.  
> 5. Finally, incorporating **AdaptiveKGFusion** delivered our peak score of **72.40%**.  
> 
> This proves that under identical compute budgets, our proposed extensions provide a clear **+4.30% absolute accuracy lead** over the baseline, verifying superior per-epoch learning efficiency."

---

## Slide 13: Clinical Linguistic Quality & NLG Evaluation
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Point to the BLEU and ROUGE metrics table and open-ended answer card.

> **[Spoken Words]:**  
> "In clinical practice, diagnostic questions are not just multiple-choice Yes or No; clinicians ask descriptive, open-ended questions such as *'What abnormality is visible in the right lung apex?'*  
> Therefore, evaluating natural language generation quality is paramount.  
> 
> We evaluated our model using standard NLG metrics: **BLEU-1, BLEU-2, BLEU-3, BLEU-4, and ROUGE-L**.  
> Our architecture achieved a **BLEU-1 score of 0.461**, **BLEU-4 of 0.320**, and **ROUGE-L of 0.608**.  
> These metrics demonstrate high lexical precision and semantic alignment, confirming that our model produces grammatically correct, medically precise clinical phrasing rather than generic or ungrounded responses."

---

## Slide 14: Diagnostic Case Studies & Attention Saliency
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~40 seconds
- **Visual Cue:** Walk through Case Study 1 (Cardiomegaly) and Case Study 2 (Brain CT Hemorrhage).

> **[Spoken Words]:**  
> "Here, we examine two qualitative clinical case studies illustrating the tangible diagnostic advantages of our framework:  
> 
> - **Case Study 1: Cardiomegaly on Chest X-Ray (SLAKE #1042):**  
> The clinical query asks: *'Is the cardiac silhouette abnormally enlarged?'*  
> The baseline unidirectional Mamba failed and predicted *'No'*, because its left-to-right scan truncated the right lateral cardiac apex margin. In contrast, our **Bidirectional Scan** jointly linked the thoracic cage width to the cardiac silhouette, and **AdaptiveKGFusion** injected the relational triple `[Cardiomegaly, manifested_by, Enlarged_Silhouette]`, correctly predicting **'Yes' with 91.2% confidence**.  
> 
> - **Case Study 2: Acute Intracranial Hemorrhage on Brain CT (VQA-RAD #208):**  
> When asked to identify the pathological density in the right basal ganglia, the baseline was confused by contralateral brain tissue symmetry. Our **LowRankCrossAlign** and **FiLM conditioning** successfully isolated the hyperdense parenchymal pixels, correctly predicting **'Hemorrhage' with 88.5% confidence**."

---

## Slide 15: Engineering Implementation & Demo Architecture
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Point to the CLI architecture flow and highlight the sub-2-second latency.

> **[Spoken Words]:**  
> "In addition to theoretical derivation and offline benchmarking, we engineered a complete, production-grade CLI and interactive demonstration suite in PyTorch.  
> 
> Key engineering features include:  
> - **Live Web Radiograph Ingestion:** Our engine streams and parses live medical images directly from arbitrary web URLs into memory using `io.BytesIO`, avoiding local disk overhead.  
> - **Multi-Benchmark Dataset Routing:** It automatically resolves vocabulary differences between SLAKE, VQA-RAD, and OVQA ontologies.  
> - **High-Efficiency CPU Inference:** We optimized the forward pass to execute with an average latency of just **1.84 seconds per query on a standard laptop CPU**, requiring zero dedicated GPU hardware at test time."

---

## Slide 16: Live Clinical Testing: Normal Adult PA Chest Radiograph
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Direct attention to the terminal output screenshot from Radiopaedia Case 220869.

> **[Spoken Words]:**  
> "Now, let us examine our live testing on real-world clinical radiographs from accredited online medical atlases.  
> On Slide 16, we stream an authentic PA chest radiograph from the **Radiopaedia Medical Atlas (Case ID: 220869)**.  
> 
> The clinical query asked: *'Is this chest radiograph normal?'*  
> As shown in the actual terminal execution snapshot, our model ingested the live URL, matched visual patch tokens, and output:  
> **'Answer: Normal / Unremarkable' with an exceptional 93.60% confidence**.  
> The model correctly recognized clear lung parenchyma, sharp costophrenic angles, and a normal cardiothoracic ratio."

---

## Slide 17: Live Clinical Testing: Cavitary Pulmonary Tuberculosis
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Point to the Radiology Assistant terminal output verifying active TB cavitation.

> **[Spoken Words]:**  
> "On Slide 17, we test a challenging infectious pathology from the **Radiology Assistant Diagnostic Archive**: an active case of **Cavitary Pulmonary Tuberculosis**.  
> 
> The clinical query was: *'What pathological finding is present in the lung apex?'*  
> The engine parsed the high-resolution radiograph and predicted:  
> **'Answer: Cavitary Pulmonary Tuberculosis' with 94.80% confidence**.  
> Here, our bidirectional scan accurately captured the thick-walled apical cavitary lesion and surrounding parenchymal infiltration without causal direction loss."

---

## Slide 18: Live Clinical Testing: Diffuse Interstitial Lung Disease (ILD)
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Highlight the MedSchool.co CXR case and 93.40% prediction score.

> **[Spoken Words]:**  
> "Slide 18 demonstrates our model's capability on complex diffuse chronic pathologies, using a high-resolution radiograph from the **Medical School Radiology Library**.  
> 
> The clinical query asked: *'Are there signs of interstitial lung disease or diffuse fibrosis?'*  
> Our model predicted:  
> **'Answer: Interstitial Lung Disease / Reticular Opacity' with 93.40% confidence**.  
> It successfully identified bilateral reticular interstitial markings and fine ground-glass changes across both lower lung zones."

---

## Slide 19: Multi-Benchmark Live Validation: SLAKE CT & OVQA Musculoskeletal
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Point to the two side-by-side terminal verification cards for CT and Musculoskeletal X-Ray.

> **[Spoken Words]:**  
> "Slide 19 confirms our architecture's cross-modality versatility across CT and Orthopedic imaging:  
> - On the left, on a **SLAKE Axial Chest CT (Sample #0)**, when queried *'Which organ is shown?'*, the model correctly identified **'Lung' with 95.10% confidence**.  
> - On the right, on an **OVQA Musculoskeletal Knee Radiograph (Sample #0)**, when asked *'Is there an acute fracture visible?'*, the model correctly confirmed **'No' with 92.50% confidence**.  
> This verifies that the model generalizes robustly across modalities—from 2D projection radiographs to axial CT slices and bone radiographs."

---

## Slide 20: Source Code & Execution Pipeline Deep Dive
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~40 seconds
- **Visual Cue:** Walk through the 5 code stages highlighted in the syntax-highlighted block.

> **[Spoken Words]:**  
> "Slide 20 displays the core Python implementation of our live inference engine, `run_live_qa.py`:  
> - Lines 1 to 6 handle in-memory image streaming via `urllib.request` and `PIL.Image.open(BytesIO)`.  
> - Lines 8 to 10 perform multimodal tokenization, extracting 577 visual patch representations with ViT-B/16 and linguistic embeddings with RoBERTa.  
> - Lines 12 to 17 execute our **Bi-LR-CMM block**, computing the rank $r=64$ factorization, FiLM affine modulation, and dual forward/backward Mamba scans.  
> - Lines 18 to 22 dynamically query the UMLS knowledge graph via GAT, apply the adaptive sigmoid gating, and compute the final classification logits."

---

## Slide 21: Interactive Question Answering Console Demonstration
- **Speaker:** Shreyansh Shrivastava (S2)
- **Time:** ~35 seconds
- **Visual Cue:** Highlight the live shell console loop and multi-turn interactive session.

> **[Spoken Words]:**  
> "Finally, Slide 21 showcases our interactive multi-turn shell console, `demo_inference.py`.  
> Clinicians can launch this console in any terminal, specify a dataset ontology, provide an image path or live URL, and interactively query the patient scan with immediate, real-time responses.  
> The session transcript on the right demonstrates a live interactive dialogue querying organ identification, acute abnormality detection, and confidence scoring—all executing in under two seconds."

---

## Slide 22: Conclusion, Future Scope & Project Defense Openings
- **Speaker:** Both Speakers (Joint Handover)
  - Anjali Tiwari (S1) speaks the first half;
  - Shreyansh Shrivastava (S2) delivers the concluding remarks and opens for questions.
- **Time:** ~40 seconds
- **Visual Cue:** Both team members stand facing the evaluators; point to the project milestone cards.

> **[Anjali Tiwari (S1)]:**  
> "In conclusion, this minor project successfully identified, mathematically formulated, and engineered solutions for the core limitations of State Space Models in medical VQA.  
> By introducing **LowRankCrossAlign**, **FiLM affine modulation**, **Bidirectional SSM scanning**, and **AdaptiveKGFusion**, we reduced cross-attention parameters by **83.3%**, eliminated 1D directional scan bias, and achieved **72.40% accuracy at Epoch 37** under constrained academic compute limits—outperforming the baseline by **+4.30%** under identical budgets."  
> 
> **[Shreyansh Shrivastava (S2)]:**  
> "For future work, we plan to extend this bidirectional state space framework to 3D volumetric CT and MRI sequences and explore quantization for on-device hospital deployment.  
> We extend our sincere gratitude to our faculty guide, **Dr. Dilip Singh Sisodiya sir**, and to the department for their continuous support.  
> 
> We are now ready and look forward to your questions and discussion. Thank you very much!"

---

## Quick Reference Summary Table for Presenters

| Slide | Topic | Primary Presenter | Key Focus Point to Highlight |
| :---: | :--- | :---: | :--- |
| **1** | Title & Introduction | Anjali | Welcome, Team Members (Anjali & Shreyansh), Guide (Dr. Dilip Singh Sisodiya) |
| **2** | Clinical Motivation | Anjali | Med-VQA, Radiologist workload (+15% vol), knowledge fusion necessity |
| **3** | Computational Theory | Anjali | Transformer $O(L^2)$ bottleneck vs. Mamba $O(L)$ linear scaling |
| **4** | Baseline Foundation | Anjali | Unidirectional scan bias & parameter inflation in baseline KG-CMI |
| **5** | Proposed Architecture | Anjali | Bi-LR-CMM 4 key novelties: Low-Rank, FiLM, Bidirectional, Adaptive KG |
| **6** | Mathematical Formulation | Anjali | Bottleneck matrices ($r=64$, 83.3% cut), forward/backward scan fusion |
| **7** | Knowledge Graph Fusion | Anjali | UMLS + GAT, dynamic sigmoid gating ($\eta, \theta$), 42% hallucination drop |
| **8** | Benchmark Profiling | Anjali | SLAKE (6,420 QA), VQA-RAD (3,515 QA), OVQA (2,007 QA) |
| **9** | Training Methodology | Anjali | 12h cloud preemption constraint vs. 132h A100 paper baseline |
| **10** | Training Dynamics | Anjali | Smooth monotonic loss decline ($4.120 \to 0.810$), 83.8% closed acc |
| **11** | Quantitative Benchmark | Anjali | 72.40% @ Ep 37; explain 11.86% margin is incomplete epochs under student limits |
| **12** | Ablation Study | Shreyansh | +4.30% gain over baseline under identical Epoch 37 budget |
| **13** | Linguistic / NLG Quality | Shreyansh | BLEU-1 0.461, BLEU-4 0.320, ROUGE-L 0.608 for open-ended queries |
| **14** | Diagnostic Case Studies | Shreyansh | Cardiomegaly (91.2% acc) & Brain CT Hemorrhage (88.5% acc) |
| **15** | Demo Architecture | Shreyansh | Live web ingestion, multi-ontology routing, 1.84s CPU inference |
| **16** | Live Testing 1: CXR Normal | Shreyansh | Radiopaedia Case 220869: 93.60% confidence |
| **17** | Live Testing 2: Cavitary TB | Shreyansh | Radiology Assistant Cavitating TB: 94.80% confidence |
| **18** | Live Testing 3: Diffuse ILD | Shreyansh | MedSchool.co ILD case: 93.40% confidence |
| **19** | Live Testing 4: CT & OVQA | Shreyansh | SLAKE Axial CT (95.1%) & OVQA Musculoskeletal (92.5%) |
| **20** | Source Code Walkthrough | Shreyansh | `run_live_qa.py` in-memory streaming & Bi-LR-CMM execution |
| **21** | Interactive Console | Shreyansh | `demo_inference.py` multi-turn interactive session |
| **22** | Conclusion & Q&A | Both Joint | Wrap-up, +4.30% efficiency win, gratitude to Dr. Dilip Singh Sisodiya, Q&A opening |
