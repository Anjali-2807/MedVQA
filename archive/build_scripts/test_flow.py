# Let's inspect how many pages we get without the artificial PageBreaks
import re

for part in ['pdf_builder/part1.py', 'pdf_builder/part2.py', 'pdf_builder/part3.py']:
    with open(part, 'r') as f:
        content = f.read()
    breaks = re.findall(r'PageBreak\(\)', content)
    print(f"{part}: {len(breaks)} PageBreak calls")
