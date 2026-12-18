# Lab 14 test cases

| ID | Requirement | Steps | Expected |
|---|---|---|---|
| L1 | R1 | Enter registered email | Email accepted |
| L2 | R2 | Enter correct password | Dashboard opens |
| L3 | R3 | Enter wrong password three times | Account temporarily locked |
| L4 | R4 | Toggle password visibility | Input switches masked/plain |
| L5 | R5 | Submit empty email | Validation error shown |
| N1 | R2 | Valid credentials after a failed attempt | Dashboard opens |
| N2 | R3 | Enter wrong password twice | No lock before threshold |
| B1 | R3 | Enter third wrong password | Lock begins at threshold |
| S1 | R1 | Enter malformed email | Rejected; precise format policy needs clarification |
| S2 | R4 | Toggle twice | Password returns to masked state |
## Тодруулах асуулт / шинээр нэмсэн артефакт

R3-ын түгжээ хэр удаан үргэлжлэх, гурав дахь оролдлогын дараа зөв нууц үг анхны сессэд нэвтрэх эсэх нь шаардлагад байхгүй тул кейсийг таамаглал болгон тэмдэглэсэн. R4 toggle-ийн эхний төлөв masking байх эсэх тодорхойгүй ч toggle буцаад нууцлахыг шалгасан. Case sensitivity мөн тусгайлан тодорхойлогдоогүй.
