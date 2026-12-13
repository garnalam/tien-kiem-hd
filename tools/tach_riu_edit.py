"""Tach rieu moi tu anh edit_image (PixelLab ve lai ca than, lech mau toan bo) de gan len than Khong_vu_khi cu.
   Lay: phan rieu nam ngoai bong than cu (luoi + dau can), va doan can de len than theo truc luoi -> dau can
   (chi diem anh mau giong mau rieu o ngoai than). Ra rotations moi = than Khong_vu_khi + rieu (khong ve them).
   python tools/tach_riu_edit.py <thu muc edit> <thu muc Khong_vu_khi/rotations> <ra>"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage


def mo(p): return np.array(Image.open(p).convert('RGBA')).astype(int)


def can(e, k):
    """Anh edit ve lai nguoi lech vai diem anh: dich cho bong nguoi khop than cu nhat."""
    ka = k[..., 3] > 0; tot = None
    y1 = np.nonzero(ka)[0].max(); y0 = y1 - 22            # vung chan / vat ao: khong co rieu
    for dy in range(-6, 7):
        for dx in range(-14, 15):
            ea = np.roll(np.roll(e[..., 3] > 0, dy, 0), dx, 1)
            d = int((ka[y0:y1 + 1] ^ ea[y0:y1 + 1]).sum())
            if tot is None or d < tot[0]: tot = (d, dy, dx)
    _, dy, dx = tot
    return np.roll(np.roll(e, dy, 0), dx, 1), (dy, dx)


def tach(e, k, h):
    e, lech = can(e, k); print(h, 'dich', lech)
    than = ndimage.binary_dilation(k[..., 3] > 0, np.ones((3, 3)))
    ngoai = (e[..., 3] > 0) & ~than
    l, n = ndimage.label(ngoai, np.ones((3, 3)))
    s = ndimage.sum(ngoai, l, range(1, n + 1))
    lon = 1 + int(np.argmax(s)); luoi = l == lon                      # luoi rieu (khoi ngoai than lon nhat)
    ys, xs = np.nonzero(luoi); c0 = np.array([ys.mean(), xs.mean()])
    giu = luoi.copy(); xa = None
    for i in range(1, n + 1):                                         # dau can: khoi >=8 diem xa luoi nhat
        if i == lon or s[i - 1] < 8: continue
        yy, xx = np.nonzero(l == i); c = np.array([yy.mean(), xx.mean()]); d = np.linalg.norm(c - c0)
        if xa is None or d > xa[0]: xa = (d, i, c)
    mau = e[luoi][:, :3]
    if xa is not None:
        giu |= l == xa[1]; mau = np.vstack([mau, e[l == xa[1]][:, :3]])
        # doan can tren than: dai rong 2 quanh truc, mau gan mau rieu ngoai than
        yy, xx = np.mgrid[:e.shape[0], :e.shape[1]]; a, b = c0, xa[2]; v = b - a; L = np.linalg.norm(v); v /= L
        t = (yy - a[0]) * v[0] + (xx - a[1]) * v[1]; dd = np.abs((yy - a[0]) * v[1] - (xx - a[1]) * v[0])
        dai = (t > 0) & (t < L) & (dd <= 2.5) & (e[..., 3] > 0) & ~giu
        if dai.any():
            c = e[dai][:, :3]; gan = np.sqrt(((c[:, None, :] - mau[None, :, :]) ** 2).sum(2)).min(1) < 18
            m = np.zeros_like(dai); m[dai] = gan; giu |= m
    o = k.copy(); o[giu] = e[giu]
    print(h, 'rieu', int(giu.sum()), 'diem')
    return o


if __name__ == '__main__':
    ed, kh, ra = sys.argv[1:4]; os.makedirs(ra, exist_ok=True)
    for f in os.listdir(ed):
        if f.endswith('.png') and f[:-4] in ('south', 'west', 'north'):
            Image.fromarray(tach(mo(f'{ed}/{f}'), mo(f'{kh}/{f}'), f[:-4]).astype(np.uint8)).save(f'{ra}/{f}')
