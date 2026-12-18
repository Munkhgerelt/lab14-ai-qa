# Lab 14 / Ajil 3 — locator prompt record

Tool/model/date: ChatGPT Codex / GPT-6 / 2026-12-18.
Prompt: “Given demo-v2.html, suggest a replacement for the broken #loginBtn locator and explain confidence. Then provide a semantic role/name locator.”

Raw model output: `getByText('Нэвтрэх', { exact: true })` is a likely self-healing locator because it targets visible button text; confidence is moderate because text can change. Prefer `getByRole('button', { name: 'Нэвтрэх' })` as the semantic locator because it uses the accessible role and name.

Observed: The ID locator passed on v1 and timed out on v2. The text locator ran on v2 and passed. The role locator passed on both versions. See `results/pw-*.txt` and `tests_pw/login.spec.ts`.
