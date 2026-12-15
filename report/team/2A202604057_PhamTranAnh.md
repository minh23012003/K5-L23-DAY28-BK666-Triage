# Báo cáo cá nhân · Day 28

Phạm Trần Anh · MSSV 2A202604057 · Nhóm BK666 · P2, Trưởng phân loại

## Việc đã thực hiện

- Phân loại 10 episode được giao, ghi mã nguyên nhân, số đo LiDAR và lập luận cho từng mục trong [kết quả cá nhân](../../ket-qua/triage_TranAnh.json). Kết quả gồm 4 MDL, 3 LBL, 2 SNS và 1 PRC.
- Rà sequence_04 và sequence_05 trên 817 track nhãn. [Bảng bàn giao cho Minh](../../ket-qua/ban-giao-Minh_TranAnh.md) ghi 26 trường hợp cần kiểm tra, trong đó 11 trường hợp ưu tiên. Minh phụ trách quyết định sửa nhãn.
- Phản biện 5 mục của Thanh bằng cách đối chiếu số điểm theo thời gian và kết quả khớp của v1, v2. Giữ cả 5 mã đề xuất. Với các kết luận về hướng nhãn và mất tín hiệu cảm biến, vẫn cần phân biệt quan sát trực tiếp với suy luận về nguyên nhân.
- Gộp bốn file cá nhân theo thứ tự của [mẫu BK666](../../ket-qua/sample40.json). [Kết quả nhóm](../../ket-qua/triage.json) có 40 episode khác nhau, cả 40 đều có mã và bằng chứng định lượng. Đối chiếu lại bảng nguyên nhân trong [báo cáo nhóm](group_report.md) và trang 4 của [bản trình bày](../../ket-qua/present.pdf).

## Kiểm chứng và điều đã học

Mỗi thành viên đóng góp đúng 10 mục theo phân công. Đếm lại từ bốn file cho kết quả MDL 15/40 (37,5%), LBL 11/40 (27,5%), SNS 9/40 (22,5%) và PRC 5/40 (12,5%). Các số này khớp với báo cáo và slide 4. Mẫu chỉ gồm lỗi của v2 và ưu tiên một số loại episode, nên không thể dùng riêng tỉ lệ 11/40 để định lượng phần recall giảm do nhãn.

Khi phản biện, so cùng vật thể ở cùng thời điểm giữa v1 và v2 giúp phân biệt lỗi mô hình với giới hạn quan sát. Khi nhiều hộp trong cùng vùng đồng thời mất điểm, cần kiểm tra vùng phủ LiDAR trước khi đề xuất xóa từng nhãn. Việc một bằng chứng có con số chỉ xác nhận đã điền đủ; độ đúng của mã còn phụ thuộc vào phép so sánh và giả thuyết thay thế.

Công cụ AI hỗ trợ tổng hợp, rà số liệu và soạn bản thảo. Các phép kiểm dùng để đối chiếu gồm chạy lại phép khớp bằng evalkit, kiểm mã episode với mẫu BK666 và đếm độc lập theo bốn nhóm nguyên nhân.
