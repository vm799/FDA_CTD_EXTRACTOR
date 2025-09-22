# FDA CTD Extractor — MVP

**Version:** 0.1.0  
**Author:** vm799  
**Status:** Enterprise-ready MVP  

---

## Overview

The **FDA CTD Extractor** is a full-stack Python + Vanilla JS tool designed to extract, parse, and structure regulatory documents (PDFs, scanned or digital) into a **strict JSON schema** compatible with FDA 505(b)(2) submissions.  

Key features:  

- OCR support for scanned PDFs (Tesseract + PyMuPDF)  
- Per-page extraction, traceable via audit logs  
- Automatic population of **CTD Modules 1–5** JSON schema  
- Clean **dark-mode, modern glassmorphism UI** for drag-and-drop file upload  
- Enterprise-grade **auditability, traceability, and config management**  

---

## Repository Structure

fda_ctd_extractor/
├── schema/
│ └── ctd_schema.json # JSON schema for Modules M1–M5
├── src/
│ ├── main.py # Pipeline orchestrator
│ ├── extractor.py # Calls OpenAI per page + schema validation
│ ├── pdf_utils.py # Extracts text from PDFs (OCR ready)
│ ├── ocr.py # OCR logic (Tesseract + PyMuPDF)
│ ├── merge_utils.py # Merge per-page JSON → document JSON
│ ├── audit.py # Audit log / traceability
│ └── config.py # Config and secrets loader
├── frontend/
│ ├── index.html # Drag-and-drop UI
│ ├── style.css # Dark-mode modern UI
│ └── script.js # Frontend logic for file upload
├── output/
│ ├── json/ # Final document-level JSON files
│ └── audit_log.csv # Per-page traceability
├── pdfs/ # Place source PDFs here
├── .env # API keys and sensitive config
├── requirements.txt
├── Dockerfile
└── README.md

yaml
Copy code

---

## Installation

1. Clone the repo:

```bash
git clone https://github.com/vm799/fda_ctd_extractor.git
cd fda_ctd_extractor
Create a virtual environment and install dependencies:

bash
Copy code
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
# venv\Scripts\activate     # Windows
pip install -r requirements.txt
Configure environment variables in .env:

ini
Copy code
OPENAI_API_KEY=<your_openai_key>
OCR_ENGINE=tesseract
Optional: adjust settings in src/config.py if needed.

Usage
1. Backend Extraction Pipeline
Run the full extraction pipeline:

bash
Copy code
python src/main.py
The script will process all PDFs in pdfs/

Outputs structured JSON to output/json/

Generates audit log at output/audit_log.csv for traceability

2. Frontend Drag-and-Drop UI
Open frontend/index.html in a browser

Drag and drop PDFs

Files are processed and output JSON is downloadable

UI is dark-mode, modern glassmorphism, optimized for enterprise usage

Note: UI calls the backend via REST or local file handling (depending on implementation).

Schema
schema/ctd_schema.json defines M1–M5 per-document extraction

Fully auditable and validated against JSON Schema Draft 7

Supports optional and required fields, with page references and quotes for traceability

Audit & Traceability
Each page is logged with extracted content

output/audit_log.csv allows full traceability from PDF page → JSON field

Enables compliance for regulatory submissions

Testing
Place sample PDFs in pdfs/

Run backend:

bash
Copy code
python src/main.py
Verify:

JSON files in output/json/

Audit log includes all pages and extraction events

Frontend allows download of final JSON

Optional: test OCR accuracy by using scanned PDFs or images

Next Steps / Enterprise Integration
Hook into cloud storage for automated PDF ingestion

Add SME verification layer for human review of extracted fields

Integrate OpenAI moderation for high-confidence extraction

Dockerize fully for CI/CD deployment

Key Notes
Only for FDA 505(b)(2) NDA/CTD extraction

Strictly JSON output

No PHI handled; fully compliant for regulatory reference documents

Designed for speed, token optimization, and auditability