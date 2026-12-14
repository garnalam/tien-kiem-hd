"""Chep do man tieu de vao game: ui/tieu_de/ (nen, mat na gio, logo, canh hoa) va ui/bo_khung/ (nut 4 trang thai cung co)."""
import os
from PIL import Image
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T, K = G + '/ui/tieu_de/', G + '/ui/bo_khung/'
os.makedirs(T, exist_ok=True); os.makedirs(K, exist_ok=True)
nen = Image.open(G + '/gen_ai/dau_vao/ui/nen_tieu_de_sua.png').convert('RGB'); nen.save(T + 'nen.png')
# mat na canh gan: bo phan nui/canh xa bi tach lan (chi giu mau hong cua hoa trong 2 o do)
mn = Image.open(G + '/gen_ai/ui/tieu_de/mat_na_gan.png').convert('L'); px, pn = mn.load(), nen.load()
for (x0, y0, x1, y1) in [(40, 150, 540, 300), (0, 520, 520, 690)]:
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b = pn[x, y]
            if not (r > g + 25 and r > 120): px[x, y] = 0
mn.save(T + 'mat_na_gan.png')
Image.open(G + '/gen_ai/ui/tieu_de/logo_sim.png').save(T + 'logo.png')
# canh hoa: tach 4 canh roi
h = Image.open(G + '/gen_ai/ui/tieu_de/canh_hoa_goc.png'); a = h.getchannel('A')
for i, (x0, y0) in enumerate([(0, 0), (32, 0), (0, 32), (32, 32)]):
    c = h.crop((x0, y0, x0 + 32, y0 + 32)); b = c.getbbox(); c.crop(b).save(T + f'canh_hoa_{i}.png')
# nut: cat sat hinh roi dat giua o chung
E = G + '/gen_ai/ui/bo_khung/kit1/bo_khung_1/elements/'
ds = {n: Image.open(E + f'nut/{n}.png') for n in ['nut', 'hover', 'pressed', 'disabled']}
ds = {n: im.crop(im.getbbox()) for n, im in ds.items()}
W = max(i.width for i in ds.values()); H = max(i.height for i in ds.values())
for n, im in ds.items():
    o = Image.new('RGBA', (W, H)); o.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2)); o.save(K + f'nut_{n}.png')
for n in ['khung_lon', 'khung_nho', 'chu_thich', 'o_tron', 'o_chieu', 'thanh_mau', 'thanh_noi_luc', 'thanh_kiem_khi', 'thanh_kinh_nghiem', 'bang_cuon', 'gach_ngang']:
    im = Image.open(E + n + '.png'); im.crop(im.getbbox()).save(K + n + '.png')
print('nut', W, H, {n: i.size for n, i in ds.items()})
