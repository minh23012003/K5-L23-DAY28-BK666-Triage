# Báo cáo cá nhân · Day 28

- MSSV: 2A202604043
- Họ và tên: Nguyễn Viết Minh
- Mã nhóm và vai trò: BK666 · P3 · Trưởng sửa nhãn

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả trong repo nhóm |
| --- | --- | --- |
| T4 | Gán nguyên nhân cho 10 mục 3, 7, 11, …, 39: 5 MDL, 3 LBL, 1 SNS, 1 PRC. Mỗi mục có bằng chứng bằng số | 10 mục trong `ket-qua/triage.json`, do Trần Anh gộp |
| T5 | Rà 946 track nhãn ở sequence_01–03, sau đó rà thêm 817 track ở sequence_04–05 để chọn thao tác cho cả nhóm | Căn cứ từng thao tác, gửi Dương đưa vào `report/team/group_report.md` |
| T5 | Chọn 30 thao tác: 12 xóa nhãn, 6 đặt kích thước, 5 gộp track, 4 tách track, 3 đặt class | `ket-qua/fixes.csv` |

Căn cứ sửa nhãn chỉ lấy từ điểm LiDAR, chuyển động đã bù xe thu và tính nhất quán của chính track. Dự đoán v1 và v2 không được dùng để chọn thao tác hay đặt giá trị.

**Sử dụng AI.** Tôi dùng Claude Code, coach đã cho phép. Công cụ này viết script đo, đề xuất mã nguyên nhân, đề xuất thao tác sửa và soạn bản nháp báo cáo này. Các gợi ý được kiểm lại như sau:

- Chạy `fixes.csv` qua hai bộ kiểm độc lập: script riêng và hàm kiểm của `error_triage.html`. Cả hai báo 0/30 dòng lỗi.
- Áp thử 30 thao tác rồi đo lại. Không có ID nào bị trùng trong cùng frame. Ở cặp track bị hoán ID, tổng sai lệch so với chuyển động đều tại frame hoán là 7,7 m nếu giữ ID cũ và 0,5 m nếu đổi chéo.
- Đối chiếu lại căn cứ với toàn bộ track. Bước này phát hiện một lý do AI nêu chưa đúng (kích thước cố định không phải dấu hiệu riêng của nhãn ảo), và căn cứ đã được sửa.

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: hộp nhãn không có điểm LiDAR chưa chắc là nhãn sai.** Bộ lọc ban đầu gợi ý xóa các đoạn nhãn có 0 điểm. Trong 5 sequence có 649 hộp như vậy trên tổng số 6816 hộp. Tôi tách chúng theo góc quét, theo frame và theo chuyển động của track:

| Nhóm hộp 0 điểm | Số hộp | Bằng chứng | Xử lý |
| --- | ---: | --- | --- |
| Mất vùng quét ở sequence_04 | 216 | Suốt 15 frame, cung 30–90° quanh xe thu không có điểm nào, trong khi các hướng khác vẫn đủ điểm | SNS, giữ nhãn |
| Nhãn lệch frame ở sequence_03 | 78 | Ở frame đầu bị lệch, nhãn khớp 30/35 hộp với dự đoán của frame kế tiếp nhưng chỉ 2/35 với frame của chính nó | PRC, giữ nhãn |
| Nhãn ảo | 44 | Thuộc 9 track, mỗi track 5 frame và không frame nào quá 1 điểm. Mỗi bước dịch tối đa 0,001 m; mức nhỏ nhất ở 771 track khác là 0,035 m | LBL, xóa |
| Còn lại | 311 | Chưa đủ bằng chứng để phân loại | Giữ nhãn |

Nếu xóa theo số điểm, nhóm sẽ bỏ nhầm ít nhất 294 hộp có nguyên nhân là cảm biến hoặc quy trình.

**Điều đã học.** Một dấu hiệu đơn lẻ không chỉ ra nguyên nhân gốc. Trong 10 mục của tôi, 6 episode `id` gồm 4 MDL và 2 LBL, còn 3 episode `miss` thuộc ba nguyên nhân khác nhau: SNS, MDL và PRC. Phép đo giúp tách chúng là xem phía nào mất tính liên tục (nhãn hay dự đoán), rồi xem v1 có lỗi ở cùng frame hay không.

**Giới hạn.**

- Không có nhãn chuẩn, nên tôi chưa đo được 30 thao tác cải thiện chất lượng nhãn bao nhiêu.
- Hai thao tác đặt kích thước áp dụng cho xe ở xa, nơi đám điểm quá thưa để đo bề rộng. Giá trị lấy từ các frame trước khi kích thước nhảy.
- Nhãn thiếu không thêm được bằng các thao tác cho phép, nên cần đưa vào khuyến nghị của nhóm.
- Các lỗi lật hướng lẻ một frame chưa được sửa, vì mỗi thao tác chỉ sửa được một frame.
