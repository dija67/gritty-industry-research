# Usage: python3 make_thumbnail.py SOURCE_sany_press_photo_SKT165Ei.jpg OUT.jpg A|B
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
src, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Anton-Regular.ttf')
BG = np.array([12, 12, 16], dtype=float)
im = Image.open(src).convert('RGB')
crop = im.crop((0, 470, 1120, 1150))                   # truck plus a little hall around it
crop = ImageEnhance.Contrast(ImageEnhance.Brightness(crop).enhance(0.92)).enhance(1.08)
W, H = 1280, 720
w = 940; h = int(crop.height * w / crop.width)
crop = crop.resize((w, h), Image.LANCZOS)
x0, y0 = W - w + 20, 112
cv = np.tile(BG, (H, W, 1))
cv[y0:y0 + h, x0:x0 + w] = np.array(crop, dtype=float)[: H - y0, : W - x0][: min(h, H - y0), : min(w, W - x0 + 0)]
# dark mask: fades the photo into the background on the left, top and bottom, and darkens the busy hall ceiling
ys, xs = np.mgrid[0:H, 0:W]
a = np.zeros((H, W))
a = np.maximum(a, np.clip((x0 + 190 - xs) / 170, 0, 1))
a = np.maximum(a, np.clip((y0 + 150 - ys) / 170, 0, 1) * 0.92)
a = np.maximum(a, np.clip((ys - (y0 + h - 90)) / 90, 0, 1))
a = np.maximum(a, (ys < y0) * 1.0)
a = np.maximum(a, (xs < x0) * 1.0)
cv = cv * (1 - a[..., None]) + BG * a[..., None]
img = Image.fromarray(cv.clip(0, 255).astype('uint8'))
d = ImageDraw.Draw(img)
def line(xy, s, size, col, stroke):
    f = ImageFont.truetype(FONT, size)
    sh = Image.new('L', img.size, 0); ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=200, stroke_width=stroke, stroke_fill=200)
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img.paste((0, 0, 0), mask=sh)
    d.text(xy, s, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
if mode == 'A':
    line((54, 18), 'NO CAB.', 150, (255, 255, 255), 5)
    line((54, 178), 'NO DRIVER.', 150, (255, 209, 0), 5)
else:
    line((54, 18), '7 MACHINES.', 150, (255, 255, 255), 5)
    line((58, 598), 'SHANGHAI, NOV 2026', 64, (255, 209, 0), 4)
img.save(out, quality=93)
img.resize((168, 94), Image.LANCZOS).save(out.replace('.jpg', '_168px.png'))
