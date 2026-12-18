# Lab 14 / Ajil 1 — test design prompt record

Tool/model/date: ChatGPT Codex / GPT-6 / 2026-12-18.
Prompt used in this work session: “Generate login test cases from R1–R5. Label each with a requirement; separate assumptions as clarification questions. Include functional, negative, boundary and security cases.”

Raw model output:
1. Registered email + correct password opens Dashboard (R1,R2).
2. Registered email + wrong password does not open Dashboard (R2).
3. Third consecutive wrong password locks account (R3).
4. Two wrong attempts do not yet lock account (R3).
5. Correct password after one failed attempt opens Dashboard (R2; confirm counter reset policy).
6. Empty email shows validation error (R5).
7. Toggle password to visible and back to masked (R4).
8. Email is accepted regardless of letter case (clarify; not specified).
9. Lock duration after threshold (clarify; duration not specified).
10. Correct password after lock stays blocked (clarify; unlock/reset behavior not specified).
11. SQL-like characters in email/password do not bypass authentication (R1/R2 security check).
12. Password is not exposed in the URL or page text after toggle (R4 security check).

Review: the 12 proposals above are the input to the revised 10-case table. Proposals 1 and 7 each became two cases so the requirements and the two toggle actions can be verified independently. Proposal 5 covers successful login before a lock without asserting a counter reset. Proposal 10 checks attempted login only while the lock is active. Proposals 8 and 9 became clarification questions. Proposals 11 and 12 were excluded because the handout does not specify those behaviors.
