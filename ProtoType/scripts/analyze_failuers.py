"""
Scan experiments/ for failed runs and produce a CSV of failure cases
with hallucination detection.
"""
import json
from pathlib import Path
import csv
from app.evaluators.hallucination_detector import detect_hallucinated_symbols

EXPERIMENTS = "experiments"
OUT = "failure_summary.csv"

def main():
    rows = []
    for run in Path(EXPERIMENTS).iterdir():
        if not run.is_dir():
            continue
        metrics_f = run / "metrics.json"
        py_f = run / (run.name.split("_")[-2] + ".py")
        test_f = next(run.glob("test_*.py"), None)
        if not metrics_f.exists() or not test_f or not py_f.exists():
            continue
        metrics = json.loads(metrics_f.read_text())
        passed = metrics.get("passed", 0)
        if passed and passed > 0:
            continue
        # load files
        src = py_f.read_text()
        test = test_f.read_text()
        hall = detect_hallucinated_symbols(src, test)
        rows.append({
            "run": run.name,
            "target": py_f.name,
            "test_file": test_f.name,
            "passed": metrics.get("passed"),
            "failed": metrics.get("failed"),
            "missing_symbols": ";".join(hall.get("missing", []))
        })
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["run","target","test_file","passed","failed","missing_symbols"])
        w.writeheader()
        w.writerows(rows)
    print("Wrote", OUT)

if __name__ == "__main__":
    main()
