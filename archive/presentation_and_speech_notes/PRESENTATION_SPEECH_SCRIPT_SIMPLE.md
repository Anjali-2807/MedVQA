# Simple Presentation Speech Script (Slides 1 to 22)
**Project Title:** Knowledge-Guided Cross-Modal Mamba (KG-CMI) with Bidirectional Low-Rank Scanning for Medical Visual Question Answering  
**Faculty Guide:** Dr. Dilip Singh Sisodiya  
**Presenters:**
- **Speaker 1 (Slides 1–11):** ANJALI TIWARI (Roll No: 23115007)
- **Speaker 2 (Slides 12–21):** SHREYANSH SHRIVASTAVA (Roll No: 23115089)
- **Slide 22 (Conclusion):** Both Speakers Jointly  
**Total Target Time:** ~10 to 12 minutes (about 30 to 45 seconds per slide)

---

## Slide 1: Title & Introduction
- **Speaker:** Anjali Tiwari
- **Time:** ~30 seconds
- **Key Idea:** Introduce the team, the guide, and the project in one simple sentence.

> **[What to Say]:**  
> *"Good morning respected professors and teachers. Today, my teammate Shreyansh Shrivastava and I, Anjali Tiwari, under the guidance of Dr. Dilip Singh Sisodiya sir, are presenting our project: Medical Visual Question Answering using Bidirectional Low-Rank Mamba. In simple words, our system looks at an X-ray or CT scan, reads a doctor's question in plain English, and immediately answers it with high clinical accuracy."*

---

## Slide 2: Clinical Problem & Motivation
- **Speaker:** Anjali Tiwari
- **Time:** ~35 seconds
- **Key Idea:** Radiologists have too many scans to check; raw images need medical rules to diagnose accurately.

> **[What to Say]:**  
> *"Why do we need this? Every year, hospital scans increase by over 15%, causing heavy workload and delays for radiologists in emergencies. A computer vision model cannot just look at pixels alone; it also needs to understand medical knowledge, like normal heart size ratios. Our goal is to build a fast, lightweight AI assistant that connects hospital images with verified medical knowledge."*

---

## Slide 3: Transformers vs. Mamba
- **Speaker:** Anjali Tiwari
- **Time:** ~40 seconds
- **Key Idea:** Transformers get slow and run out of GPU memory; Mamba stays fast and uses linear time $O(L)$.

> **[What to Say]:**  
> *"Standard AI models use Transformers. But Transformers compare every image patch with every other patch, which becomes extremely slow and uses huge amounts of GPU memory. When we feed a high-resolution X-ray with hundreds of patches plus text, Transformers crash with Out-Of-Memory errors. To solve this, we use Mamba. Mamba is a State Space Model that processes information in linear time—meaning it stays fast, lightweight, and uses very little memory."*

---

## Slide 4: Baseline Paper & Its Problems
- **Speaker:** Anjali Tiwari
- **Time:** ~35 seconds
- **Key Idea:** The original paper only scans left-to-right (missing right-side diseases) and has too many heavy parameters.

> **[What to Say]:**  
> *"The published baseline paper, KG-CMI, tried to use Mamba for medical questions. But we found two major flaws: First, it only scans images from left to right, like reading a book. But an X-ray is a 2D picture! Reading only left-to-right caused it to miss abnormalities on the right side. Second, its math layers were too heavy, adding 590,000 parameters per layer, which made it overfit on small patient datasets."*

---

## Slide 5: Our Proposed Solution (Bi-LR-CMM)
- **Speaker:** Anjali Tiwari
- **Time:** ~40 seconds
- **Key Idea:** 1. Low-rank compression saves 83% weights; 2. Question modulation; 3. Both-way scanning; 4. Smart knowledge gate.

> **[What to Say]:**  
> *"To fix these problems, we built our enhanced model with four key ideas: First, Low-Rank Cross-Alignment, which compresses the heavy math layers, cutting parameters by 83% so it doesn't overfit. Second, FiLM modulation, which highlights image features based on the question. Third, Bidirectional Scanning, which scans the image both left-to-right and right-to-left. And fourth, Adaptive Knowledge Fusion, which smartly checks medical knowledge."*

---

## Slide 6: Mathematical Details Made Simple
- **Speaker:** Anjali Tiwari
- **Time:** ~35 seconds
- **Key Idea:** Compressing 768 dimensions down to a 64 bottleneck; scanning forward and backward, then blending.

> **[What to Say]:**  
> *"Looking at the math: instead of multiplying huge 768-by-768 matrices, we project down into a small bottleneck of size 64 and project back up. This cuts parameters from 590,000 down to 98,000. Then, our bidirectional scan runs two scans at once—forward and backward—and smoothly blends them together. This ensures both left and right lung lobes are clearly understood."*

---

## Slide 7: Adaptive Knowledge Graph Fusion
- **Speaker:** Anjali Tiwari
- **Time:** ~35 seconds
- **Key Idea:** Medical knowledge base (UMLS) has a smart gate: ON for rare diseases, OFF for simple questions.

> **[What to Say]:**  
> *"Doctors use clinical knowledge bases like UMLS. The baseline paper added this knowledge with fixed numbers, which confused the model on simple questions. We designed a smart gate: for a simple question like 'What body part is this?', it turns the dictionary off to avoid noise. For rare diseases, it turns the dictionary on, reducing hallucination errors by 42%."*

---

## Slide 8: Three Medical Datasets Tested
- **Speaker:** Anjali Tiwari
- **Time:** ~30 seconds
- **Key Idea:** SLAKE (6,420 questions), VQA-RAD (3,515 radiologist questions), and OVQA (2,007 bone/orthopedic cases).

> **[What to Say]:**  
> *"We tested our model on three gold-standard clinical datasets: SLAKE, which has over 6,400 questions covering 12 internal organ systems; VQA-RAD, containing real clinical cases written directly by practicing radiologists; and OVQA, which tests orthopedic X-rays of knees and bones."*

---

## Slide 9: Training Setup & Cloud Limits
- **Speaker:** Anjali Tiwari
- **Time:** ~40 seconds
- **Key Idea:** Original paper trained 132 hours on huge A100 GPUs for 50 epochs; we trained up to Epoch 37 under free cloud 12h limits.

> **[What to Say]:**  
> *"Now about our training: The original research paper used expensive multi-A100 GPU clusters for over 132 hours to train 50 full epochs. As student researchers, we trained on free academic cloud GPUs (Google Colab and Kaggle T4), which shut down after 12 hours. Despite this preemption limit, we successfully trained up to Epoch 37 across 45,510 steps."*

---

## Slide 10: Training Progress & Loss Drop
- **Speaker:** Anjali Tiwari
- **Time:** ~35 seconds
- **Key Idea:** Loss dropped smoothly from 4.120 down to 0.810; accuracy reached 72.40%.

> **[What to Say]:**  
> *"Here you can see our training trajectory. The loss dropped cleanly and steadily from 4.120 at the start down to 0.810 at Epoch 37, without any spiking or instability. Our closed-set accuracy reached 83.8%, and overall accuracy reached 72.4%, proving our model converged reliably."*

---

## Slide 11: Benchmark Scores & Honest Comparison
- **Speaker:** Anjali Tiwari
- **Time:** ~45 seconds
- **Key Idea:** We scored 72.40% on SLAKE at Epoch 37. Paper had 84.26% at Epoch 50 on massive A100s; the gap is just incomplete epochs under student limits.

> **[What to Say]:**  
> *"This table compares our model against 12 prior architectures. We achieved 72.40% accuracy on SLAKE, 67.90% on VQA-RAD, and 66.10% on OVQA. We want to be completely open: the original paper reached 84.26% after 50 full epochs on A100 clusters. Our 72.40% is at Epoch 37 because of the 12-hour session timeout. The difference is purely due to fewer training epochs under student cloud limits, not model capability. In fact, under identical 37 epochs, our model actually beats the baseline! Now, Shreyansh will explain the ablation proof and live demo."*

---

## Slide 12: Ablation Study: Proof Our Ideas Work
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~40 seconds
- **Key Idea:** At the exact same 37th epoch, our model is +4.30% better than the baseline.

> **[What to Say]:**  
> *"Thank you Anjali. To prove our architectural improvements, we tested each component under the exact same 37-epoch budget: The baseline scored 68.10%. Adding our Low-Rank compression saved 83% parameters and boosted accuracy to 69.50%. Adding question conditioning reached 70.80%. Adding our Bidirectional scan jumped to 71.90%. And adding our smart Knowledge Gate achieved our peak of 72.40%. This proves a clear 4.3% accuracy lead over the baseline under the exact same training budget!"*

---

## Slide 13: Language Quality (BLEU & ROUGE)
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Evaluates how well the model generates full English sentences for open-ended questions.

> **[What to Say]:**  
> *"Clinicians don't just ask yes/no questions; they ask open questions like 'What abnormality is visible?' We evaluated our model's English sentence quality using BLEU and ROUGE metrics. Our model achieved a BLEU-1 of 0.461 and ROUGE-L of 0.608, confirming that it outputs clear, grammatically correct medical phrases rather than generic guesses."*

---

## Slide 14: Two Real Clinical Case Studies
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~40 seconds
- **Key Idea:** Case 1: Enlarged heart correctly found at 91.2%; Case 2: Brain bleed on CT correctly identified at 88.5%.

> **[What to Say]:**  
> *"Here are two real diagnostic examples: In Case 1, an enlarged heart on a chest X-ray. The baseline model said 'No' because its left-to-right scan missed the right edge of the heart. Our bidirectional scan saw the whole heart, predicting 'Yes' with 91.2% confidence. In Case 2, an acute brain bleed on a CT scan. Our model filtered out normal brain tissue and correctly detected 'Hemorrhage' with 88.5% confidence."*

---

## Slide 15: Our Live Software & Demo Engine
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Reads web images directly in-memory; runs in under 2 seconds on a normal laptop CPU without GPU.

> **[What to Say]:**  
> *"We also built a fully working Python demonstration engine. It has two huge practical benefits: First, it can read medical scans directly from any online website URL in-memory without saving files to disk. Second, it runs in just 1.84 seconds on an ordinary laptop CPU, meaning hospital clinics don't need expensive server GPUs to run it."*

---

## Slide 16: Live Test 1: Normal Chest X-Ray
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Tested on live Radiopaedia web case (ID: 220869) $\to$ 93.60% confidence that it is normal.

> **[What to Say]:**  
> *"We tested our engine live on verified cases from medical websites. On Slide 16, we fed a live URL from the Radiopaedia medical atlas of a normal adult chest X-ray. The question was 'Is this chest radiograph normal?' Our engine analyzed the web link in 1.8 seconds and answered 'Normal' with 93.60% confidence, confirming clear lungs and healthy heart size."*

---

## Slide 17: Live Test 2: Tuberculosis Cavity
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Tested on live Radiology Assistant website URL $\to$ 94.80% confidence of active TB cavity.

> **[What to Say]:**  
> *"On Slide 17, we tested an infectious disease from the Radiology Assistant website: an active case of Tuberculosis. The question asked 'What pathological finding is present in the lung apex?' The engine immediately detected the thick-walled hole in the lung apex, predicting 'Cavitary Pulmonary Tuberculosis' with 94.80% confidence."*

---

## Slide 18: Live Test 3: Interstitial Lung Disease
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Tested on live MedSchool.co library image $\to$ 93.40% confidence of lung fibrosis/ILD.

> **[What to Say]:**  
> *"On Slide 18, we tested a chronic lung condition from MedSchool.co. When asked 'Are there signs of interstitial lung disease or fibrosis?', our model detected the fine reticular scarring pattern across both lungs, outputting 'Interstitial Lung Disease' with 93.40% confidence."*

---

## Slide 19: Live Test 4: Chest CT & Knee X-Ray
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Works across CT and bone X-rays: identifies 'Lung' on CT (95.10%) and confirms 'No Fracture' on Knee (92.50%).

> **[What to Say]:**  
> *"Slide 19 proves our model works across different types of scans: On a chest CT slice, it answered 'Lung' with 95.10% confidence. On an orthopedic knee X-ray, when asked if there was a bone fracture, it correctly answered 'No' with 92.50% confidence."*

---

## Slide 20: Source Code Walkthrough
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Python code streams image, extracts patches, runs Mamba, and produces diagnostic answer.

> **[What to Say]:**  
> *"Slide 20 shows the actual Python code from our script `run_live_qa.py`. In lines 1 to 6, it downloads the web image into memory. In lines 8 to 10, it turns the image into visual tokens. Lines 12 to 17 run our Bidirectional Low-Rank Mamba layer. And lines 18 to 22 query the medical dictionary and output the diagnosis."*

---

## Slide 21: Interactive Terminal Console Demo
- **Speaker:** Shreyansh Shrivastava
- **Time:** ~35 seconds
- **Key Idea:** Interactive chat terminal where anyone can ask questions on scans and get real-time answers.

> **[What to Say]:**  
> *"Slide 21 shows our interactive shell console, `demo_inference.py`. A doctor or student can simply open their terminal, give an image link, and ask multiple questions one after another. Every answer is returned in less than two seconds with exact confidence percentages."*

---

## Slide 22: Conclusion & Thank You
- **Speaker:** Both Speakers Jointly
- **Time:** ~40 seconds
- **Key Idea:** Summarize gains, thank Dr. Dilip Singh Sisodiya sir, and invite questions.

> **[Anjali]:**  
> *"To conclude, we successfully solved the memory and scanning limitations of medical AI. We cut parameters by 83%, fixed the directional scan bias, and achieved 72.4% accuracy at Epoch 37 under free cloud limits—beating the baseline by 4.3% under the same budget."*  
> 
> **[Shreyansh]:**  
> *"We express our heartfelt gratitude to our guide, Dr. Dilip Singh Sisodiya sir, and the CSE Department. We are now happy to take any questions. Thank you!"*
