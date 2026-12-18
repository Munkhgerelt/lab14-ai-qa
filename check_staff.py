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
from unicodedata import name as unicode_name

AS_OF = date(2026, 9, 1)
REQUIRED_FIELDS = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name", "job_title",
    "education", "email", "hire_date", "updated_at",
)
PLACEHOLDERS = {"", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
EMAIL_PATTERN = re.compile(r"[^@\s,;]+@(?:[^@.\s,;]+\.)+[^@.\s,;]+")


def is_missing(value):
    return (value or "").strip().casefold() in PLACEHOLDERS


def is_cyrillic_letter(character):
    return character.isalpha() and unicode_name(character, "").startswith("CYRILLIC ")


def parse_iso_date(value):
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.isoformat() == value else None


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """Ижил мөрийн доод хуулбар болон өөр хүнд давхар олгосон ID-г олно."""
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
        if is_missing(sid) or any(map(is_missing, person)):
            continue
        if sid in owners and owners[sid] != person:
            found.append((n, "U2 staff_id өөр хүнд давхар"))
        else:
            owners[sid] = person
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, record in rows:
        for field in REQUIRED_FIELDS:
            if is_missing(record.get(field)):
                found.append((n, f"C1 {field} дутуу"))
        for field in ("ext_phone", "room"):
            value = record.get(field) or ""
            if value.strip() and is_missing(value):
                found.append((n, f"C1 {field} орлуулагч утга"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, r in rows:
        email = r.get("email", "")
        if not is_missing(email) and not EMAIL_PATTERN.fullmatch(email):
            found.append((n, "V1 email формат"))
        for field, pattern, code in (("ext_phone", r"[0-9]{4}", "V2"), ("staff_id", r"S[0-9]{5}", "V4")):
            value = r.get(field, "")
            if not is_missing(value) and not re.fullmatch(pattern, value):
                found.append((n, f"{code} {field} формат"))
        room = r.get("room", "")
        if not is_missing(room):
            suffix = room[3:]
            valid_suffix = not suffix or (len(suffix) == 1 and is_cyrillic_letter(suffix) and suffix.islower())
            if not re.fullmatch(r"[0-9]{3}", room[:3]) or not valid_suffix:
                found.append((n, "V3 room формат"))
        for field in ("hire_date", "updated_at"):
            value = r.get(field, "")
            if is_missing(value):
                continue
            parsed = parse_iso_date(value)
            if parsed is None or (field == "hire_date" and parsed > AS_OF):
                found.append((n, f"V5 {field} огноо"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    allowed = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"}
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r.get(field, "")
            if not is_missing(value) and any(c != "-" and not is_cyrillic_letter(c) for c in value):
                found.append((n, f"C2 {field} бичлэг"))
        if not is_missing(r.get("job_title")) and r["job_title"] not in allowed:
            found.append((n, "C3 job_title жагсаалт"))
        if not is_missing(r.get("education")) and r["education"] not in {"Бакалавр", "Магистр", "Доктор"}:
            found.append((n, "C4 education жагсаалт"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, record in rows:
        unit_id = record.get("unit_id")
        unit_name = record.get("unit_name")
        if is_missing(unit_id):
            continue
        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        elif not is_missing(unit_name) and unit_name != units[unit_id]:
            found.append((n, "A2 unit_name лавлахтай зөрсөн"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    cutoff = date(2024, 9, 1)
    found = []
    for n, r in rows:
        updated_at = parse_iso_date(r.get("updated_at") or "")
        if updated_at is not None and updated_at < cutoff:
            found.append((n, "T1 2 жилээс хуучин"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    counts = Counter(tuple(r.get(k, "") for k in qi) for _, r in rows)
    return [n for n, r in rows if counts[tuple(r.get(k, "") for k in qi)] == 1]


DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    counted_rows = set()
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        dimension_rows = {n for n, _ in found}
        summary[dim] = len(dimension_rows - counted_rows)
        counted_rows.update(dimension_rows)
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print("Дэлгэрэнгүй хэсэгт бүх зөрчил, дүгнэлтэд мөр бүрийн эхний хэмжүүрийг тоолов.")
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
