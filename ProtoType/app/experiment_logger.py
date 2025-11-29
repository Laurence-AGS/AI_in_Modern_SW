import json
from pathlib import Path
from datetime import datetime

def start_experiment_run(base_dir: str = "experiments", model_name: str = "model", target_module: str = "unknown"):
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = Path(base_dir) / f"{model_name}_{target_module}_{ts}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir

def save_json(run_dir, name, data):
    path = Path(run_dir) / f"{name}.json"
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def save_file(run_dir, name, contents):
    path = Path(run_dir) / name
    with open(path, "w", encoding="utf-8") as f:
        f.write(contents)
