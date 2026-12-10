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
| L1 | s01f08 s01f53 s02f37 s03f01 s03f58 s04f29 | YuSh1n | Mambo | Entity-Solo | 31 |
| L2 | s01f00 s01f55 s02f15 s04f05 s04f59 s05f33 | Mambo | Entity-Solo | YuSh1n | 41 |
| L3 | s01f13 s01f44 s03f32 s04f06 s04f42 s05f22 | Entity-Solo | YuSh1n | Mambo | 83 |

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

## Vòng 1 · lượt K2

- Bản nhãn v0 gồm `r1_L1_K2.csv` (84 hộp), `r1_L2_K2.csv` (85 hộp) và `r1_L3_K2.csv` (70 hộp).
- K2 phải soi lại ≥ 3 hộp K1 đã sửa. L1: s01f08#3464, s01f53#3393, s02f37#3413; phát hiện #3464 bị K1 kéo cao quá, ghi E3 với nguồn K1. L2: s01f00#8382, s02f15#8432, đều đúng. L3: s01f13#8441, s01f44#8445, s01f44#8455; #8441 đúng hướng nhưng đáy còn lơ lửng 0,93 m, ghi E2.
- Nhật ký vòng 1 có 37 dòng: 23 dòng ở lượt 2 và 14 dòng ở lượt 3.

## Đơn đổi yêu cầu (phút 145) và guideline v1

- Coach công bố **đơn A**: dung sai trong 30 m siết còn ±5% với Car/Truck/Bus và ±10% với Ped/Cyc. Nhóm giữ các hộp 30–50 m của v0 và dùng dung sai ±15% cho dải đó.
- Đề xuất đã duyệt: ĐX-01, ĐX-02, ĐX-03, ĐX-04. ĐX-05 bị từ chối. Chi tiết trong `cr_form.csv` và changelog của `guideline_v1.md`.
- `checks.py` sửa theo v1: R_SIZE dùng dung sai theo khoảng cách, R_CLASS_SHAPE dùng ngưỡng của ĐX-02.

## Vòng 2 · cổng QC

Lịch `schedule_r2.csv` giữ tác giả và frame, đổi chỗ K1/K2. Trước khi chuyền, người vừa sửa chạy `checks.py` với Data-VF (`Data-VF/Data-VF`) trên bản vừa lưu.

| Phần việc | Cờ trên bản xuất phát r1_K2 | Đã sửa trước khi chuyền | Cờ còn trên r2_T | Lý do giữ |
| --- | ---: | ---: | ---: | --- |
| L1 | 21 | 8 (6 R_SIZE trong 30 m theo đơn A, 2 R_DAY lệch ≥ 0,45 m) | 10 | R_DAY lệch 0,30–0,45 m "vỉa hè hoặc dốc" (8 cờ); lớp đã xác minh; Bus ngoài 30 m |
| L2 | 13 | 1 (R_SIZE) | 12 | Xe đỗ ngược chiều làn (R_HEADING); ngoài 30 m (R_SIZE); lớp đã xác minh; R_DAY lệch 0,31–0,38 m |
| L3 | 6 | 1 (R_SIZE) | 5 | Cyclist #8451 "đỗ ngược chiều" (R_HEADING); ngoài 30 m (R_SIZE); R_DAY #8438 lệch 0,32 m |

Có 4 cờ R_DAY bị giữ với lý do sai ("vỉa hè hoặc dốc"): s01f08 #3462 và s03f01 #3420 (L1), s02f15 #8423 (L2), s01f13 #8438 (L3). Người kiểm sau mở view Side và xác nhận cả 4 là E2, rồi ghi `co_bi_script_co = co`. Nhật ký vòng 2 có 9 dòng: 6 dòng ở lượt 2 và 3 dòng ở lượt 3.

## Khóa v1 trước QC5

- Bản nhãn v1 gồm `r2_L1_K2.csv` (84 hộp), `r2_L2_K2.csv` (86 hộp) và `r2_L3_K2.csv` (70 hộp). SHA256 khi ghép ba tệp theo thứ tự: `a546f5d2b9d2ae27d27df6c9c4bf2c305888b25b35cf9c5a7d464439241a5885`.

## Ghi chú minh bạch về dữ liệu

- **Dữ liệu thật** (làm trên CVAT): `r0_*`, `r1_*_T`, `r1_*_K1`, `r1_*_K2`, `r2_*_K1`, `r2_*_K2`. Các dòng lượt 2 của `audit_log_r1.csv` suy ra từ diff thật T → K1.
- Phần mô phỏng được neo vào Data-VF thật: lỗi E2 lấy từ cờ R_DAY thật và hạ hộp về mặt đất đo được; hộp ma E6 (#3445) có 2 điểm thật; các vật thiếu E5 do K2/K1 thêm và F-01 đến F-03 là cụm điểm thật chưa có hộp. Hướng (E1), occluded (E8) và lớp cần camera nên vẫn là giả định.
- `script_eval_r*.json`, `flags_eval_r*.csv` và `audit_report_r*.json` do script của repo chạy thật trên Data-VF và các snapshot trên.
