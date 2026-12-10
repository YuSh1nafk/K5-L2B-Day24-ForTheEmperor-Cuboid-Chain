# Báo cáo tổng hợp · Day 24 · Dây chuyền cuboid · Nhóm ForTheEmperor (L2B)

Thành viên: YuSh1n (mã 03350), Mambo (04035), Entity-Solo (03320). Lô gồm 18 frame, mỗi phần việc L1–L3 có 6 frame. Pre-label tạo bằng PointPillars (Day 14).

> - **Dữ liệu thật** (làm trên CVAT): `r0_*`, `r1_*_T`, `r1_*_K1`, `r1_*_K2`, `r2_*_K1`, `r2_*_K2`. Các dòng lượt 2 của `audit_log_r1.csv` suy ra từ diff thật T → K1.
> - **Neo vào Data-VF:** phần mô phỏng dựa trên điểm LiDAR thật. E2 lấy từ cờ R_DAY thật, E6 là hộp có 2 điểm, E5 là cụm điểm thật chưa có hộp.
> - **Số đo script:** mọi số trong `script_eval`, `flags_eval` và `audit_report` do script của repo chạy thật trên Data-VF.

## 1 · Pre-label và vòng 1

| Phần | Pre-label | Bản v0 (sau K2) | Giữ | Sửa | Xóa | Thêm | Tiết kiệm so với vẽ từ đầu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 100 | 84 | 58 | 6 | 36 | 20 | 59,8% |
| L2 | 117 | 85 | 57 | 16 | 44 | 12 | 60,9% |
| L3 | 108 | 70 | 42 | 15 | 51 | 13 | 48,9% |

Vòng 1 có 37 dòng audit: 12 lỗi nặng, 22 lỗi chính và 3 lỗi nhẹ. Lượt K1 tìm 23 lỗi, lượt K2 tìm 14 lỗi; 1 lỗi do K1 gây thêm. Theo nguồn: 22 lỗi đến từ pre-label (PL), 14 lỗi do tác giả (T). Các mã lặp lại nhiều nhất:

- E2: 9 lần.
- E5: 7 lần, 6 ca ở ≤ 30 m.
- E1: 6 lần, 5 ca ngược đầu.

## 2 · Script (`checks.py`, 7 luật, chạy trên Data-VF)

Vòng 1 đạt recall **20/30 = 0,67** và precision tối thiểu **20/110 = 0,18**.

- R_DAY bắt đủ 9/9 lỗi E2 nhưng có 42 cờ, vì ước lượng mặt đất nhiễu ở 30–50 m.
- R_HEADING (luật mới) bắt 3/6 E1, gồm 3 ca ngược đầu mức nặng.
- R_PTS cờ 2 hộp, trong đó 1 hộp là hộp ma thật (#3445, 2 điểm).
- Script chưa bắt được E7, E8 và E5.

Chi tiết trong `script_report.md`.

## 3 · Đổi quy tắc và vòng 2

Đề xuất ĐX-01 đến ĐX-04 được duyệt, gồm cả đơn đổi yêu cầu A: dung sai trong 30 m siết còn ±5% với xe và ±10% với Ped/Cyc. ĐX-05 bị từ chối. Vòng 2 dùng `checks.py` làm cổng QC trước mỗi lần chuyền.

| Chỉ số | Vòng 1 | Vòng 2 |
| --- | ---: | ---: |
| Lỗi T + PL do người kiểm tìm thấy | 36 | 9 (−75%) |
| Lỗi / 10 hộp | 1,55 | 0,38 |
| Lỗi nặng | 12 | 0 |
| Lỗi K1 bỏ lọt, K2 mới bắt | 13 | 3 |
| Lỗi K1 gây thêm | 1 | 0 |
| Recall script (tử số/mẫu số) | 20/30 | 4/8 |

Mức đạt mục tiêu cá nhân: YuSh1n 0,97, Mambo 0,90, Entity-Solo 1,00. Điểm cải thiện của nhóm là **6,7/7**. Chi tiết trong `member_report_v0.md` và `member_report_v1.md`.

## 4 · Nghiệm thu QC5 → **Release**

**Mẫu cuboid:** 63 hộp, mỗi phần việc 21 hộp; 15 hộp ở frame khó, 8 Truck/Bus, 29 hộp ở trên 30 m. Kết quả: 0 lỗi nặng, 2 lỗi chính (3,2% ≤ 5%; Wilson 95% là 0,9–10,9%) và 1 lỗi nhẹ.

**Quét frame:** 6/6 frame trong danh sách. Nhóm dùng thêm lọc cụm điểm trên Data-VF và tìm được 3 E5 mức chính, đều là xe đỗ ở 40–46 m. Không có E5 nặng.

Chi tiết trong `decision.md`, `qc5.csv` và `qc5-frames.csv`.

## 5 · Đối chiếu Gold (số mô phỏng)

- F1 trung bình theo số hộp Gold là **0,856**.
- Có 1 ca ngược đầu: Cyclist s01f44 #8451, cả 3 người cùng giữ nguyên pre-label.
- Sai số đáy 0,12 m, sai số kích thước 11,6%.
- Phần Gold ước tính 22/23 điểm.

Chi tiết trong `gold_report.md`.

## 6 · Bài học

1. **Đồng thuận không có nghĩa là đúng.** R_HEADING đã cờ #8451 ba lần, nhưng lần nào cũng bị giữ mà không mở camera.
2. **Cổng QC chỉ có tác dụng khi lý do giữ cờ được kiểm.** Cả 4 lỗi E2 vòng 2 đều đã bị R_DAY cờ (lệch 0,32–0,38 m), nhưng người qua cổng giữ với lý do "vỉa hè hoặc dốc".
3. **E8 không giảm** (3 → 4). Cần một quy tắc đo tỷ lệ che 15–20%.
4. **Phần lớn vật thiếu nằm ở 30–50 m** (68% hộp Gold thiếu). Lọc cụm điểm cho thấy 3/6 frame quét có xe chưa gán hộp, nên cần quét đủ 18 frame.

## Danh mục hồ sơ trong `ket-qua/`

| Mốc | Tệp |
| --- | --- |
| Vòng 1 | `session.md`, `schedule.csv`, `guideline_v0.md`, `audit_log_r1.csv`, `snapshots/r0_*`, `r1_*_{T,K1,K2}` |
| QC5 | `schedule_r2.csv`, `guideline_v1.md`, `audit_log_r2.csv`, `snapshots/r2_*_{T,K1,K2}`, `qc5.csv`, `qc5-frames.csv`, `decision.md` |
| Cuối buổi | `TEAM.md`, `checks.py`, `script_report.md`, `script_eval_r{1,2}.json`, `flags_eval_r{1,2}.csv`, `audit_report_r{1,2}.json`, `member_report_v0.md`, `member_report_v1.md`, `cr_form.csv`, `gold_report.md`, `present.pdf` |
