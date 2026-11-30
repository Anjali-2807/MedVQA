import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        if self._pageNumber == 1:
            return  # Suppress headers/footers on cover page
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColorHex("#4A5568")
        
        # Running header
        self.drawString(54, 750, "KG-CMI: Medical VQA via Bidirectional Low-Rank Cross-Modal Mamba")
        self.setStrokeColorHex("#CBD5E0")
        self.setLineWidth(0.5)
        self.line(54, 742, 612 - 54, 742)
        
        # Running footer
        self.line(54, 45, 612 - 54, 45)
        self.drawString(54, 32, "Minor Project Technical Report | Academic Year 2025-2026")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_text)
        self.restoreState()

print("NumberedCanvas definition verified")
