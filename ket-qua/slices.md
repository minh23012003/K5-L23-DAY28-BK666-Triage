# Cắt lát — Nhóm BK666

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số, ví dụ `71,2% (412/579)`. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu. Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2. Một hộp được tính vào tử số khi `lab_match >= 0`. Xem ví dụ ở mục 5 của `docs/lab-day28.html`.

Cách tính: với mỗi sequence, `load_seq` + `match_all` (BEV IoU 0,3, giao thức công bố) cho v1 và v2 trên **cùng 6816 hộp nhãn**; mỗi hộp nhãn gắn khoảng cách `hypot(x, y)` tới xe ego, `cls`, `n_points` của dòng `src=label` trong `support.csv`, chỉ số frame và khoảng đứt (`gaps` của `load_seq`: frame không có phép biến đổi ego). Tổng các lát của mỗi nhóm bằng đúng 5683 (v1) và 5438 (v2) trên 6816, khớp `metrics_repro.md`.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego | 92,3% (492/533) | 91,2% (486/533) | −1,1 điểm %, gần như không đổi |
| Khoảng cách 10–20 m | như trên | 89,2% (1044/1171) | 80,8% (946/1171) | −8,4 điểm %, **giảm mạnh nhất theo khoảng cách** (−98 TP) |
| Khoảng cách 20–30 m | như trên | 84,8% (1077/1270) | 79,1% (1004/1270) | −5,7 điểm % (−73 TP) |
| Khoảng cách 30–50 m | như trên | 83,2% (1985/2386) | 80,4% (1919/2386) | −2,8 điểm % (−66 TP) |
| Khoảng cách ≥ 50 m | như trên | 74,5% (1085/1456) | 74,4% (1083/1456) | Thấp ở cả hai bản, gần như không đổi |
| Class 1 | `cls = 1` | 82,8% (3808/4597) | 82,4% (3787/4597) | −0,5 điểm % (−21 TP) |
| Class 2 | `cls = 2` | 91,0% (202/222) | 91,0% (202/222) | Không đổi |
| Class 3 | `cls = 3` | 80,6% (125/155) | 80,6% (125/155) | Không đổi |
| Class 4 | `cls = 4` | 83,9% (1107/1320) | 82,8% (1093/1320) | −1,1 điểm % (−14 TP) |
| Class 5 | `cls = 5` | 84,5% (441/522) | 44,3% (231/522) | **−40,2 điểm % (−210 TP), chiếm 210/245 TP v2 mất** |
| Class 5, < 30 m | `cls = 5` và khoảng cách < 30 m | 91,3% (209/229) | 23,6% (54/229) | −67,7 điểm %: class 5 ở gần gần như bị bỏ sót |
| Class 5, ≥ 30 m | `cls = 5` và khoảng cách ≥ 30 m | 79,2% (232/293) | 60,4% (177/293) | −18,8 điểm % |
| < 8 điểm LiDAR trong hộp | theo cột `n_points` với `src=label` của `support.csv` | 8,2% (73/888) | 8,0% (71/888) | Thấp ở cả hai bản, chỉ −2 TP |
| 8–19 điểm LiDAR | như trên | 93,8% (1010/1077) | 91,5% (985/1077) | −2,3 điểm % |
| 20–49 điểm LiDAR | như trên | 91,5% (1353/1479) | 85,3% (1262/1479) | −6,2 điểm % |
| ≥ 50 điểm LiDAR | như trên | 96,3% (3247/3372) | 92,5% (3120/3372) | −3,8 điểm %: v2 trượt cả hộp nhiều điểm |
| Đầu sequence | frame trong 1/3 đầu (0–19) | 88,0% (2427/2758) | 83,8% (2310/2758) | −4,2 điểm % |
| Giữa sequence | frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | −4,0 điểm % |
| Cuối sequence | frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | −2,2 điểm %; thấp nhất ở cả hai bản |
| Gần khoảng đứt dữ liệu | trong vòng 1 frame quanh một khoảng đứt (frame g−2 đến g+1, cùng định nghĩa `near_gap` của công cụ) | 89,9% (968/1077) | 85,7% (923/1077) | −4,2 điểm %, gần bằng phần xa khoảng đứt |
| Xa khoảng đứt dữ liệu | các frame còn lại | 82,2% (4715/5739) | 78,7% (4515/5739) | −3,5 điểm % |

Khoảng đứt theo sequence: sequence_01 không có; sequence_02 frame 28, 49, 52; sequence_03 frame 5, 21; sequence_04 frame 4, 7; sequence_05 frame 3, 20, 26, 29, 36.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**: recall 84,5% (441/522) → 44,3% (231/522), mất 210 TP, tức **210 trong 245 TP** mà v2 mất so với v1 (86%). Riêng class 5 trong 30 m giảm từ 91,3% (209/229) xuống 23,6% (54/229). v2 cũng phát ra ít hộp class 5 hơn hẳn: 286 so với 467 của v1 (−181), trong khi các class khác gần như giữ nguyên. Bỏ class 5 ra, 6294 hộp còn lại chỉ giảm từ 83,3% (5242/6294) xuống 82,7% (5207/6294), −0,6 điểm % (−35 TP).

Lát này **thay đổi bức tranh chung**: con số gộp −3,6 điểm % trông như suy giảm nhẹ trên diện rộng, nhưng thực chất là suy giảm rất nặng tập trung ở một class. Đây cũng là lý do lát 10–30 m giảm mạnh (class 5 ở gần), còn ≥ 50 m gần như không đổi. Khoảng đứt dữ liệu **không** giải thích được suy giảm: gần và xa khoảng đứt giảm tương đương (−4,2 và −3,5 điểm %), và sequence_01 không có khoảng đứt nào vẫn giảm −4,9 điểm %. Trong 245 hộp, v1 khớp mà v2 trượt; không có hộp nào v2 khớp mà v1 trượt.

Theo thời gian: frame mất nhiều hộp nhất (v1 khớp, v2 trượt) là sequence_01 frame 2 (8/37 hộp), sequence_02 frame 10 (6/36), sequence_03 frame 19 và 20 (6/51, 6/48, sát khoảng đứt ở frame 21), sequence_04 frame 3 (6/28, sát khoảng đứt ở frame 4). Không có frame nào mất quá 8 hộp cùng lúc, nên không thấy dấu hiệu cả loạt track lỗi đồng thời do một sự cố dữ liệu.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **< 8 điểm LiDAR trong hộp**: 8,2% (73/888) ở v1 và 8,0% (71/888) ở v2. Hộp gần như không có điểm thì không bản nào phát hiện được; khả năng là giới hạn cảm biến (`SNS`) hoặc hộp nhãn không có vật thật (`LBL`), cần mở episode để phân biệt. Lát này không đổi khi gần khoảng đứt (7,9%, 5/63).
- **Khoảng cách ≥ 50 m**: 74,5% (1085/1456) và 74,4% (1083/1456), gắn với số điểm ít ở xa.
- **Cuối sequence (frame 40–59)**: 76,9% (1448/1884) và 74,6% (1406/1884), thấp hơn đầu sequence khoảng 9–11 điểm % ở cả hai bản; cần kiểm xem có phải do vật ở xa hơn hay ít điểm hơn trong các frame cuối.
- Riêng sequence_03 phần xa khoảng đứt: 73,0% (651/892) và 70,1% (625/892), thấp ở cả hai bản.
