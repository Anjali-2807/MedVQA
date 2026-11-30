from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_slide_layout = prs.slide_layouts[6] # blank layout
slide = prs.slides.add_slide(blank_slide_layout)
print("python-pptx initialized successfully with 16:9 widescreen layout.")
