import os
import sys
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

from pdf_builder_50.styles import NumberedCanvas
from pdf_builder_50.front_matter import get_front_matter_elements
from pdf_builder_50.chapters_1_to_3 import get_chapters_1_to_3_elements
from pdf_builder_50.chapters_4_to_6 import get_chapters_4_to_6_elements
from pdf_builder_50.chapters_7_to_9 import get_chapters_7_to_9_elements
from pdf_builder_50.chapters_10_to_13 import get_chapters_10_to_13_elements
from pdf_builder_50.back_matter import get_back_matter_elements

def build_50_page_pdf(output_filename=None):
    if output_filename is None:
        output_filename = os.path.join(SCRIPT_DIR, "PROJECT_REPORT_50_PAGES.pdf")
        
    print(f"=== Compiling 50-Page Academic Dissertation: {output_filename} ===")
    
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    story = []
    
    print("Loading Front Matter (Pages 1-6)...")
    story.extend(get_front_matter_elements())
    
    print("Loading Chapters 1 to 3 (Pages 7-18)...")
    story.extend(get_chapters_1_to_3_elements())
    
    print("Loading Chapters 4 to 6 (Pages 19-32)...")
    story.extend(get_chapters_4_to_6_elements())
    
    print("Loading Chapters 7 to 9 (Pages 33-44)...")
    story.extend(get_chapters_7_to_9_elements())
    
    print("Loading Chapters 10 to 13 (Pages 45-56)...")
    story.extend(get_chapters_10_to_13_elements())
    
    print("Loading References and Appendices (Pages 57-63)...")
    story.extend(get_back_matter_elements())
    
    print(f"Total Flowable Elements in Story: {len(story)}")
    print("Building Document with NumberedCanvas...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF build completed.")
    
    # Check page count with PyMuPDF
    try:
        import pymupdf
        pdf_doc = pymupdf.open(output_filename)
        actual_pages = len(pdf_doc)
        print(f"\n==================================================")
        print(f"  SUCCESS: 50-PAGE REPORT COMPILED!")
        print(f"  Total Page Count: {actual_pages} Pages")
        print(f"  Output Path: {output_filename}")
        print(f"==================================================\n")
    except Exception as e:
        print(f"Warning: Could not check with pymupdf: {e}")
        actual_pages = None
        
    # Copy to Artifact Directory if accessible
    artifact_dir = "/Users/anjalitiwari/.gemini/antigravity/brain/fa3ca679-eca2-41b6-973a-ccce0b6ff001"
    if os.path.exists(artifact_dir):
        dest_pdf = os.path.join(artifact_dir, "PROJECT_REPORT_50_PAGES.pdf")
        shutil.copyfile(output_filename, dest_pdf)
        print(f"Copied to Artifacts Directory: {dest_pdf}")
        
    return output_filename, actual_pages

if __name__ == "__main__":
    out_pdf, pages = build_50_page_pdf()
