# Quyết định — Nhóm BK666

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng (bản mô hình / sequence) | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 | **Rework** | Recall Pedestrian 84,5% (441/522) → 44,3% (231/522); trong 30 m chỉ còn 23,6% (54/229). Recall có trọng số 83,7% → 77,3%. IDSW 49 → 94. Bus sai kích thước 0 → 125 cặp khớp | Đội mô hình sửa phần Pedestrian, kích thước Bus và đổi ID. Đo lại cùng giao thức: recall Pedestrian ≥ 84,5%, recall gộp ≥ 83,4%, IDSW ≤ 49 |
| Mô hình v1 | **Release** (giữ bản đang dùng) | Recall gộp 83,4% (5683/6816), cao hơn hoặc bằng v2 ở mọi class | Chỉ dùng tới khi v2 đạt điều kiện trên. Recall ở hộp dưới 8 điểm LiDAR chỉ 8,2% (73/888), cần ghi rõ giới hạn này |
| Bộ nhãn sequence_03 | **Rework** | Frame 22–30 lệch 1 frame: 9/118 hộp khớp dự đoán cùng frame, 109/118 khớp frame kế tiếp; v1 cho kết quả tương tự | Đội dữ liệu đồng bộ lại đoạn này. Đạt khi tỉ lệ khớp cùng frame tương đương các đoạn lân cận (v1: 71/76 ở frame 31–38) |
| Bộ nhãn sequence_04 | **Hold** | Một cung khoảng 100° mất điểm LiDAR suốt 15 frame, ảnh hưởng 209 hộp nhãn. Chưa kiểm được các hộp này bằng LiDAR | Đội dữ liệu đối chiếu 209 hộp với ảnh camera và kiểm nguyên nhân mất điểm |
| Bộ nhãn sequence_01, sequence_05 | **Hold** | Có 14 và 7 thao tác sửa trong `fixes.csv`, chưa có kết quả đo chất lượng sau sửa | Chuyển sang Release khi coach xác nhận chất lượng nhãn tăng |
| Bộ nhãn sequence_02 | **Release** có điều kiện | v1 đạt precision 100,0% (987/987) và 0 IDSW trên nhãn này; không có thao tác sửa nào được chọn | Kiểm ngẫu nhiên thêm bằng ảnh camera, vì khớp với mô hình chưa chứng minh nhãn đúng |

## Điều có thể làm quyết định thay đổi

- Nếu đo lại sau khi sửa nhãn mà recall Pedestrian của v2 vẫn thấp hơn v1, Rework v2 giữ nguyên.
- Nếu kiểm từng hộp trong 210 hộp Pedestrian v2 bỏ sót cho thấy phần lớn là nhãn sai, nhóm sẽ xem lại kết luận về v2.
