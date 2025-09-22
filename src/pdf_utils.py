import fitz

def extract_page_texts(pdf_path):
    """Extract text per page. If scanned, replace with OCR call."""
    doc = fitz.open(pdf_path)
    for i, page in enumerate(doc):
        yield i + 1, page.get_text("text")
