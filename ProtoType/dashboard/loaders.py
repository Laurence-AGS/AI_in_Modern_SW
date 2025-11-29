import json
from pathlib import Path
import pandas as pd

def load_all_metrics(experiments_dir: str = "experiments"):
    runs = []
    for folder in Path(experiments_dir).iterdir():
        if not folder.is_dir():
            continue
        m = folder / "metrics.json"
        if m.exists():
            data = json.loads(m.read_text())
            data["run"] = folder.name
            runs.append(data)
    if not runs:
        return pd.DataFrame()
    df = pd.json_normalize(runs)
    return df
