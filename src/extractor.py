import json, openai
from .config import OPENAI_MODEL, OPENAI_API_KEY, SCHEMA_PATH
from jsonschema import validate

with open(SCHEMA_PATH) as f:
    CTD_SCHEMA = json.load(f)

def call_openai(page_text, page_number, doc_title, doc_type):
    system_prompt = """
    You are an FDA CTD extraction assistant.
    Rules:
    - Extract ONLY fields matching the schema.
    - Always include page_refs with quotes.
    - If no data is relevant, return empty {} in that module.
    - Never hallucinate trial IDs, results, or attributes.
    - Strictly output valid JSON conforming to schema.
    """

    user_prompt = f"""
    Extract CTD-structured information from this FDA submission page.

    Page: {page_number}
    Title: {doc_title}
    Document type: {doc_type}

    Page text:
    \"\"\"{page_text}\"\"\"
    """

    resp = openai.ChatCompletion.create(
        model=OPENAI_MODEL,
        api_key=OPENAI_API_KEY,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0,
        response_format={"type": "json_schema", "json_schema": CTD_SCHEMA}
    )
    raw_json = resp.choices[0].message["content"]

    data = json.loads(raw_json)
    validate(instance=data, schema=CTD_SCHEMA)
    return data
