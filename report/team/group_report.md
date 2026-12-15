# Báo cáo gửi đội mô hình — Nhóm BK666

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Nhãn có lỗi thật, nhưng không giải thích được mức giảm recall từ v1 sang v2: trên cùng 6816 hộp nhãn và cùng dữ liệu LiDAR, v2 mất 245 hộp mà v1 khớp, trong đó 210 hộp (86%) là Pedestrian. Nhóm đề nghị **Rework v2**, tiếp tục dùng v1, và đồng bộ lại nhãn sequence_03 frame 22–30.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816). Chênh lệch = −3,6 điểm phần trăm. Cả 8 số công bố đều tái lập được; ở IoU 0,5 chênh lệch là −3,5 điểm.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 9 | 20 |
| LBL | 5 | 20 |
| SNS | 4 | 20 |
| PRC | 2 | 20 |

**Số tạm: mới có phần của Dương và Minh (20/40), chờ bản gộp của Trần Anh.** Mẫu ưu tiên `id`, `cls`, `yaw`, `size` (tối đa 24/40) và chỉ lấy từ v2, nên các tỉ lệ này không phải tỉ lệ nguyên nhân của mức giảm recall.

So cùng hộp, cùng frame: 245 hộp v1 khớp mà v2 sót, 0 hộp ngược lại, 1133 hộp cả hai cùng sót. Hai bản dùng chung nhãn và LiDAR, nên nhóm quy phần giảm 245 hộp chủ yếu cho mô hình. Giả định: lỗi nhãn và cảm biến tác động như nhau lên hai bản. Nhóm chưa mở từng hộp trong 245 hộp để kiểm giả định này.

## Căn cứ sửa nhãn

`fixes.csv` có 30 thao tác, căn cứ theo điểm LiDAR và chuyển động đã bù xe thu, không theo dự đoán của mô hình.

| Thao tác số | Loại | Căn cứ |
| --- | --- | --- |
| 5–13, 28–30 | Xóa nhãn (12) | Nhãn ảo: 9 track, 44 hộp không có điểm LiDAR, mỗi bước dịch tối đa 0,001 m, trong khi mức nhỏ nhất ở 771 track khác là 0,035 m. Nhãn trùng (thao tác 28–30): 3 đoạn, 17 hộp, nằm chồng lên một nhãn khác trên cùng một xe với IoU trung bình 0,92–0,94; số điểm LiDAR trong hai hộp chênh không quá 3 |
| 1–4, 23–27 | Tách (4), gộp (5) | ID đứt hoặc hoán đổi. Ở cặp hoán ID, tổng sai lệch so với chuyển động đều là 7,7 m nếu giữ ID cũ, 0,5 m nếu đổi chéo |
| 14–19 | Kích thước (6) | Kích thước nhảy trong track. Hai thao tác ở vật xa lấy giá trị từ các frame trước khi nhảy |
| 20–22 | Class (3) | 3 track nhãn ghi Truck nhưng cỡ Car: trung vị dài 4,19–4,44 m, cao 1,40–1,58 m. Trung vị toàn bộ nhãn là 4,42 × 1,80 × 1,55 m ở Car và 5,99 × 2,36 × 2,43 m ở Truck. Một track đã đối chiếu độc lập ở T4 cho cùng kết quả; chưa loại trừ xe bán tải nếu không có ảnh camera |

Phần chất lượng nhãn khôi phục: chờ coach trả kết quả.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót Pedestrian | Recall 84,5% (441/522) → 44,3% (231/522). Trong 30 m: 91,3% (209/229) → 23,6% (54/229). Hộp từ 20 điểm LiDAR trở lên: 300/315 → 111/315, nên không phải do thiếu điểm | Tìm thay đổi ở v2 liên quan Pedestrian (dữ liệu huấn luyện, ngưỡng score), sửa rồi đo lại | Cao nhất |
| 2 | MDL: v2 kém đi ở kích thước, hướng, class, ID | Số cặp khớp có lỗi, v1 → v2: Bus sai kích thước 0 → 125, Cyclist ngược hướng 0 → 23, Car sai class 12 → 52. IDSW 49 → 94 | Thêm các phép kiểm này vào bộ kiểm trước phát hành, vì recall không bắt được | Cao |
| 3 | PRC: nhãn sequence_03 lệch 1 frame | Frame 22–30, ngay sau khoảng đứt: 9/118 hộp khớp v2 cùng frame, 109/118 khớp frame kế tiếp (v1: 9/118 và 110/118) | Đồng bộ lại frame nhãn. Các thao tác sửa nhãn hiện có không làm được | Cao |
| 4 | SNS: thiếu điểm LiDAR | 815/1133 hộp cả hai bản cùng sót có dưới 8 điểm. Ở sequence_04, một cung khoảng 100° mất điểm suốt 15 frame (209 hộp) | Kiểm cảm biến; báo recall riêng cho hộp dưới 8 điểm | Trung bình |
| 5 | LBL: nhãn ảo, hoán ID, sai class, sai kích thước | 30 thao tác sửa ở 4 sequence | Kiểm tự động track không có điểm và không dịch chuyển | Trung bình |

## Recall có trọng số theo class

Trọng số theo hậu quả khi bỏ sót: Cyclist và Pedestrian 3 (không có khung xe bảo vệ), Truck và Bus 2 (khối lượng lớn), Car 1 (mốc so sánh). Bộ này được chốt trước khi tính, dùng chung cho v1 và v2, áp theo class của hộp nhãn.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 9106 | 10877 | 83,7% |
| v2 | 8413 | 10877 | 77,3% |

Recall thường giảm 3,6 điểm, recall có trọng số giảm 6,4 điểm, vì phần giảm dồn vào Pedestrian. Với bộ trọng số 1/1/1/2/2, mức giảm là 5,4 điểm (7231/8658 → 6762/8658), nên kết luận không phụ thuộc vào một bộ trọng số. Giới hạn: nhãn sai class làm lệch các số này. IDSW báo riêng: 49 lần đổi ID ở v1, 94 lần ở v2.

## Quyết định: Rework v2 — điều kiện: Pedestrian đạt lại mức v1

Recall Pedestrian ≥ 84,5%, recall gộp ≥ 83,4% và IDSW ≤ 49, đo bằng cùng giao thức. Chi tiết trong `ket-qua/decision.md`.
