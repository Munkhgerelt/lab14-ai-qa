import csv
import sys
import re
from collections import defaultdict

FIELDS = ("name", "email", "age", "country", "role")
def check(path):
    errors = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 20: errors.append(f"Мөрийн тоо {len(rows)} — хүлээгдсэн 20")
    seen = defaultdict(list)
    for line, row in enumerate(rows, 2):
        for field in FIELDS:
            if not row.get(field, "").strip(): errors.append(f"Мөр {line}: {field} хоосон")
        email = row.get("email", "").strip()
        seen[email.lower()].append(line)
        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email): errors.append(f"Мөр {line}: email формат буруу")
        try:
            age = int(row.get("age", ""))
            if not 0 < age < 120: errors.append(f"Мөр {line}: age={age} мужаас гадуур")
        except ValueError: errors.append(f"Мөр {line}: age бүхэл тоо биш")
    for email, lines in seen.items():
        if email and len(lines) > 1: errors.append(f"Мөр {', '.join(map(str, lines[1:]))}: {email} давхардсан")
    print("\n".join(errors) if errors else f"OK: {len(rows)} мөр, алдаа олдсонгүй")
    return bool(errors)
if __name__ == "__main__": sys.exit(1 if check(sys.argv[1]) else 0)
