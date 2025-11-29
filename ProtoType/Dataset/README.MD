Dataset plan for Phase 2

Structure:

- dataset/basic: small single-function modules (sanity)
- dataset/medium: 2-5 function modules (edge cases)
- dataset/advanced: modules with dependencies and I/O (hard)

Size and justification:

- 20 modules total: 8 basic, 8 medium, 4 advanced.
- This size allows prototype evaluation and statistical comparison.
- We will expand in Phase 3.

Preprocessing:

- No code transformation required for most Python files.
- We will remove network calls and external side effects from modules before experiments by using stubs.
