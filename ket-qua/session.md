# Session · Day 24 · Nhóm ForTheEmperor

- Mã nhóm: ForTheEmperor
- Lớp: L2B
- SEED từ coach: _chờ coach_
- SHA256 danh sách frame: _chờ chạy `session.py`_
- Gói frame: 18 frame (3 phần việc × 6), lưu ở `local/frames.txt` theo đúng thứ tự coach giao

## Thành viên và vai phụ trách

| Số thứ tự | Thành viên | Tác giả phần | Vai phụ trách |
| ---: | --- | --- | --- |
| 1 | YuSh1n | L1 | Guideline owner, QA lead |
| 2 | Mambo | L2 | Audit lead |
| 3 | Entity-Solo | L3 | Script lead |

## Lịch chuyền vòng 1 (`schedule.csv`)

| Phần việc | Frame | T | K1 | K2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| L1 | _chờ frame_ | YuSh1n | Mambo | Entity-Solo | |
| L2 | _chờ frame_ | Mambo | Entity-Solo | YuSh1n | |
| L3 | _chờ frame_ | Entity-Solo | YuSh1n | Mambo | |

Vòng 2 (`schedule_r2.csv`) giữ tác giả và frame, đổi chỗ K1/K2.

Lệnh tạo lịch, chạy ở gốc repo sau khi có `local/frames.txt`:

```powershell
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --round 2 --out ket-qua/schedule_r2.csv
```

Chép chuỗi SHA256 in ra vào dòng ở đầu tệp và điền cột Frame từ `schedule.csv`.

## Cấu hình pre-label

- `best_config.json` dùng chung: _ghi tên cấu hình hoặc "mặc định"_
