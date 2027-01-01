"""Quái Cồn Cát Hát (31/12/2026).   py -X utf8 tools/quai_con_cat_hat.py [ảnh xem thử]   (ở thư mục project)
   -> chien_dau/sau_cat.png (+_khoi): vẽ bằng tay trong tệp này. 29 cột, ô 118x92, chân ở hàng 85: đứng 0-3, đi 4-11, lấy đà 12-14, táp 14-19, trúng đòn 20, gục 21-28.
   -> chien_dau/dai_bang.png: chim_ung.png phóng 1.25 lần, lông vàng đồng, đầu trắng ngà. Ô 130x110, cột như chim_ung.
   -> chien_dau/dau_linh_cuop.png: cuop.png phóng 1.4 lần, áo choàng đỏ thẫm, khăn vàng đất, vệt đao cam. Ô 138x107, cột như cuop."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
CW, CH, CHAN = 118, 92, 85
BANG = np.array([(58, 30, 26), (98, 54, 38), (142, 84, 50), (184, 118, 66), (216, 156, 90), (244, 200, 130)], float); BUNG = np.array([(84, 42, 38), (132, 74, 60), (176, 112, 86), (208, 148, 114), (232, 182, 144), (250, 214, 178)], float)
def sau(P, mo=0., ut=1., cat_=1.):                                                           # P: điểm sống lưng từ gốc tới đầu (px ô); mo: há miệng 0..1; ut: độ mập; cat_: ụ cát quanh gốc
    P = np.array(P, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); from scipy.interpolate import CubicSpline; f = CubicSpline(s, P); L = s[-1]; u = np.arange(0, L, .5); q, t = f(u), f(u, 1); t /= np.linalg.norm(t, axis=1, keepdims=True)
    y, x = np.mgrid[0:CH, 0:CW] + .5; a = np.zeros((CH, CW, 4)); r_ = ut * (13.4 - 3.6 * np.sin(np.clip(u / L, 0, 1) * 2.6) + 1.2 * np.clip((u - L + 12) / 12, 0, 1))
    for i, ((px, py), (tx, ty), r) in enumerate(zip(q, t, r_)):
        khoang = (u[i] % 9.) / 9.; r2 = r * (1.0 - .15 * (khoang < .2) + .05 * math.sin(khoang * math.pi)); dx, dy = x - px, y - py; d = np.hypot(dx, dy); m = d < r2
        if not m.any(): continue
        ngang = (dx * -ty + dy * tx) / r2                                                      # -1 lưng .. 1 bụng (bụng quay sang phải, phía người)
        nx, ny = dx / r2, dy / r2; nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1)); sg = .30 + .50 * nz + .34 * (-ny) - .16 * nx - (.46 if khoang < .2 else -.12 if .3 < khoang < .55 else 0); lv = np.clip((sg * 5.2).astype(int), 0, 5)
        bung = ngang * (1 if tx * 0 + 1 else 1) > .38; c = np.where(bung[..., None], BUNG[lv], BANG[lv]); a[m] = np.dstack([c, np.full((CH, CW), 255.)])[m]
    (hx, hy), (tx, ty), r = q[-1], t[-1], r_[-1]; cx, cy = hx + tx * r * .45, hy + ty * r * .45; e1 = (x - cx) * tx + (y - cy) * ty; e2 = -(x - cx) * ty + (y - cy) * tx; rm = r * (.74 + .20 * mo)
    m = (e1 / (rm * (.42 + .24 * mo))) ** 2 + (e2 / rm) ** 2 < 1; a[m] = (70, 18, 26, 255); m2 = (e1 / (rm * (.42 + .24 * mo) * .55)) ** 2 + (e2 / (rm * .58)) ** 2 < 1; a[m2] = (26, 8, 16, 255)
    for k in np.linspace(0, 2 * math.pi, 11)[:-1]:                                             # răng chụm vào trong
        bx, by = math.cos(k) * rm * (.42 + .24 * mo), math.sin(k) * rm
        for w in np.linspace(0, .40, 9): zx, zy = cx + (bx * tx - by * ty) * (1 - w), cy + (bx * ty + by * tx) * (1 - w); a[np.hypot(x - zx, y - zy) < 1.5 * (1 - w / .62) * .72 + .2] = (244, 222, 178, 255)
    for e in (-1, 1):                                                                         # hai ngàm khép mở
        for w in np.linspace(0, 1, 26): g = .55 + .75 * mo * w; ln = r * (.55 + 1.05 * w); zx = hx + tx * ln * math.cos(g * .7) - ty * e * (r * .92 + ln * .42 * mo * w - 5.2 * w * (1 - mo)); zy = hy + ty * ln * math.cos(g * .7) + tx * e * (r * .92 + ln * .42 * mo * w - 5.2 * w * (1 - mo)); k_ = np.hypot(x - zx, y - zy) < 2.8 * (1 - w) + .7; a[k_] = (*((110, 58, 40) if w < .55 else (228, 196, 150)), 255)
    for e, o in ((-.62, 5), (-.30, 8)): zx, zy = hx - tx * o * .6 - ty * e * r, hy - ty * o * .6 + tx * e * r; a[np.hypot(x - zx, y - zy) < 2.0] = (24, 10, 14, 255); a[np.hypot(x - zx - .4, y - zy + .5) < .8] = (255, 190, 80, 255)      # mắt nhỏ
    a[(y > CHAN)] = 0; al = a[..., 3] > 0; v = al & ~nd.binary_erosion(al); a[v, :3] = a[v, :3] * .42
    if cat_:                                                                                  # ụ cát tung quanh gốc
        bx = P[0][0]; rn = np.random.default_rng(int(bx * 7) % 97); w_ = 25 * cat_; h_ = 10 * cat_; dy = (CHAN - y) / h_; m = (np.abs(x - bx) < w_) & (y <= CHAN + 2) & (dy < np.sqrt(np.clip(1 - ((x - bx) / w_) ** 2, 0, 1)) * (.88 + .12 * np.sin(x * .55 + bx)))
        t_ = (x - bx) / w_; c = np.where((t_ > .1)[..., None], np.array((240., 190, 122)), np.where((t_ > -.45)[..., None], np.array((222., 168, 104)), np.array((184., 128, 88)))); a[m, :3] = c[m]; a[m, 3] = 255; top = m & ~np.roll(m, 1, 0); a[top, :3] = (255, 220, 156)
        for _ in range(round(9 * cat_)): zx, zy = bx + rn.uniform(-1.15, 1.15) * w_, CHAN - rn.uniform(4, 17) * cat_; a[np.hypot(x - zx, y - zy) < rn.uniform(.6, 1.4)] = (236, 186, 118, 255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def cong(cao, nga, uon, x0=46):                                                               # đường sống lưng: vươn lên cao px, đầu ngả sang phải nga px, uốn chữ S uon
    return [(x0, CHAN + 5), (x0 - 7 - uon, CHAN - cao * .32), (x0 - 4 + uon * .8, CHAN - cao * .68), (x0 + nga * .45, CHAN - cao), (x0 + nga, CHAN - cao * .93)]
def bang_sau():
    K = []
    for i in range(4): p = i / 4 * 2 * math.pi; K.append(sau(cong(56 + 1.6 * math.sin(p), 18, 2.4 * math.cos(p)), .15 + .1 * math.sin(p)))
    for i in range(8): p = i / 8 * 2 * math.pi; K.append(sau(cong(47 + 6 * math.sin(p), 24 + 4 * math.cos(p), 5 * math.cos(p)), .2, 1., 1.12 + .08 * math.sin(2 * p)))
    for c, n, u, mo in ((58, 8, 5, .2), (62, -2, 9, .5), (62, -6, 11, .9)): K.append(sau(cong(c, n, u), mo))
    for c, n, u, mo in ((52, 34, -3, 1.), (34, 52, -5, 1.), (28, 54, -5, .1), (36, 42, -2, 0.), (50, 26, 1, .1)): K.append(sau(cong(c, n, u), mo, 1., 1.1))
    K.append(sau(cong(50, 2, 8), .8))
    for c, n, mo, ca in ((54, 12, .9, 1.), (48, 26, 1., 1.), (36, 40, .8, 1.05), (24, 46, .5, 1.1), (15, 44, .4, 1.15), (10, 40, .3, 1.2)): K.append(sau(cong(c, n, 2), mo, 1. if c > 20 else .84, ca))
    K += [sau([(46, CHAN + 24), (46, CHAN + 20), (47, CHAN + 17), (48, CHAN + 15)], 0, .5, q) for q in (1.1, .8)]; return ghep(K)
def ghep(K): w, h = K[0].size; o = Image.new('RGBA', (w * len(K), h)); [o.paste(k, (i * w, 0)) for i, k in enumerate(K)]; return o
def phong(im, w, k, w2, h2, chan, chan2):                                                     # phóng to từng ô k lần, giữ nét
    a = np.array(im).astype(float); n = im.width // w; S = 4; ds = []
    for i in range(n):
        o = a[:, i * w:(i + 1) * w]; al = o[..., 3] / 255; m4 = (1 / k / S, 0, w / 2 - w2 / 2 / k, 0, 1 / k / S, chan - chan2 / k); lay = lambda c: np.array(Image.fromarray(c.astype(np.float32)).transform((w2 * S, h2 * S), Image.AFFINE, m4, Image.NEAREST)).reshape(h2, S, w2, S).mean((1, 3))
        A = lay(al); q = np.stack([lay(o[..., c] * al) for c in range(3)], -1) / np.maximum(A, .05)[..., None]; q += (q - nd.gaussian_filter(q, (.8, .8, 0))) * .5; m = A > .5; v = m & ~nd.binary_erosion(m); q[v] *= .72; ds.append(Image.fromarray(np.dstack([q, m * 255.]).clip(0, 255).astype(np.uint8)))
    return ghep(ds)
def dai_bang():
    im = Image.open('chien_dau/chim_ung.png').convert('RGBA'); a = np.array(im).astype(float); al = a[..., 3] > 127; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); o = a[..., :3].copy(); vang = (r > 150) & (g > 95) & (b < 90); xam = al & ~vang & (l > 14)
    o[xam] = np.array([(44, 24, 22), (88, 50, 32), (134, 82, 44), (178, 116, 58), (212, 158, 88), (248, 226, 184)], float)[np.digitize(l, (30, 48, 68, 96, 140))][xam]; a[..., :3] = o; return phong(Image.fromarray(a.clip(0, 255).astype(np.uint8)), 104, 1.25, 130, 110, 78, 98)
def dau_linh():
    im = Image.open('chien_dau/cuop.png').convert('RGBA'); a = np.array(im).astype(float); w = 98; al = a[..., 3] > 127; r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a[..., :3] @ np.array([.3, .59, .11]); da = (r > 118) & (r > g * 1.32); lam = al & (b > r * 1.04) & (l > 60); vai = al & ~da & ~lam & (l > 14) & (l < 150); o = a[..., :3].copy()
    DO = np.array([(38, 12, 18), (78, 18, 26), (124, 26, 32), (164, 40, 40), (198, 66, 52), (226, 118, 84)], float)[np.digitize(l, (28, 44, 62, 84, 110))]; KH = np.array([(52, 30, 20), (98, 62, 30), (150, 100, 42), (196, 142, 62), (228, 180, 90), (250, 218, 140)], float)[np.digitize(l, (28, 44, 62, 84, 110))]; o[vai] = DO[vai]
    for i in range(im.width // w):                                                            # khăn đầu: 15 hàng trên cùng của người (tính từ da mặt lên)
        s_ = slice(i * w, (i + 1) * w); t = vai[:, s_]; hg = np.flatnonzero(t.sum(1) > 4)
        if len(hg): m = t.copy(); m[hg[0] + 12:] = False; o[:, s_][m] = KH[:, s_][m]
    c = np.stack([b * 1.06, g * .82, r * .42], -1); o[lam] = c[lam]; a[..., :3] = o; return phong(Image.fromarray(a.clip(0, 255).astype(np.uint8)), 98, 1.4, 138, 107, 72, 101)
if __name__ == '__main__':
    R = {'sau_cat': (bang_sau(), CW), 'dai_bang': (dai_bang(), 130), 'dau_linh_cuop': (dau_linh(), 138)}
    for t, (im, w) in R.items(): luu(im, f'chien_dau/{t}.png'); khoi(im, f'chien_dau/{t}_khoi.png'); print(t, im.size, im.width // w)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (10 * 138, 600), (236, 184, 116)); y = 0
        for t, ks in (('sau_cat', (0, 2, 4, 7, 9, 12, 13, 14, 15, 16)), ('sau_cat', (17, 18, 19, 20, 21, 23, 24, 25, 26, 28)), ('dai_bang', (0, 2, 4, 8, 10, 12, 14, 20, 26, 34)), ('dau_linh_cuop', (0, 2, 5, 8, 13, 16, 20, 23, 25, 28))):
            im, w = R[t]
            for i, k in enumerate(ks): q = im.crop((k * w, 0, k * w + w, im.height)); T.paste(q, (i * 138, y), q)
            y += im.height + 30
        T.save(sys.argv[1])
