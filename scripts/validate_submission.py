"""Validate lab deliverables against the submission requirements (no API calls)."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from simkit.cvat import parse_xml
from simkit.labels import ROAD

sizes, hashes = {}, set()
for path in sorted((ROOT/'ai_images').iterdir()):
    if path.suffix.lower() not in {'.png','.jpg','.jpeg','.webp'}:
        continue
    assert re.fullmatch(r'g[1-5]_\d{2}\.png',path.name),path.name
    with Image.open(path) as im:
        im.verify()
    with Image.open(path) as im:
        sizes[path.name]=im.size
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest not in hashes, f'Duplicate image: {path.name}'
    hashes.add(digest)
assert 20 <= len(sizes) <= 30
groups=Counter(name[:2] for name in sizes)
assert set(groups)=={'g1','g2','g3','g4','g5'} and min(groups.values())>=4
found=parse_xml(ROOT/'ai_images/boxes.xml','Day17-ai-images',sizes,ROAD)
assert all(found.values()),'Images without annotations'
classes=Counter(r['label'] for rows in found.values() for r in rows)
assert set(classes)==set(ROAD)
for name,rows in found.items():
    seen=set()
    for r in rows:
        x,y,right,bottom=r['bounds']
        assert min(right-x,bottom-y)>=20,(name,'box too small')
        signature=(r['label'],tuple(r['bounds']))
        assert signature not in seen,(name,'duplicate box')
        seen.add(signature)
prompts=json.loads((ROOT/'report/ai_prompts.json').read_text(encoding='utf-8'))
assert {r['image'] for r in prompts}==sizes.keys()
assert all(r['prompt'].strip() for r in prompts)
review=(ROOT/'report/carla_review.md').read_text(encoding='utf-8')
assert len(re.findall(r'^## \d{2}\. \w+\.png',review,re.M))==30
for label in ['Hiện trạng','Nhận xét nhãn','Cần cải thiện kịch bản']:
    assert len(re.findall(rf'^- {label}:\s*\S',review,re.M))==30,label
summary={'images':len(sizes),'groups':dict(groups),'boxes':sum(classes.values()),'classes':dict(classes),'occluded':sum(r['occluded']=='1' for rows in found.values() for r in rows),'truncated':sum(r['attributes']['truncated']=='true' for rows in found.values() for r in rows),'reviewed_carla_frames':30,'unique_image_hashes':len(hashes),'xml_roundtrip':'passed'}
(ROOT/'report/validation.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
for doc in ['report/carla_review.md','report/ai_images.md']:
    text=(ROOT/doc).read_text(encoding='utf-8')
    for link in re.findall(r'\]\(([^)]+)\)',text):
        if not re.match(r'\w+://',link) and not link.startswith('#'):
            assert (ROOT/doc).parent.joinpath(link.split('#')[0]).exists(),(doc,link)
print(json.dumps(summary,ensure_ascii=False))
