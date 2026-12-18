# Lab 14 / Ajil 2 — validator tests prompt record

Tool/model/date: ChatGPT Codex / GPT-6 / 2026-12-18.
Prompt: “Use the complete validator docstring and implementation. Write pytest tests to the documented specification even where the implementation disagrees. Cover invalid email and password-strength boundaries.”

Raw output summary: verify exactly one @; reject empty local part; require a dot after @; reject test.com; accept standard address; password lengths below 8 are weak; length 8 without both digit and letter is medium; both classes at length 8 are strong.

Recorded result: against starter implementation 3 failed and 5 passed (`results/pytest-ai-before.txt`). After correcting code, 8 passed (`results/pytest-ai-after.txt`). The test expectations were not changed to make the starter green.
