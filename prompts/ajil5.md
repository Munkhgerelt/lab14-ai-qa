# Lab 14 / Ajil 5 — staff quality rule prompt record

Tool/model/date: ChatGPT Codex / GPT-6 / 2026-12-18.
Prompt: “Use DATA_DICTIONARY.md and the first ten synthetic staff rows to list measurable DQ rules. Label each rule with one of the six dimensions; distinguish explicit rules from suggestions not stated in the dictionary.”

Raw model output (explicit rules):
- Uniqueness: exact duplicate lower row and reused staff_id for another person.
- Completeness: required columns blank/placeholder.
- Validity: staff_id pattern, one email with local@domain.tld shape, date/phone/room formats and date ranges.
- Consistency: Cyrillic-only names with permitted hyphen and no extra spaces; controlled job_title and education values.
- Accuracy: unit_id exists and unit_name matches units.csv.
- Timeliness: updated_at before 2024-09-01 is stale.

Suggestions not directly specified and therefore not implemented as violations: validating phone area codes, proving an email mailbox exists, forbidding future updated_at beyond the as-of rule, or inferring that hire_date must precede updated_at. The script avoids these unsupported assumptions.
