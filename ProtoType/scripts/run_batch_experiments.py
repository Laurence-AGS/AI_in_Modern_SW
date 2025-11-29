"""
Run the pipeline on every file in dataset/ or example_targets/ and save experiments.
Usage: python scripts/run_batch_experiments.py --source-folder example_targets --model local
"""
import argparse
from pathlib import Path
from app.runner_dashboard_ready import run_experiment
from app.llm.prompts.test_prompt import load_prompt_template

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source-folder", default="example_targets")
    p.add_argument("--model", default="local")
    args = p.parse_args()

    prompt = load_prompt_template()
    folder = Path(args.source_folder)
    for file in folder.glob("*.py"):
        print("Running for", file.name)
        res = run_experiment(str(file), prompt, model_name=args.model, refine_rounds=1)
        print("Saved to", res["run_dir"])

if __name__ == "__main__":
    main()
