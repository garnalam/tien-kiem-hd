"""Anh mau map 10 (Bai San Ho). py -X utf8 ghep_mau_10.py
   mau_10.png = bo hoa sen tren nuoc bien, bo san ho moc tren vach da kho (thay bang bui cay / da canh ben)"""
import numpy as np
from PIL import Image
a = np.array(Image.open('y_tuong/goc/10_bai_san_ho.png').convert('RGB')).astype(float); g = a.copy()
def nhoe(v, n):
    for ax in (0, 1): v = np.stack([np.convolve(np.pad(r, n, 'edge'), np.ones(2 * n + 1) / (2 * n + 1), 'valid') for r in np.moveaxis(v, ax, 0).reshape(v.shape[ax], -1).T], -1).reshape(np.moveaxis(v, ax, 0).shape); v = np.moveaxis(v, 0, ax)
    return v
def chep(x0, y0, x1, y1, X, Y, m=9, mau=False):
    """chep manh; mau=True: chinh tong manh theo bon mep cho dan (noi suy tuyen tinh) de khong lo vet ghep"""
    t = g[y0:y1, x0:x1].copy(); h, w = t.shape[:2]; H_, W_ = a[Y:Y + h, X:X + w].shape[:2]; t = t[:H_, :W_]; h, w = H_, W_; d = g[Y:Y + h, X:X + w]
    if mau:
        e = 8; k = d - t; u = np.linspace(0, 1, w)[None, :, None]; v = np.linspace(0, 1, h)[:, None, None]; L, R, T, B = k[:, :e].mean((0, 1)), k[:, -e:].mean((0, 1)), k[:e].mean((0, 1)), k[-e:].mean((0, 1)); L = R if X == 0 else L
        t = t + ((1 - u) * L + u * R + (1 - v) * T + v * B) / 2
    f = lambda n, dau, cuoi: np.clip(np.minimum(np.arange(n) + 1 + 999 * dau, n - np.arange(n) + 999 * cuoi) / m, 0, 1); c = (f(w, X == 0, X + w >= a.shape[1])[None] * f(h, 0, 0)[:, None])[..., None]
    a[Y:Y + h, X:X + w] = a[Y:Y + h, X:X + w] * (1 - c) + t * c
chep(90, 560, 206, 636, 0, 322, 16, True)                                    # sen tren nuoc
chep(90, 720, 260, 806, 66, 628, 16, True)
chep(190, 880, 300, 960, 312, 884, 16, True)
chep(300, 960, 400, 1010, 650, 924, 10, True); chep(1290, 740, 1350, 790, 1030, 895)
chep(1330, 900, 1420, 950, 1200, 890); chep(1150, 225, 1206, 270, 1204, 226); chep(1390, 260, 1440, 310, 1440, 288); chep(1400, 950, 1440, 990, 1496, 950)
chep(450, 48, 578, 128, 322, 92); chep(450, 48, 578, 128, 588, 164)           # san ho tren da kho -> bui cay
chep(900, 0, 1040, 66, 1036, 0); chep(1180, 0, 1300, 66, 1416, 0)
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save('y_tuong/mau_10.png')
