# Tái lập số liệu — Nhóm BK666

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0 | 5683 / 6816 | Khớp; cùng giao thức công bố (IoU 0,3, greedy, không xét class, cộng tử/mẫu qua 5 sequence) |
| Recall | v2 | 79,8% | 79,8% | 0 | 5438 / 6816 | Khớp; v2 mất 245 TP trên cùng 6816 hộp nhãn (−3,6 điểm %) |
| Precision | v1 | 96,8% | 96,8% | 0 | 5683 / 5869 | Khớp |
| Precision | v2 | 95,9% | 95,9% | 0 | 5438 / 5673 | Khớp; v2 dự đoán ít hơn 196 hộp |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện trên 6816 hộp nhãn | Khớp; đếm trên mỗi track nhãn khi pred ID khác lần khớp trước, kể cả khi giữa hai lần khớp có frame trượt |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện trên 6816 hộp nhãn | Khớp; cùng cách đếm |
| Frag | v1 | 207 | 207 | 0 | 207 = tổng (số đoạn khớp liên tiếp − 1) trên các track nhãn | Khớp |
| Frag | v2 | 225 | 225 | 0 | 225, cùng cách đếm | Khớp |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

Recall giảm ở cả 5 sequence. Giảm nhiều nhất: sequence_02 −5,2 điểm % (−56 TP) và sequence_01 −4,9 điểm % (−81 TP); ít nhất: sequence_05 −1,6 điểm % (−25 TP). IDSW tăng ở cả 5 sequence, sequence_02 từ 0 lên 11.

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 (mặc định của `evalkit`, trùng `model_report.json`).
- Cách khớp: greedy theo IoU giảm dần, mỗi hộp nhãn khớp tối đa một hộp dự đoán.
- Có xét class không: không (class-agnostic), trùng công bố.
- Cách gộp sequence: cộng tử số và mẫu số qua 5 sequence (không lấy trung bình 5 tỉ lệ).
- Nếu có số không khớp công bố: không có số nào lệch. Nhóm vẫn đổi từng yếu tố một để xem kết luận "v2 kém hơn v1" có phụ thuộc giao thức không:

| Phép thử | Recall v1 | Recall v2 | Chênh v2 − v1 | IDSW v1 → v2 | Frag v1 → v2 |
| --- | --- | --- | --- | --- | --- |
| Công bố (IoU 0,3) | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm % | 49 → 94 | 207 → 225 |
| `--iou 0.5` | 82,1% (5598/6816) | 78,6% (5359/6816) | −3,5 điểm % | 48 → 92 | 221 → 233 |
| `--consecutive-idsw` | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm % | 27 → 51 | 207 → 225 |

  - `--iou 0.5` làm cả hai bản giảm khoảng 1,2–1,3 điểm %, nhưng khoảng cách v1–v2 gần như giữ nguyên (−3,5 so với −3,6). Suy giảm recall không đến từ việc chọn ngưỡng IoU.
  - `--consecutive-idsw` chỉ đếm ID switch khi lần khớp trước ở frame liền kề: IDSW giảm còn 27 (v1) và 51 (v2), tức 22/49 và 43/94 sự kiện xảy ra sau một đoạn mất khớp. Dù vậy v2 vẫn gần gấp đôi v1 (51 so với 27), nên tăng IDSW không chỉ do khoảng mất khớp dài hơn.
