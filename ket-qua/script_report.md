# Báo cáo sprint script · Nhóm ForTheEmperor · Day 24

Script lead: Entity-Solo. Tệp luật: `ket-qua/checks.py`, gồm 7 luật: 3 luật starter và 4 luật mới. Mọi số dưới đây do `scripts/script_eval.py` chạy trên Data-VF thật (5 sequence × 60 frame).

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "Data-VF/Data-VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "Data-VF/Data-VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

Đo trên snapshot trước mỗi lượt kiểm: dòng audit lượt 2 so với `r<n>_L<k>_T.csv`, dòng lượt 3 so với `r<n>_L<k>_K1.csv`. Không đo trên `_K2`.

## Danh sách luật

| Luật | Mã | Rule ID | Ý tưởng | Cần điểm LiDAR |
| --- | --- | --- | --- | --- |
| R_DAY (starter) | E2 | R-FTE-04 | Đáy hộp lệch > 0,3 m so với mặt đất ước lượng quanh hộp | Có |
| R_SIZE (starter, sửa theo v1) | E3 | R-FTE-06 | Kích thước ngoài Bảng 4.3; trong 30 m dùng ±5% xe, ±10% Ped/Cyc (ĐX-04); ngoài 30 m dùng ±15% | Không |
| R_PTS (starter) | E6 | R-FTE-02 | < 5 điểm trong hộp | Có |
| **R_HEADING** (mới) | E1 | R-FTE-03 | Xe/Cyclist song song với ≥ 2 xe cùng dòng làn (≤ 18 m, lệch ngang ≤ 4,5 m) mà chỉ ngược đa số | Không |
| **R_DUP** (mới) | E6 | R-FTE-02 | Hai hộp cùng frame có BEV-IoU > 0,30 → hộp trùng | Không |
| **R_CLASS_SHAPE** (mới) | E4 | R-FTE-05 | Car dài > 5,57 m hoặc cao > 2,21 m → Truck; Pedestrian dài > 1,2 m → Cyclist; Cyclist dài < 1,0 m → Pedestrian | Không |
| **R_FLOAT** (mới) | E2 | R-FTE-04 | Đáy xe lệch > 0,35 m so với trung vị đáy của ≥ 3 xe trong 15 m. Dùng khi `ground_z` không đo được | Không |

## Vòng 1 · tổng hợp (`script_eval_r1.json`)

Đã chạy 6 snapshot: `r1_L{1,2,3}_T.csv` và `r1_L{1,2,3}_K1.csv`.

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall | 20 lỗi khớp cờ | 30 dòng audit đối chiếu được | **0,667** |
| Precision (cận dưới) | 20 cờ khớp | 110 cờ | **0,182** |
| Dòng audit ngoài mẫu | 7 dòng E5 (vật chưa có hộp trong snapshot đo) | — | không tính |

### Theo mã lỗi

| Mã | Dòng audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 6 | 13 | 3 | 3/6 = 0,500 | 3/13 = 0,231 |
| E2 | 9 | 42 | 9 | 9/9 = 1,000 | 9/42 = 0,214 |
| E3 | 6 | 35 | 4 | 4/6 = 0,667 | 4/35 = 0,114 |
| E4 | 4 | 18 | 3 | 3/4 = 0,750 | 3/18 = 0,167 |
| E6 | 1 | 2 | 1 | 1/1 = 1,000 | 1/2 = 0,500 |
| E7 | 1 | 0 | 0 | 0/1 = 0,000 | `null` (0 cờ, chưa có luật E7) |
| E8 | 3 | 0 | 0 | 0/3 = 0,000 | `null` (0 cờ, occluded cần camera) |

### Theo luật

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_PTS | 2 | 1 | 0,500 |
| R_FLOAT | 6 | 2 | 0,333 |
| R_HEADING | 13 | 3 | 0,231 |
| R_DAY | 42 | 9 | 0,214 |
| R_CLASS_SHAPE | 18 | 3 | 0,167 |
| R_SIZE | 35 | 4 | 0,114 |
| R_DUP | 0 | 0 | `null` (không có cặp IoU > 0,30 trong dữ liệu) |

Một cờ có thể do hai luật cùng bắn (ví dụ R_DAY và R_FLOAT trên cùng hộp), nên tổng theo luật (116) lớn hơn số cờ duy nhất (110).

## Ví dụ cờ đúng (trong dữ liệu)

1. **R_HEADING · `r1_L3_T.csv` s01f13 #8441 (Car, 37,5 m).** Yaw 1,76 rad, trong khi hai xe cùng dòng làn #8443 và #8444 có yaw 4,75 và 4,73. K1 (YuSh1n) lật lại 168° và ghi E1 nặng. Cũng hộp này trên `r1_L3_K1.csv` vẫn bị R_DAY cờ (đáy cao hơn mặt đường 0,93 m): K1 chỉ lật hướng mà chưa hạ hộp, nên K2 (Mambo) ghi thêm E2.
2. **R_PTS · `r1_L1_K1.csv` s03f58 #3445 (Car, 26,1 m).** Chỉ có 2 điểm trong hộp, đáy lơ lửng 0,60 m. K2 (Entity-Solo) xóa hộp và ghi E6. R_DAY cũng cờ hộp này.
3. **R_CLASS_SHAPE · `r1_L1_T.csv` s01f53 #3393.** Hộp gán Pedestrian nhưng dài 1,33 m. K1 đổi thành Cyclist và ghi E4 nặng.

## Ví dụ cờ nhầm hoặc chưa xác nhận

1. **R_HEADING · `r1_L2_T.csv` s02f15 #8414 và #8421 (Car, 11–18 m).** Hai xe này đi làn ngược chiều nhưng chỉ cách trục làn bên kia 3–4 m. Ngưỡng 4,5 m gom cả xe ngược chiều vào cùng dòng. Camera xác nhận đầu xe đúng. Cần siết ngưỡng ngang xuống khoảng 2,5 m hoặc yêu cầu ≥ 3 xe cùng chiều.
2. **R_DAY · `r1_L1_T.csv` s01f53 #3386 và #3391 (Cyclist, khoảng 35 m).** Đáy lệch +0,34 m và −0,34 m, tức hai hộp sát nhau lệch theo hai chiều ngược nhau. Ở 35 m điểm nền thưa, nên `ground_z` lấy phân vị 5% của vùng gồm cả vỉa hè và lòng đường. Không ai ghi lỗi cho hai hộp này. Đây là lý do R_DAY có 42 cờ nhưng chỉ khớp 9.
3. **R_SIZE · `r1_L1_T.csv` s03f58 #3476 (Bus, 44,8 m).** Rộng 3,58 m, lớn hơn 3,1 m × 1,15, vì cụm điểm rộng khoảng 3,5 m tính cả gương chiếu hậu. Lab đã cảnh báo trường hợp này ("Script cờ gần như mọi Bus"). Nhóm giữ ±15% cho Bus ngoài 30 m.

Precision ở trên là cận dưới. Ví dụ, cờ R_HEADING trên s01f44 #8451 (Cyclist) bị tính là cờ không khớp vì không ai ghi audit, nhưng khi mở Gold thì đây là ca ngược đầu (xem `gold_report.md`).

## Ca tự tạo cho luật chưa có ca thật (không tính vào số đo)

**R_DUP.** Dữ liệu thật không có cặp nào có IoU > 0,30. Nhóm tự tạo hai hộp Car 4,5 × 1,8 m cách tâm 0,63 m, lệch yaw 0,08 rad, IoU khoảng 0,6. Kết quả: `rule_dup` cờ E6 trên hộp ID 2 và không cờ hộp ID 1, nên mỗi cặp chỉ ra một cờ.

## Vòng 2 với cổng QC (`script_eval_r2.json`)

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall | 4 | 8 dòng audit đối chiếu được (1 E5 ngoài mẫu) | 0,500 |
| Precision (cận dưới) | 4 | 51 cờ | 0,078 |

| Mã | Dòng audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E2 | 4 | 21 | 4 | 4/4 = 1,000 | 4/21 = 0,190 |
| E8 | 4 | 0 | 0 | 0/4 = 0,000 | `null` (0 cờ) |
| E1 / E3 / E4 | 0 | 8 / 12 / 10 | 0 | `null` (không có dòng audit) | 0,000 |

Cả 4 cờ khớp đều là **R_DAY** trên Cyclist/Pedestrian hoặc xe có đáy lệch 0,32–0,38 m: s01f08 #3462, s03f01 #3420 (L1), s02f15 #8423 (L2) và s01f13 #8438 (L3). Ở cổng QC, tác giả đã sửa mọi cờ R_DAY lệch ≥ 0,45 m nhưng giữ các cờ lệch 0,30–0,45 m với lý do "vỉa hè hoặc đường dốc". Người kiểm sau mở view Side và xác nhận cả 4 là E2 thật. 4 dòng E8 còn lại là loại script không thể bắt.

## Nhận xét

- **Luật bắt tốt nhất:** R_DAY có recall E2 9/9 ở vòng 1 và 4/4 ở vòng 2, nhưng precision chỉ 0,21 vì `ground_z` nhiễu ở dải 30–50 m. R_HEADING là luật mới hữu ích nhất: bắt 3/6 E1, gồm 3 ca ngược đầu mức nặng (8441, 3392, 8494).
- **Luật cờ nhầm nhiều nhất:** R_SIZE (4/35). Sau khi siết ±5% theo đơn A, luật này cờ nhiều Car rộng 2,0–2,1 m.
- **Lỗ hổng:** E7 và E8 chưa có luật (recall 0/1 và 0/3 ở vòng 1, 0/4 E8 ở vòng 2). E5 không đo được bằng cách so cờ trên hộp có sẵn.
- **Hành động tiếp:** không cho giữ cờ R_DAY nếu chưa mở view Side; chỉ chạy R_DAY trong 30 m hoặc ước lượng mặt đất theo ô 2 m; siết ngưỡng ngang của R_HEADING; thêm luật E7 so tâm hộp với tâm cụm điểm.
