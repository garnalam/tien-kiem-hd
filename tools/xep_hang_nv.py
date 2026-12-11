"""Anh xep hang tat ca nhan vat choi duoc (dung, nhin xuong) theo ti le CO_NGUOI de soat chieu cao dong nhat.
   python tools/xep_hang_nv.py ra.png ten=co ...   (ten=co: thu ti le moi, khong sua nhan_vat.gd)"""
import re, sys
from PIL import Image, ImageDraw
g = open('nhan_vat/nhan_vat.gd', encoding='utf-8').read()
ten = re.findall(r'^\t"(\w+)": \["res://nhan_vat/', g, re.M)
co = {k: float(v) for k, v in re.findall(r'"(\w+)": ([0-9.]+)', g[g.index('const CO_NGUOI'):g.index('var co_nguoi')])}
ra = sys.argv[1]
for a in sys.argv[2:]:
    k, v = a.split('='); co[k] = float(v)
    if k not in ten: ten.append(k)
ten = [t for t in ten if t not in ('goc', 'bach_y', 'nu_024')]
S = 3; W = 90 * S; H = 150 * S
o = Image.new('RGBA', (W * len(ten), H), (64, 78, 60, 255)); d = ImageDraw.Draw(o)
for i, t in enumerate(ten):
    im = Image.open(f'nhan_vat/{t}_di_chuyen.png').convert('RGBA'); c = im.height // 9
    f = im.crop((0, c, c, 2 * c)); k = co.get(t, 1.0) * S
    f = f.resize((round(c * k), round(c * k)), Image.NEAREST)
    cx, cy = c / 2 * k, (c / 2 + 32) * k            # chan cach tam o 32 px
    o.alpha_composite(f, (round(i * W + W / 2 - cx), round(H - 20 - cy)))
    d.text((i * W + 4, 4), f'{t}\n{co.get(t, 1.0)}', fill='white')
d.line((0, H - 20, o.width, H - 20), fill='black')
for y in range(0, H, 10 * S): d.line((0, y, 6, y), fill='white')
o.save(ra); print(ra, o.size)
