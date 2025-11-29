import time
from pathlib import Path
from .agents import generate_tests_for_source, evaluate_test_execution
from .experiment_logger import start_experiment_run, save_json, save_file

def run_experiment(source_path: str, prompt_template: str, model_name: str = "local", refine_rounds: int = 1):
    module_name = Path(source_path).stem
    run_dir = start_experiment_run(model_name=model_name, target_module=module_name)

    source_code = Path(source_path).read_text()
    save_file(run_dir, Path(source_path).name, source_code)

    t1 = time.time()
    test_filename, test_contents, gen_meta = generate_tests_for_source(source_code, module_name, prompt_template, model_name)
    t2 = time.time()

    save_file(run_dir, test_filename, test_contents)

    t3 = time.time()
    eval_report = evaluate_test_execution(str(run_dir), test_filename)
    t4 = time.time()

    metrics = {
        "model": model_name,
        "target_module": module_name,
        "timestamp": time.time(),
        "generation_time_seconds": round(t2 - t1, 4),
        "evaluation_time_seconds": round(t4 - t3, 4),
        "tests_run": eval_report.get("tests_run"),
        "passed": eval_report.get("passed"),
        "failed": eval_report.get("failed"),
        "errors": eval_report.get("errors"),
        "refinement_rounds_used": 0,
        "llm_meta": gen_meta
    }

    save_json(run_dir, "metrics", metrics)
    save_json(run_dir, "pytest_report", eval_report.get("raw_report", {}))

    return {"run_dir": str(run_dir), "metrics": metrics}
