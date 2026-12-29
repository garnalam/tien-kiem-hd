"""Ảnh động đòn thường 8 hướng từ chính tấm hình của game. py -X utf8 tools/don_cheo_gif.py <nv> <ra.gif>"""
import re, sys
from PIL import Image, ImageDraw, ImageFont
nv, ra = sys.argv[1:3]
def doc(p):
    s = open(p, encoding='utf8').read(); c = int(re.search(r'const COT := (\d+)', s).group(1)); h = int(re.search(r'const HANG := (\d+)', s).group(1))
    return c, h, [[float(x) for x in g.split(',')] for g in re.findall(r'gio = \[([^\]]*)\]', s)], [int(x) for x in re.findall(r'trung = (\d+)', s)]
B = {}
for t in ('combo', 'combo_cheo'):
    c, h, g, tr = doc(f'chien_dau/{nv}_{t}.gd'); im = Image.open(f'chien_dau/{nv}_{t}.png').convert('RGBA'); B[t] = (im, im.width // c, g, tr, int((re.search(r'O_LECH := (-?\d+)', open(f'chien_dau/{nv}_{t}.gd', encoding='utf8').read()) or [0, 0])[1]))
O = [(-1, -1), (0, -1), (1, -1), (-1, 0), None, (1, 0), (-1, 1), (0, 1), (1, 1)]; TEN = ['chéo lên trái', 'lên', 'chéo lên phải', 'trái', '', 'phải', 'chéo xuống trái', 'xuống', 'chéo xuống phải']
C, Y, K, BUOC = 176, 136, 2, 0.05; F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12)
def chuoi(d):
    """[(khung, giây)] của J-JJ-JJJ nối nhau: đòn sau cắt đòn trước sau khung trúng 2 khung như lúc bấm liên tục."""
    x, y = d; cheo = x and y; t = 'combo_cheo' if cheo else 'combo'; im, w, g, tr, le = B[t]; goc = (0 if y > 0 else 5) if cheo else {(-1, 0): 0, (1, 0): 0, (0, 1): 3, (0, -1): 6}[d]; r = []
    for don in range(3):
        j = goc + don; n = len(g[j]) if don == 2 else min(tr[j] + 4, len(g[j]))
        for k in range(n):
            o = im.crop((k * w, j * w, k * w + w, j * w + w)); o = o.transpose(0) if x > 0 else o
            t0 = Image.new('RGBA', (C, C)); t0.paste(o, (C // 2 - w // 2, Y - w // 2 - 37 - le)); r.append((t0, g[j][k]))
    return r
S = [chuoi(d) if d else None for d in O]; tong = max(sum(t for _, t in s) for s in S if s) + 0.35; L = []
for f in range(int(tong / BUOC)):
    W = Image.new('RGB', (C * 3, C * 3), (112, 132, 122)); D = ImageDraw.Draw(W)
    for i, s in enumerate(S):
        x, y = i % 3 * C, i // 3 * C
        if not s: continue
        t = f * BUOC; im = s[-1][0]
        for a, g in s:
            if t < g: im = a; break
            t -= g
        D.ellipse((x + C // 2 - 22, y + Y - 6, x + C // 2 + 22, y + Y + 6), fill=(88, 106, 98)); W.paste(im, (x, y), im); D.text((x + 4, y + C - 15), TEN[i], font=F, fill=(255, 240, 190))
    L.append(W.resize((W.width * K, W.height * K), 0))
q = [x.quantize(128, dither=0) for x in L]; q[0].save(ra, save_all=True, append_images=q[1:], duration=int(BUOC * 1000), loop=0); L[int(0.25 / BUOC)].save(ra.replace('.gif', '_1.png')); L[len(L) // 2].save(ra.replace('.gif', '_2.png')); print(ra, len(L), L[0].size)
