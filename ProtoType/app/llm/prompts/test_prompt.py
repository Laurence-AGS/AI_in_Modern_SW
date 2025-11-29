from pathlib import Path

def load_prompt_template():
    p = Path(__file__).parent / "test_prompt.txt"
    return p.read_text()
