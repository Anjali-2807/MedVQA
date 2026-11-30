import os
import sys
import re
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "../.."))
os.chdir(PROJECT_ROOT)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate
from pdf_builder.styles import NumberedCanvas
from pdf_builder.part1 import get_part1_elements
from pdf_builder.part2 import get_part2_elements
from pdf_builder.part3 import get_part3_elements

def get_page_count(pdf_path):
    with open(pdf_path, 'rb') as f:
        content = f.read()
    # Find /Count in Pages dictionary
    matches = re.findall(rb'/Type\s*/Pages.*?/Count\s+(\d+)', content, re.DOTALL)
    if matches:
        return int(matches[0])
    # Fallback to count of /Page objects
    page_matches = re.findall(rb'/Type\s*/Page\b', content)
    return len(page_matches)

def build_pdf(output_filename=None):
    if output_filename is None:
        output_filename = os.path.join(SCRIPT_DIR, "PROJECT_REPORT_15_PAGES.pdf")
    print(f"Compiling {output_filename}...")
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    story = []
    print("Loading Part 1 elements...")
    story.extend(get_part1_elements())
    
    print("Loading Part 2 elements...")
    story.extend(get_part2_elements())
    
    print("Loading Part 3 elements...")
    story.extend(get_part3_elements())
    
    print(f"Total story flowables: {len(story)}")
    doc.build(story, canvasmaker=NumberedCanvas)
    
    pages = get_page_count(output_filename)
    print(f"SUCCESS: Generated PDF has {pages} pages!")
    print(f"File size: {os.path.getsize(output_filename):,} bytes")
            
    # Also copy to artifact directory
    artifact_dir = "/Users/anjalitiwari/.gemini/antigravity/brain/fa3ca679-eca2-41b6-973a-ccce0b6ff001"
    if os.path.exists(artifact_dir):
        dest = os.path.join(artifact_dir, os.path.basename(output_filename))
        shutil.copy2(output_filename, dest)
        print(f"Copied to artifact path: {dest}")

if __name__ == "__main__":
    build_pdf()
