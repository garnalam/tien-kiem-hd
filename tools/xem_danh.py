"""Phim xem thử: ra đòn J, JJ, JJJ với vũ khí mới trong tay, qua 6 bậc, trên nền bản đồ thật, đúng cỡ người trong game (vẽ đúng phép tính của game).
python tools/xem_danh.py gif <ra.gif> | khung <ra.png> <số khung,…>"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import lap_tay as L, do_vu_khi as dv, xem_vu_khi as xv
CANH = [['kim_kiem_nam', 'kim_kiem', 'kim_giao', 'moc_gay_nam', 'moc_gay', 'kim_giao_nu'], ['thuy_quat_nam', 'thuy_quat', 'hoa_tieu4_nam', 'thuy_truong', 'thuy_truong_nu', 'hoa_tieu4'], ['hoa_dai_dao', 'hoa_dai_dao_nu', 'tho_riu', 'tho_dan_nam', 'tho_dan_nu', 'tho_riu_nu']]
OX, OY, COT = 340, 262, 3; TREN = 86; W, H = OX * COT, OY * 2 + 56 + TREN; NHIP = 21      # mỗi đòn 21 nhịp
def nguoi(ng):
    k = 2 * xv.CO.get(ng, 1.); G = L.mau(ng); R = L.thay(ng, 'combo'); A, cw, ch, cot = dv.tam(ng, 'combo'); O = []; goc = {}
    for bac, r in zip(range(1, 7), (0, 1, 2, 3, 4, 5)):
        F0 = A[r * ch:r * ch + ch, :cw]; ys, xs = np.nonzero(F0[..., 3] > 127); goc = (cw / 2, ys.max()); K = []; n = max(q for q in range(cot) if (A[r * ch:r * ch + ch, q * cw:q * cw + cw, 3] > 127).any()) + 1; nho = {}
        for t in range(NHIP):
            q = min(n - 1, t)
            if q not in nho:
                F = A[r * ch:r * ch + ch, q * cw:q * cw + cw]; p = R[r][q]; m = None if p is None else L.tach(F, p, G); X = F if m is None else L.ve(F, m, L.the(p, G), ng, G, bac)[1]; d = max(cw, ch); V = np.zeros((d, d, 4), np.uint8); V[:ch, :cw] = X; f = xv.phong(Image.fromarray(V), round(d * k)); s = f.width / d; nho[q] = (f, round(goc[0] * s), round(goc[1] * s))
            K.append(nho[q])
        O += K
    return O
def dung():
    from concurrent.futures import ProcessPoolExecutor; from phac_riu_nu_map import nen_map
    ds = [x for c in CANH for x in c]
    with ProcessPoolExecutor(7) as ex: M = dict(zip(ds, ex.map(nguoi, ds)))
    N = nen_map().convert('RGBA'); s = max((xv.W) / N.width, xv.H / N.height, 1); N = N.resize((int(N.width * s + .9), int(N.height * s + .9)), 0).crop((470, 312, 860, 585)); B = Image.new('RGBA', (W, H))
    for y in range(3):
        for x in range(3): n = ImageOps.mirror(N) if x % 2 else N; B.paste(ImageOps.flip(n) if y % 2 else n, (x * 390, y * 273))
    B.alpha_composite(Image.new('RGBA', B.size, (18, 22, 30, 70))); d = Image.new('RGBA', B.size); q = ImageDraw.Draw(d); cho = [(i % COT * OX + OX // 2, i // COT * OY + OY + TREN) for i in range(6)]
    for x, y in cho: q.ellipse((x - 34, y - 9, x + 34, y + 9), fill=(14, 18, 28, 110))
    B.alpha_composite(d); F = ImageFont.truetype(__import__('mu_dong').PHONG, 24); R = []
    for c in CANH:
        for j in range(NHIP * 6):
            P = B.copy()
            for (x, y), ng in zip(cho, c): f, gx, gy = M[ng][j]; X, Y = x - gx, y - gy; P.alpha_composite(f, (max(0, X), max(0, Y)), (max(0, -X), max(0, -Y)))
            b = j // NHIP + 1; ImageDraw.Draw(P).text((W // 2, 20), f'Vũ khí bậc {b}: {xv.BAC[b]}', font=F, fill=(255, 236, 170), anchor='mm', stroke_width=2, stroke_fill=(30, 22, 30)); R.append(P.convert('RGB'))
    return R
def gif(ra, ms=70):
    R = dung(); m_ = Image.new('RGB', (W * 3, H * 6)); [m_.paste(R[int(i * (len(R) - 1) / 17)], (i % 3 * W, i // 3 * H)) for i in range(18)]; pal = m_.quantize(255, method=0, kmeans=1, dither=0); Q = [np.asarray(r.quantize(palette=pal, dither=0)).copy() for r in R]; I = []
    for a in [Q[0]] + [np.where(b == a, 255, b).astype(np.uint8) for a, b in zip(Q, Q[1:])]: x = Image.fromarray(a); x.putpalette((pal.getpalette() + [0] * 768)[:768]); I.append(x)
    I[0].save(ra, save_all=True, append_images=I[1:], duration=int(ms), loop=0, optimize=False, transparency=255, disposal=1); print(ra, len(I), os.path.getsize(ra) // 1024, 'KB')
def khung(ra, ds):
    R = dung(); ds = [int(x) for x in ds.split(',')]; T = Image.new('RGB', (W * 2, -(-len(ds) // 2) * H)); [T.paste(R[k], (i % 2 * W, i // 2 * H)) for i, k in enumerate(ds)]; T.save(ra); print(len(R), T.size)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
