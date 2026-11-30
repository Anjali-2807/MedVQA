from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, PageBreak
from pdf_builder.part1 import get_part1_elements
from pdf_builder.part2 import get_part2_elements
from pdf_builder.part3 import get_part3_elements

el1 = get_part1_elements()
el2 = get_part2_elements()
el3 = get_part3_elements()

all_el = el1 + el2 + el3

# Keep only first 3 PageBreaks (Cover, Abstract, TOC) and last one before Appendices
filtered_el = []
pb_count = 0
for e in all_el:
    if isinstance(e, PageBreak):
        pb_count += 1
        if pb_count in [1, 2, 3, 17, 18]:
            filtered_el.append(e)
    else:
        filtered_el.append(e)

doc = SimpleDocTemplate('test_filtered.pdf', pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)

pages = []
def tracker(flowable):
    pages.append(doc.page)

doc.afterFlowable = tracker
doc.build(filtered_el)

max_p = max(pages) if pages else 0
print(f"Total pages with natural flow: {max_p}")
