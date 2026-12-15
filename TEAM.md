# Thành viên và phân công · Day 28

- Tên nhóm: BK666
- Mã nhóm dùng cho evalkit và giao diện: BK666

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Lê Đức Thanh | 2A202603328 | P1 · Trưởng đánh giá | Dẫn T2–T3: `metrics_repro.md`, `slices.md`; T4 mục 1, 5, 9, …, 37; T6 tính recall có trọng số theo class; slide 2–3 |
| Phạm Trần Anh | 2A202604057 | P2 · Trưởng phân loại | Dẫn T4: hợp nhất `triage.json`, xuất `sample40.json`; T4 mục 2, 6, 10, …, 38; T6 bảng nguyên nhân và phát hiện; slide 4 |
| Nguyễn Viết Minh | 2A202604043 | P3 · Trưởng sửa nhãn, kiêm P5 · Điều phối | Dẫn T5: `fixes.csv` và căn cứ sửa nhãn; T4 mục 3, 7, 11, …, 39; giữ giờ, kiểm bảo mật, commit và push tag `fixes-d28`, `nop-d28` |
| Cao Văn Dương | 2A202604056 | P4 · Trưởng báo cáo | Dẫn T6: `group_report.md`, `decision.md`, `present.pdf`; T4 mục 4, 8, 12, …, 40; slide 1 và 5 |

## Chia 40 episode ở T4

Số mục là thứ tự trong `sample40.json`. Chia xen kẽ để mỗi người có 10 mục gồm cả loại id/cls/yaw/size và miss/fp.

| Người gán | Mục | Người phản biện (ít nhất 5 mục) |
| --- | --- | --- |
| Lê Đức Thanh | 1, 5, 9, 13, 17, 21, 25, 29, 33, 37 | Phạm Trần Anh |
| Phạm Trần Anh | 2, 6, 10, 14, 18, 22, 26, 30, 34, 38 | Nguyễn Viết Minh |
| Nguyễn Viết Minh | 3, 7, 11, 15, 19, 23, 27, 31, 35, 39 | Cao Văn Dương |
| Cao Văn Dương | 4, 8, 12, 16, 20, 24, 28, 32, 36, 40 | Lê Đức Thanh |

## Mô tả vai trò

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Trưởng đánh giá dẫn cả T2 và T3. Nhóm 5 người có Điều phối riêng. Nhóm 4 người giao Trưởng sửa nhãn kiêm Điều phối. Ở T4, chia 40 episode cho cả nhóm và phản biện chéo ít nhất 5 episode của người khác mỗi người.

Điền tệp này trước phút 10. Dùng mã nhóm 2–24 ký tự gồm chữ in hoa không dấu, số, dấu - hoặc _. Giữ nguyên mã đến lúc nộp. Từng thành viên ghi phần đóng góp và điều đã học vào [mẫu báo cáo cá nhân](templates/individual_report.md).
