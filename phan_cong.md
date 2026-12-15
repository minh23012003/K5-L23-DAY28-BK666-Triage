# Phân công Lab Day 28 · Nhóm BK666

Bài lab: đội mô hình báo recall giảm từ 83,4% (v1) xuống 79,8% (v2) và đổ lỗi cho nhãn. Nhóm mình kiểm tra độc lập: đo lại số, tìm nguyên nhân của 40 episode lỗi, sửa nhãn có bằng chứng, rồi quyết định Release / Hold / Rework.

| Người | Vai trò | Việc chính | File phụ trách |
| --- | --- | --- | --- |
| Thanh | P1 · Trưởng đánh giá | T2, T3 | `metrics_repro.md`, `slices.md` |
| Trần Anh | P2 · Trưởng phân loại | T4 | `triage.json`, `sample40.json` |
| Minh | P3 · Trưởng sửa nhãn | T5, commit và tag | `fixes.csv` |
| Dương | P4 · Trưởng báo cáo | T6 | `group_report.md`, `decision.md`, `present.pdf` |
| Huy | P5 · Điều phối | Giữ giờ, phần nâng cao | `cvat_features.md`, `src/tinh-nang/` |

Mỗi file chỉ người phụ trách sửa. Người khác thấy sai thì nhắn người đó.

## Cả nhóm · trước phút 10

- [ ] Clone repo: `git clone https://github.com/minh23012003/K5-L23-DAY28-BK666-Triage.git`
- [ ] Nhận `student_pack` từ coach, giải nén vào thư mục gốc của repo, cạnh `error_triage.html`
- [ ] Chạy `python -m pip install -r requirements.txt`
- [ ] Chạy `python check_setup.py`, phải thấy **"Sẵn sàng."**
- [ ] Mở `error_triage.html`, nhập mã nhóm **`BK666`** (không dùng mã khác, vì mã quyết định mẫu 40 episode)

Nếu lệnh báo lỗi hiển thị tiếng Việt, chạy `$env:PYTHONIOENCODING="utf-8"` trong PowerShell trước.

## Thanh

- [ ] **10–40′** T2: chạy `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`, điền `ket-qua/metrics_repro.md`. Số nào lệch với công bố thì đổi từng yếu tố một (`--consecutive-idsw`, `--iou 0.5`) để tìm lý do
- [ ] **10–40′** T3: điền `ket-qua/slices.md` với recall v1 và v2 theo khoảng cách, class, số điểm LiDAR, vị trí trong sequence, vùng gần khoảng đứt. Ô nào cũng ghi tử số/mẫu số
- [ ] **40–75′** T4: gán mục 1, 5, 9, 13, 17, 21, 25, 29, 33, 37
- [ ] **75–85′** Phản biện 5 mục của Dương
- [ ] **85–110′** Soát lại T2, T3; làm slide 2 (số liệu tái lập) và slide 3 (các lát)
- [ ] **110–125′** Báo cáo cá nhân `report/team/2A202603328_LeDucThanh.md`
- [ ] **125–135′** Soát số liệu trong báo cáo nhóm

## Trần Anh

- [ ] **10–40′** T4: gán mục 2, 6, 10, 14, 18, 22, 26, 30, 34, 38
- [ ] **40–75′** Rà nhãn sequence_04 và sequence_05, ghi track nghi sai kèm số đo LiDAR để gửi Minh
- [ ] **75–85′** Phản biện 5 mục của Thanh
- [ ] **85–90′** Nhập `triage.json` của từng người vào công cụ, xử lý mục trùng, kiểm đủ 40/40 có mã và có số. Xuất `triage.json`, `sample40.json` vào `ket-qua/` rồi gửi coach
- [ ] **90–110′** Bảng nguyên nhân cho báo cáo nhóm; slide 4 (kết quả phân loại)
- [ ] **110–125′** Báo cáo cá nhân `report/team/2A202604057_PhamTranAnh.md`
- [ ] **125–135′** Soát phần nguyên nhân trong báo cáo nhóm

## Minh

- [ ] **10–40′** Rà nhãn sequence_01, sequence_02, sequence_03, ghi track nghi sai kèm số đo LiDAR
- [ ] **40–75′** T4: gán mục 3, 7, 11, 15, 19, 23, 27, 31, 35, 39
- [ ] **75–85′** Phản biện 5 mục của Trần Anh
- [ ] **85–110′** T5: chọn tối đa 30 thao tác, nhập ở thẻ 4, sửa hết dòng báo lỗi, xuất `ket-qua/fixes.csv`. Commit, push tag `fixes-d28` **trước phút 110** (chỉ được chấm một lần)
- [ ] **110–125′** Viết căn cứ từng thao tác sửa nhãn gửi Dương; báo cáo cá nhân `report/team/2A202604043_NguyenVietMinh.md`
- [ ] **125–135′** Commit hồ sơ cuối, push tag `nop-d28` **trước phút 135**

## Dương

- [ ] **10–40′** Tính recall có trọng số theo class cho v1 và v2 (cùng bộ trọng số, có lý do chọn, ghi tử số/mẫu số). Dựng khung `report/team/group_report.md`
- [ ] **40–75′** T4: gán mục 4, 8, 12, 16, 20, 24, 28, 32, 36, 40
- [ ] **75–85′** Phản biện 5 mục của Minh
- [ ] **85–90′** Slide 1 (giả thuyết và phương pháp)
- [ ] **90–110′** Viết báo cáo nhóm một trang và `ket-qua/decision.md`
- [ ] **110–125′** Slide 5 (quyết định và điều kiện); báo cáo cá nhân `report/team/2A202604056_CaoVanDuong.md`
- [ ] **125–135′** Ghép báo cáo và slide, xuất `ket-qua/present.pdf`, giao Minh commit

## Huy

Phần nâng cao được cộng tối đa 10 điểm. Không ai phải chờ phần này.

- [ ] **Cả buổi** Nhắc giờ ở các phút 75, 85, 110, 125, 135
- [ ] **10–40′** Chọn vấn đề, viết khung `ket-qua/cvat_features.md`: ít nhất 5 tính năng, mỗi tính năng có vấn đề kèm số, hành vi mong muốn, ưu tiên, cách đo trước/sau
- [ ] **40–75′** Viết 1 tính năng chạy thật trong `src/tinh-nang/`. Gợi ý: bảng sức khỏe track, cảnh báo track có kích thước hoặc hướng nhảy bất thường
- [ ] **75–85′** Phản biện mục 5, 10, 15, 20, 25
- [ ] **85–110′** Hoàn thành tính năng, hướng dẫn chạy tối đa 5 dòng, đo một con số hiệu quả
- [ ] **110–125′** Hoàn thiện `cvat_features.md`; slide 6; báo cáo cá nhân `report/team/2A202604055_PhamQuangHuy.md`
- [ ] **125–135′** Kiểm danh sách file nộp, không có dữ liệu hay ảnh VinFast

Đến phút 125 chưa xong thì nhóm nộp hồ sơ chính đúng giờ và bỏ slide 6.

## Ba mốc giao nhận

| Phút | Ai gửi | Gửi gì | Cho ai |
| --- | --- | --- | --- |
| 75 | Thanh, Trần Anh, Minh, Dương | `triage.json` chỉ gồm 10 mục của mình | Trần Anh và người phản biện |
| 75 | Cả nhóm | Track nghi lỗi nhãn kèm số đo LiDAR | Minh |
| 85 | Người gán | `triage.json` bản cuối, đã sửa theo góp ý | Trần Anh |
| 125 | Cả nhóm | Phần chữ và slide của mình | Dương |

Gửi các file này qua kênh nội bộ coach thông báo.

## Cách gán một episode ở T4

Mở episode trong `error_triage.html`, xem BEV và đồ thị số điểm, chọn mã, bấm **Chèn số liệu** rồi sửa thành câu có lập luận.

| Dấu hiệu | Nghi ngờ |
| --- | --- |
| Vật gần, đủ điểm, nhãn ổn định mà v2 vẫn sai | MDL (mô hình) |
| Nhãn sai kích thước, hướng hoặc class; vật có thật nhưng thiếu nhãn | LBL (nhãn) |
| Ít điểm LiDAR, vật xa hoặc bị che | SNS (cảm biến) |
| Nhiều track lỗi cùng lúc, sát khoảng đứt dữ liệu | PRC (quy trình) |

- Bằng chứng nào cũng phải có ít nhất một con số.
- Bảng trên chỉ để đặt giả thuyết. Gán hàng loạt theo loại lỗi sẽ bị trừ điểm.
- Chưa chắc thì chọn mã tạm, ghi giả thuyết còn lại và phép đo để phân biệt.
- Chỉ điền 10 mục của mình. Điền sang mục người khác sẽ gây trùng khi gộp.

## Quy định phải nhớ

- Không commit, không gửi qua chat `student_pack`. Không chụp màn hình BEV hay bản đồ nhiệt.
- Sửa nhãn theo điểm LiDAR, không sửa cho khớp dự đoán v2.
- Chỉ dùng công cụ AI khi coach cho phép, và chỉ trên số tổng hợp.
- Không bịa hay ước lượng số liệu.

## Mỗi người tự nộp

- [ ] Báo cáo cá nhân, chép từ `templates/individual_report.md`
- [ ] Exit ticket 3 câu, phút 175–180
- [ ] Link repo nhóm trên LMS bằng tài khoản của mình
