import fitz  # PyMuPDF
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

def ocr_page(page):
    """Run OCR on a PyMuPDF page object."""
    pix = page.get_pixmap()
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    text = pytesseract.image_to_string(img)
    return text

def extract_pdf_text(pdf_path):
    """
    Extract text per page from a PDF.
    If digital text exists, use it; else OCR.
    Returns: list of tuples [(page_number, text)]
    """
    doc = fitz.open(pdf_path)
    pages = []
    for i, page in enumerate(doc):
        text = page.get_text("text")
        if not text.strip():  # scanned page
            text = ocr_page(page)
        pages.append((i + 1, text))
    return pages
