"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

import check_staff
from check_staff import (
    check_accuracy, check_completeness, check_consistency, check_timeliness,
    check_uniqueness, check_validity, k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


def test_u2_duplicate_identifier_for_other_person():
    assert check_uniqueness(rows_of(row(), row(firstname="Сүх"))) == [(3, "U2 staff_id өөр хүнд давхар")]


def test_completeness_finds_missing_and_placeholder_values():
    rows = rows_of(row(email=" ", ext_phone="0", room="мэдээлэл байхгvй"))
    assert check_completeness(rows) == [
        (2, "C1 email дутуу"), (2, "C1 ext_phone орлуулагч утга"), (2, "C1 room орлуулагч утга"),
    ]


def test_completeness_accepts_blank_optional_fields():
    assert check_completeness(rows_of(row(ext_phone="", room=""))) == []


@pytest.mark.parametrize(("field", "value", "expected"), [
    ("email", "@b.co", "V1 email формат"),
    ("email", "a@b.", "V1 email формат"),
    ("email", "a b@c.co", "V1 email формат"),
    ("email", "a@b.co;c@d.co", "V1 email формат"),
    ("ext_phone", "12", "V2 ext_phone формат"),
    ("room", "321Ө", "V3 room формат"),
    ("room", "321o", "V3 room формат"),
    ("staff_id", "S1234", "V4 staff_id формат"),
    ("hire_date", "2026-09-02", "V5 hire_date огноо"),
    ("updated_at", "20240831", "V5 updated_at огноо"),
])
def test_validity_finds_bad_formats_and_future_hire_date(field, value, expected):
    assert check_validity(rows_of(row(**{field: value}))) == [(2, expected)]


def test_validity_accepts_cyrillic_room_and_ignores_placeholders():
    rows = rows_of(row(room="321ө", hire_date="2026-09-01", updated_at="2026-09-02"),
                   row(email="-", ext_phone="мэдээлэл байхгvй"))
    assert check_validity(rows) == []


def test_consistency_finds_lookalike_and_unlisted_values():
    rows = rows_of(row(firstname="Бoлд", job_title="Туршигч", education="магистр"))
    assert check_consistency(rows) == [
        (2, "C2 firstname бичлэг"), (2, "C3 job_title жагсаалт"), (2, "C4 education жагсаалт"),
    ]


def test_consistency_accepts_mongolian_letters_and_hyphen():
    assert check_consistency(rows_of(row(lastname="Өлзий", firstname="Үүрийн-Туяа"))) == []


def test_accuracy_finds_unknown_unit_and_wrong_name():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Алдаа"))
    assert check_accuracy(rows, UNITS) == [
        (2, "A1 unit_id лавлахад байхгүй"), (3, "A2 unit_name лавлахтай зөрсөн"),
    ]


def test_accuracy_accepts_the_reference_and_leaves_missing_fields_to_completeness():
    assert check_accuracy(rows_of(row(), row(unit_id="-"), row(unit_name="")), UNITS) == []


def test_timeliness_finds_a_date_just_before_the_cutoff():
    assert check_timeliness(rows_of(row(updated_at="2024-08-31"))) == [(2, "T1 2 жилээс хуучин")]


def test_timeliness_accepts_the_cutoff_and_leaves_bad_format_to_validity():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"), row(updated_at="20240831"))) == []


def test_k_anonymity_singleton_and_shared_group():
    found = k_anonymity(rows_of(row(), row(unit_id="U02")))
    assert found == [2, 3]
    assert k_anonymity(rows_of(row(), row(staff_id="S10002", email="other@example.edu"))) == []


def test_summary_counts_one_row_across_dimensions(monkeypatch):
    files = {
        "staff": rows_of(row(email="bad", firstname="Bat")),
        "units": rows_of({"unit_id": "U01", "unit_name": UNITS["U01"]}),
    }
    monkeypatch.setattr(check_staff, "load", files.__getitem__)
    summary = check_staff.run("staff", "units")
    assert summary["Validity"] == 1
    assert summary["Consistency"] == 0
    assert sum(summary.values()) == 1
