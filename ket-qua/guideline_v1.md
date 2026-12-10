# Guideline v1 · Nhóm ForTheEmperor · Day 24

Chủ guideline: YuSh1n. Áp dụng cho vòng 2 và nghiệm thu QC5. Bản này giữ nguyên v0 và chỉ thêm các thay đổi đã duyệt trong `cr_form.csv` (ĐX-01 đến ĐX-04). ĐX-05 bị từ chối nên R-FTE-02 giữ ngưỡng 5 điểm.

**Phạm vi.** Mỗi vật là một cuboid **Shape** trên một frame, trong bán kính **50 m** quanh LiDAR. 5 lớp: `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`. Theo đơn đổi yêu cầu A, dung sai kích thước siết lại trong **30 m**. Hộp 30–50 m của v0 được giữ, không xóa, và vẫn dùng dung sai ±15%.

**Kích thước chuẩn (Bảng 4.3, dài × rộng × cao, m).** Car 3,8–5,3 × 1,7–2,1 × 1,4–2,1 · Truck 2,0–16,0 × 1,5–2,6 × 0,8–4,1 · Bus 10,0–18,5 × 2,5–3,1 × 3,0–3,5 · Cyclist 1,6–3,5 × 0,5–1,5 × 1,4–2,0 · Pedestrian 0,3–0,9 × 0,3–0,9 × 0,9–1,95.
**Dung sai (v1).** Trong 30 m: ±5% với Car/Truck/Bus, ±10% với Pedestrian/Cyclist. Từ 30 đến 50 m: ±15%.

## Quy tắc

| Rule ID | Chủ đề | Quy tắc đo được (v1) | Lỗi nếu vi phạm |
| --- | --- | --- | --- |
| [R-FTE-01] | Che khuất | Giữ như v0: bật `occluded` khi ≥ 20% thân bị che; < 15% thì tắt; 15–20% giữ giá trị và **ghi `ghi_chu`**. Dựng đủ kích thước thật. | E8 nhẹ, E3 |
| [R-FTE-02] | Thưa điểm, thiếu vật | Giữ ngưỡng **≥ 5 điểm** hoặc thấy rõ trên camera. **Mới (ĐX-03):** trước khi lưu mỗi frame, quét camera theo 4 góc phần tư và view Top bán kính 20 m để tìm Pedestrian/Cyclist chưa có hộp. | E6, E5 |
| [R-FTE-03] | Hướng đầu | Giữ như v0 (yaw ≤ 30°, > 90° là ngược đầu). **Mới (ĐX-01):** xe đỗ và Pedestrian/Cyclist đứng yên phải xác nhận yaw bằng camera trước/sau. Cờ `R_HEADING` chỉ được giữ khi đã mở camera và ghi lý do. | E1 nặng / chính |
| [R-FTE-04] | Đáy chạm đường | Giữ như v0: đáy trong ±0,20 m quanh hàng điểm mặt đường ở view Side, kéo cả hộp. Cờ `R_DAY`/`R_FLOAT` phải mở view Side trước khi giữ. | E2 khi lệch > 0,3 m |
| [R-FTE-05] | Ranh giới lớp | **Mới (ĐX-02):** Car dài > 5,57 m hoặc cao > 2,21 m (Bảng 4.3 + 5%) đổi thành **Truck**, trừ khi camera thấy rõ là Car (ghi lý do). Bus khi dài ≥ 10 m và có nhiều cửa sổ khách. | E4 |
| [R-FTE-06] | Kích thước và tâm | **Mới (ĐX-04, đơn A):** kích thước trong Bảng 4.3 ± dung sai v1 ở trên. Mép cách điểm ngoài cùng ≤ 0,2 m, tâm lệch ≤ 0,3 m ở view Top. | E3, E7 |

Mã lỗi E1–E8 và thứ tự kiểm một hộp giữ nguyên như v0.

## Cổng QC vòng 2 (mới)

Trước khi chuyền phần việc, người vừa sửa chạy `python ket-qua/checks.py <snapshot vừa lưu> --data-vf <Data-VF> --out local/flags.csv`. Mỗi cờ phải được sửa hoặc ghi lý do giữ (ví dụ "ngoài 30 m, kích thước khớp cụm điểm"). Phần việc còn cờ chưa xử lý thì chưa được chuyền.

## Changelog v0 → v1

| Phiên bản | Rule ID | Thay đổi | Mã đề xuất | Trạng thái |
| --- | --- | --- | --- | --- |
| v1 | R-FTE-03 | Xác nhận yaw bằng camera cho xe đỗ và Ped/Cyc; cờ R_HEADING phải có lý do khi giữ | ĐX-01 | da_duyet (Coach) |
| v1 | R-FTE-05 | Ngưỡng Car → Truck: dài > 5,57 m hoặc cao > 2,21 m | ĐX-02 | da_duyet (Coach) |
| v1 | R-FTE-02 | Thêm bước quét Ped/Cyc 20 m trước khi lưu frame | ĐX-03 | da_duyet (Coach) |
| v1 | R-FTE-06 | Dung sai trong 30 m: ±5% xe, ±10% Ped/Cyc (đơn đổi yêu cầu A) | ĐX-04 | da_duyet (Coach) |
| — | R-FTE-02 | Hạ ngưỡng điểm Pedestrian từ 5 xuống 3: **không áp dụng** | ĐX-05 | tu_choi |

Script đổi theo v1: `R_SIZE` dùng dung sai ±5%/±10% trong 30 m (ĐX-04); `R_CLASS_SHAPE` dùng ngưỡng 5,3 m × 1,05 và 2,1 m × 1,05 (ĐX-02).
