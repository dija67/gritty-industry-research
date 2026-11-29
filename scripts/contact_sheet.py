#!/usr/bin/env python3
"""Build labelled thumbnail contact sheets so an analyst can inspect many thumbnails at once.
usage: contact_sheet.py <thumb_dir> <out.png> <id1,label1|id2,label2|...>  (or a file with one 'id|label' per line, prefixed @)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
tdir, out, spec = sys.argv[1], sys.argv[2], sys.argv[3]
items = [l.rstrip('\n').split('|', 1) for l in open(spec[1:])] if spec.startswith('@') else [x.split(',', 1) for x in spec.split('|')]
W, H, COLS = 426, 240, 4
rows = (len(items) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * W, rows * (H + 34)), 'white')
dr = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: font = ImageFont.load_default()
for i, (vid, label) in enumerate(items):
    x, y = (i % COLS) * W, (i // COLS) * (H + 34)
    p = os.path.join(tdir, f'{vid}.jpg')
    if os.path.exists(p):
        im = Image.open(p).convert('RGB').resize((W, H)); sheet.paste(im, (x, y))
    else:
        dr.rectangle([x, y, x + W, y + H], fill='#ddd'); dr.text((x + 10, y + 100), 'missing', fill='black', font=font)
    dr.text((x + 4, y + H + 2), label[:68], fill='black', font=font)
    dr.text((x + 4, y + H + 17), label[68:136], fill='black', font=font)
sheet.save(out); print('saved', out, sheet.size)
