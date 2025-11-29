"""
Abstract LLM adapter. Swap implementations here.
Implement `generate` to call the model of choice.
"""

from typing import Dict, Any
import time
from .local_model import LocalModel  # default local model adapter

class LLMAdapter:
    def __init__(self, backend: str = "local", settings: Dict[str, Any] = None):
        self.backend = backend
        self.settings = settings or {}
        if backend == "local":
            self.impl = LocalModel(self.settings)
        else:
            raise ValueError(f"Unsupported backend: {backend}")

    def generate(self, prompt: str, max_tokens: int = 1024, temperature: float = 0.0, **kwargs) -> str:
        # returns text response
        t0 = time.time()
        out = self.impl.generate(prompt=prompt, max_tokens=max_tokens, temperature=temperature, **kwargs)
        latency = time.time() - t0
        return out, {"latency_seconds": latency, "backend": self.backend, "temperature": temperature}
