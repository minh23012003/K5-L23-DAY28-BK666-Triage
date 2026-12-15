# Tính năng CVAT cần có — Nhóm BK666 (nâng cao, tùy chọn)

Số lấy từ `python -m evalkit`, `python src/tinh-nang/track_health.py` và `ket-qua/fixes.csv` trên `student_pack` (5 sequence × 60 frame, 1763 track nhãn). Cột cuối đo số lượng phải xem, không đo thời gian người.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | Kích thước nhãn nhảy giữa hai frame liền kề: 207/1763 track có l/w/h đổi hơn 1,3 lần, lớn nhất là sequence_01 track 1105 (×3,53 trong 12 frame). Trong mẫu BK666, `05-size-L1305-23` có nhãn nhảy ×6,94 còn `04-size-L1200-7` nhãn không nhảy (0,0): cùng loại `size`, hai hướng nguyên nhân khác nhau, chỉ đo mới tách được. | Bảng sức khỏe track: liệt kê track theo mức nhảy kích thước; bấm dòng để nhảy tới frame đó trong BEV. **(đã làm: `track_health.py`, cột `size_jump`)** | Cao: tách "nhãn tự nhảy" khỏi "v2 sai kích thước" bằng một con số. Ghi chú: ngưỡng 1,3 nằm ở phân vị ~88 nên còn nhiễu, cần sắp theo mức nhảy chứ không chỉ lọc. | Số track phải mở để tìm track nhãn nhảy: 1763 (xem hết) vs. đọc bảng từ trên xuống. Đo số track phải xem, không đo thời gian người. |
| 2 | Hướng nhãn lật 180°: 104/1763 track có bước nhảy hướng > 90°, trong đó 99 track ≥ 150° (cao nhất 180,0° ở sequence_01 track 1271, 5 frame). Phân bố có một vách rõ: phân vị 90 là 21,6° nhưng phân vị 95 là 164,9°. | Cảnh báo bước nhảy hướng > 90° giữa hai frame; gợi ý lật lại hướng theo frame lân cận. **(đã làm: cột `yaw_jump`)** | Cao: lỗi hình học thuần, không cần suy diễn, và là tín hiệu sạch nhất trong ba cờ. | Số track bị cờ `yaw`/tổng: 104/1763. Số trong đó khớp track có episode `yaw`/`cls`/`size` phía nhãn: 9/104 (xem lưu ý bên dưới). |
| 3 | Hộp nhãn không có điểm LiDAR: 649 hộp nhãn có 0 điểm, thuộc 231 track; 92 track không có điểm ở frame nào (`support.csv`, `n_points = 0`). | Tô hộp theo số điểm (0 điểm = đỏ) trong khung nhìn 3D; lọc nhanh "hộp 0 điểm". **(đã làm: cột `hộp_0_điểm`)** | Cao: hộp 0 điểm là bằng chứng LBL hoặc SNS và tách được bằng một số. | Số track phải mở để thấy hết track 0 điểm: 1763 (xem hết) vs. 231 (đọc bảng, cờ `empty`). |
| 4 | Sửa nhãn tối đa 30 thao tác, nộp một lần; tách hoặc gộp track làm ID các dòng sau đổi (CHECKPOINTS yêu cầu kiểm lại tay). `ket-qua/fixes.csv` của nhóm dùng đủ 30/30 thao tác (12 `delete_label`, 6 `set_size`, 5 `merge`, 4 `split`, 3 `set_class`). Trong đó 9 thao tác `split`/`merge` đổi ID, và các dòng `merge` sau đó tham chiếu ID mới 30001, 30002 do `split` sinh ra nên phải kiểm lại bằng tay. | Xem trước bảng thao tác: tự tính lại ID sau mỗi tách/gộp, báo dòng mâu thuẫn, đếm thao tác còn lại. | Trung bình: tránh nộp `fixes.csv` lỗi vì chỉ chấm một lần. | Số dòng phụ thuộc ID sinh ra từ `split` mà người sửa phải kiểm tay (hiện: 2 dòng `merge` dùng 30001, 30002) vs. 0 khi công cụ tự kiểm. |
| 5 | Lỗi dồn quanh khoảng đứt dữ liệu (nghi PRC), theo cờ `near_gap` của evalkit: sequence_03 có 8/60 frame sát khoảng đứt nhưng 95/249 episode (38%) sát khoảng đứt; sequence_05 có 19/60 frame (32%) và 69/214 episode (32%), gần bằng nhau nên không phải dấu hiệu PRC. Sequence_01 không có khoảng đứt. | Vạch khoảng đứt trên thanh frame và đếm tự động tỉ lệ episode gần/xa khoảng đứt theo sequence. | Trung bình: bác bỏ hoặc xác nhận PRC trong vài giây thay vì đếm tay trên bản đồ nhiệt. | Số cặp (sequence, tỉ lệ) phải đếm tay: 4 sequence có khoảng đứt, đếm tay qua bản đồ nhiệt, vs. mục tiêu 1 lệnh in cả 4 (chưa làm); kết quả phải trùng với số ở cột trái. |

## Tính năng đã làm

- Tên tính năng: Bảng sức khỏe track nhãn (`src/tinh-nang/track_health.py`). Đọc `labels.csv` và `support.csv`, cờ `size` (bước nhảy kích thước > 1,3 lần), `yaw` (bước nhảy hướng > 90°) và `empty` (hộp có 0 điểm). Dùng chung ngưỡng với `evalkit/episodes.py`. Sắp theo số cờ rồi mức nhảy kích thước.
- Cách chạy (tối đa 5 dòng):

```
python -m pip install -r requirements.txt
python src/tinh-nang/track_health.py                  # cả 5 sequence, chỉ các track bị cờ
python src/tinh-nang/track_health.py --seq sequence_04 --all
python -m pytest -q tests/test_track_health.py
```

- Một con số cho thấy tác dụng: 481/1763 track (27%) bị cờ ít nhất một lỗi; chỉ 58 track (3,3%) bị từ hai cờ trở lên và nằm đầu bảng, đủ để rà trước thay vì mở cả 1763 track.
- Lưu ý khi dùng: bảng chỉ cho biết track nghi ngờ, không nói đó là lỗi nhãn. Các cờ nhìn **nhãn tự nhất quán theo thời gian**, còn episode `size`/`yaw` của evalkit so nhãn với dự đoán v2, nên hai tập chỉ trùng một phần (cờ `size` khớp 22/207, `yaw` 9/104, `empty` 5/231 với track có episode `size`/`yaw`/`cls`). Chưa có nhãn chuẩn nên chưa thể nói bao nhiêu cờ là lỗi thật.
- Demo: không có video; chạy trực tiếp bằng lệnh ở trên khi trình bày (không dùng ảnh BEV hay bản đồ nhiệt, theo RULES).
