"""
Simple local model stub. Replace with actual HF model loader if you run real weights.
This stub returns deterministic test content for the example_targets modules.
"""

from typing import Dict, Any
import textwrap

class LocalModel:
    def __init__(self, settings: Dict[str, Any] = None):
        self.settings = settings or {}

    def generate(self, prompt: str, max_tokens: int = 1024, temperature: float = 0.0, **kwargs) -> str:
        # Very small heuristic generator for demonstration
        if "def add" in prompt and "def divide" in prompt:
            return textwrap.dedent("""\
            import pytest
            from example_targets import calculator

            def test_add_positive():
                assert calculator.add(2, 3) == 5

            def test_add_zero():
                assert calculator.add(0, 0) == 0

            def test_divide_normal():
                assert calculator.divide(10, 2) == 5

            def test_divide_by_zero():
                with pytest.raises(ZeroDivisionError):
                    calculator.divide(1, 0)
            """)
        if "reverse" in prompt and "uppercase" in prompt:
            return textwrap.dedent("""\
            import pytest
            from example_targets import string_utils

            def test_reverse_simple():
                assert string_utils.reverse('abc') == 'cba'

            def test_uppercase():
                assert string_utils.uppercase('aBc') == 'ABC'
            """)
        # fallback placeholder
        return "# LLM output placeholder\n"
