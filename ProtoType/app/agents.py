from typing import Tuple, Dict, Any
from .llm.llm_adapter import LLMAdapter
from pathlib import Path
import os

llm = LLMAdapter(backend="local")

def generate_tests_for_source(source_code: str, module_name: str, prompt_template: str, model_name: str = "local") -> Tuple[str, str, Dict[str,Any]]:
    prompt = prompt_template.replace("{{source}}", source_code)
    test_filename = f"test_{module_name}.py"
    output, meta = llm.generate(prompt, temperature=0.0)
    return test_filename, output, meta

def evaluate_test_execution(workdir: str, test_filename: str) -> Dict[str, Any]:
    """
    Runs pytest with JSON report. Returns a dictionary summary and raw report when available.
    """
    import subprocess, json, os
    json_report = os.path.join(workdir, "pytest_report.json")
    cmd = [
        "pytest",
        test_filename,
        "--maxfail=1",
        "--disable-warnings",
        "--json-report",
        f"--json-report-file={json_report}"
    ]
    proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True)
    report = {}
    if os.path.exists(json_report):
        try:
            with open(json_report, "r") as f:
                report = json.load(f)
        except Exception:
            report = {"error": "failed-read-report"}
    else:
        report = {
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr
        }
    summary = {
        "returncode": proc.returncode,
        "tests_run": report.get("summary", {}).get("total"),
        "passed": report.get("summary", {}).get("passed"),
        "failed": report.get("summary", {}).get("failed"),
        "errors": report.get("summary", {}).get("errors"),
        "raw_report": report
    }
    return summary
