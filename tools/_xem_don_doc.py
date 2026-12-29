"""Soát đòn thường hướng xuống / lên trong tấm hình của game: mỗi người 6 đòn (xuống J JJ JJJ, lên J JJ JJJ), mỗi đòn 3 khung quanh lúc trúng.
py -X utf8 tools/_xem_don_doc.py <ra>  -> <ra>0..4.png"""
import re, sys
from PIL import Image, ImageDraw
from _do_co_huong import N
C = 104
for t in range(5):
    W = Image.new('RGB', (18 * C, 4 * (C + 14)), (90, 120, 110)); D = ImageDraw.Draw(W)
    for i, n in enumerate(N[t * 4:t * 4 + 4]):
        s = open(f'chien_dau/{n}_combo.gd', encoding='utf8').read(); im = Image.open(f'chien_dau/{n}_combo.png').convert('RGBA'); w = im.width // int(re.search(r'COT := (\d+)', s)[1]); tr = [int(x) for x in re.findall(r'trung = (\d+)', s)]; g = [len(x.split(',')) for x in re.findall(r'gio = \[([^\]]*)\]', s)]
        le = int((re.search(r'O_LECH := (-?\d+)', s) or [0, 0])[1])
        for q, j in enumerate((3, 4, 5, 6, 7, 8)):
            for k in range(3):
                f = min(max(tr[j] - 1 + k * 1, 0), g[j] - 1); o = im.crop((f * w, j * w, f * w + w, j * w + w)); m = w // 2; r = 80; cy = m + 37 + le - 45
                o = o.crop((m - r, cy - r, m + r, cy + r)).resize((C, C), 0); X, Y = (q * 3 + k) * C, i * (C + 14); W.paste(o, (X, Y + 14), o)
            D.text((q * 3 * C + 2, Y), f'{n} {"xuong" if q < 3 else "len"} {"J" * (q % 3 + 1)}', fill=(255, 255, 0)); D.line((q * 3 * C, Y, q * 3 * C, Y + C + 14), fill=(200, 200, 200))
    W.save(f'{sys.argv[1]}{t}.png')
