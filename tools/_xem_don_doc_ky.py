"""Mọi khung của 6 đòn lên / xuống một người, viền đỏ = khung trúng. py -X utf8 tools/_xem_don_doc_ky.py <ra.png> <nv> [nv2]"""
import re, sys
from PIL import Image, ImageDraw
L = []
for n in sys.argv[2:]:
    s = open(f'chien_dau/{n}_combo.gd', encoding='utf8').read(); im = Image.open(f'chien_dau/{n}_combo.png').convert('RGBA'); w = im.width // int(re.search(r'COT := (\d+)', s)[1]); le = int((re.search(r'O_LECH := (-?\d+)', s) or [0, 0])[1])
    tr = [int(x) for x in re.findall(r'trung = (\d+)', s)]; g = [len(x.split(',')) for x in re.findall(r'gio = \[([^\]]*)\]', s)]
    for j in range(3, 9): L.append((n, j, g[j], tr[j], im, w, w // 2 + 37 + le))
C = 150; W = Image.new('RGB', (17 * C, len(L) * C), (90, 120, 110)); D = ImageDraw.Draw(W)
for y, (n, j, g, t, im, w, chan) in enumerate(L):
    for k in range(g):
        o = im.crop((k * w + w // 2 - C // 2, j * w + chan - 118, k * w + w // 2 + C // 2, j * w + chan + 32)); W.paste(o, (k * C, y * C), o)
        if k == t: D.rectangle((k * C + 1, y * C + 1, k * C + C - 2, y * C + C - 2), outline=(230, 60, 50))
    D.text((3, y * C + 2), f'{n} {"XUONG" if j < 6 else "LEN"} {"J" * (j % 3 + 1)}', fill=(255, 255, 0))
W.save(sys.argv[1])
