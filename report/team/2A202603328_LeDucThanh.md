# Báo cáo cá nhân · Day 28

- MSSV: 2A202603328
- Họ và tên: Lê Đức Thanh
- Mã nhóm và vai trò: BK666 · P1 · Trưởng đánh giá

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| T2 | Tái lập recall, precision, IDSW, Frag của v1 và v2 trên 5 sequence theo giao thức công bố; đổi từng yếu tố (`--iou 0.5`, `--consecutive-idsw`) để kiểm độ nhạy | `ket-qua/metrics_repro.md` |
| T3 | Cắt recall v1 và v2 theo khoảng cách, class, số điểm LiDAR, vị trí trong sequence và khoảng đứt dữ liệu; ô nào cũng có tử số và mẫu số | `ket-qua/slices.md` |
| T4 | Gán 10 mục 1, 5, 9, …, 37: 3 LBL, 3 SNS, 2 MDL, 2 PRC. Gửi Minh 3 track nghi lỗi nhãn kèm số đo LiDAR (2 track sai kích thước, 1 track ngược hướng) | Phần `triage.json` gửi Trần Anh gộp; 2 dòng `set_size` trong `ket-qua/fixes.csv` |
| T6 | Slide 2 (số liệu tái lập) và slide 3 (các lát) | `ket-qua/present.pdf` |

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: số liệu của đội mô hình.** Tôi chạy `evalkit` cho cả hai bản và gộp 5 sequence bằng cách cộng tử số và mẫu số. Recall v1 là 83,4% (5683/6816), v2 là 79,8% (5438/6816). Precision, IDSW (49 → 94) và Frag (207 → 225) cũng khớp số công bố, chênh lệch 0. Để biết kết luận có phụ thuộc giao thức hay không, tôi đổi từng yếu tố một:
- Ngưỡng IoU 0,5: hai bản còn 82,1% và 78,6%, khoảng cách vẫn −3,5 điểm %.
- Chỉ đếm ID switch ở frame liền kề: IDSW còn 27 và 51. v2 vẫn gần gấp đôi v1, nên IDSW tăng không chỉ do mất khớp dài hơn.

Khi cắt lát, tôi kiểm tổng các lát của mỗi nhóm cộng lại đúng 5683 và 5438, để chắc không bỏ sót hay đếm trùng hộp nào.

**Điều đã học.** Con số gộp −3,6 điểm % trông như suy giảm nhẹ trên diện rộng, nhưng cắt lát cho thấy suy giảm tập trung ở một class:
- Class 5 giảm từ 84,5% (441/522) xuống 44,3% (231/522), chiếm 210 trong 245 TP mà v2 mất. Trong 30 m, class 5 chỉ còn 23,6% (54/229).
- Bỏ class 5 ra, 6294 hộp còn lại chỉ giảm 0,6 điểm % (5242 → 5207).
- Khoảng đứt dữ liệu không giải thích được suy giảm: gần và xa khoảng đứt giảm tương đương (−4,2 và −3,5 điểm %), và sequence_01 không có khoảng đứt vẫn giảm 4,9 điểm %.

Đổi ngưỡng đo không làm đổi kết luận, nhưng cắt lát làm đổi cách hiểu kết luận.

**Sai sót đã sửa ở T4.** Với một episode đổi ID, ban đầu tôi chọn SNS vì số điểm trong hộp giảm mạnh qua vài frame. Sau đó tôi nhận ra khoảng cách tăng là do chính xe ego chạy, và quan trọng hơn: v1 vẫn bám được vật ở đúng các frame mà v2 trượt, khi hộp còn trên 90 điểm. Tôi đổi mã sang MDL. Bài học là so v1 với v2 trên cùng hộp nhãn là phép đo tách lỗi mô hình khỏi lỗi cảm biến hay nhãn. Số điểm giảm một mình chưa đủ.

**Giới hạn.** Kết luận "một cung góc mất điểm" ở 3 mục SNS dựa trên tệp điểm BEV, vốn chỉ giữ 3000 điểm mỗi frame. Mã của 10 mục chưa được đối chiếu với ảnh camera.
