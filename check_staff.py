#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """Жишээ болгож U1-ийг бичиж өгсөн. U2-ийг (staff_id зөрчил) ТА нэм."""
    found = []
    seen = set()
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
    owners = {}
    for n, r in rows:
        sid = r.get("staff_id", "")
        person = (r.get("lastname", ""), r.get("firstname", ""))
        if sid in owners and owners[sid] != person:
            found.append((n, "U2 staff_id өөр хүнд давхар"))
        else:
            owners[sid] = person
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    required = ("staff_id", "lastname", "firstname", "unit_id", "unit_name", "job_title", "education", "email", "hire_date", "updated_at")
    placeholders = {"", "-", "0", "мэдээлэл байхгүй"}
    return [(n, f"C1 {field} дутуу") for n, r in rows for field in required
            if r.get(field, "").strip().lower() in placeholders]


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, r in rows:
        email = r.get("email", "").strip()
        if email and (email.count("@") != 1 or "." not in email.split("@")[-1]): found.append((n, "V1 email формат"))
        for field, pattern, code in (("ext_phone", r"\d{4}", "V2"), ("room", r"\d{3}[а-яё]?", "V3"), ("staff_id", r"S\d{5}", "V4")):
            value = r.get(field, "").strip()
            if value and not re.fullmatch(pattern, value): found.append((n, f"{code} {field} формат"))
        for field in ("hire_date", "updated_at"):
            value = r.get(field, "").strip()
            if value:
                try:
                    parsed = date.fromisoformat(value)
                    if parsed.isoformat() != value or (field == "hire_date" and parsed > AS_OF) or (field == "updated_at" and parsed > AS_OF): found.append((n, f"V5 {field} огноо"))
                except ValueError: found.append((n, f"V5 {field} огноо"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    cyr = re.compile(r"^[А-Яа-яЁё-]+$")
    allowed = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"}
    for n, r in rows:
        for field in ("lastname", "firstname"):
            v = r.get(field, "")
            if v and (v != v.strip() or "  " in v or not cyr.fullmatch(v)): found.append((n, f"C2 {field} бичлэг"))
        if r.get("job_title") and r["job_title"] not in allowed: found.append((n, "C3 job_title жагсаалт"))
        if r.get("education") and r["education"] not in {"Бакалавр", "Магистр", "Доктор"}: found.append((n, "C4 education жагсаалт"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    return [(n, "A1 unit_id лавлахад байхгүй") for n, r in rows if r.get("unit_id") and r["unit_id"] not in units] + [(n, "A2 unit_name лавлахтай зөрсөн") for n, r in rows if r.get("unit_id") in units and r.get("unit_name") != units[r["unit_id"]]]


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    cutoff = date(2024, 9, 1)
    found = []
    for n, r in rows:
        try:
            if date.fromisoformat(r.get("updated_at", "")) < cutoff: found.append((n, "T1 2 жилээс хуучин"))
        except ValueError: pass
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    counts = Counter(tuple(r.get(k, "") for k in qi) for _, r in rows)
    return [n for n, r in rows if counts[tuple(r.get(k, "") for k in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
