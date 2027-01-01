"""Phim xem thử 20 người đổi vũ khí qua 6 bậc, ghép đúng như game ghép (trang_bi/), trên nền bản đồ thật, đúng cỡ người trong game.
python tools/xem_vu_khi.py gif <ra.gif> | khung <ra.png> <số khung,…>"""
import sys, os, re, numpy as np; sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import do_vao_game as g
O = 144; CO = {k: float(v) for k, v in re.findall(r'"(\w+)": ([\d.]+)', re.search(r'const CO_NGUOI := \{(.*?)\n\}', open('nhan_vat/nhan_vat.gd', encoding='utf8').read(), re.S)[1])}
OX, OY, COT, HANG = 172, 176, 5, 4; W, H = OX * COT + 44, OY * HANG + 34
# (câu ghi, áo, mũ, vũ khí, hàng hình, lật, số khung)
BAC = ['', 'Ngân', 'Cương', 'Lân', 'Vũ', 'Vân', 'Liên']
def lop(i): return [(f'Vũ khí bậc {b}: {BAC[b]}', b, b, b, r, 0, n) for b in range(1, 7) for r, n in ((12, 10), (3, 8), (5, 8))]
def _ten():
    s = open('ui/chon_nv/chon_nv.gd', encoding='utf8').read(); return s
def phong(f, n):      # phóng số lẻ mà nét vẫn đều: phóng nguyên 8 lần rồi lấy trung bình, đúng như game làm mịn mép điểm ảnh
    a = np.asarray(f).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; a = Image.fromarray(a.round().astype(np.uint8), 'RGBA').resize((f.width * 8, f.height * 8), 0); L = [np.asarray(x.resize((n, n), Image.BOX)).astype(np.float32) for x in a.split()]; r = np.dstack(L); r[..., :3] *= 255 / np.maximum(r[..., 3:], 1); return Image.fromarray(np.clip(r, 0, 255).round().astype(np.uint8), 'RGBA')
def nguoi(a):
    i, ng = a; k = 2 * CO.get(ng, 1.); R = []; nho = {}
    for _, ao, mu, vk, r, lat, n in lop(i):
        if (ao, mu, vk) not in nho: nho[ao, mu, vk] = g.mac_thu(ng, ao, mu, vk)
        for c in range(n):
            f = Image.fromarray(nho[ao, mu, vk][r * O:r * O + O, (c % (8 if r in (6, 7, 8, 11, 14) else 16)) * O:(c % (8 if r in (6, 7, 8, 11, 14) else 16)) * O + O]); f = ImageOps.mirror(f) if lat else f; R.append(phong(f, round(O * k)))
    return R
def dung():
    from concurrent.futures import ProcessPoolExecutor; from phac_riu_nu_map import nen_map
    with ProcessPoolExecutor(8) as ex: L = list(ex.map(nguoi, enumerate(g.HET)))
    N = nen_map().convert('RGBA'); s = max(W / N.width, H / N.height, 1); N = N.resize((int(N.width * s + .9), int(N.height * s + .9)), 0).crop((470, 312, 860, 585)); B = Image.new('RGBA', (W, H))      # khoảng sân gạch trống, soi gương cho đủ rộng
    for y in range(3):
        for x in range(3): n = ImageOps.mirror(N) if x % 2 else N; B.paste(ImageOps.flip(n) if y % 2 else n, (x * 390, y * 273))
    bg = Image.new('RGBA', B.size, (18, 22, 30, 70)); B.alpha_composite(bg); d = Image.new('RGBA', B.size); q = ImageDraw.Draw(d)
    for i in range(20): x, y = i % COT * OX + OX // 2 + 16, i // COT * OY + OY - 8 + 30; q.ellipse((x - 30, y - 8, x + 30, y + 8), fill=(14, 18, 28, 110))
    B.alpha_composite(d); F = ImageFont.truetype([p for p in (__import__('mu_dong').PHONG,) if os.path.exists(p)][0], 24); chu = [t for t, *_, n in lop(0) for _ in range(n)]; R = []
    for j in range(len(chu)):
        P = B.copy()
        for i, l in enumerate(L): f = l[j]; k = f.width / O; x, y = round(i % COT * OX + OX // 2 + 16 - 72 * k), round(i // COT * OY + OY - 8 + 30 - 104 * k); P.alpha_composite(f, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
        q = ImageDraw.Draw(P); q.text((W // 2, 18), chu[j], font=F, fill=(255, 236, 170), anchor='mm', stroke_width=2, stroke_fill=(30, 22, 30)); R.append(P.convert('RGB'))
    return R
def gif(ra):
    R = dung(); m_ = Image.new('RGB', (W * 3, H * 3)); [m_.paste(R[int(i * (len(R) - 1) / 8)], (i % 3 * W, i // 3 * H)) for i in range(9)]; pal = m_.quantize(255, method=0, kmeans=1, dither=0); Q = [np.asarray(r.quantize(palette=pal, dither=0)).copy() for r in R]; I = []
    for a in [Q[0]] + [np.where(b == a, 255, b).astype(np.uint8) for a, b in zip(Q, Q[1:])]: x = Image.fromarray(a); x.putpalette((pal.getpalette() + [0] * 768)[:768]); I.append(x)
    I[0].save(ra, save_all=True, append_images=I[1:], duration=80, loop=0, optimize=False, transparency=255, disposal=1); print(ra, len(I), os.path.getsize(ra) // 1024, 'KB')
def khung(ra, ds):
    R = dung(); ds = [int(x) for x in ds.split(',')]; T = Image.new('RGB', (W * len(ds), H)); [T.paste(R[k], (i * W, 0)) for i, k in enumerate(ds)]; T.save(ra)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
