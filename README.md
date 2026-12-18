# Лаб 14 — AI-д суурилсан QA

Оюутан: М.Мөнхгэрэлт — B232270012. Python: results-д pytest-ийн гаралт бий.

## Ажил 1

`test-cases.md`-д R1–R5 болон negative/boundary/security кейсүүд бий. Файлаар өгөгдсөн prompt/AI түүх байгаагүй; prompts дотор AI-н гаралтыг зохиомлоор бүртгээгүй.

## Ажил 2

`validators.py`-ийг docstring шаардлагатайгаар зассан. `pytest -v`-ийн 17 тест бүгд passed (`results/pytest-final.txt`). Дараах дүрмүүдийг хамруулсан: email-ийн яг нэг @, domain-д цэг, local хэсэг хоосон биш, test.com-ыг хаах.

## Ажил 3

ID locator v1 дээр passed, v2 дээр timeout болсон; `getByText` self-heal ба `getByRole` семантик локатор v1/v2 дээр тус бүр passed. Бүрэн лог `results/pw-*.txt`-д. Семантик локатор нь хүртээмжийн нэрэнд тулгуурлан UI-ийн дотоод өөрчлөлтөд илүү тогтвортой. Өөрчлөлт гарах бүрд locator-ийг шинэчлэх нь эмчилгээ; role/name хэрэглэж эхлэх нь урьдчилан сэргийлэлт.

## Ажил 4

`users.csv` 20 зохиомол мөртэй, checker цэвэр гэж шалгасан. `users-bad.csv` нь мөрийн тоо, хоосон талбар, email формат, age муж, duplicate-ийн асуудлыг суулгасан; бүх асуудал `results/check-bad.txt`-д илэрнэ.

## Ажил 5

`check_staff.py` зургаан хэмжүүр, лавлах тааруулалт, k=1 мөрүүдийг шалгана. 7 хэмжүүрийн test group бүр зөрчил илрүүлэлт ба цэвэр мөрийн шалгалттай (`results/pytest-final.txt`). `results/check_staff.txt`-д одоогийн 296 мөрийн summary, дүрэм бүрийн илэрсэн мөрүүд байна. DQ асуудлыг илрүүлээд тайлагнадаг; эх өгөгдөлд өөрчлөлт хийгээгүй.

## Хязгаарлалт

`prompts/`-д энэ сессийн бодит ерөнхий prompt, хэрэгслийн нэр/model/date болон тусгай prompt-аар тусдаа AI candidate үүсгээгүй гэдгийг тэмдэглэв. GitHub repo, PR/CI болон self-review inline тайлбарыг нийтлэх үе шат тусдаа.

