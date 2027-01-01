"""Hồn lính cổ, quái Phế Tích Cổ Quốc (31/12/2026).   py -X utf8 tools/quai_phe_tich_co_quoc.py [ảnh xem thử]   (ở thư mục project)
   Hình PixelLab gen_ai/ban_do/hoa/phe_tich_co_quoc/quai/hl_<di|danh|nga>_<khung>.png (168x168, quay mặt sang phải). Giáp sắt đổi thành đồng cũ bạc cát, mặt chỉ còn bóng tối với đốm mắt hổ phách, chân nhòa thành cát.
   -> chien_dau/hon_linh_co.png (+_khoi): ô 120x84, chân ở hàng 79. 33 cột: đứng 0-3, đi 4-11, hạ giáo rút về 12-14, đâm 15-19, trúng đòn 20, tan thành cát 21-28, đống cát úp mũ sắt -> dựng dậy thành người 29-32."""
import sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, 'tools')
from nhan_vat_kho import luu, khoi
from quai_vach_day_leo import thu, bang
Q = 'gen_ai/ban_do/hoa/phe_tich_co_quoc/quai/hl_'; K = .54; CW, CH, CHAN, TAM = 120, 84, 79, 50
lum = lambda a: a[..., :3] @ np.array([.3, .59, .11])
DONG = np.array([(38, 26, 28), (74, 52, 42), (118, 86, 58), (162, 124, 78), (206, 168, 108), (244, 216, 158)], float); DO = np.array([(44, 16, 22), (84, 28, 30), (128, 44, 38), (166, 66, 50), (198, 98, 70)], float); CAT = np.array([(176, 120, 74), (214, 156, 92), (242, 192, 118), (255, 224, 158)], float)
def doc(t):
    a = np.array(Image.open(Q + t + '.png').convert('RGBA')).astype(float); a[a[..., 3] < 128] = 0; r, g, b = a[..., 0], a[..., 1], a[..., 2]; al = a[..., 3] > 0; l = lum(a); a[al & (b > 170) & (g > 150) & (r < 90)] = 0      # vệt xanh lạc màu của máy vẽ
    al = a[..., 3] > 0; H = np.flatnonzero(al.any(1)); y0 = H[0]; yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; o = a.copy()
    sat = al & (np.abs(r - b) < 62) & (b > r * .86) & (l > 16); o[sat, :3] = DONG[np.digitize(l, (26, 52, 84, 124, 176))][sat]
    do = al & (r > 90) & (r > g * 2.1) & (r > b * 1.8); o[do, :3] = DO[np.digitize(l, (34, 56, 76, 96))][do]
    da = al & (r > 176) & (g > r * .56) & (g < r * .86) & (b > r * .42) & (b < r * .74) & (yy < y0 + 62); da = nd.binary_opening(da) | da & nd.binary_dilation(nd.binary_opening(da)); o[da, :3] = (26, 16, 22)      # da mặt, da tay thành bóng tối
    lb, n = nd.label(da)
    if n:
        k = max(range(1, n + 1), key=lambda i: (lb == i).sum() - 3 * abs(np.nonzero(lb == i)[0].mean() - y0 - 34)); ys, xs = np.nonzero(lb == k)
        if len(ys) > 8: ey, ex = round(ys.mean()) - 1, xs.max() - 3; o[ey:ey + 3, ex - 2:ex + 2] = (255, 176, 60, 255); o[ey + 1, ex - 1:ex + 1] = (255, 240, 176, 255)
    return o
def day(a): return int(np.flatnonzero((a[..., 3] > 0).sum(1) > 4)[-1])
def mong_chan(a, muc=1., hat=0):                                                             # cẳng chân nhòa vào cát xoáy
    g = np.random.default_rng(hat); o = a.copy(); y1 = day(a); yy = np.mgrid[0:a.shape[0], 0:a.shape[1]][0]; nz = nd.gaussian_filter(g.random(a.shape[:2]), 1.1); nz = (nz - nz.min()) / np.ptp(nz); t = np.clip((yy - (y1 - 30)) / 30, 0, 1) * muc; al = o[..., 3] > 0
    v = al & (nz < t * .95); o[v, :3] = CAT[np.clip((lum(o) / 60).astype(int), 0, 3)][v]; v = al & (nz < t * .34); o[v] = 0; return o
def f(a, tam=84, dx=0, dy=0, y=None): return thu(a, K, CW, CH, (tam, y if y is not None else day(a)), (TAM + dx, CHAN - dy))
def dong(a, b, hat, mu=None):                                                                # đống cát nửa bề rộng b, cao h, úp mũ
    h = max(1, b * .34); y, x = np.mgrid[0:CH, 0:CW]; t = (x - TAM + 2) / b; m = (np.abs(t) < 1) & (y <= CHAN) & (CHAN - y < h * np.sqrt(np.clip(1 - t ** 2, 0, 1)) * (.86 + .14 * np.sin(x * .7 + hat))); c = CAT[np.where(t < -.35, 0, np.where(t < .2, 1, 2))]; o = np.array(a); o[m, :3] = c[m]; o[m, 3] = 255; top = m & ~np.roll(m, 1, 0); o[top, :3] = CAT[3]; return o
def tan(a, p, hat=5, mu=None):                                                               # p: 0 còn nguyên .. 1 thành đống cát
    im = np.array(a); g = np.random.default_rng(hat); nz = nd.gaussian_filter(g.random((CH, CW)), 1.0); nz = (nz - nz.min()) / np.ptp(nz); yy, xx = np.mgrid[0:CH, 0:CW]; al = im[..., 3] > 0; T = nz * .55 + .45 * np.clip((CHAN - yy) / 62, 0, 1)      # chân tan trước, mũ tan sau
    o = im.copy(); v = al & (T < p + .16); o[v, :3] = CAT[np.clip((lum(im) / 62).astype(int), 0, 3)][v]; v = al & (T < p); o[v] = 0
    if p < 1: lun = round(p * 26); o = np.concatenate([np.zeros((lun, CW, 4), np.uint8), o[:CH - lun]]) if lun else o
    o[CHAN + 1:] = 0; o = dong(o, 6 + 17 * min(1, p * 1.25), hat) if p > .06 else o
    for _ in range(round(46 * math.sin(math.pi * min(1, p)))): x, y = TAM + g.normal(-3, 13), CHAN - g.uniform(2, 58 * (1 - p * .5)); o[int(y):int(y) + (1 if g.random() < .6 else 2), int(x):int(x) + (2 if g.random() < .5 else 1)] = (*CAT[g.integers(1, 4)], 255)
    if mu is not None and p > .72: w, h = mu.size; q = np.array(mu); s = q[..., 3] > 0; Y, X = CHAN - 6 - h + 2, TAM - w // 2 - 2; o[Y:Y + h, X:X + w][s] = q[s]
    return Image.fromarray(o.clip(0, 255).astype(np.uint8))
def lun_(a, hong, n): o = a.copy(); o[n:hong] = a[:hong - n]; o[:n] = 0; return o
def lam():
    g0 = doc('di_1'); di = [mong_chan(doc(f'di_{i}'), 1, i) for i in range(1, 9)]; d = [doc(f'danh_{i}') for i in range(9)]; ng = [doc(f'nga_{i}') for i in range(9)]; y = 142; G = [mong_chan(g0, 1, i) for i in range(4)]; D = [mong_chan(q, 1, 9 + i) for i, q in enumerate(d)]
    dung = [f(G[0]), f(lun_(G[1], 110, 1)), f(lun_(G[2], 110, 2)), f(lun_(G[3], 110, 1))]; goc = f(g0)
    a = np.array(goc); ys, xs = np.nonzero(a[..., 3]); y0 = ys.min(); q = a[:, :TAM + 6].copy(); r = np.nonzero(q[..., 3].any(1))[0][0]; mu = Image.fromarray(q[r:r + 13]); mu = mu.crop(mu.getbbox())
    def dam(i, dx, vet=0):
        h = np.array(f(D[i], 84, dx)); s = h[..., 3] > 0; x1 = np.flatnonzero(s.any(0))[-1]; y1 = int(np.median(np.nonzero(s[:, x1 - 2])[0]))
        for k in range(vet):
            for e, w in ((-3, 1), (3, 1), (-5, 2)): X = x1 - 5 - k * 2; (0 <= X < CW and h[y1 + e, X, 3] == 0 and (k * 7 + e) % 9 < 7 - k * .12) and h.__setitem__((slice(y1 + e, y1 + e + 1), slice(X, X + 2)), (*CAT[3 if k < 12 else 2], 255))
        return Image.fromarray(h)
    A = [f(D[2], 84, -2), dam(3, -8), dam(4, -13)]; B = [dam(5, 10, 22), dam(5, 12, 10), dam(4, 6), f(D[2], 84, 1), f(D[1])]; trung = f(mong_chan(ng[3], 1, 3), 88, -3); quy = f(mong_chan(ng[4], 1, 4), 88, -4)
    nga = [trung, tan(trung, .16, 5, mu), tan(quy, .34, 6, mu), tan(quy, .52, 7, mu), tan(quy, .70, 8, mu), tan(goc, .84, 9, mu), tan(goc, 1.0, 9, mu), tan(goc, 1.0, 9, mu)]
    day_ = [tan(goc, 1.0, 9, mu), tan(goc, .74, 12, mu), tan(goc, .40, 13), tan(goc, .12, 14)]
    return dung + [f(q) for q in di] + A + B + [trung] + nga + day_
if __name__ == '__main__':
    F = lam(); assert len(F) == 33; W = bang(F, CW, CH); luu(W, 'chien_dau/hon_linh_co.png'); khoi(W, 'chien_dau/hon_linh_co_khoi.png'); print(len(F), W.size)
    if len(sys.argv) > 1:
        T = Image.new('RGB', (11 * CW, 3 * CH), (206, 176, 158)); [T.paste(q, (i % 11 * CW, i // 11 * CH), q) for i, q in enumerate(F)]; T.resize((T.width * 2 * 1 // 1, T.height * 2), 0).crop((0, 0, 2 * T.width, 2 * T.height)).save(sys.argv[1])
