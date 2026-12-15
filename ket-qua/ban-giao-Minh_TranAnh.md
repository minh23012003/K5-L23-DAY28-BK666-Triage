# Bàn giao rà nhãn cho Minh — Trần Anh, BK666

Đã quét toàn bộ nhãn của sequence_04 và sequence_05 bằng dữ liệu phát trong student_pack, rồi đo sâu 26 trường hợp chọn lọc. Đây là bảng ứng viên để Minh kiểm chứng và quyết định sửa. Chưa thay đổi labels.csv hoặc fixes.csv.

## Phạm vi và cách đọc

| Sequence | Frame | Track nhãn | Dòng nhãn |
| --- | ---: | ---: | ---: |
| sequence_04 | 60 | 324 | 1422 |
| sequence_05 | 60 | 493 | 1498 |

Frame được đánh số từ 0, cùng công cụ. L là track nhãn, P là track dự đoán. P1 là ưu tiên kiểm trước, P2 là kiểm tiếp nếu đủ thời gian. Ưu tiên thể hiện giá trị kiểm tra, không phải mức chắc chắn rằng nhãn sai.

Số điểm support lấy từ support.csv. Số điểm BEV được đếm riêng trên tập điểm hiển thị, giải mã scale_m và kiểm trong hình chữ nhật xoay. Hai số này khác nhau do tập điểm hiển thị không đầy đủ. Vùng mở rộng thêm 2 m mỗi phía chỉ dùng để xem lân cận. Không dùng BEV 2D để xác nhận chiều cao hoặc hướng đầu–đuôi khi hình đối xứng.

Quét tự động tìm class thay đổi, hướng nhảy hơn 150°, kích thước thay đổi hơn 1.7 lần giữa frame liền kề không có gap, và track từ 3 frame có support bằng 0 suốt track. Những ngưỡng này do người phân tích chọn để sàng lọc, không phải ngưỡng chấm bài hay quy định nhãn. Bảng chính bổ sung kiểm chồng nhãn và dự đoán có điểm nhưng thiếu nhãn. Không sử dụng nhãn sạch hoặc đáp án coach.

## Bảng bàn giao

| Mã | Ưu tiên | Sequence / track | Frame cần xem | Dấu hiệu và số đo | Đề xuất kiểm tra |
| --- | --- | --- | --- | --- | --- |
| RA01 | P1 | sequence_04 / L1201 | 8, 9, 10, 11, 12 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 15.06–28.87 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 0–40 điểm. Tốc độ trung vị sau bù ego 0.000789 m/s; l,w,h giữ nguyên.  | Kiểm vùng hộp và vật che, nhất là frame 8–9 trước khi mất quan sát theo vùng. Chỉ xóa nếu xác nhận hộp không đại diện vật thể. |
| RA02 | P1 | sequence_04 / L1347 | 28, 29, 30, 31, 32 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 12.06–27.62 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 14–343 điểm. Tốc độ trung vị sau bù ego 0.000276 m/s; l,w,h giữ nguyên.  | Ưu tiên xem frame 30 vì hộp gần xe nhưng vẫn không có điểm, trong khi vùng mở rộng có điểm. Xác nhận trước khi xóa. |
| RA03 | P1 | sequence_04 / L1365 | 34, 35, 36, 37, 38 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 24.42–40.56 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 4–72 điểm. Tốc độ trung vị sau bù ego 0.000528 m/s; l,w,h giữ nguyên.  | Soát cụm điểm, che khuất và tọa độ tại frame 34–38. Không dùng 0 điểm làm lý do xóa duy nhất. |
| RA04 | P1 | sequence_04 / P20268 | 56, 57, 58, 59 | Nghi thiếu nhãn. Support LiDAR min/trung vị/max 20/207.5/1096 điểm; khoảng cách 10.40–49.71 m. IoU lớn nhất với mọi nhãn theo frame: f56=0.000, f57=0.000, f58=0.000, f59=0.000; BEV trong hộp theo frame: f56=0, f57=6, f58=93, f59=16 | Xác nhận cụm điểm là một vật thể độc lập qua 4 frame. Nếu thiếu nhãn, dựng hộp theo LiDAR và gán ID liên tục, không chép hộp dự đoán. |
| RA05 | P2 | sequence_04 / P20161 | 21, 22, 23, 24, 25 | Nghi thiếu nhãn. Support LiDAR min/trung vị/max 15/90/226 điểm; khoảng cách 26.25–38.17 m. IoU lớn nhất với mọi nhãn theo frame: f21=0.000, f22=0.000, f23=0.000, f24=0.000, f25=0.000; BEV trong hộp theo frame: f21=2, f22=7, f23=28, f24=49, f25=11 | Kiểm cụm điểm qua frame 21–25, loại trừ nền và vật đã có nhãn. Chỉ thêm hộp sau xác nhận vật thật. |
| RA06 | P2 | sequence_04 / P20155 | 21, 22, 23, 24, 25, 26 | Nghi nhãn bắt đầu muộn. Support LiDAR min/trung vị/max 7/46.5/207 điểm; khoảng cách 23.00–50.91 m. IoU lớn nhất với mọi nhãn theo frame: f21=0.000, f22=0.000, f23=0.000, f24=0.000, f25=0.000, f26=0.724; BEV trong hộp theo frame: f21=13, f22=33, f23=32, f24=5, f25=1, f26=1 | So danh tính vật thể với L1335 ở frame 26. Nếu liên tục và thấy rõ trong LiDAR, rà phần đầu track 21–25 để bổ sung. |
| RA07 | P2 | sequence_04 / L1128 | 1, 2, 3 | Nhảy hướng gần 180°. Support LiDAR min/trung vị/max 39/302/347 điểm; khoảng cách 22.51–25.47 m. L1128 f1→2: nhảy hướng 170.9° | Xem hướng đầu vật thể và chuyển động đã bù ego. Kiểm frame 1 có bị đảo hướng so với frame 2–3; không chọn hướng theo dự đoán. |
| RA08 | P2 | sequence_04 / L1268 | 20, 21, 22, 23 | Hướng đổi qua lại. Support LiDAR min/trung vị/max 92/147/166 điểm; khoảng cách 23.53–37.93 m. L1268 f20→21: nhảy hướng 166.2°; L1268 f21→22: nhảy hướng 175.3° | Soát hướng ở frame 21 so với 20 và 22–23. Chỉ chuẩn hóa hướng khi xác định được đầu vật thể. |
| RA09 | P2 | sequence_04 / L1339 | 29, 30, 31 | Nhảy hướng gần 180°. Support LiDAR min/trung vị/max 28/86/471 điểm; khoảng cách 19.12–60.07 m. L1339 f30→31: nhảy hướng 178.6° | Kiểm frame 31 so với 29–30, đối chiếu chuyển động và cấu trúc điểm. BEV hình chữ nhật tự nó không phân biệt đầu–đuôi. |
| RA10 | P2 | sequence_04 / L1126 | 1, 2 | Class thay đổi. Support LiDAR min/trung vị/max 192/254.5/317 điểm; khoảng cách 29.22–29.40 m. L1126 f1→2: class 1→2 | Track chỉ có 2 frame; kiểm danh tính và loại vật thể trước khi thống nhất class. Không suy class đúng từ detector. |
| RA11 | P2 | sequence_04 / L1227 | 46, 47, 48, 49 | Chiều cao thay đổi mạnh. Support LiDAR min/trung vị/max 74/133/214 điểm; khoảng cách 16.20–18.61 m. L1227 f47→48: h 0.93→1.68 m (1.81 lần) | Chiều cao cần điểm 3D hoặc công cụ có trục z. BEV 2D không đủ xác nhận chiều cao đúng. Kiểm frame 47–48 trước khi sửa. |
| RA12 | P2 | sequence_04 / L1259 | 20, 21, 22, 23 | Chiều dài thay đổi mạnh. Support LiDAR min/trung vị/max 34/97/144 điểm; khoảng cách 13.80–21.89 m. L1259 f20→21: l 0.80→0.41 m (1.95 lần) | Kiểm cụm điểm theo trục dọc ở frame 20–23; phân biệt hộp co bất thường với tư thế hoặc che khuất của vật thể. |
| RA13 | P1 | sequence_05 / L1215 | 9, 10, 11, 12, 13 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 19.82–31.65 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 0–0 điểm. Tốc độ trung vị sau bù ego 0.000587 m/s; l,w,h giữ nguyên.  | Kiểm vùng không có điểm, vật che và tính liên tục trước/sau track. Chỉ xóa khi có căn cứ vật thể không tồn tại. |
| RA14 | P1 | sequence_05 / L1223 | 10, 11, 12, 13, 14 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 17.50–43.42 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 0–0 điểm. Tốc độ trung vị sau bù ego 0.000691 m/s; l,w,h giữ nguyên.  | Xem kỹ frame 10–11 khi khoảng cách gần nhất; soát vật che và dữ liệu 3D trước khi quyết định xóa. |
| RA15 | P1 | sequence_05 / L1582 | 52, 53, 54, 55, 56 | Hộp không có điểm suốt track. Support LiDAR min/trung vị/max 0/0/0 điểm; khoảng cách 23.69–27.31 m. Cả 5 frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có 0–0 điểm. Tốc độ trung vị sau bù ego 0.000589 m/s; l,w,h giữ nguyên.  | Kiểm dữ liệu 3D và vùng hộp suốt frame 52–56; không có gap trong đoạn này nhưng vẫn cần loại trừ che khuất. |
| RA16 | P1 | sequence_05 / P20034 | 6, 7, 8, 9, 10, 11, 12 | Nghi thiếu nhãn giữa track L1141. Support LiDAR min/trung vị/max 1462/2952.5/5684 điểm; khoảng cách 3.94–11.76 m. IoU lớn nhất với mọi nhãn theo frame: f6=0.927, f7=0.000, f8=0.000, f9=0.000, f11=0.000, f12=0.940; BEV trong hộp theo frame: f6=476, f7=531, f8=468, f9=494, f11=260, f12=175 | L1141 vắng frame 7–11. Đối chiếu cùng vật trước frame 6 và sau frame 12. P20034 có điểm ở 7,8,9,11; frame 10 phải kiểm riêng, không nội suy mặc định. |
| RA17 | P1 | sequence_05 / P20027 | 9, 10, 11, 12, 13, 14, 15 | Nghi thiếu nhãn giữa track L1137. Support LiDAR min/trung vị/max 1117/1169/5624 điểm; khoảng cách 4.66–12.08 m. IoU lớn nhất với mọi nhãn theo frame: f9=0.816, f10=0.000, f11=0.000, f12=0.000, f13=0.000, f14=0.000, f15=0.967; BEV trong hộp theo frame: f9=204, f10=236, f11=167, f12=148, f13=212, f14=318, f15=394 | L1137 vắng frame 10–14. Kiểm cụm điểm liên tục trong đoạn thiếu và danh tính ở hai đầu trước khi thêm hộp theo LiDAR. |
| RA18 | P1 | sequence_05 / L1447, L1459 | 31, 32, 33, 34, 35 | Nhãn chồng và class không nhất quán. Support LiDAR min/trung vị/max 50/62/104 điểm; khoảng cách 50.13–73.27 m. f33: IoU nhãn–nhãn 0.995, tâm cách 0.005 m, class 2/1; L1447 f34→35: class 2→1 | Hai nhãn ở frame 33 gần như trùng. Xác định có một hay hai vật thể, chọn ID giữ lại theo lịch sử track rồi thống nhất class sau kiểm loại vật thể. |
| RA19 | P1 | sequence_05 / L1471, L1490 | 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50 | Nhãn chồng, nghi đổi danh tính, class dao động. Support LiDAR min/trung vị/max 204/642/9085 điểm; khoảng cách 4.13–26.74 m. f39: IoU nhãn–nhãn 0.943, tâm cách 0.092 m, class 1/2; f40: IoU nhãn–nhãn 0.970, tâm cách 0.030 m, class 1/2; L1471 f42→43: class 1→2; L1471 f44→45: class 2→1; L1471 f46→47: class 1→2; L1471 f47→48: class 2→1 | Rà điểm chuyển frame 38→39 trước khi gộp/xóa. L1471 chuyển vị trí và hình dạng, chồng L1490 ở 39–40. Không gộp toàn track một cách máy móc; xác định danh tính, giữ hộp đúng và thống nhất class. |
| RA20 | P2 | sequence_05 / L1463 | 34, 35 | Class thay đổi. Support LiDAR min/trung vị/max 147/310/473 điểm; khoảng cách 20.19–22.76 m. L1463 f34→35: class 1→2 | Kiểm loại vật thể và danh tính ở hai frame. Chọn class từ quan sát thực, không theo dự đoán. |
| RA21 | P2 | sequence_05 / L1187 | 7, 8, 9, 10, 11 | Class và kích thước thay đổi đồng thời. Support LiDAR min/trung vị/max 17/21/26 điểm; khoảng cách 68.27–74.98 m. L1187 f7→8: class 3→1 | Frame 7 class 3 với chiều dài 7 m, từ frame 8 class 1 với chiều dài khoảng 4.5 m. Kiểm đây là nhãn sai hay nối nhầm hai vật thể trước khi sửa class. |
| RA22 | P2 | sequence_05 / L1147 | 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 | Nhảy hướng gần 180°. Support LiDAR min/trung vị/max 23/510/4026 điểm; khoảng cách 5.05–69.10 m. L1147 f11→12: nhảy hướng 179.8° | Ưu tiên cặp frame có bước nhảy lớn trong bằng chứng chi tiết; xác nhận hướng đầu vật thể và chuyển động sau bù ego. |
| RA23 | P2 | sequence_05 / L1424 | 29, 30, 31, 32, 33, 34, 35 | Nhảy hướng gần 180°. Support LiDAR min/trung vị/max 56/170/2596 điểm; khoảng cách 6.65–49.97 m. L1424 f30→31: nhảy hướng 179.6° | So hướng qua frame liền kề, kiểm sự thay đổi thật của vật thể và hướng đầu trên cụm điểm trước khi sửa. |
| RA24 | P2 | sequence_05 / L1426 | 29, 30, 31, 32, 33, 34 | Nhảy hướng gần 180°. Support LiDAR min/trung vị/max 15/668/4229 điểm; khoảng cách 3.85–45.40 m. L1426 f31→32: nhảy hướng 179.8° | So hướng qua frame liền kề, ưu tiên đoạn nhiều điểm. Điểm ít hoặc hình đối xứng có thể gây mơ hồ đầu–đuôi. |
| RA25 | P2 | sequence_05 / L1233 | 11, 12 | Chiều cao thay đổi mạnh. Support LiDAR min/trung vị/max 66/182.5/299 điểm; khoảng cách 25.12–32.81 m. L1233 f11→12: h 1.00→1.90 m (1.89 lần) | Track chỉ có 2 frame; chiều cao tăng từ 1.0 lên 1.9 m. Cần dữ liệu z để chọn hộp đúng, không kết luận từ BEV. |
| RA26 | P2 | sequence_05 / L1171 | 5, 6, 7, 8, 9, 10, 11, 12, 13 | Chiều cao thay đổi mạnh. Support LiDAR min/trung vị/max 3/18/33 điểm; khoảng cách 34.39–69.41 m. L1171 f5→6: h 0.70→1.49 m (2.13 lần); L1171 f10→11: h 1.54→0.70 m (2.20 lần); L1171 f11→12: h 0.70→1.50 m (2.14 lần) | Soát các frame 5,11 có chiều cao 0.7 m với frame liền kề. Tín hiệu LiDAR ít, cần dữ liệu 3D trước khi sửa. |

## Những đoạn cần giữ lại để phân biệt nguyên nhân

- sequence_04, L1187 và L1212 không được đề xuất xóa chỉ vì mất điểm. Tại frame 9, 0/12 nhãn ở vùng y>5 m có support bằng 0; tại frame 10 là 14/14, frame 11 là 13/13. Dấu hiệu mất quan sát theo vùng cần kiểm cảm biến hoặc quy trình trước. L1201 được ưu tiên kiểm vì đã không có điểm từ frame 8–9, trước bất thường đồng thời.
- sequence_04, L1200 frame 7 được giữ ngoài danh sách nghi nhãn sai. Hộp nhãn dài 6.40 m có 65 điểm BEV, trải khoảng 6.01 m theo trục dọc. Hộp dự đoán dài 3.86 m chỉ chứa 40 điểm, bỏ ra ngoài 25 điểm nằm trong nhãn. Bằng chứng hiện có hỗ trợ lỗi kích thước dự đoán hơn lỗi nhãn.
- Với L1141 sequence_05, nhãn thiếu ở frame 7–11 nhưng P20034 không có hộp tại frame 10. Kiểm riêng frame 10 bằng dữ liệu, không tự dựng nhãn bằng nội suy.
- Với các nhãn class mâu thuẫn, bảng chỉ chỉ ra bất nhất. Class đúng phải xác nhận từ quan sát, không suy ra từ dự đoán.
- Với L1471 sequence_05, cần rà danh tính tại 38→39 trước khi sửa class hoặc gộp nhãn. Không coi toàn bộ lịch sử hai track chồng là cùng một vật thể mặc định.

## Trình tự Minh có thể thực hiện

1. Kiểm RA16–RA19 trước để xác nhận đoạn thiếu nhãn và nhãn trùng. Các đoạn thiếu có khả năng cần nhiều thao tác nên tính ngân sách sau khi biết rõ frame nào sửa.
2. Kiểm RA01–RA03 và RA13–RA15 bằng LiDAR, vùng lân cận và vật che để xác nhận hộp thừa. Không tự động xóa cả track từ số điểm bằng 0.
3. Kiểm các mục P2 còn lại. Đối với hướng/kích thước, dùng điểm LiDAR để chọn hộp đúng. Các frame nhảy hướng có thể mơ hồ đầu–đuôi và chiều cao cần dữ liệu 3D.
4. Nhập từng thao tác đã xác nhận ở tab 4, xem lỗi kiểm định và số thao tác thực tế. Chọn trong ngân sách tối đa 30 thao tác cho cả nhóm. Một dòng trong bảng này không tương đương một thao tác sửa.
5. Sau sửa, kiểm ID qua các frame và ghi căn cứ cho Dương. Chỉ Minh xuất fixes.csv và thực hiện mốc nộp theo phân công.

## Tệp kèm theo

- ban-giao-Minh_TranAnh.csv chứa cùng bảng để lọc theo ưu tiên và sequence.
- Chạy `python ket-qua/ra_nhan.py` tại gốc repo với môi trường đã cài numpy để tạo lại bảng và hai tệp số đo cục bộ `bang-chung-do-luong.json`, `ung-vien-tu-dong.json`. Hai tệp số đo này không nằm trong bộ hồ sơ được push.
- ra_nhan.py là mã tái tạo kết quả cục bộ với Python có numpy. Chạy bằng Python của môi trường .venv trong repo.

Chưa có kiểm chứng bằng quan sát 3D trực tiếp trong công cụ hoặc xác nhận từ coach. Số đo được tính từ gói dữ liệu; các đề xuất sửa vẫn cần Minh kiểm bằng LiDAR. Hồ sơ có số đo theo track/frame, chỉ bàn giao qua kênh nội bộ được lớp duyệt. Không kèm ảnh BEV, bản đồ nhiệt hay dữ liệu thô.
