"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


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

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд
from check_staff import (check_uniqueness, check_completeness, check_validity,
                         check_consistency, check_accuracy, check_timeliness,
                         k_anonymity)
from test_check_staff import row, rows_of

UNITS = {"U01": "Компьютерийн ухааны тэнхим"}
def test_u2_duplicate_identifier_for_other_person():
    assert check_uniqueness(rows_of(row(), row(firstname="Сүх"))) == [(3, "U2 staff_id өөр хүнд давхар")]
def test_completeness_missing_and_clean():
    assert check_completeness(rows_of(row(email="-")))
    assert check_completeness(rows_of(row())) == []
def test_validity_bad_phone_and_clean():
    assert check_validity(rows_of(row(ext_phone="12")))
    assert check_validity(rows_of(row())) == []
def test_consistency_bad_script_and_clean():
    assert check_consistency(rows_of(row(lastname="Bat")))
    assert check_consistency(rows_of(row())) == []
def test_accuracy_wrong_unit_name_and_clean():
    assert check_accuracy(rows_of(row(unit_name="Алдаа")), UNITS)
    assert check_accuracy(rows_of(row()), UNITS) == []
def test_timeliness_old_and_boundary_clean():
    assert check_timeliness(rows_of(row(updated_at="2024-08-31")))
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []
def test_k_anonymity_singleton_and_shared_group():
    found = k_anonymity(rows_of(row(), row(unit_id="U02")))
    assert found == [2, 3]
    assert k_anonymity(rows_of(row(), row(staff_id="S10002", email="other@example.edu"))) == []
