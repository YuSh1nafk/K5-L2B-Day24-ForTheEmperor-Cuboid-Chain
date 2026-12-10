# Báo cáo điểm yếu v1 · Nhóm ForTheEmperor

Nguồn vòng 1: `audit_log_r1.csv` có 37 dòng. Nguồn vòng 2: `audit_log_r2.csv` có 9 dòng: 6 dòng ở lượt 2 và 3 dòng ở lượt 3. Vòng 2 có 0 lỗi nặng, 5 lỗi chính và 4 lỗi nhẹ. Theo nguồn lỗi có 5 dòng T, 4 dòng PL và 0 dòng K1.

Vòng 2 giữ tác giả và frame, đổi chỗ K1 và K2 theo `schedule_r2.csv`. Áp guideline v1 (ĐX-01 đến ĐX-04) và cổng QC bằng `checks.py` chạy trên Data-VF. Số hộp trong snapshot tác giả vòng 2: L1 có 84 hộp, L2 có 85 hộp và L3 có 70 hộp. Số hộp thay đổi so với vòng 1 vì bản v0 sau K2 đã thêm hoặc xóa hộp.

## Bảng 1 · Mã lỗi × tác giả (T + PL), vòng 1 → vòng 2

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng v1 → v2 | Lỗi / 10 hộp v1 → v2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YuSh1n (L1) | 2 → 0 | 3 → 2 | 2 → 0 | 3 → 0 | 4 → 0 | 1 → 0 | 0 → 0 | 1 → 1 | 16 → 3 | 1,98 → 0,36 |
| Mambo (L2) | 2 → 0 | 1 → 1 | 0 → 0 | 0 → 0 | 3 → 1 | 0 → 0 | 0 → 0 | 1 → 1 | 7 → 3 | 0,85 → 0,35 |
| Entity-Solo (L3) | 2 → 0 | 5 → 1 | 3 → 0 | 1 → 0 | 0 → 0 | 0 → 0 | 1 → 0 | 1 → 2 | 13 → 3 | 1,86 → 0,43 |
| **Cả nhóm** | 6 → 0 | 9 → 4 | 5 → 0 | 4 → 0 | 7 → 1 | 1 → 0 | 1 → 0 | 3 → 4 | 36 → 9 | 1,55 → 0,38 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1), vòng 1 → vòng 2

| Người kiểm | K1 vòng 1 | Bỏ lọt v1 | Gây thêm v1 | K1 vòng 2 | Bỏ lọt v2 | Gây thêm v2 |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| Mambo | L1 | 5 | 1 | L3 | 1 (E8) | 0 |
| Entity-Solo | L2 | 3 | 0 | L1 | 1 (E2) | 0 |
| YuSh1n | L3 | 5 | 0 | L2 | 1 (E8) | 0 |

## Mỗi người một điểm yếu, một hành động, kết quả vòng 2

| Thành viên | Điểm yếu (vòng 1) | Hành động | Chỉ số vòng 1 | Mục tiêu | Kết quả vòng 2 | Mức đạt |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| YuSh1n | E5: 4/16 lỗi L1 | Quét Ped/Cyc 20 m trước khi lưu (ĐX-03) | 1,98 | 0,30 | 0,36 (3/84). E5 giảm 4 → 0 | (0,36 − 1,98) / (0,30 − 1,98) = **0,97** |
| Mambo | E1: 2/7 lỗi L2 | Xác nhận hướng bằng camera (ĐX-01) | 0,85 | 0,30 | 0,35 (3/85). E1 giảm 2 → 0 | (0,35 − 0,85) / (0,30 − 0,85) = **0,90** |
| Entity-Solo | E2 + E3: 8/13 lỗi L3 | Kiểm đáy ở view Side, chạy R_DAY/R_FLOAT trước khi chuyền | 1,86 | 0,50 | 0,43 (3/70). E2 + E3 giảm 8 → 1 | 1,05, tính tối đa **1,00** |

Điểm cải thiện của nhóm theo rubric: 7 × (0,97 + 0,90 + 1,00) / 3 = **6,7 / 7**. Các tỷ lệ được tính từ số chưa làm tròn: 16/81, 3/84, 7/82, 3/85, 13/70 và 3/70.

Khác biệt cần lưu ý khi đọc số: vòng 2 đổi người K1/K2, nên mỗi phần việc có người kiểm khác vòng 1. Bản xuất phát vòng 2 là v0 đã qua K2, nên ít lỗi pre-label hơn. Dung sai kích thước trong 30 m siết theo đơn A. Vì vậy một phần mức giảm đến từ việc lỗi đã được sửa ở vòng 1, không hoàn toàn do hành động cá nhân.

## Lỗi lặp lại còn lại sau v1

| Mã lỗi | Vòng 1 | Vòng 2 | Nhận xét |
| --- | ---: | ---: | --- |
| E8 | 3 | 4 | Không giảm. Guideline chưa có cách đo tỷ lệ che 15–20%, và script không có luật cho E8. Cần ĐX mới ở buổi sau. |
| E2 | 9 | 4 | Cả 4 ca vòng 2 đều đã bị R_DAY cờ (đáy lệch 0,32–0,38 m), nhưng người qua cổng giữ cờ với lý do "vỉa hè hoặc đường dốc". Lý do này sai khi mở view Side. |
| E5 | 7 | 1 | Ca còn lại là Car ở 44,8 m, mức chính, nằm ngoài vùng quét 20 m của ĐX-03. |

## Ba kết luận có số

1. Tổng lỗi T + PL do người kiểm tìm thấy giảm từ 36 xuống 9 (−75%). Tính trên 10 hộp, chỉ số giảm từ 1,55 xuống 0,38. Lỗi nặng giảm từ 12 xuống 0.
2. Ba thay đổi guideline có đích đo rõ đều đạt mục tiêu: E1 từ 6 xuống 0 (ĐX-01), E4 từ 4 xuống 0 (ĐX-02), E5 nặng từ 6 xuống 0 (ĐX-03).
3. K1 bỏ lọt giảm từ 13 lỗi (vòng 1) xuống 3 lỗi (vòng 2). Lỗi do K1 gây thêm giảm từ 1 xuống 0. E2 và E8 chiếm 8/9 lỗi vòng 2. Với E2, cổng QC đã cờ đủ 4/4 ca, nên điểm cần sửa là quy định "không giữ cờ R_DAY nếu chưa mở view Side".

