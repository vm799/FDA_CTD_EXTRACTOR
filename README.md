# FDA_CTD_EXTRACTOR
FDA CTD Extraction MVP — OCR Enabled

This project automates per-page extraction of FDA CTD modules (M1–M5) from PDFs, including scanned documents, producing auditable JSON outputs.

⚡ Key Features

Schema-enforced JSON for all CTD modules (M1–M5)

OCR integration (Tesseract + PyMuPDF) for scanned PDFs

Per-page extraction → token efficient → lower OpenAI costs

Traceability / audit logs → FDA-ready

Environment config via .env → secrets safe

Modular code → easy extension for new modules, RLD types, or FDA guidances

🗂 File Overview
File	Purpose
schema/ctd_schema.json	JSON schema defining required CTD fields per module
src/main.py	Orchestrates the pipeline: PDF → OCR/text → OpenAI extraction → JSON → Audit
src/extractor.py	Core OpenAI schema extraction per page
src/pdf_utils.py	Reads PDF pages, calls OCR when needed
src/ocr.py	Handles OCR of scanned pages
src/merge_utils.py	Merges page-level JSON into a single document-level JSON
src/audit.py	Generates page-level audit log (traceability matrix)
src/config.py	Loads .env secrets, sets constants, toggles OCR
pdfs/	Drop folder for PDFs (scanned or digital)
output/json/	Stores final per-document JSON
output/audit_log.csv	Stores page-level audit / traceability log
.env	Stores OpenAI API key and pipeline configuration
Dockerfile	Optional containerized runtime
⚡ Usage Instructions
1. Install dependencies
pip install -r requirements.txt
sudo apt-get install tesseract-ocr poppler-utils

2. Set .env variables
cp .env.example .env
# then edit OPENAI_API_KEY, model, paths

3. Drop PDFs

Place digital or scanned PDFs into pdfs/.

4. Run the pipeline
python -m src.main


Extracts text per page

Runs OCR if needed

Calls OpenAI → fills schema JSON per page

Merges JSON → document-level output

Updates audit log for traceability

5. Outputs

JSON → output/json/<doc_id>.json

Audit → output/audit_log.csv

📝 Notes / Brutal Truths

OCR Accuracy: Tesseract is not perfect. Small tables or very low-res scans may misread. Audit log allows manual verification.

Token Management: Extract 1 page at a time → reduces cost and prevents model truncation.

Audit + Quotes: All extractions include page refs and direct quotes → ensures FDA traceability.

Extensible: You can plug new modules, RLDs, or guidances without touching the OCR or extraction logic.

🔧 Test File

tests/sample.pdf — includes:

Page 1: digital text (simulate a digital approval letter)

Page 2: scanned page image (simulate scanned label/table)

Run to validate:

python -m src.main tests/sample.pdf


Should produce document JSON + audit log.

✅ Summary

OCR file goes in: src/ocr.py

Config file updated → loads .env variables

Pipeline modularized → PDF → OCR → per-page JSON → merged → audit

MVP fully auditable, FDA-ready JSON, optimized for token/cost efficiency