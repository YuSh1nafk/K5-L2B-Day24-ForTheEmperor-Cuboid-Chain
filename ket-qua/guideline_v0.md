# Guideline v0 · Nhóm ForTheEmperor · Day 24

Chủ guideline: YuSh1n. Áp dụng cho vòng 1. Chỉ đổi qua đề xuất `ĐX-xx` đã duyệt trong `cr_form.csv`.

**Phạm vi.** Mỗi vật là một cuboid **Shape** trên một frame, trong bán kính **50 m** quanh LiDAR. 5 lớp cố định: `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist` (người và xe đạp/xe máy chung một hộp). Không gán vật ngoài 50 m.

**Kích thước chuẩn (Bảng 4.3, dài × rộng × cao, m).** Car 3,8–5,3 × 1,7–2,1 × 1,4–2,1 · Truck 2,0–16,0 × 1,5–2,6 × 0,8–4,1 · Bus 10,0–18,5 × 2,5–3,1 × 3,0–3,5 · Cyclist 1,6–3,5 × 0,5–1,5 × 1,4–2,0 · Pedestrian 0,3–0,9 × 0,3–0,9 × 0,9–1,95. Dung sai ±15%.

## Quy tắc

| Rule ID | Chủ đề | Quy tắc đo được | Lỗi nếu vi phạm |
| --- | --- | --- | --- |
| [R-FTE-01] | Che khuất | Bật `occluded` khi ước lượng ≥ 20% thân vật bị che trên camera hoặc mất điểm LiDAR; < 15% thì tắt. Từ 15% đến dưới 20%: giữ giá trị hiện có, ghi `ghi_chu`. Vật bị che vẫn dựng **đủ kích thước thật** theo phần nhìn thấy và Bảng 4.3, không co hộp theo phần còn điểm. | E8 nhẹ, E3 |
| [R-FTE-02] | Thưa điểm | Gán hộp khi có **≥ 5 điểm** LiDAR trong hộp, hoặc vật thấy rõ trên camera trong 50 m. Dưới 5 điểm và không thấy trên camera thì xóa (hộp ma). Vật thưa điểm: lấy kích thước giữa khoảng Bảng 4.3 của lớp, đặt tâm vào cụm điểm. | E6, E5 |
| [R-FTE-03] | Hướng đầu xe | Mũi tên hộp chỉ về **đầu** vật. Xe: xác nhận bằng camera (đèn pha, kính chắn gió là đầu; đèn hậu là đuôi). Xe đỗ: theo đầu xe, không theo làn. Pedestrian: hướng mặt hoặc hướng bước. Cyclist: hướng bánh trước. Sai số yaw cho phép **≤ 30°**. Lệch > 90° là ngược đầu. | E1 nặng (> 90°), E1 chính (30°–90°) |
| [R-FTE-04] | Đáy chạm đường | Mặt đáy hộp nằm trong **±0,20 m** quanh hàng điểm mặt đường ở view Side. Sửa bằng cách kéo **cả hộp** lên/xuống, không kéo riêng cạnh đáy (giữ chiều cao). | E2 khi lệch > 0,3 m |
| [R-FTE-05] | Ranh giới Car/Truck | Bán tải, van, SUV: **Car** nếu dài ≤ 5,3 m **và** cao ≤ 2,1 m. Vượt một trong hai ngưỡng, hoặc có thùng hàng kín/cabin tách rời: **Truck**. Bus khi dài ≥ 10 m và có nhiều cửa sổ khách. | E4 |
| [R-FTE-06] | Kích thước và tâm | Hộp bao sát cụm điểm, mỗi mép cách điểm ngoài cùng ≤ 0,2 m ở view Top. Tâm lệch so với tâm cụm điểm ≤ 0,3 m. Nới cạnh nếu hộp cắt thân vật; dời cả hộp nếu đúng kích thước nhưng sai vị trí. | E3 (> 15%), E7 (> 0,3 m) |

## Mã lỗi (giữ nguyên E1–E8 của lab, không thêm mã riêng)

| Mã | Lỗi | Mức | Mã | Lỗi | Mức |
| --- | --- | --- | --- | --- | --- |
| E1 | Sai hướng | nặng > 90°, chính 30°–90° | E5 | Thiếu vật | nặng ≤ 30 m, chính 30–50 m |
| E2 | Sai đáy z > 0,3 m | chính | E6 | Hộp ma | chính |
| E3 | Sai kích thước > 15% | chính | E7 | Lệch tâm > 0,3 m | chính |
| E4 | Sai lớp | nặng nếu Pedestrian ↔ Cyclist, còn lại chính | E8 | Sai `occluded` | nhẹ |

## Thứ tự kiểm một hộp (tác giả, K1, K2 đều làm)

1. Camera: vật có thật không, lớp gì, đầu ở đâu (R-FTE-02, 03, 05).
2. Top: hướng, tâm, dài, rộng (R-FTE-03, 06). 3. Side: đáy, cao (R-FTE-04). 4. Front: rộng, cao.
5. Đặt `occluded` (R-FTE-01). 6. Quét frame tìm vật chưa có hộp trong 50 m, ưu tiên ≤ 30 m (E5).

**Ghi nhật ký.** Mỗi dòng lỗi ghi Rule ID và số đo vào `ghi_chu`, ví dụ `R-FTE-04: đáy cao hơn mặt đường 0,45 m ở view Side`. K2 phải soi lại ít nhất 3 hộp K1 đã sửa. Ca mơ hồ: ghi bằng chứng, chuyển phân xử, không tự đổi quy tắc.
