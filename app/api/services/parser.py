# Copilot: Create a safe JSON extractor that finds the first JSON object in a text blob and returns parsed dict.
import re
import json
from typing import Any, Dict

def safe_parse_json(text: str) -> Dict[str, Any]:
    m = re.search(r'(\{.*\})', text, re.S)
    if not m:
        raise ValueError("No JSON object found in text")
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON parse error: {e}")
