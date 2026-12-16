# Báo cáo gửi đội mô hình — Nhóm BK666

## Kết luận ngắn

Nhãn có lỗi thật nhưng không giải thích được mức giảm recall: trên cùng 6816 hộp nhãn, v2 mất 245 hộp mà v1 khớp, trong đó 210 hộp (86%) là Pedestrian. Nhóm đề nghị **Rework v2**, tiếp tục dùng v1 và đồng bộ lại nhãn sequence_03 frame 22–30.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816), chênh lệch −3,6 điểm phần trăm. Cả 8 số công bố đều tái lập được.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 15 | 40 |
| LBL | 11 | 40 |
| SNS | 9 | 40 |
| PRC | 5 | 40 |

Mẫu ưu tiên một số loại lỗi và chỉ lấy từ v2, nên đây không phải tỉ lệ nguyên nhân của mức giảm recall. So cùng hộp, cùng frame: 245 hộp chỉ v1 khớp, 0 hộp chỉ v2 khớp, 1133 hộp cả hai cùng sót. Hai bản dùng chung nhãn và LiDAR, nên nhóm quy 245 hộp này chủ yếu cho mô hình. Giới hạn: nhóm giả định lỗi nhãn và cảm biến tác động như nhau lên hai bản, chưa kiểm từng hộp.

## Căn cứ sửa nhãn

30 thao tác trong `fixes.csv` dựa trên điểm LiDAR và chuyển động đã bù xe thu, không dựa trên dự đoán của mô hình.

| Thao tác số | Loại | Căn cứ |
| --- | --- | --- |
| 1–4 | Tách, gộp | Hai track hoán ID: sai lệch so với chuyển động đều là 7,7 m nếu giữ ID cũ, 0,5 m nếu đổi chéo |
| 5–13 | Xóa | 9 track nhãn ảo: 44 hộp 0 điểm LiDAR, mỗi bước dịch tối đa 0,001 m (771 track khác: từ 0,035 m) |
| 14–19 | Kích thước | Hộp phình đột ngột giữa track; lấy lại cỡ trước khi phình |
| 20–22 | Class | Ghi Truck nhưng cỡ Car: cao 1,40–1,58 m, trung vị Truck là 2,43 m. Chưa loại trừ xe bán tải |
| 23–24 | Tách | Một ID chứa hai xe: vị trí nhảy, đồng thời hướng hoặc chiều cao đổi hẳn |
| 25–27 | Gộp | Cùng một vật bị đứt ID 1–2 frame, vị trí nối lệch 0,4–1,9 m |
| 28–30 | Xóa | Nhãn trùng trên cùng một xe: 17 hộp, IoU trung bình 0,92–0,94 |

Phần chất lượng nhãn khôi phục: chờ coach trả kết quả.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót Pedestrian | Recall 84,5% (441/522) → 44,3% (231/522). Hộp từ 20 điểm LiDAR vẫn giảm 300/315 → 111/315 | Tìm nguyên nhân trong v2, sửa rồi đo lại | Cao nhất |
| 2 | MDL: v2 kém đi ở kích thước, hướng, class | Bus sai kích thước 0 → 125, Cyclist ngược hướng 0 → 23, Car sai class 12 → 52 cặp khớp | Kiểm các lỗi này trước khi phát hành | Cao |
| 3 | PRC: nhãn sequence_03 lệch 1 frame | Frame 22–30: 9/118 hộp khớp v2 cùng frame, 109/118 khớp frame kế tiếp | Đồng bộ lại nhãn (ngoài khả năng của `fixes.csv`) | Cao |
| 4 | SNS: mất điểm LiDAR | sequence_04: cung khoảng 100° mất điểm suốt 15 frame (209 hộp) | Kiểm cảm biến; báo recall riêng cho hộp dưới 8 điểm | Trung bình |
| 5 | LBL: nhãn ảo, trùng, sai ID, class, kích thước | 30 thao tác sửa ở 4 sequence | Tự động kiểm track 0 điểm, đứng yên; bổ sung nhãn thiếu | Trung bình |

## Recall có trọng số theo class

Trọng số theo hậu quả khi bỏ sót: Cyclist, Pedestrian 3 (không có khung xe bảo vệ); Truck, Bus 2 (khối lượng lớn); Car 1. Dùng chung cho v1 và v2, theo class của hộp nhãn.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 9106 | 10877 | 83,7% |
| v2 | 8413 | 10877 | 77,3% |

Recall có trọng số giảm 6,4 điểm, so với 3,6 điểm ở recall thường, vì phần giảm dồn vào Pedestrian. Nhãn sai class có thể làm lệch số này. IDSW báo riêng: v1 49 lần đổi ID, v2 94 lần.

## Quyết định: Rework v2 — điều kiện: Pedestrian đạt lại mức v1

Recall Pedestrian ≥ 84,5%, recall gộp ≥ 83,4% và IDSW ≤ 49, đo bằng cùng giao thức. Chi tiết trong `ket-qua/decision.md`.
