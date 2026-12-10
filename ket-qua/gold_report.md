# Báo cáo đối chiếu Gold · Nhóm ForTheEmperor

Bộ so sánh: bản v1 `r2_L{1,2,3}_K2.csv`, đúng bộ đã khóa ở QC5 với SHA256 `a546f5d2…1a5885`. Ghép cặp đúng lớp khi BEV-IoU ≥ 0,50, chỉ xét hộp trong 50 m.

## F1 theo lớp

| Lớp | Hộp Gold | Hộp v1 | Ghép đúng (TP) | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | 186 | 180 | 162 | 0,900 | 0,871 | 0,885 |
| Cyclist | 36 | 34 | 27 | 0,794 | 0,750 | 0,771 |
| Pedestrian | 12 | 10 | 8 | 0,800 | 0,667 | 0,727 |
| Bus | 7 | 7 | 6 | 0,857 | 0,857 | 0,857 |
| Truck | 6 | 5 | 4 | 0,800 | 0,667 | 0,727 |
| **F1 trung bình theo số hộp Gold** | 247 | 236 | 207 | | | **0,856** |

Điểm F1 theo rubric: F1 = 0,856 ≥ 0,85, nên đạt **15 / 15**.

## Hình học trên các cặp đã ghép

| Chỉ số | Giá trị | Điểm |
| --- | --- | ---: |
| Ca ngược đầu (lệch > 90°) | **1** (s01f44 #8451, Cyclist ở 23,9 m) | 3 / 4 |
| Sai số đáy trung bình | 0,12 m (≤ 0,20 m) | 4 / 4 (cùng dòng dưới) |
| Sai số kích thước trung bình (lấy chiều lệch nhiều nhất của mỗi cặp) | 11,6% (≤ 15%) | |
| Cặp có BEV-IoU trong [0,50; 0,70), ghi là E7 | 16 / 207 cặp (7,7%) | không trừ điểm, ghi riêng |

Tổng phần Gold (mô phỏng): 15 + 3 + 4 = **22 / 23**.

## Chuyển tiếp giữa các lượt theo Gold (vòng 2)

| Cặp lượt | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) |
| --- | ---: | ---: | ---: |
| T → K1 | 6 | 0 | 8 |
| K1 → K2 | 3 | 0 | 6 |

## Ba nhận xét có số

1. **Lỗi còn sót sau v1.** Có 40 hộp Gold chưa ghép được (FN), gồm 24 Car, 9 Cyclist, 4 Pedestrian, 2 Truck và 1 Bus. Ngoài ra v1 có 29 hộp thừa hoặc lệch dưới IoU 0,50 (FP). 27/40 ca (68%) nằm ở 30–50 m. Lượt quét QC5 tìm đúng 3 ca trong số này (F-01 đến F-03), nhưng chỉ phủ 6/18 frame. Lọc cụm điểm trên Data-VF cho thấy các frame chưa quét còn nhiều cụm cỡ xe ở 40–46 m. Buổi sau cần quét đủ 18 frame ở dải 30–50 m.
2. **Một thao tác kiểm gây thêm lỗi.** Ở vòng 1, K1 kéo `h` của #3464 từ 2,20 lên 2,66 m bằng chấm góc trên, nên nóc hộp vượt nóc cụm điểm khoảng 0,5 m. K1 sửa được đáy (lệch 0,46 m) nhưng làm hỏng chiều cao, nên hộp vẫn sai sau K1 (chuyển tiếp sai → sai). K2 mới sửa đúng. Vòng 2 không có ca gây thêm (0 ở cả hai cặp lượt). Cách phòng: sau khi kéo một cạnh, đối chiếu nóc và đáy với hàng điểm ở view Side trước khi lưu, như README mục B và C hướng dẫn.
3. **Pre-label sai mà cả nhóm không sửa.** Cyclist s01f44 #8451 giữ nguyên yaw của pre-label qua cả 6 lượt. Gold cho thấy ca này ngược đầu, lệch khoảng 170°. R_HEADING đã cờ #8451 ở `r1_L3_T`, `r1_L3_K1` và cổng QC vòng 2, nhưng lần nào người xử lý cũng giữ cờ với lý do "đỗ ngược chiều làn" mà không mở camera. Đồng thuận không có nghĩa là đúng: 3 người cùng giữ một lỗi pre-label nên IoU giữa các lượt bằng 1,0.
