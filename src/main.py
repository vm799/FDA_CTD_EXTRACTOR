import os
import json
from src.config import *
from src.pdf_utils import extract_pdf_text
from src.extractor import extract_schema_from_text
from src.merge_utils import merge_page_jsons
from src.audit import log_audit

def process_pdf(pdf_path):
    print(f"[INFO] Processing {pdf_path}")
    pages = extract_pdf_text(pdf_path)  # OCR if needed
    page_jsons = []
    for page_num, text in pages:
        page_json = extract_schema_from_text(text, page_num)
        page_jsons.append(page_json)
        log_audit(pdf_path, page_num, page_json)
    doc_json = merge_page_jsons(page_jsons, pdf_path)
    output_file = os.path.join(OUTPUT_JSON_DIR, os.path.basename(pdf_path).replace(".pdf", ".json"))
    with open(output_file, "w") as f:
        json.dump(doc_json, f, indent=2)
    print(f"[INFO] Finished {pdf_path}, output saved to {output_file}")

if __name__ == "__main__":
    os.makedirs(OUTPUT_JSON_DIR, exist_ok=True)
    pdf_dir = "pdfs"
    pdfs = [os.path.join(pdf_dir, f) for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]
    for pdf_file in pdfs:
        process_pdf(pdf_file)
