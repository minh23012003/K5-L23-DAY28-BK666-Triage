# Báo cáo cá nhân · Day 28

- MSSV: 2A202604056
- Họ và tên: Cao Văn Dương
- Mã nhóm và vai trò: BK666 · P4 · Trưởng báo cáo

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| T4 | 10 mục 4, 8, 12, …, 40: 4 MDL, 2 LBL, 3 SNS, 1 PRC | Phần `triage.json` gửi Trần Anh gộp |
| T6 | Recall có trọng số theo class cho v1 và v2 | `report/team/group_report.md` |
| T6 | Báo cáo nhóm, quyết định, slide | `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` |

**Sử dụng AI.** Tôi dùng Claude Code để viết script tính số, đề xuất mã và soạn bằng chứng cho 10 mục T4, soạn báo cáo, quyết định và slide. Script đọc số từng hộp tại máy; AI chọn mã chủ yếu dựa trên mức thô, ví dụ "từ 20 điểm trở lên". Có hai ngoại lệ: một dòng số liệu của một episode được dán vào phiên AI, và một lần script lỗi in ra khối điểm LiDAR thô của một frame.

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: recall có trọng số.** Phần recall thường do script tính trùng tử số và mẫu số với `evalkit` (5683/6816 và 5438/6816). Trên dữ liệu thử, script cho đúng 70% như ví dụ trong đề. Đổi từ bộ trọng số 1/2/2/3/3 sang 1/1/1/2/2, mức giảm là 5,4 thay vì 6,4 điểm, nên kết luận v2 kém hơn không đổi.

**Lỗi đã gặp.** Lần đầu tôi nhập mã nhóm `BK66` thay vì `BK666`, nên 9/10 episode nằm ngoài mẫu của nhóm. Lỗi được phát hiện khi đối chiếu `triage.json` với mẫu do `evalkit` tạo, và cả 10 mục đã được làm lại.

**Điều đã học.** Một episode `miss` hay `fp` không tự cho biết bên nào sai. Ở sequence_03 frame 22–30, hộp nhãn chỉ khớp 9/118 khi so cùng frame nhưng khớp 109/118 khi so với frame kế tiếp, nên nguyên nhân là quy trình. So v1 với v2 trên cùng nhãn là phép đo giúp tách lỗi mô hình khỏi ba nguyên nhân còn lại.

**Giới hạn.** Mã của 10 mục dựa trên LiDAR và v1, chưa đối chiếu với ảnh camera.
