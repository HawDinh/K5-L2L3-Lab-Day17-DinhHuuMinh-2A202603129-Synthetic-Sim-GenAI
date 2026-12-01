"""Build the CARLA report from visual observations and verify supplied masks."""
import json
import re
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
path = ROOT/'report/carla_review.md'
names = re.findall(r'^## \d+\. (\w+\.png)', path.read_text(encoding='utf-8'), re.M)
notes = json.loads((ROOT/'report/carla_observations.json').read_text(encoding='utf-8'))
labels = json.loads((ROOT/'labels_carla/objects.json').read_text(encoding='utf-8'))
assert len(names) == len(notes) == 30
counts, visible, tiny = Counter(), Counter(), Counter()
errors = []
for name in names:
    inst = np.array(Image.open(ROOT/'labels_carla/instance'/name))
    cls = np.array(Image.open(ROOT/'labels_carla/class'/name))
    for row in labels[name]:
        counts[row['class']] += 1
        ys, xs = np.where(inst == row['instance_id'])
        actual = [int(xs.min()),int(ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1)] if len(xs) else None
        if actual != row['bbox_xywh'] or len(xs) != row['visible_pixels']:
            errors.append([name,row['instance_id'],'bbox/pixels'])
        if len(xs) and not np.all(cls[ys,xs] == {'person':1,'car':2,'bus':3}[row['class']]):
            errors.append([name,row['instance_id'],'class'])
        if actual:
            visible[row['class']] += 1
            if min(actual[2:]) < 20:
                tiny[row['class']] += 1
assert not errors, errors
people = [r for name in names for r in labels[name] if r['class']=='person' and r['bbox_xywh']]
parts = ['# Report review lô ảnh CARLA\n',
    'Đối chiếu 30 frame được chỉ định với S-01 trong [SCENARIO.md](../SCENARIO.md). Đã xem RGB, overlay, `labels_carla/objects.json`, kiểm tra box với instance mask và class mask. Không dùng nhãn cũ `v1.json`.\n',
    'Các nhận xét ánh sáng, mưa và tiếp xúc bánh xe là quan sát từ RGB; không suy ra chính xác thời tiết, khoảng cách, vận tốc hay va chạm từ một ảnh. `visibility` là tỷ lệ nhìn thấy do mô phỏng, không phải confidence của detector.\n']
for i,(name,note) in enumerate(zip(names,notes),1):
    rows = [r for r in labels[name] if r['bbox_xywh']]
    metrics = '; '.join(f"{r['class']}#{r['instance_id']}: {r['bbox_xywh'][2]}×{r['bbox_xywh'][3]} px, visibility={r['visibility']}" for r in rows)
    parts += [f'## {i:02d}. {name}\n',f'![{name}](../data/class_pack/road/qc/rgb/{name})\n',f'![nhãn {name}](../labels_carla/overlay/{name})\n',
        f'- Hiện trạng: {note[0]}\n- Nhận xét nhãn: {note[1]} Dữ liệu: {metrics}.\n- Cần cải thiện kịch bản: {note[2]}\n']
parts += ['## Tổng kết cả lô\n',
    '### Bằng chứng định lượng\n',
    f'- 30/30 ảnh có bus; tổng đối tượng có phần nhìn thấy: {dict(visible)}. Có {tiny["car"]} box car có ít nhất một chiều dưới 20 px. Ngưỡng này là quy tắc QC đề xuất, không sửa nhãn gốc.\n',
    f'- Có {len(people)} nhãn person nhìn thấy; visibility nhỏ nhất = {min(r["visibility"] for r in people)}. Vì vậy lô review thiếu người bị bus che đáng kể, dù có bus bị cây/cột che.\n',
    '- Kiểm tra tự động 30 cặp instance/class mask: số pixel nhìn thấy và hộp bao tính từ instance mask khớp `objects.json`; pixel từng instance có class đúng. Điều này xác nhận tính nhất quán nội bộ, không chứng minh tuyệt đối nhãn đúng ngữ nghĩa với RGB.\n',
    '### Ba vấn đề lặp lại\n',
    '1. Thời tiết/ánh sáng: nhiều ảnh trông sáng như chập tối có đèn mạnh; vệt mưa không rõ, mặt đường ướt không đồng đều. Ảnh trong hầm có thể bóng do đèn, không chứng minh có mưa. Không thể xác nhận −8°, mưa 42, mây 66, sương 12 chỉ từ RGB.\n',
    '2. Bố trí bus và người: bus thường nằm gần ngang toàn bộ đường, nhiều frame có dấu hiệu thiếu bóng/tiếp xúc bánh xe. Người chính gần như luôn ở phía camera nhìn thấy trước bus; thiếu pha khuất→ló ra. Cần kiểm tra vật lý và va chạm bằng simulator trước khi quy kết lỗi.\n',
    '3. Đa dạng và nhãn: lặp bus trắng/xanh và nhân vật chính; cảnh quan có thay đổi (nhà, giao lộ, hầm, cầu) nhưng bố cục bus/người tương tự. Nhiều car chỉ còn vài pixel hoặc một dải dưới gầm. Mật độ thấy trong ảnh thấp; giới hạn tối đa 40 xe/20 người là của toàn bản đồ, không phải số vật thể bắt buộc trong camera.\n',
    '### Tình huống còn thiếu\n',
    'Trẻ em/người vóc nhỏ xuất hiện sau đầu hoặc đuôi bus; người che 25–75%; nhiều người giao cắt; đêm mưa có giọt kính/chói đèn; ngõ Việt Nam có xe đỗ; sương dày/ngược sáng; tan tầm nhiều xe trong trường nhìn. Nhóm G1–G5 của bộ AI bổ sung các hướng này.\n',
    '### Đề xuất lần chạy sau\n',
    '| Thành phần | Thử nghiệm đề xuất | Tiêu chí QC |\n|---|---|---|\n',
    '| Bus | Raycast xuống đường, bật vật lý, chờ 2–3 s; khoảng cách 8/12/18 m, yaw 30/60/90° | Không lơ lửng/xuyên nền; giữ riêng ca chắn ngang có chủ đích |\n',
    '| Người | Lấy chuỗi trước/khi/sau ló ra ở đầu và đuôi bus; vận tốc 0,8/1,2/1,5 m/s | Mỗi mức visibility 0,25/0,5/0,75/1 có mẫu; nhiều blueprint, trang phục |\n',
    '| Thời tiết | So sánh mưa 42/70/90, wetness 50/80/100, sương 12/35/60, sun −8/−15° | Kiểm tra RGB thấy mưa/sương; còn chi tiết người, tránh cháy đèn |\n',
    '| Giao thông | Giữ giới hạn toàn map, điều phối 3–8 xe và 2–6 người vào trường nhìn | Có xe con đủ lớn, nhiều mức che; không chỉ tăng số actor toàn map |\n',
    '| Camera/nhãn | Giữ baseline 960×540/FOV 90°, thay offset nhỏ và exposure; box phần thấy | Bỏ/ignore vật <20 px một chiều hoặc visibility cực thấp; giữ ca khuất lớn đủ nhận dạng |\n',
    '| Đánh giá | Nhiều seed/địa điểm; chia train/val/test theo lần chạy | Tránh các frame gần nhau lọt sang nhiều split; đo kết quả riêng trên dữ liệu thật |\n',
    '\nCác giá trị thay đổi là đề xuất, chưa chạy lại CARLA. Không tuyên bố đã cải thiện độ chính xác mô hình vì lab này chưa huấn luyện/đánh giá detector.\n']
path.write_text('\n'.join(parts),encoding='utf-8')
print(json.dumps({'frames':len(names),'visible':dict(visible),'small_boxes':dict(tiny),'min_person_visibility':min(r['visibility'] for r in people),'mask_errors':errors},ensure_ascii=False))
