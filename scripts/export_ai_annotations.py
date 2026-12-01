"""Export reviewed visible-extent boxes to CVAT 1.1 and render QC overlays."""
import json
from pathlib import Path
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from simkit.cvat import write_xml, parse_xml
from simkit.labels import ROAD

data=json.loads((ROOT/'report/ai_annotations.json').read_text(encoding='utf-8'))
images,found={},{}
colors={'person':'#ff3344','car':'#00baff','bus':'#ffdc00'}
out=ROOT/'out/ai_overlays'
out.mkdir(parents=True,exist_ok=True)
for path in sorted((ROOT/'ai_images').glob('*.png')):
    with Image.open(path) as im:
        w,h=im.size
        images[path.name]=(w,h)
        sx,sy=w/data['coordinate_space'][0],h/data['coordinate_space'][1]
        rows=[]
        preview=im.convert('RGB')
        draw=ImageDraw.Draw(preview)
        for r in data['images'][path.stem]:
            r={**r,'attributes':dict(r['attributes'])}
            x,y,right,bottom=r['bounds']
            r['bounds']=[round(x*sx),round(y*sy),round(right*sx),round(bottom*sy)]
            rows.append(r)
            draw.rectangle(r['bounds'],outline=colors[r['label']],width=3)
            draw.text((r['bounds'][0]+3,r['bounds'][1]+3),r['label']+(' occ' if r['occluded']=='1' else ''),fill=colors[r['label']],stroke_width=1,stroke_fill='black')
        found[path.name]=rows
        preview.save(out/path.name)
write_xml(ROOT/'ai_images/boxes.xml','Day17-ai-images',images,found)
assert parse_xml(ROOT/'ai_images/boxes.xml','Day17-ai-images',images,ROAD)==found
for group in range(1,6):
    sheet=Image.new('RGB',(1536,1080),'white')
    draw=ImageDraw.Draw(sheet)
    for i,path in enumerate(sorted(out.glob(f'g{group}_*.png'))):
        x=(i%2)*768; y=(i//2)*540
        draw.text((x+5,y+5),path.name,fill='black')
        with Image.open(path) as im: sheet.paste(im.resize((768,512)),(x,y+28))
    sheet.save(ROOT/'out'/f'ai_boxes_g{group}.jpg')
print(f'Exported and parsed {len(images)} images / {sum(map(len,found.values()))} boxes')
