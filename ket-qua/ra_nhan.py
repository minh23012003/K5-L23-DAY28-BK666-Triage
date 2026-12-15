"""Rà nhãn cục bộ, xuất số đo và bảng ứng viên để người sửa nhãn kiểm tra."""
import base64
import csv
import json
import sys
from pathlib import Path
from collections import Counter
import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))
from evalkit.core import load_seq, _track_rows, iou_bev, wrap, match_all
from evalkit.episodes import _speed

seqs = {sn: load_seq(sn, REPO/'student_pack') for sn in ['sequence_04', 'sequence_05']}
clouds = {sn: json.loads((REPO/'student_pack'/sn/'bev_points.json').read_text()) for sn in seqs}
cloud_cache = {}

def points(sn, f):
    key = sn, f
    if key not in cloud_cache:
        cloud_cache[key] = np.frombuffer(base64.b64decode(clouds[sn]['frames'][f]), dtype='<i2').reshape(-1, 2) * clouds[sn]['scale_m']
    return cloud_cache[key]

def point_counts(sn, f, b):
    rel = points(sn, f)-b[:2]
    c, s = np.cos(b[6]), np.sin(b[6])
    uv = rel @ np.array([[c, -s], [s, c]])
    mask = (abs(uv[:, 0]) <= b[3]/2) & (abs(uv[:, 1]) <= b[4]/2)
    near = (abs(uv[:, 0]) <= b[3]/2+2) & (abs(uv[:, 1]) <= b[4]/2+2)
    return int(mask.sum()), int(near.sum())

def frame_record(sn, side, tid, r):
    s = seqs[sn]
    t = s['labels'] if side == 'L' else s['preds']
    f, b = int(t['frame'][r]), t['box'][r]
    sup = s['support'][('label' if side == 'L' else 'pred', f, tid)]
    n, near = point_counts(sn, f, b)
    return dict(frame=f, cls=int(t['cls'][r]), lwh=[round(float(v), 4) for v in b[3:6]],
                yaw_deg=round(float(np.degrees(b[6]) % 360), 2), support_points=int(sup[0]),
                dist_m=float(sup[1]), bev_points=n, bev_points_expanded_2m=near)

# Các điều kiện dưới đây chỉ chọn ứng viên kiểm tra, không tự quyết định lỗi nhãn.
flags = []
for sn, s in seqs.items():
    l = s['labels']
    for tid, rr in _track_rows(l).items():
        pts = [s['support'][('label', int(l['frame'][r]), tid)][0] for r in rr]
        classes = sorted(set(map(int, l['cls'][rr])))
        yaw_jumps, dim_jumps = [], []
        for a, b in zip(rr, rr[1:]):
            fa, fb = int(l['frame'][a]), int(l['frame'][b])
            if fb != fa+1 or s['ego'][fb] is None:
                continue
            yaw = abs(float(wrap(l['box'][b, 6]-l['box'][a, 6])))*180/np.pi
            ratio = float(max(np.max(l['box'][a, 3:6]/l['box'][b, 3:6]), np.max(l['box'][b, 3:6]/l['box'][a, 3:6])))
            if yaw > 150:
                yaw_jumps.append([fa, fb, round(yaw, 2)])
            if ratio > 1.7:
                dim_jumps.append([fa, fb, round(ratio, 3)])
        reasons = []
        if len(classes) > 1: reasons.append('class thay đổi')
        if yaw_jumps: reasons.append('hướng nhảy >150°')
        if dim_jumps: reasons.append('kích thước đổi >1.7 lần')
        if len(rr) >= 3 and max(pts) == 0: reasons.append('support bằng 0 suốt track >=3 frame')
        if reasons:
            flags.append(dict(sequence=sn, track=tid, frames=list(map(int, l['frame'][rr])), reasons=reasons,
                              support_min=min(pts), support_median=float(np.median(pts)), support_max=max(pts),
                              classes=classes, yaw_jumps=yaw_jumps, size_jumps=dim_jumps))

# Danh sách đã xem sâu. Frame là chỉ số 0-based của công cụ.
# side L/P xác định nhãn hay dự đoán, không phải mã nguyên nhân.
cases = [
 ('04','L',[1201],list(range(8,13)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Kiểm vùng hộp và vật che, nhất là frame 8–9 trước khi mất quan sát theo vùng. Chỉ xóa nếu xác nhận hộp không đại diện vật thể.'),
 ('04','L',[1347],list(range(28,33)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Ưu tiên xem frame 30 vì hộp gần xe nhưng vẫn không có điểm, trong khi vùng mở rộng có điểm. Xác nhận trước khi xóa.'),
 ('04','L',[1365],list(range(34,39)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Soát cụm điểm, che khuất và tọa độ tại frame 34–38. Không dùng 0 điểm làm lý do xóa duy nhất.'),
 ('04','P',[20268],list(range(56,60)),'Nghi thiếu nhãn','P1','Kiểm tra thêm nhãn', 'Xác nhận cụm điểm là một vật thể độc lập qua 4 frame. Nếu thiếu nhãn, dựng hộp theo LiDAR và gán ID liên tục, không chép hộp dự đoán.'),
 ('04','P',[20161],list(range(21,26)),'Nghi thiếu nhãn','P2','Kiểm tra thêm nhãn', 'Kiểm cụm điểm qua frame 21–25, loại trừ nền và vật đã có nhãn. Chỉ thêm hộp sau xác nhận vật thật.'),
 ('04','P',[20155],list(range(21,27)),'Nghi nhãn bắt đầu muộn','P2','Kiểm tra kéo dài track', 'So danh tính vật thể với L1335 ở frame 26. Nếu liên tục và thấy rõ trong LiDAR, rà phần đầu track 21–25 để bổ sung.'),
 ('04','L',[1128],[1,2,3],'Nhảy hướng gần 180°','P2','Kiểm tra hướng nhãn', 'Xem hướng đầu vật thể và chuyển động đã bù ego. Kiểm frame 1 có bị đảo hướng so với frame 2–3; không chọn hướng theo dự đoán.'),
 ('04','L',[1268],[20,21,22,23],'Hướng đổi qua lại','P2','Kiểm tra hướng nhãn', 'Soát hướng ở frame 21 so với 20 và 22–23. Chỉ chuẩn hóa hướng khi xác định được đầu vật thể.'),
 ('04','L',[1339],[29,30,31],'Nhảy hướng gần 180°','P2','Kiểm tra hướng nhãn', 'Kiểm frame 31 so với 29–30, đối chiếu chuyển động và cấu trúc điểm. BEV hình chữ nhật tự nó không phân biệt đầu–đuôi.'),
 ('04','L',[1126],[1,2],'Class thay đổi','P2','Kiểm tra class', 'Track chỉ có 2 frame; kiểm danh tính và loại vật thể trước khi thống nhất class. Không suy class đúng từ detector.'),
 ('04','L',[1227],[46,47,48,49],'Chiều cao thay đổi mạnh','P2','Kiểm tra kích thước', 'Chiều cao cần điểm 3D hoặc công cụ có trục z. BEV 2D không đủ xác nhận chiều cao đúng. Kiểm frame 47–48 trước khi sửa.'),
 ('04','L',[1259],[20,21,22,23],'Chiều dài thay đổi mạnh','P2','Kiểm tra kích thước', 'Kiểm cụm điểm theo trục dọc ở frame 20–23; phân biệt hộp co bất thường với tư thế hoặc che khuất của vật thể.'),
 ('05','L',[1215],list(range(9,14)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Kiểm vùng không có điểm, vật che và tính liên tục trước/sau track. Chỉ xóa khi có căn cứ vật thể không tồn tại.'),
 ('05','L',[1223],list(range(10,15)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Xem kỹ frame 10–11 khi khoảng cách gần nhất; soát vật che và dữ liệu 3D trước khi quyết định xóa.'),
 ('05','L',[1582],list(range(52,57)),'Hộp không có điểm suốt track','P1','Kiểm tra hộp thừa', 'Kiểm dữ liệu 3D và vùng hộp suốt frame 52–56; không có gap trong đoạn này nhưng vẫn cần loại trừ che khuất.'),
 ('05','P',[20034],list(range(6,13)),'Nghi thiếu nhãn giữa track L1141','P1','Kiểm tra bổ sung L1141', 'L1141 vắng frame 7–11. Đối chiếu cùng vật trước frame 6 và sau frame 12. P20034 có điểm ở 7,8,9,11; frame 10 phải kiểm riêng, không nội suy mặc định.'),
 ('05','P',[20027],list(range(9,16)),'Nghi thiếu nhãn giữa track L1137','P1','Kiểm tra bổ sung L1137', 'L1137 vắng frame 10–14. Kiểm cụm điểm liên tục trong đoạn thiếu và danh tính ở hai đầu trước khi thêm hộp theo LiDAR.'),
 ('05','L',[1447,1459],[31,32,33,34,35],'Nhãn chồng và class không nhất quán','P1','Kiểm tra bỏ nhãn trùng/class', 'Hai nhãn ở frame 33 gần như trùng. Xác định có một hay hai vật thể, chọn ID giữ lại theo lịch sử track rồi thống nhất class sau kiểm loại vật thể.'),
 ('05','L',[1471,1490],list(range(36,51)),'Nhãn chồng, nghi đổi danh tính, class dao động','P1','Kiểm tra ID, nhãn trùng và class', 'Rà điểm chuyển frame 38→39 trước khi gộp/xóa. L1471 chuyển vị trí và hình dạng, chồng L1490 ở 39–40. Không gộp toàn track một cách máy móc; xác định danh tính, giữ hộp đúng và thống nhất class.'),
 ('05','L',[1463],[34,35],'Class thay đổi','P2','Kiểm tra class', 'Kiểm loại vật thể và danh tính ở hai frame. Chọn class từ quan sát thực, không theo dự đoán.'),
 ('05','L',[1187],[7,8,9,10,11],'Class và kích thước thay đổi đồng thời','P2','Kiểm tra class/kích thước/ID', 'Frame 7 class 3 với chiều dài 7 m, từ frame 8 class 1 với chiều dài khoảng 4.5 m. Kiểm đây là nhãn sai hay nối nhầm hai vật thể trước khi sửa class.'),
 ('05','L',[1147],list(range(3,14)),'Nhảy hướng gần 180°','P2','Kiểm tra hướng nhãn', 'Ưu tiên cặp frame có bước nhảy lớn trong bằng chứng chi tiết; xác nhận hướng đầu vật thể và chuyển động sau bù ego.'),
 ('05','L',[1424],list(range(29,36)),'Nhảy hướng gần 180°','P2','Kiểm tra hướng nhãn', 'So hướng qua frame liền kề, kiểm sự thay đổi thật của vật thể và hướng đầu trên cụm điểm trước khi sửa.'),
 ('05','L',[1426],list(range(29,35)),'Nhảy hướng gần 180°','P2','Kiểm tra hướng nhãn', 'So hướng qua frame liền kề, ưu tiên đoạn nhiều điểm. Điểm ít hoặc hình đối xứng có thể gây mơ hồ đầu–đuôi.'),
 ('05','L',[1233],[11,12],'Chiều cao thay đổi mạnh','P2','Kiểm tra kích thước', 'Track chỉ có 2 frame; chiều cao tăng từ 1.0 lên 1.9 m. Cần dữ liệu z để chọn hộp đúng, không kết luận từ BEV.'),
 ('05','L',[1171],list(range(5,14)),'Chiều cao thay đổi mạnh','P2','Kiểm tra kích thước', 'Soát các frame 5,11 có chiều cao 0.7 m với frame liền kề. Tín hiệu LiDAR ít, cần dữ liệu 3D trước khi sửa.'),
]

rows, details = [], []
for k, (short, side, tids, frames, sign, priority, proposal, check) in enumerate(cases, 1):
    sn = 'sequence_'+short
    s = seqs[sn]
    t = s['labels'] if side == 'L' else s['preds']
    recs = []
    for tid in tids:
        rr = np.where((t['id'] == tid) & np.isin(t['frame'], frames))[0]
        for r in rr:
            rec = frame_record(sn, side, tid, r)
            rec['track'] = tid
            recs.append(rec)
    pts = [r['support_points'] for r in recs]
    dist = [r['dist_m'] for r in recs]
    evidence = f"Support LiDAR min/trung vị/max {min(pts)}/{float(np.median(pts)):g}/{max(pts)} điểm; khoảng cách {min(dist):.2f}–{max(dist):.2f} m. "
    extra = []
    if 'không có điểm' in sign:
        near = [r['bev_points_expanded_2m'] for r in recs]
        evidence += f"Cả {len(recs)} frame có 0 điểm trong hộp trên BEV; vùng mở rộng 2 m có {min(near)}–{max(near)} điểm. "
        rr = _track_rows(t)[tids[0]]
        evidence += f"Tốc độ trung vị sau bù ego {_speed(s,rr):.6f} m/s; l,w,h giữ nguyên. "
    if len(tids) > 1:
        for f in frames:
            a = np.where((t['id']==tids[0]) & (t['frame']==f))[0]
            b = np.where((t['id']==tids[1]) & (t['frame']==f))[0]
            if len(a) and len(b):
                ba, bb = t['box'][a[0]], t['box'][b[0]]
                extra.append(f"f{f}: IoU nhãn–nhãn {iou_bev(ba,bb):.3f}, tâm cách {np.linalg.norm(ba[:2]-bb[:2]):.3f} m, class {int(t['cls'][a[0]])}/{int(t['cls'][b[0]])}")
    if side == 'L':
        for tid in tids:
            rr = np.where((t['id']==tid) & np.isin(t['frame'],frames))[0]
            for a,b in zip(rr,rr[1:]):
                fa,fb=int(t['frame'][a]),int(t['frame'][b])
                if fb!=fa+1 or s['ego'][fb] is None: continue
                ya=abs(float(wrap(t['box'][b,6]-t['box'][a,6])))*180/np.pi
                ratios=np.maximum(t['box'][a,3:6]/t['box'][b,3:6],t['box'][b,3:6]/t['box'][a,3:6])
                if ya>150: extra.append(f"L{tid} f{fa}→{fb}: nhảy hướng {ya:.1f}°")
                if ratios.max()>1.7:
                    dim='lwh'[int(ratios.argmax())]
                    ai=3+int(ratios.argmax())
                    extra.append(f"L{tid} f{fa}→{fb}: {dim} {t['box'][a,ai]:.2f}→{t['box'][b,ai]:.2f} m ({ratios.max():.2f} lần)")
                if t['cls'][a]!=t['cls'][b]: extra.append(f"L{tid} f{fa}→{fb}: class {int(t['cls'][a])}→{int(t['cls'][b])}")
    else:
        l=s['labels']
        maxious=[]
        for r in np.where((t['id']==tids[0]) & np.isin(t['frame'],frames))[0]:
            lr=np.where(l['frame']==t['frame'][r])[0]
            maxious.append((int(t['frame'][r]),max([float(iou_bev(t['box'][r],l['box'][j])) for j in lr]+[0])))
        extra.append('IoU lớn nhất với mọi nhãn theo frame: '+', '.join(f'f{f}={v:.3f}' for f,v in maxious))
        extra.append('BEV trong hộp theo frame: '+', '.join(f"f{r['frame']}={r['bev_points']}" for r in recs))
    evidence+='; '.join(extra)
    row=dict(ma=f'RA{k:02d}',uu_tien=priority,sequence=sn,track=', '.join(side+str(t) for t in tids),frame=', '.join(map(str,frames)),dau_hieu=sign,so_do=evidence,de_xuat=proposal,can_kiem_tra=check,trang_thai='Ứng viên, chưa sửa')
    rows.append(row)
    details.append(dict(**row,frame_measurements=recs))

csvpath=OUT/'ban-giao-Minh_TranAnh.csv'
with csvpath.open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
(OUT/'bang-chung-do-luong.json').write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n')
(OUT/'ung-vien-tu-dong.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2)+'\n')

report = '''# Bàn giao rà nhãn cho Minh — Trần Anh, BK666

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
'''
for r in rows:
    report += '| '+' | '.join(str(v).replace('|','/') for v in [r['ma'],r['uu_tien'],r['sequence']+' / '+r['track'],r['frame'],r['dau_hieu']+'. '+r['so_do'],r['can_kiem_tra']])+' |\n'
report+='''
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
'''
(OUT/'ban-giao-Minh_TranAnh.md').write_text(report)
print(json.dumps({'reviewed_sequences':2,'label_tracks_scanned':sum(len(set(s['labels']['id'])) for s in seqs.values()),'label_rows_scanned':sum(len(s['labels']['id']) for s in seqs.values()),'screening_flags':len(flags),'review_cases':len(rows),'priority':dict(Counter(r['uu_tien'] for r in rows))},ensure_ascii=False))
