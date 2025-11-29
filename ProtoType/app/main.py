from fastapi import FastAPI, UploadFile, File, Form
from pathlib import Path
import os
from .runner_dashboard_ready import run_experiment
from .llm.prompts.test_prompt import load_prompt_template

app = FastAPI(title="AI Test Prototype API")

@app.post("/generate-and-evaluate")
async def generate_and_evaluate(file: UploadFile = File(...), model_name: str = Form("local"), refine_rounds: int = Form(1)):
    contents = await file.read()
    tmp_dir = "/tmp/ai_test_prototype_uploads"
    os.makedirs(tmp_dir, exist_ok=True)
    tmp_path = Path(tmp_dir) / file.filename
    tmp_path.write_bytes(contents)

    prompt_template = load_prompt_template()
    result = run_experiment(str(tmp_path), prompt_template, model_name=model_name, refine_rounds=refine_rounds)

    try:
        tmp_path.unlink()
    except Exception:
        pass

    return result
