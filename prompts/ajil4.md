# Lab 14 / Ajil 4 — synthetic CSV prompt record

Tool/model/date: ChatGPT Codex / GPT-6 / 2026-12-18.
Prompt: “Generate exactly 20 rows of fictional, non-PII users as CSV with name,email,age,country,role. Keep unique well-formed emails and ages 1–119.”

Raw output is the 20-line CSV in `users.csv`. The checker found no issue in the first dataset (`results/check-v1.txt`). A separately hand-seeded `users-bad.csv` checks row count, empty field, malformed email, out-of-range age, and duplicate email; all five kinds are reported in `results/check-bad.txt`.
