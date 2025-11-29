from typing import List, Dict
import ast

def detect_hallucinated_symbols(source_code: str, test_code: str) -> Dict[str, List[str]]:
    """
    Finds names used in tests that are not present in source code.
    Returns dictionary with 'referenced' and 'missing' lists.
    """
    src_tree = ast.parse(source_code)
    test_tree = ast.parse(test_code)

    src_names = {n.id for n in ast.walk(src_tree) if isinstance(n, ast.Name)}
    referenced = {n.id for n in ast.walk(test_tree) if isinstance(n, ast.Name)}
    missing = sorted(list(referenced - src_names))
    return {"referenced": sorted(list(referenced)), "missing": missing}
