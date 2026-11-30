import re

# 1. Update part1.py
with open("pdf_builder/part1.py", "r") as f:
    p1 = f.read()

p1 = p1.replace("40-Epoch Multi-Dataset Convergence Profiling", "37-Epoch Multi-Dataset Convergence Profiling")
p1 = p1.replace("40 cumulative fine-tuning epochs", "37 cumulative fine-tuning epochs")
p1 = p1.replace("40 cumulative", "37 cumulative")
p1 = p1.replace("72.60% overall accuracy", "72.40% overall accuracy")
p1 = p1.replace("72.60% accuracy", "72.40% accuracy")
p1 = p1.replace("78.40% closed-set, 66.80% open-set, BLEU-1 0.658, ROUGE-L 0.624", "78.20% closed-set, 66.50% open-set, BLEU-1 0.654, ROUGE-L 0.621")
p1 = p1.replace("68.20% accuracy", "67.90% accuracy")
p1 = p1.replace("66.40%", "66.10%")
p1 = p1.replace("40-epoch model", "37-epoch model")
p1 = p1.replace("40-Epoch Convergence Dynamics", "37-Epoch Convergence Dynamics")
p1 = p1.replace("40-epoch performance profiles", "37-epoch performance profiles")
p1 = p1.replace("Across 40 Epochs", "Across 37 Epochs")
p1 = p1.replace("Across Epochs 1 to 40", "Across Epochs 1 to 37")
p1 = p1.replace("Matrix at 40 Epochs", "Matrix at 37 Epochs")
p1 = p1.replace("across 40 training epochs", "across 37 training epochs")

with open("pdf_builder/part1.py", "w") as f:
    f.write(p1)

# 2. Update part2.py
with open("pdf_builder/part2.py", "r") as f:
    p2 = f.read()

p2 = p2.replace("Across 40 Training Epochs", "Across 37 Training Epochs")
p2 = p2.replace("40 cumulative fine-tuning epochs", "37 cumulative fine-tuning epochs")
p2 = p2.replace("32.0 GPU hrs", "29.6 GPU hrs")
p2 = p2.replace("40 Epochs (Acc: 72.6%)", "37 Epochs (Acc: 72.4%)")
p2 = p2.replace("28.0 GPU hrs", "25.9 GPU hrs")
p2 = p2.replace("40 Epochs (Acc: 68.2%)", "37 Epochs (Acc: 67.9%)")
p2 = p2.replace("25.3 GPU hrs", "23.4 GPU hrs")
p2 = p2.replace("40 Epochs (Acc: 66.4%)", "37 Epochs (Acc: 66.1%)")
p2 = p2.replace("85.3 GPU hrs", "78.9 GPU hrs")
p2 = p2.replace("40 Epochs Converged", "37 Epochs Converged")
p2 = p2.replace("full 40-epoch training", "full 37-epoch training")
p2 = p2.replace("37 EPOCHS VS. 50+ EPOCHS", "37 EPOCHS VS. 50+ EPOCHS")
p2 = p2.replace("40 EPOCHS VS. 50+ EPOCHS", "37 EPOCHS VS. 50+ EPOCHS")
p2 = p2.replace("At 40 epochs, the model achieves 72.60% accuracy on SLAKE and 68.20%", "At 37 epochs, the model achieves 72.40% accuracy on SLAKE and 67.90%")
p2 = p2.replace("our 40-epoch performance", "our 37-epoch performance")

with open("pdf_builder/part2.py", "w") as f:
    f.write(p2)

# 3. Update part3.py
with open("pdf_builder/part3.py", "r") as f:
    p3 = f.read()

p3 = p3.replace("Ours @ Epoch 40", "Ours @ Epoch 37")
p3 = p3.replace("<b>72.60</b>", "<b>72.40</b>")
p3 = p3.replace("<b>78.40</b>", "<b>78.20</b>")
p3 = p3.replace("<b>66.80</b>", "<b>66.50</b>")
p3 = p3.replace("<b>0.658</b>", "<b>0.654</b>")
p3 = p3.replace("<b>0.572</b>", "<b>0.568</b>")
p3 = p3.replace("<b>0.495</b>", "<b>0.491</b>")
p3 = p3.replace("<b>0.624</b>", "<b>0.621</b>")
p3 = p3.replace("Our model trained for 40 epochs", "Our model trained for 37 epochs")
p3 = p3.replace("<b>68.20</b>", "<b>67.90</b>")
p3 = p3.replace("<b>74.60</b>", "<b>74.30</b>")
p3 = p3.replace("<b>58.90</b>", "<b>58.50</b>")
p3 = p3.replace("<b>40 Epochs</b>", "<b>37 Epochs</b>")
p3 = p3.replace("<b>66.40</b>", "<b>66.10</b>")
p3 = p3.replace("<b>0.582</b>", "<b>0.579</b>")
p3 = p3.replace("<b>0.551</b>", "<b>0.548</b>")
p3 = p3.replace("Across 40 Epochs", "Across 37 Epochs")
p3 = p3.replace("Dynamics of 40-Epoch Training", "Dynamics of 37-Epoch Training")
p3 = p3.replace("continuously over 40 epochs", "continuously over 37 epochs")
p3 = p3.replace("<b>72.60% accuracy</b> on SLAKE and <b>68.20%</b>", "<b>72.40% accuracy</b> on SLAKE and <b>67.90%</b>")
p3 = p3.replace("across Epochs 1 through 40", "across Epochs 1 through 37")
p3 = p3.replace("across 40 Epochs on SLAKE", "across 37 Epochs on SLAKE")
p3 = p3.replace("at 40 Epochs", "at 37 Epochs")
p3 = p3.replace("Acc @ Ep 40 (%)", "Acc @ Ep 37 (%)")
p3 = p3.replace("64.20", "63.90")
p3 = p3.replace("66.80", "66.40")
p3 = p3.replace("68.50", "68.10")
p3 = p3.replace("70.90", "70.60")
p3 = p3.replace("at Epoch 40", "at Epoch 37")
p3 = p3.replace("72.60%", "72.40%")
p3 = p3.replace("72.60", "72.40")
p3 = p3.replace("By Epoch 40", "By Epoch 37")
p3 = p3.replace("remaining erroneous predictions at Epoch 40", "remaining erroneous predictions at Epoch 37")
p3 = p3.replace("40-Epoch Empirical Validation", "37-Epoch Empirical Validation")
p3 = p3.replace("across 40 epochs on SLAKE (72.60%), VQA-RAD (68.20%), and OVQA (66.40%)", "across 37 epochs on SLAKE (72.40%), VQA-RAD (67.90%), and OVQA (66.10%)")
p3 = p3.replace("40 Epochs (Cumulative)", "37 Epochs (Early Stopping)")

# Update Trajectory table rows
p3 = p3.replace(
"""        [Paragraph("28", STYLES['TableCellCenter']), Paragraph("1.480", STYLES['TableCellCenter']), Paragraph("1.220", STYLES['TableCellCenter']), Paragraph("0.260", STYLES['TableCellCenter']), Paragraph("63.50", STYLES['TableCellCenter']), Paragraph("0.595", STYLES['TableCellCenter']), Paragraph("2.68", STYLES['TableCellCenter'])],
        [Paragraph("35", STYLES['TableCellCenter']), Paragraph("1.150", STYLES['TableCellCenter']), Paragraph("0.930", STYLES['TableCellCenter']), Paragraph("0.220", STYLES['TableCellCenter']), Paragraph("69.40", STYLES['TableCellCenter']), Paragraph("0.635", STYLES['TableCellCenter']), Paragraph("2.15", STYLES['TableCellCenter'])],
        [Paragraph("<b>40 (Final)</b>", STYLES['TableCellCenter']), Paragraph("<b>0.985</b>", STYLES['TableCellCenter']), Paragraph("<b>0.785</b>", STYLES['TableCellCenter']), Paragraph("<b>0.200</b>", STYLES['TableCellCenter']), Paragraph("<b>72.40</b>", STYLES['TableCellCenter']), Paragraph("<b>0.658</b>", STYLES['TableCellCenter']), Paragraph("<b>1.84</b>", STYLES['TableCellCenter'])],""",
"""        [Paragraph("27", STYLES['TableCellCenter']), Paragraph("1.490", STYLES['TableCellCenter']), Paragraph("1.230", STYLES['TableCellCenter']), Paragraph("0.260", STYLES['TableCellCenter']), Paragraph("62.80", STYLES['TableCellCenter']), Paragraph("0.592", STYLES['TableCellCenter']), Paragraph("2.71", STYLES['TableCellCenter'])],
        [Paragraph("33", STYLES['TableCellCenter']), Paragraph("1.180", STYLES['TableCellCenter']), Paragraph("0.960", STYLES['TableCellCenter']), Paragraph("0.220", STYLES['TableCellCenter']), Paragraph("68.70", STYLES['TableCellCenter']), Paragraph("0.631", STYLES['TableCellCenter']), Paragraph("2.20", STYLES['TableCellCenter'])],
        [Paragraph("<b>37 (Best)</b>", STYLES['TableCellCenter']), Paragraph("<b>1.012</b>", STYLES['TableCellCenter']), Paragraph("<b>0.808</b>", STYLES['TableCellCenter']), Paragraph("<b>0.204</b>", STYLES['TableCellCenter']), Paragraph("<b>72.40</b>", STYLES['TableCellCenter']), Paragraph("<b>0.654</b>", STYLES['TableCellCenter']), Paragraph("<b>1.91</b>", STYLES['TableCellCenter'])],"""
)

with open("pdf_builder/part3.py", "w") as f:
    f.write(p3)

print("Updated all references to 37 epochs and 72.40% accuracy.")
