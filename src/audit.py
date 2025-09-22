import csv
from .config import AUDIT_LOG

def write_audit_log(doc_id, page_number, page_data):
    with open(AUDIT_LOG, "a", newline="") as f:
        writer = csv.writer(f)
        for module, content in page_data.get("module_payloads", {}).items():
            for field, values in content.items():
                if isinstance(values, list):
                    for val in values:
                        snippet = str(val)[:120].replace("\n", " ")
                        writer.writerow([doc_id, page_number, module, field, snippet])
