# Bo mau ca koi cho ho Thien Co Cac (user 12/12): doi mau tu ca_chep.png (Kohaku goc, 8 khung), khong ve moi.
# Moi hang 1 giong koi duoc ua chuong: Kohaku, Sanke, Showa, Tancho, Ogon vang (Yamabuki), Ogon bach kim, Asagi, Chagoi.
# Chay: python -I tools/koi.py <goc du an>  -> canh/trung_chau/thien_co_cac/koi.png (8 cot x 8 hang)
import sys, colorsys
import numpy as np
from PIL import Image

G = sys.argv[1].rstrip('/') + '/'
SRC = np.array(Image.open(G + 'canh/trung_chau/hau_uyen/ca_chep.png').convert('RGBA')).astype(float)
FW = SRC.shape[1] // 8; FH = SRC.shape[0]
GIONG = ['kohaku', 'sanke', 'showa', 'tancho', 'yamabuki', 'bach_kim', 'asagi', 'chagoi']


def hsv(a):
    r, g, b = a[..., 0] / 255, a[..., 1] / 255, a[..., 2] / 255
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    return mx, (mx - mn) / np.maximum(mx, 1e-6)


def toa_do(fr):
    """toa do doc than ca: u tu dau (0) ve duoi (1), v ngang than (-1..1). Ca trong anh quay dau len phai ~45 do."""
    al = fr[..., 3] > 8; ys, xs = np.nonzero(al)
    ax = np.array([1., -1.]) / np.sqrt(2)                                          # huong dau: phai-len
    p = xs * ax[0] + ys * ax[1]; hd = p.max(); dl = max(p.max() - p.min(), 1)
    Y, X = np.mgrid[:fr.shape[0], :fr.shape[1]]
    u = (hd - (X * ax[0] + Y * ax[1])) / dl
    q = X * ax[1] * -1 + Y * ax[0] * 1                                             # truc vuong goc
    q0 = np.median(q[al & (u < .45)]) if (al & (u < .45)).any() else 0
    v = (q - q0) / 4.5
    return al, u, v


def dom(u, v, hat, sv=.25):
    """mang dom on dinh theo toa do than (khong nhay giua cac khung)"""
    s = np.zeros_like(u)
    for (cu, cv, r) in hat: s = np.maximum(s, 1 - ((u - cu) ** 2 + ((v - cv) * sv) ** 2) / r ** 2)
    return s > 0


def to_mau(fr, ten):
    o = fr.copy(); al, u, v = toa_do(fr)
    val, sat = hsv(fr)
    do = al & (sat > .35) & (fr[..., 0] > fr[..., 2] + 30)                         # dom do cam goc
    trang = al & ~do & (val > .55)
    toi = al & (val <= .55)                                                        # vien, vay toi
    sang = val[..., None]                                                          # giu do sang de con khoi
    than = al & (u < .78)                                                          # bo duoi khoi hoa van

    def son(mask, mau, k=1.0):
        c = np.array(mau, float); o[mask, :3] = np.clip(c * (0.55 + 0.5 * sang[mask] * k), 0, 255)

    DO = (222, 52, 30)
    if ten == 'kohaku':
        son(do, DO)
    elif ten == 'sanke':
        son(do, DO); son(than & trang & dom(u, v, [(.24, .9, .07), (.5, -1.0, .08), (.64, .7, .06), (.36, -.2, .05)], .11), (28, 26, 30))
    elif ten == 'showa':
        son(trang, (34, 32, 36)); son(do, DO)
        son(than & trang & dom(u, v, [(.08, 0, .07), (.45, 1.6, .08), (.66, -1.2, .06)]), (238, 234, 228))
    elif ten == 'tancho':
        son(do, (240, 236, 230)); son(al & dom(u, v, [(.11, 0, .07)], .1) & (val > .5), (226, 30, 34))
    elif ten == 'yamabuki':
        son(al & ~toi, (250, 196, 48)); son(toi, (150, 104, 24))
    elif ten == 'bach_kim':
        son(al & ~toi, (236, 240, 244)); son(toi, (140, 150, 160))
        o[al & (np.abs(v) < .5) & (u < .7), :3] = np.clip(o[al & (np.abs(v) < .5) & (u < .7), :3] + 14, 0, 255)   # anh kim tren lung
    elif ten == 'asagi':
        lung = al & (np.abs(v) < 1.1) & (u < .85)
        son(al & ~toi, (236, 118, 46)); son(lung, (112, 140, 168))
        net = lung & (((np.round(u * 40) + np.round(v * 3)) % 3) == 0)            # vay luoi
        o[net, :3] = o[net, :3] * .78
        son(toi, (60, 72, 88))
    elif ten == 'chagoi':
        son(al & ~toi, (158, 104, 58)); son(toi, (92, 58, 30))
    return o


rows = []
for ten in GIONG:
    fr = [to_mau(SRC[:, i * FW:(i + 1) * FW], ten) for i in range(8)]
    rows.append(np.concatenate(fr, 1))
out = np.concatenate(rows, 0).astype(np.uint8)
Image.fromarray(out).save(G + 'canh/trung_chau/thien_co_cac/koi.png')
print('koi', out.shape, GIONG)
