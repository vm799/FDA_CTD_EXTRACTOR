import os

OPENAI_MODEL = "gpt-4.1"
OPENAI_API_KEY =
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1")
SCHEMA_PATH = os.getenv("SCHEMA_PATH", "schema/ctd_schema.json")
OUTPUT_JSON_DIR = os.getenv("OUTPUT_JSON_DIR", "output/json")
AUDIT_LOG_PATH = os.getenv("AUDIT_LOG_PATH", "output/audit_log.csv")
OCR_ENABLED = True  # toggle OCR on/off
