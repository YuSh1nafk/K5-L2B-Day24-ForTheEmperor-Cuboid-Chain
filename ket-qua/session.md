# Session · Day 24 · Nhóm ForTheEmperor

- Mã nhóm: ForTheEmperor
- Lớp: L2B
- SEED: mã thành viên theo số thứ tự `03350`, `04035`, `03320`, kết hợp SEED buổi `D14-CEA1144A4E81` (seed_tag `82ac3100fd`)
- SHA256 danh sách frame: `0bae8cf17377d7be6b816e04028e0dad336e3c21e32aef4d7d58699159829588`
- Gói frame: 18 frame (3 phần việc × 6), lưu ở `local/frames.txt`

## Cách sinh gói frame

1. Với mỗi mã thành viên, chạy bộ chọn frame Day 14 (`vf_d14.select_d14(mã, "D14-CEA1144A4E81", 5 sequence × 60 frame)`), lấy tập B 12 frame. Bộ này giống `vf_cvat.py day14 --student <mã> --seed D14-CEA1144A4E81`.
2. Lấy các frame ở vị trí 1, 3, 5, 7, 9, 11 của tập B (cách một lấy một) để phủ đủ 4 sequence của mỗi người.
3. Ghép theo số thứ tự thành viên: L1 = mã 03350, L2 = mã 04035, L3 = mã 03320. Ba tập không trùng frame.

## Thành viên và vai phụ trách

| Số thứ tự | Thành viên | Mã seed | Tác giả phần | Vai phụ trách |
| ---: | --- | --- | --- | --- |
| 1 | YuSh1n | 03350 | L1 | Guideline owner, QA lead |
| 2 | Mambo | 04035 | L2 | Audit lead |
| 3 | Entity-Solo | 03320 | L3 | Script lead |

## Lịch chuyền vòng 1 (`schedule.csv`)

| Phần việc | Frame | T | K1 | K2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f08 s01f53 s02f37 s03f01 s03f58 s04f29 | YuSh1n | Mambo | Entity-Solo | 82 |
| L2 | s01f00 s01f55 s02f15 s04f05 s04f59 s05f33 | Mambo | Entity-Solo | YuSh1n | 83 |
| L3 | s01f13 s01f44 s03f32 s04f06 s04f42 s05f22 | Entity-Solo | YuSh1n | Mambo | 81 |

## Lịch chuyền vòng 2 (`schedule_r2.csv`)

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | YuSh1n | Entity-Solo | Mambo |
| L2 | Mambo | YuSh1n | Entity-Solo |
| L3 | Entity-Solo | Mambo | YuSh1n |

Lệnh đã chạy ở gốc repo:

```powershell
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt YuSh1n Mambo Entity-Solo --round 2 --out ket-qua/schedule_r2.csv
```

## Cấu hình pre-label

- `best_config.json` dùng chung: cấu hình Day 14 của mã 03350 (`score_thr=0.4`, `min_points=0`, `voxel_size=0.16`, `range_m=50`), áp cho cả 3 phần việc.
- Pre-label do YuSh1n chạy, lưu ở `ket-qua/prelabel/`: `pp_L<n>.json` (raw PointPillars) và `pre_L<n>.csv` (để nạp CVAT).

| Phần việc | Số hộp pre-label | Hộp có cảnh báo kích thước |
| --- | ---: | ---: |
| L1 | 100 | 2 (s01f53) |
| L2 | 117 | 1 (s01f00) |
| L3 | 108 | 1 (s05f22) |
