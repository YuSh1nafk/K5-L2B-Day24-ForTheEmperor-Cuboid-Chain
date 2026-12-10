# Báo cáo điểm yếu v0 · Nhóm ForTheEmperor

Nguồn: `audit_log_r1.csv`, gồm 37 dòng: 23 dòng ở lượt 2 và 14 dòng ở lượt 3. Sau lượt 3 có tổng cộng 37 lỗi: 12 lỗi nặng, 22 lỗi chính và 3 lỗi nhẹ. Theo nguồn lỗi có 22 dòng PL, 14 dòng T và 1 dòng K1. Bảng chạy bằng `audit_report.py` nằm trong `audit_report_r1.json`.

Số hộp trong snapshot tác giả: L1 có 81 hộp, L2 có 82 hộp và L3 có 70 hộp.

## Bảng 1 · Mã lỗi × tác giả

Bảng đếm lỗi còn trong bản của tác giả, gồm lỗi do tác giả gây ra (T) và lỗi pre-label tác giả chưa sửa (PL). Cột "trong đó T" khớp bảng `loi_tac_gia` của `audit_report.py`.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Trong đó T | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| YuSh1n (L1) | 2 | 3 | 2 | 3 | 4 | 1 | 0 | 1 | 16 | 6 | 1,98 |
| Mambo (L2) | 2 | 1 | 0 | 0 | 3 | 0 | 0 | 1 | 7 | 1 | 0,85 |
| Entity-Solo (L3) | 2 | 5 | 3 | 1 | 0 | 0 | 1 | 1 | 13 | 7 | 1,86 |
| **Cả nhóm** | 6 | 9 | 5 | 4 | 7 | 1 | 1 | 3 | 36 | 14 | 1,55 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm

Bảng đếm lỗi K1 bỏ lọt và K2 mới bắt được. Cột "Gây thêm" là lỗi do K1 làm hỏng (`nguon_loi = K1`).

| Người kiểm (K1) | Phần | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mambo | L1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 5 | 1 |
| Entity-Solo | L2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 3 | 0 |
| YuSh1n | L3 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 1 | 5 | 0 |

Ca gây thêm: ở s01f08 #3464, K1 kéo `h` từ 2,20 m lên 2,66 m. Đo trên Data-VF, nóc cụm điểm chỉ cao khoảng 2,3 m so với mặt đường, nên nóc hộp vượt lên khoảng 0,5 m. K2 (Entity-Solo) đưa `h` về 2,35 m, ghi E3 với nguồn K1, và đổi lớp sang Truck (rộng 2,68 m).

## Mỗi người một điểm yếu, một hành động

Chỉ số chung là **số lỗi T + PL do K1 và K2 tìm thấy trên 10 hộp của phần mình làm tác giả**. Mẫu số là số hộp trong snapshot `_T` của vòng đang đo. Vòng 2 đo lại theo đúng định nghĩa này.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | ---: | ---: |
| YuSh1n | E5 chiếm 4/16 lỗi của L1. Cả 4 ca là Pedestrian/Cyclist ở 8–14 m chưa có hộp. | Áp ĐX-03: quét camera 4 góc phần tư và Top 20 m trước khi lưu mỗi frame | 1,98 | 0,30 |
| Mambo | E1 chiếm 2/7 lỗi của L2. Cả 2 ca là Pedestrian/Cyclist, trong đó 1 ca lệch 176°. | Áp ĐX-01: mở camera xác nhận hướng mọi Ped/Cyc và xe đỗ, ghi lý do cho mọi cờ R_HEADING | 0,85 | 0,30 |
| Entity-Solo | E2 + E3 chiếm 8/13 lỗi của L3: đáy lệch 0,35–1,84 m, cao lệch 26–56%. | Kiểm đáy ở view Side cho mọi hộp trước khi lưu và chạy R_DAY/R_FLOAT trước khi chuyền | 1,86 | 0,50 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất | Trạng thái |
| --- | ---: | --- | --- | --- |
| E1 | 6 (5 nặng) | R-FTE-03 chưa bắt xác nhận camera cho xe đỗ và Ped/Cyc | ĐX-01 | da_duyet |
| E4 | 4 | R-FTE-05 chưa có ngưỡng số để đổi Car → Truck | ĐX-02 | da_duyet |
| E5 | 7 (6 nặng) | R-FTE-02 chưa có bước quét Ped/Cyc gần | ĐX-03 | da_duyet |
| E3 | 6 | Đơn đổi yêu cầu A siết dung sai trong 30 m | ĐX-04 | da_duyet |
| E5 (Pedestrian) | 3 | Đề xuất hạ ngưỡng điểm cho Pedestrian | ĐX-05 | tu_choi |

E2 là mã lặp lại nhiều nhất (9 lần), nhưng R-FTE-04 đã đủ rõ (±0,20 m ở view Side). Lỗi đến từ việc không mở view Side, không phải từ câu chữ của quy tắc. Vì vậy nhóm xử lý E2 bằng hành động cá nhân và cổng QC với R_DAY, không gửi đề xuất đổi quy tắc.

