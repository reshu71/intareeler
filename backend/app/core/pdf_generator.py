from fpdf import FPDF
import os
import logging
import re

logger = logging.getLogger(__name__)

class PDFGenerator(FPDF):
    def __init__(self):
        super().__init__()
        self.set_margins(20, 20, 20)
        self.set_auto_page_break(auto=True, margin=20)

    def header(self):
        self.set_font('helvetica', 'B', 14)
        self.cell(170, 10, 'ReelRecall - Content Extraction', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(170, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def sanitize_text(self, text):
        """Removes characters not supported by standard PDF fonts."""
        if not text:
            return ""
        # Keep basic Latin-1 characters
        return "".join(c if ord(c) < 256 else "?" for c in str(text))

    def generate(self, extraction, thumb_path=None, output_path="backend/tmp/output.pdf"):
        self.add_page()
        
        # Title
        self.set_font('helvetica', 'B', 16)
        title = self.sanitize_text(extraction.get('title', 'Reel Extraction'))
        self.multi_cell(170, 10, title)
        
        # Creator
        self.set_font('helvetica', 'I', 11)
        creator = self.sanitize_text(extraction.get('creator', 'Unknown'))
        self.cell(170, 8, f"Creator: {creator}", 0, 1)
        self.ln(5)

        # Thumbnail if available
        if thumb_path and os.path.exists(thumb_path):
            try:
                self.image(thumb_path, x=20, w=50)
                self.ln(10)
            except Exception as e:
                logger.error(f"Error adding image to PDF: {e}")

        # Summary
        self.set_font('helvetica', 'B', 12)
        self.cell(170, 10, 'Summary', 0, 1)
        self.set_font('helvetica', '', 10)
        summary = self.sanitize_text(extraction.get('summary', ''))
        self.multi_cell(170, 6, summary)
        self.ln(5)

        # Details
        category = self.sanitize_text(extraction.get('category', 'Extraction'))
        self.set_font('helvetica', 'B', 12)
        self.cell(170, 10, f"{category} Details", 0, 1)
        
        details = extraction.get('details', {})
        self.set_font('helvetica', '', 10)

        if details.get('ingredients'):
            self.set_font('helvetica', 'B', 11)
            self.cell(170, 8, "Ingredients:", 0, 1)
            self.set_font('helvetica', '', 10)
            for item in details['ingredients']:
                text = self.sanitize_text(item)
                self.multi_cell(170, 6, f"- {text}")
            self.ln(5)

        if details.get('steps'):
            self.set_font('helvetica', 'B', 11)
            self.cell(170, 8, "Instructions:", 0, 1)
            self.set_font('helvetica', '', 10)
            for step in details['steps']:
                text = self.sanitize_text(step)
                self.multi_cell(170, 6, f"- {text}")
            self.ln(5)

        if details.get('code_blocks'):
            self.set_font('helvetica', 'B', 11)
            self.cell(170, 8, "Code Blocks:", 0, 1)
            self.set_font('courier', '', 9)
            code = self.sanitize_text(details['code_blocks'])
            self.multi_cell(170, 4, code, border=1)
            self.ln(5)

        # Ensure directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        self.output(output_path)
        logger.info(f"PDF generated at {output_path}")
        return output_path
