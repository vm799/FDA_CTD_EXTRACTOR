def merge_page_into_doc(doc_json, page_json):
    for module, content in page_json.get("module_payloads", {}).items():
        if module not in doc_json["module_payloads"]:
            doc_json["module_payloads"][module] = content
        else:
            for key, value in content.items():
                if isinstance(value, list):
                    doc_json["module_payloads"][module].setdefault(key, []).extend(value)
                elif isinstance(value, dict):
                    for sub_key, sub_val in value.items():
                        if isinstance(sub_val, list):
                            doc_json["module_payloads"][module][key].setdefault(sub_key, []).extend(sub_val)
                        elif sub_val:
                            doc_json["module_payloads"][module][key][sub_key] = sub_val
