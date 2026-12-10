# Phiếu QC 5 · Quyết định lô · Nhóm ForTheEmperor

**Quyết định: RELEASE**

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Mã lô và nhóm | DAY24-ForTheEmperor, L1–L3 |
| Task CVAT | L1 = 31, L2 = 41, L3 = 83 (máy tác giả) |
| Bộ snapshot v1 | `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` (SHA256 khi ghép theo thứ tự: `a546f5d2b9d2ae27d27df6c9c4bf2c305888b25b35cf9c5a7d464439241a5885`) |
| Phiên bản guideline | `guideline_v1.md` (ĐX-01 đến ĐX-04 đã duyệt) |
| Danh sách frame | `local/frames.txt`, SHA256 `0bae8cf1…29588` (xem `session.md`) |
| Tổng số frame trong lô | 18 |
| Tổng cuboid v1 | 240 hộp, trong đó 236 hộp nằm trong 50 m |
| Người ký | YuSh1n (QA lead), Mambo hỗ trợ lấy mẫu |
| Đã đối chiếu phiên bản và phạm vi | Có |

## Mẫu cuboid (`qc5.csv`)

Lấy mẫu phân tầng theo phần việc với seed `24` (`random.Random(24)`). Mỗi phần việc lấy 21 hộp theo thứ tự ưu tiên: (1) 3 hộp ở frame khó, (2) 1 Truck hoặc Bus nếu có, (3) 5 hộp ở dải trên 30–50 m. Phần còn lại bốc ngẫu nhiên. Frame khó theo danh sách coach chỉ định: s01f53 (L1), s04f59 (L2), s04f06 (L3).

| Mục trên phiếu | Giá trị |
| --- | ---: |
| Số cuboid duy nhất đã kiểm | **63** |
| Lỗi nặng | **0** |
| Lỗi chính | **2** (QC-008 E7, QC-034 E3) |
| Lỗi nhẹ | 1 (QC-051 E8) |
| Cuboid chờ phân xử | 0 |
| Số cuboid ở phần việc ít mẫu nhất | 21 (L1 = L2 = L3 = 21) |
| Cuboid trong frame khó | 15 (s01f53: 6, s04f06: 6, s04f59: 3) |
| Truck hoặc Bus, dải trên 30–50 m | Đủ: 8 Truck/Bus, 29 hộp ở trên 30 m |

Tỷ lệ lỗi chính là 2/63 = **3,2%**, không vượt ngưỡng 5%. Khoảng tin cậy Wilson 95% là 0,9%–10,9%. Với 63 mẫu, số này chưa đủ để khẳng định tỷ lệ lỗi của cả lô ≤ 5%. Đây là quyết định theo quy ước của phiếu.

Ba hộp không đạt hoặc có ghi chú:

| QC | Phần | Frame | Hộp | Khoảng cách | Mã | Mức | Bằng chứng |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| QC-008 | L1 | s04f29 | #3454 | 42,0 m | E7 | chính | Tâm lệch 0,33 m theo trục dọc ở view Top (R-FTE-06) |
| QC-034 | L2 | s05f33 | #8472 | 13,4 m | E3 | chính | Rộng lệch 7% so với cụm điểm, vượt ±5% của đơn A (R-FTE-06) |
| QC-051 | L3 | s04f42 | #8489 | 37,3 m | E8 | nhẹ | Che khoảng 18%, nằm trong vùng 15–20%; giữ giá trị nhưng thiếu ghi chú (R-FTE-01) |

## Quét frame (`qc5-frames.csv`)

| Mục | Giá trị |
| --- | ---: |
| Số frame trong danh sách quét (chốt trước) | 6 (mỗi phần việc 2 frame) |
| Số frame đã quét | 6 |
| Số frame có E5 đã xác minh | 3 / 6 |
| E5 nặng (≤ 30 m) | **0** |
| E5 chính (trên 30 đến 50 m) | 3 (F-01: s03f58, 40,9 m; F-02: s04f05, 45,8 m; F-03: s04f06, 40,0 m) |
| Phát hiện chờ phân xử | 0 |
| Có ≥ 1 frame mỗi phần việc | Có |
| Hai CSV khớp phạm vi, không trùng, có bằng chứng | Có |

Frame quét: L1 gồm s03f58 và s04f29; L2 gồm s04f05 và s04f59; L3 gồm s04f06 và s04f42. Tiêu chí chọn: ưu tiên frame nhiều hộp ở xa và frame khó. Ngoài nhìn camera, nhóm chạy lọc cụm điểm trên Data-VF (cụm cao 0,3–2,5 m trên mặt đường, dài 2,5–5,8 m, nằm ngoài mọi hộp) để không bỏ sót vật. Cả 3 phát hiện đều là xe đỗ ở 40–46 m. Các cụm trong 30 m ở s04f29 và s04f42 là gốc cây, cột điện và bồn cây. F-01, F-02 và F-03 được giao cho tác giả từng phần thêm hộp sau nghiệm thu. Các lỗi này không làm đổi quyết định vì là E5 mức chính.

## Áp luật quyết định (mục 8.5, theo thứ tự)

1. Đã xác minh phiên bản và phạm vi → tiếp tục.
2. Lỗi nặng trong mẫu = 0 và E5 nặng đã xác minh = 0 → không Rework.
3. Không có số liệu mâu thuẫn hay dòng ngoài phạm vi → không Hold.
4. Hạn ngạch đạt: 63 ≥ 60, mỗi phần việc 21 ≥ 10, frame khó 15 ≥ 6, có Truck/Bus → không Hold.
5. Lỗi chính 2/63 = 3,2% ≤ 5% → không Rework.
6. Đã quét đủ 6/6 frame và không có ca chờ phân xử ở cả hai nhật ký → không Hold.
7. → **Release**.

Kết quả nhập vào `docs/qc5.html` cũng ra **Release**: "Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%."

## Việc tiếp theo sau Release

- Thêm hộp F-01 (L1), F-02 (L2) và F-03 (L3), sửa QC-008 và QC-034 ở bản giao kế tiếp.
- Ghi chú bắt buộc cho các ca che 15–20% vì E8 không giảm qua hai vòng (3 → 4).
- Quét đủ 18 frame ở dải 30–50 m: 3/6 frame quét có xe chưa gán hộp, nên các frame chưa quét có thể còn lỗi tương tự.

Ký: YuSh1n (QA lead) · Ngày lab 10/12/2026
