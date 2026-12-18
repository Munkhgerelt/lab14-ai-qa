# DQ_REPORT — staff.csv

Нийт 296 зохиомол мөр; дэлгэрэнгүй мөр/кодын лог `results/check_staff.txt`.

| Хэмжүүр | Дүрэм | Зөрчилтэй мөр | Жишээ мөр | Засах эх үүсвэр | Үндэслэл |
|---|---|---:|---|---|---|
| Uniqueness | U1 exact duplicate; U2 reused ID | 10 | 104,117 | Эх систем | Давхардсан staff identity-г эх дээр засвал export бүрд зөв болно. |
| Completeness | C1 required value/placeholder | 8 | 29,56 | Эх систем | Талбарын эзэмшигч утгыг бүртгэлийн эх дээр нөхнө. |
| Validity | V1–V5 email, format, date | 22 | 20,46 | Эх систем | Формат буруу утгыг хэрэглэгчийн оруулгын үеэр хаах боломжтой. |
| Consistency | C2–C4 name script/spacing, controlled vocabulary | 89 | 18,28 | Эх систем | Нэр болон жагсаалтын утгыг эх дээр нэг хэвшилд оруулна. |
| Accuracy | A1/A2 unit reference | 5 | 42,73 | Эх систем | Нэгжийн ID болон нэрийг authoritative units лавлахтай тулган засна. |
| Timeliness | T1 updated_at older than cutoff | 8 | 35,282 | Эх систем | Хуучирсан бүртгэлийг эхэд хариуцагч дахин баталгаажуулна. |

Portal дээр алдаа мэдээлж болно; засварын үндсэн цэг нь upstream эх систем байвал бусад экспорт, хуулбар ч зөв болно.
