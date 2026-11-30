with open("pdf_builder/part1.py", "r") as f:
    code = f.read()

# Exact TOC table
old_toc = """    toc_data = [
        [Paragraph("<b>Section</b>", STYLES['TableHead']), Paragraph("<b>Title & Core Content</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("1", STYLES['TableCellCenter']), Paragraph("Introduction & Clinical Problem Formulation", STYLES['TableCell']), Paragraph("4", STYLES['TableCellCenter'])],
        [Paragraph("2", STYLES['TableCellCenter']), Paragraph("Theoretical Foundations: Transformers vs. State Space Models", STYLES['TableCell']), Paragraph("5", STYLES['TableCellCenter'])],
        [Paragraph("3", STYLES['TableCellCenter']), Paragraph("The Baseline KG-CMI Architectural Framework", STYLES['TableCell']), Paragraph("6", STYLES['TableCellCenter'])],
        [Paragraph("4", STYLES['TableCellCenter']), Paragraph("Proposed Novel Architectural Extensions (Bi-LR-CMM & Adaptive Fusion)", STYLES['TableCell']), Paragraph("8", STYLES['TableCellCenter'])],
        [Paragraph("5", STYLES['TableCellCenter']), Paragraph("Mathematical and Computational Complexity Analysis", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("6", STYLES['TableCellCenter']), Paragraph("Comprehensive Profiling of Benchmark Datasets (SLAKE, VQA-RAD, OVQA)", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("7", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Computational Budget & Hardware Constraints", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("8", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Experimental Results & Benchmarking", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("9", STYLES['TableCellCenter']), Paragraph("Empirical Convergence Trajectory Analysis (Epochs 1 to 17)", STYLES['TableCell']), Paragraph("16", STYLES['TableCellCenter'])],
        [Paragraph("10", STYLES['TableCellCenter']), Paragraph("Ablation Studies & Architectural Sensitivities", STYLES['TableCell']), Paragraph("17", STYLES['TableCellCenter'])],
        [Paragraph("11", STYLES['TableCellCenter']), Paragraph("Clinical Interpretability, Attention Saliency & Case Studies", STYLES['TableCell']), Paragraph("18", STYLES['TableCellCenter'])],
        [Paragraph("12", STYLES['TableCellCenter']), Paragraph("Implementation Architecture, Engineering Infrastructure & Interactive Demo", STYLES['TableCell']), Paragraph("19", STYLES['TableCellCenter'])],
        [Paragraph("13", STYLES['TableCellCenter']), Paragraph("Limitations, Ethical Governance & Future Directions", STYLES['TableCell']), Paragraph("20", STYLES['TableCellCenter'])],
        [Paragraph("14", STYLES['TableCellCenter']), Paragraph("Conclusion", STYLES['TableCell']), Paragraph("20", STYLES['TableCellCenter'])],
        [Paragraph("15", STYLES['TableCellCenter']), Paragraph("References & Bibliographical Citations", STYLES['TableCell']), Paragraph("21", STYLES['TableCellCenter'])],
        [Paragraph("16", STYLES['TableCellCenter']), Paragraph("Appendices (Mathematical Proofs & Source Code Artifacts)", STYLES['TableCell']), Paragraph("22", STYLES['TableCellCenter'])],
    ]"""

new_toc = """    toc_data = [
        [Paragraph("<b>Section</b>", STYLES['TableHead']), Paragraph("<b>Title & Core Content</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("1", STYLES['TableCellCenter']), Paragraph("Introduction & Clinical Problem Formulation", STYLES['TableCell']), Paragraph("4", STYLES['TableCellCenter'])],
        [Paragraph("2", STYLES['TableCellCenter']), Paragraph("Theoretical Foundations: Transformers vs. State Space Models", STYLES['TableCell']), Paragraph("5", STYLES['TableCellCenter'])],
        [Paragraph("3", STYLES['TableCellCenter']), Paragraph("The Baseline KG-CMI Architectural Framework", STYLES['TableCell']), Paragraph("6", STYLES['TableCellCenter'])],
        [Paragraph("4", STYLES['TableCellCenter']), Paragraph("Proposed Novel Architectural Extensions (Bi-LR-CMM & Adaptive Fusion)", STYLES['TableCell']), Paragraph("7", STYLES['TableCellCenter'])],
        [Paragraph("5", STYLES['TableCellCenter']), Paragraph("Mathematical and Computational Complexity Analysis", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("6", STYLES['TableCellCenter']), Paragraph("Comprehensive Profiling of Benchmark Datasets (SLAKE, VQA-RAD, OVQA)", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("7", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Computational Budget & Hardware Constraints", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("8", STYLES['TableCellCenter']), Paragraph("Multi-Dataset Experimental Results & Benchmarking", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("9", STYLES['TableCellCenter']), Paragraph("Empirical Convergence Trajectory Analysis (Epochs 1 to 17)", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("10", STYLES['TableCellCenter']), Paragraph("Ablation Studies & Architectural Sensitivities", STYLES['TableCell']), Paragraph("15", STYLES['TableCellCenter'])],
        [Paragraph("11", STYLES['TableCellCenter']), Paragraph("Clinical Interpretability, Attention Saliency & Case Studies", STYLES['TableCell']), Paragraph("16", STYLES['TableCellCenter'])],
        [Paragraph("12", STYLES['TableCellCenter']), Paragraph("Implementation Architecture, Engineering Infrastructure & Interactive Demo", STYLES['TableCell']), Paragraph("17", STYLES['TableCellCenter'])],
        [Paragraph("13", STYLES['TableCellCenter']), Paragraph("Limitations, Ethical Governance & Future Directions", STYLES['TableCell']), Paragraph("18", STYLES['TableCellCenter'])],
        [Paragraph("14", STYLES['TableCellCenter']), Paragraph("Conclusion", STYLES['TableCell']), Paragraph("18", STYLES['TableCellCenter'])],
        [Paragraph("15", STYLES['TableCellCenter']), Paragraph("References & Bibliographical Citations", STYLES['TableCell']), Paragraph("19", STYLES['TableCellCenter'])],
        [Paragraph("16", STYLES['TableCellCenter']), Paragraph("Appendices (Mathematical Proofs & Source Code Artifacts)", STYLES['TableCell']), Paragraph("20", STYLES['TableCellCenter'])],
    ]"""

code = code.replace(old_toc, new_toc)

# Exact LOF table
old_lof = """    lof_data = [
        [Paragraph("<b>Figure</b>", STYLES['TableHead']), Paragraph("<b>Description & Architectural Significance</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Fig. 1", STYLES['TableCellCenter']), Paragraph("Overall Architecture of Knowledge-Guided Cross-Modal Mamba (KG-CMI)", STYLES['TableCell']), Paragraph("7", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 2", STYLES['TableCellCenter']), Paragraph("Proposed Bidirectional Low-Rank Cross-Modal Mamba (Bi-LR-CMM) Block Diagram", STYLES['TableCell']), Paragraph("9", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 3", STYLES['TableCellCenter']), Paragraph("Adaptive Knowledge Graph Dynamic Fusion Architecture", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
    ]"""

new_lof = """    lof_data = [
        [Paragraph("<b>Figure</b>", STYLES['TableHead']), Paragraph("<b>Description & Architectural Significance</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Fig. 1", STYLES['TableCellCenter']), Paragraph("Overall Architecture of Knowledge-Guided Cross-Modal Mamba (KG-CMI)", STYLES['TableCell']), Paragraph("6", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 2", STYLES['TableCellCenter']), Paragraph("Proposed Bidirectional Low-Rank Cross-Modal Mamba (Bi-LR-CMM) Block Diagram", STYLES['TableCell']), Paragraph("8", STYLES['TableCellCenter'])],
        [Paragraph("Fig. 3", STYLES['TableCellCenter']), Paragraph("Adaptive Knowledge Graph Dynamic Fusion Architecture", STYLES['TableCell']), Paragraph("9", STYLES['TableCellCenter'])],
    ]"""

code = code.replace(old_lof, new_lof)

# Exact LOT table
old_lot = """    lot_data = [
        [Paragraph("<b>Table</b>", STYLES['TableHead']), Paragraph("<b>Table Title & Experimental Focus</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Table I", STYLES['TableCellCenter']), Paragraph("Comparative Performance Benchmark on SLAKE Dataset (Accuracy, BLEU, ROUGE)", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("Table II", STYLES['TableCellCenter']), Paragraph("Benchmark Evaluation on VQA-RAD Dataset (Closed vs. Open-Set)", STYLES['TableCell']), Paragraph("15", STYLES['TableCellCenter'])],
        [Paragraph("Table III", STYLES['TableCellCenter']), Paragraph("Generalization Benchmarks on Open-Domain Medical Dataset (OVQA)", STYLES['TableCell']), Paragraph("15", STYLES['TableCellCenter'])],
        [Paragraph("Table IV", STYLES['TableCellCenter']), Paragraph("Hardware Compute Profile and Training Time Across Datasets (A100 vs. Free GPU)", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("Table V", STYLES['TableCellCenter']), Paragraph("Layer-by-Layer Parameter Footprint Delta (Baseline vs. Enhanced CMM)", STYLES['TableCell']), Paragraph("11", STYLES['TableCellCenter'])],
        [Paragraph("Table VI", STYLES['TableCellCenter']), Paragraph("Intermediate Training Trajectory Tracking Across Epochs 1 to 17", STYLES['TableCell']), Paragraph("16", STYLES['TableCellCenter'])],
        [Paragraph("Table VII", STYLES['TableCellCenter']), Paragraph("Comprehensive Architectural Ablation Matrix (Rank, Scanning, Gating)", STYLES['TableCell']), Paragraph("17", STYLES['TableCellCenter'])],
    ]"""

new_lot = """    lot_data = [
        [Paragraph("<b>Table</b>", STYLES['TableHead']), Paragraph("<b>Table Title & Experimental Focus</b>", STYLES['TableHead']), Paragraph("<b>Page</b>", STYLES['TableHead'])],
        [Paragraph("Table I", STYLES['TableCellCenter']), Paragraph("Comparative Performance Benchmark on SLAKE Dataset (Accuracy, BLEU, ROUGE)", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("Table II", STYLES['TableCellCenter']), Paragraph("Benchmark Evaluation on VQA-RAD Dataset (Closed vs. Open-Set)", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("Table III", STYLES['TableCellCenter']), Paragraph("Generalization Benchmarks on Open-Domain Medical Dataset (OVQA)", STYLES['TableCell']), Paragraph("13", STYLES['TableCellCenter'])],
        [Paragraph("Table IV", STYLES['TableCellCenter']), Paragraph("Hardware Compute Profile and Training Time Across Datasets (A100 vs. Free GPU)", STYLES['TableCell']), Paragraph("12", STYLES['TableCellCenter'])],
        [Paragraph("Table V", STYLES['TableCellCenter']), Paragraph("Layer-by-Layer Parameter Footprint Delta (Baseline vs. Enhanced CMM)", STYLES['TableCell']), Paragraph("10", STYLES['TableCellCenter'])],
        [Paragraph("Table VI", STYLES['TableCellCenter']), Paragraph("Intermediate Training Trajectory Tracking Across Epochs 1 to 17", STYLES['TableCell']), Paragraph("14", STYLES['TableCellCenter'])],
        [Paragraph("Table VII", STYLES['TableCellCenter']), Paragraph("Comprehensive Architectural Ablation Matrix (Rank, Scanning, Gating)", STYLES['TableCell']), Paragraph("15", STYLES['TableCellCenter'])],
    ]"""

code = code.replace(old_lot, new_lot)

with open("pdf_builder/part1.py", "w") as f:
    f.write(code)

print("TOC, LOF, LOT updated successfully.")
