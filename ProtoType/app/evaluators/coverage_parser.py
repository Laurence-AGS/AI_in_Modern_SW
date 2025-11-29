"""
Simple coverage parser placeholder.
If you run coverage.py and save JSON, parse it here.
"""

import json
from pathlib import Path

def parse_coverage_json(path: str):
    p = Path(path)
    if not p.exists():
        return {}
    with open(p, "r") as f:
        try:
            data = json.load(f)
            # return basic numbers if present
            totals = data.get("totals", {})
            return {
                "statements": totals.get("num_statements"),
                "covered": totals.get("covered_lines"),
                "coverage_percent": totals.get("percent_covered")
            }
        except Exception:
            return {}
