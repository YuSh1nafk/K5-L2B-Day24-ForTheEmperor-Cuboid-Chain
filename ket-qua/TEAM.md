# TEAM · Day 24

- Mã nhóm: ForTheEmperor
- Lớp: L2B 

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | YuSh1n | Mambo | Entity-Solo | Entity-Solo | Mambo |
| L2 | Mambo | Entity-Solo | YuSh1n | YuSh1n | Entity-Solo |
| L3 | Entity-Solo | YuSh1n | Mambo | Mambo | YuSh1n |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | YuSh1n |
| Gom audit và snapshot | Mambo |
| Sprint script | Entity-Solo |
| Nghiệm thu QC 5 | YuSh1n (Mambo hỗ trợ lấy mẫu) |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.

## Phân công chi tiết

Lịch tạo bằng `session.py` với thứ tự cố định `YuSh1n Mambo Entity-Solo` ở cả hai vòng:

```powershell
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --round 2 --out ket-qua/schedule_r2.csv
```

Phần việc nằm trên máy tác giả. K1 rồi K2 sang máy đó kiểm, xuất snapshot ngay sau khi lưu rồi mới chuyền. Người kiểm ghi audit ngay khi kiểm.

| Thành viên | Tác giả | Kiểm vòng 1 | Kiểm vòng 2 | Hồ sơ đứng chính trong `ket-qua/` |
| --- | --- | --- | --- | --- |
| YuSh1n | L1 | K1 của L3, K2 của L2 | K1 của L2, K2 của L3 | `guideline_v0.md` (≤1 trang, ≥5 Rule ID đo được), `cr_form.csv`, `guideline_v1.md` kèm changelog; `qc5.csv` (≥60 cuboid trong 50 m, chia hạn ngạch L1–L3), `qc5-frames.csv`, `decision.md`, `gold_report.md` |
| Mambo | L2 | K1 của L1, K2 của L3 | K1 của L3, K2 của L1 | `session.md` (ghi SHA256 frames), `schedule.csv`, `schedule_r2.csv`, `audit_log_r1.csv`, `audit_log_r2.csv`, đủ snapshot `r0/r1/r2` trong `snapshots/`, chạy `python -m labkit --checkpoint round-1` và `qc` |
| Entity-Solo | L3 | K1 của L2, K2 của L1 | K1 của L1, K2 của L2 | `checks.py` (≥6 luật: 3 starter và ≥3 luật mới), `script_report.md` (recall/precision kèm tử số, mẫu số), chạy cổng QC trước khi chuyền ở vòng 2 |

### Việc chung

- Mỗi người tự nạp pre-label cho phần việc của mình và xuất `r0_L<n>.csv`.
- Trước vòng 2, mỗi người chốt một chỉ số và mục tiêu khác số vòng 1 (ví dụ số lỗi trên 10 hộp), ghi vào `member_report_v0.md`. Đo lại cùng định nghĩa ở `member_report_v1.md`.
- `present.pdf` 5 slide: YuSh1n làm slide guideline và QC5, Mambo làm slide audit, Entity-Solo làm slide script, cả nhóm làm slide kết luận. Mọi kết luận có số.
- Exit ticket: mỗi người tự làm. Nộp: một người push, cả ba nộp link fork lên LMS.

### Mốc thời gian

| Giờ | YuSh1n | Mambo | Entity-Solo |
| --- | --- | --- | --- |
| 14:00 | Viết guideline v0, nạp pre-label L1 | Tạo lịch, ghi session, nạp pre-label L2 | Nạp pre-label L3, đọc `checks_starter.py` |
| 14:45 | Chuyền vòng 1 | Chuyền vòng 1, gom audit r1 | Chuyền vòng 1 |
| 15:30 | Duyệt đề xuất, viết guideline v1 | Chạy `audit_report.py`, đọc cờ cùng Entity-Solo | Viết `checks.py`, chạy `script_eval.py` |
| 16:30 | Chuyền vòng 2 | Chuyền vòng 2, gom audit r2 | Chuyền vòng 2, chạy cổng QC |
| 17:10 | Lấy mẫu QC5, ra quyết định | Khóa snapshot v1, hỗ trợ QC5 | Ghi số gold coach công bố |
| 17:35 | Trình bày | Trình bày | Trình bày |
