# Thành viên và phân công · Day 28

- Tên nhóm: BK666
- Mã nhóm dùng cho evalkit và giao diện: BK666

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Lê Đức Thanh | 2A202603328 | P1 · Trưởng đánh giá | Dẫn T2–T3: `metrics_repro.md`, `slices.md`; T4 mục 1, 5, 9, …, 37; slide 2–3 |
| Phạm Trần Anh | 2A202604057 | P2 · Trưởng phân loại | Dẫn T4: hợp nhất `triage.json`, xuất `sample40.json`; T4 mục 2, 6, 10, …, 38; rà nhãn sequence_04–05 cho T5; T6 bảng nguyên nhân và phát hiện; slide 4 |
| Nguyễn Viết Minh | 2A202604043 | P3 · Trưởng sửa nhãn | Dẫn T5: rà nhãn sequence_01–03, `fixes.csv` và căn cứ sửa nhãn; T4 mục 3, 7, 11, …, 39; commit và push tag `fixes-d28`, `nop-d28` |
| Cao Văn Dương | 2A202604056 | P4 · Trưởng báo cáo | Dẫn T6: `group_report.md`, `decision.md`, `present.pdf`; recall có trọng số theo class; T4 mục 4, 8, 12, …, 40; slide 1 và 5 |
| Phạm Quang Huy | 2A202604055 | P5 · Điều phối | Giữ giờ, kiểm bảo mật dữ liệu; phần nâng cao: `cvat_features.md`, mã trong `src/tinh-nang/`, slide 6; phản biện T4 mục 5, 10, 15, 20, 25 |

## Chia 40 episode ở T4

Số mục là thứ tự trong `sample40.json`. Chia xen kẽ để mỗi người có 10 mục gồm cả loại id/cls/yaw/size và miss/fp.

| Người gán | Mục | Người phản biện (ít nhất 5 mục) |
| --- | --- | --- |
| Lê Đức Thanh | 1, 5, 9, 13, 17, 21, 25, 29, 33, 37 | Phạm Trần Anh |
| Phạm Trần Anh | 2, 6, 10, 14, 18, 22, 26, 30, 34, 38 | Nguyễn Viết Minh |
| Nguyễn Viết Minh | 3, 7, 11, 15, 19, 23, 27, 31, 35, 39 | Cao Văn Dương |
| Cao Văn Dương | 4, 8, 12, 16, 20, 24, 28, 32, 36, 40 | Lê Đức Thanh |

Phạm Quang Huy phản biện thêm mục 5, 10, 15, 20, 25. Góp ý gửi sau phút 85 thì người gán không phải chờ.

## Lịch làm song song

Mỗi tệp chỉ một người sửa. Ai cũng có việc ngay từ phút 10 và chỉ cần `student_pack` để làm.

| Phút | Thanh (P1) | Trần Anh (P2) | Minh (P3) | Dương (P4) | Huy (P5) |
| --- | --- | --- | --- | --- | --- |
| 10–40 | T2, T3 | T4: 10 mục | Rà nhãn sequence_01–03 | Recall có trọng số theo class; khung báo cáo | Chọn vấn đề, viết khung `cvat_features.md` |
| 40–75 | T4: 10 mục | Rà nhãn sequence_04–05 | T4: 10 mục | T4: 10 mục | Viết tính năng trong `src/tinh-nang/` |
| 75–85 | Phản biện 5 mục | Phản biện 5 mục | Phản biện 5 mục | Phản biện 5 mục | Phản biện 5 mục |
| 85–90 | Soát lại T2, T3 | Gộp và xuất `triage.json` | Chọn lọc dòng sửa nhãn | Slide 1 | Viết tiếp tính năng |
| 90–110 | Slide 2–3 | Bảng nguyên nhân, slide 4 | Chốt `fixes.csv`, tag `fixes-d28` | Viết báo cáo, `decision.md` | Chạy thử, đo một con số hiệu quả |
| 110–125 | Báo cáo cá nhân | Báo cáo cá nhân | Căn cứ sửa nhãn, báo cáo cá nhân | Báo cáo cá nhân, slide 5 | Hoàn thiện `cvat_features.md`, slide 6, báo cáo cá nhân |
| 125–135 | Soát số liệu trong báo cáo | Soát phần nguyên nhân | Commit cuối, tag `nop-d28` | Ghép báo cáo và `present.pdf` | Kiểm danh sách tệp và bảo mật |

Các mốc giao nhận:

- **Phút 75.** Mỗi người gửi `triage.json` chỉ gồm 10 mục của mình cho người phản biện và Trần Anh; gửi track nghi lỗi nhãn kèm số đo LiDAR cho Minh. Người phản biện chỉ gửi góp ý, người gán tự sửa và gửi lại bản cuối trước phút 85.
- **Phút 110.** Chỉ Minh nhập bảng sửa nhãn và xuất `fixes.csv`.
- **Phút 125.** Mọi người gửi phần chữ và slide của mình cho Dương.

Không chặng nào chờ phần nâng cao. Nếu đến phút 125 phần này chưa xong, nhóm nộp hồ sơ chính đúng giờ và bỏ slide 6.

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
