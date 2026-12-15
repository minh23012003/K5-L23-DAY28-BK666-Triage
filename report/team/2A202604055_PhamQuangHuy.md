# Báo cáo cá nhân · Day 28

- MSSV: 2A202604055
- Họ và tên: Phạm Quang Huy
- Mã nhóm và vai trò: BK666 · P5 · Điều phối

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| Nâng cao | Viết bảng sức khỏe track nhãn: cờ track có kích thước nhảy, hướng nhảy hoặc hộp 0 điểm LiDAR | `src/tinh-nang/track_health.py`, `tests/test_track_health.py` |
| Nâng cao | Danh sách 5 tính năng CVAT, mỗi tính năng có vấn đề kèm số lấy từ dữ liệu, hành vi mong muốn, ưu tiên và cách đo | `ket-qua/cvat_features.md` |
| Điều phối | Theo dõi tiến độ hồ sơ nhóm trên repo so với danh sách nộp, kiểm không có dữ liệu hay ảnh trong repo | Đối chiếu hồ sơ nhóm trên repo với danh sách nộp trong `SUBMISSION.md` (file đã có, file còn thiếu); kiểm không có ảnh hoặc dữ liệu `student_pack` trong repo (`present.pdf` 5 trang, 0 ảnh nhúng; `student_pack` bị `.gitignore` chặn) |
| T4 | Phản biện mục 5, 10, 15, 20, 25 | Phản biện 5 mục (5, 10, 15, 20, 25) của Thanh, Trần Anh, Minh, Dương: đọc từng bằng chứng, đối chiếu mục 20 với `evalkit` (49 điểm, 29,46 m, không sát khoảng đứt, khớp), rồi gửi góp ý cho người gán qua kênh nội bộ. Góp ý chính: mục 10 nên so v1 ở cùng frame vì track chỉ 4 frame và tốc độ 0,28 m/s; mục 25 nên nêu rõ giới hạn 3000 điểm mỗi frame của tệp BEV |

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: bảng sức khỏe track.** Trên 5 sequence (1763 track nhãn), bảng cờ 481 track (27%) với ít nhất một lỗi: 207 track `size` (nhảy kích thước > 1,3 lần), 104 track `yaw` (nhảy hướng > 90°) và 231 track `empty` (có hộp 0 điểm). Chỉ 58 track (3,3%) bị từ hai cờ trở lên. Tôi kiểm bằng test với dữ liệu giả lập (`tests/test_track_health.py`) và chạy toàn bộ bộ test của repo (10 test qua), rồi đối chiếu cờ với episode của `evalkit`: cờ `size` khớp 22/207 track có episode `size`/`yaw`/`cls` phía nhãn, `yaw` khớp 9/104, `empty` khớp 5/231.

**Điều đã học.**
- Mỗi cờ có độ tin khác nhau. Cờ `yaw` sạch nhất: 99 trong 104 track bị cờ có bước nhảy từ 150° trở lên, phân bố có một vách rõ (phân vị 90 là 21,6° nhưng phân vị 95 là 164,9°). Cờ `size` nhiễu hơn vì ngưỡng 1,3 nằm ở phân vị khoảng 88, nên phải sắp theo mức nhảy chứ không chỉ lọc.
- Tỉ lệ trùng thấp với episode của `evalkit` không có nghĩa cờ sai. Cờ của tôi nhìn nhãn nhất quán theo thời gian, còn episode so nhãn với dự đoán v2, nên hai tập đo hai thứ khác nhau.
- Cùng loại episode `size` có thể có hai nguyên nhân: trong mẫu BK666, một episode nhãn nhảy ×6,94 (nghiêng về nhãn) còn một episode nhãn không nhảy (0,0), nghiêng về mô hình. Phép đo kích thước nhãn theo thời gian là cách tách chúng.
- Khoảng đứt dữ liệu không đủ giải thích lỗi theo kiểu chung: sequence_03 có 8/60 frame sát khoảng đứt nhưng 38% episode (95/249) sát khoảng đứt, trong khi sequence_05 có 32% frame và 32% episode, nên chỉ sequence_03 nghiêng về PRC.

**Giới hạn.** Chưa có nhãn chuẩn nên chưa biết bao nhiêu cờ là lỗi nhãn thật. Tính năng 5 trong `cvat_features.md` (vạch khoảng đứt và đếm tỉ lệ) mới là đề xuất, chưa làm. Chưa đo thời gian người dùng bảng; cột "đo trước/sau" chỉ đo số track phải xem.

**Dùng công cụ AI.** Coach đã cho phép dùng công cụ AI. Tôi dùng Claude Code chạy cục bộ để viết `track_health.py`, chạy `evalkit` và soạn `cvat_features.md`; tệp `student_pack` không được tải lên dịch vụ ngoài, nhưng kết quả chạy theo từng track (mã track, mức nhảy) đã hiện trong phiên làm việc. Cách kiểm lại: chạy test (10 test qua), đối chiếu cờ với episode của `evalkit`. Tôi chưa mở các track bị cờ trong `error_triage.html` để xác nhận bằng mắt, nên các cờ vẫn chỉ là nghi ngờ. Tôi cũng đối chiếu bảng với 4 track Thanh báo nghi lỗi nhãn: 3/4 bị cờ `size` (track 1305 hạng 50/493, 1348 hạng 19/324, 1116 hạng 58/371), còn track 1121 (nhãn ngược hướng chạy ở mọi frame) không bị cờ vì `yaw_jump` chỉ 2,2°. Đây là điểm yếu: cờ `yaw` chỉ bắt nhãn lật giữa các frame, không bắt nhãn ngược hướng chạy ổn định.
