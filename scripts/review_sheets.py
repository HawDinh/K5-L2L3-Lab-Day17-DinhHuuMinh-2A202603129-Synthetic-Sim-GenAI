"""Create local contact sheets of the 30 assigned CARLA frames for review."""
from pathlib import Path
import re
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
names = re.findall(r'^## \d+\. (\w+\.png)', (ROOT/'report/carla_review.md').read_text(encoding='utf-8'), re.M)
out = ROOT/'out'
out.mkdir(exist_ok=True)
for start in range(0, len(names), 5):
    sheet = Image.new('RGB', (1440, 5*430), 'white')
    draw = ImageDraw.Draw(sheet)
    for row, name in enumerate(names[start:start+5]):
        draw.text((8, row*430+5), f'{start+row+1:02d} {name}: RGB / overlay', fill='black')
        for col, folder in enumerate(('data/class_pack/road/qc/rgb', 'labels_carla/overlay')):
            with Image.open(ROOT/folder/name) as im:
                sheet.paste(im.convert('RGB').resize((720,405)), (col*720,row*430+25))
    sheet.save(out/f'carla_{start+1:02d}.jpg')
print(f'Created {len(names)} frame pairs in out/carla_*.jpg')
