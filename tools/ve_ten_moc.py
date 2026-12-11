# Ve hinh dan cho nuoc Moc (chien_dau/): mui ten bay, ten roi tu troi, ten tu luc, coc moc, kiem khi luc.
# Chay: ~/anaconda3/python.exe -I tools/ve_ten_moc.py   (tu thu muc goc du an)
import os
import numpy as np
from PIL import Image

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RA = f'{GOC}/chien_dau'
LUC = [(0x17, 0x3a, 0x1a), (0x2f, 0x6b, 0x2a), (0x4f, 0xa3, 0x3c), (0x8f, 0xd6, 0x5a), (0xd4, 0xf5, 0x9a), (0xff, 0xff, 0xff)]
GO = [(0x2a, 0x1a, 0x10), (0x4a, 0x2f, 0x1a), (0x7a, 0x52, 0x30), (0xa8, 0x79, 0x4a)]
LA = [(0x1f, 0x4d, 0x1c), (0x3c, 0x8a, 0x2e), (0x7c, 0xc6, 0x4a), (0xb9, 0xe8, 0x6a)]


def nen(w, h):
    return np.zeros((h, w, 4), np.uint8)


def cham(a, x, y, mau):
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]:
        a[y, x] = (*mau, 255)


def gian(m, r=1):   # no rong mat na r pixel (chu thap)
    o = m.copy()
    for _ in range(r):
        n = o.copy()
        n[1:] |= o[:-1]; n[:-1] |= o[1:]; n[:, 1:] |= o[:, :-1]; n[:, :-1] |= o[:, 1:]
        o = n
    return o


def doi(m, dx, dy):   # dich mat na, khong cuon vong qua mep
    o = np.zeros_like(m); h, w = m.shape
    o[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = m[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return o


def hao_quang(a, lop, keo=(0, 0), seed=1):
    """Them vien sang quanh hinh: moi lop (ban kinh, mau, do thua). keo: keo dai vet ve mot phia (dx,dy) nhu lua."""
    rng = np.random.default_rng(seed)
    m = a[..., 3] > 0
    trong = ~m
    for r, mau, thua in lop:
        v = gian(m, r)
        if keo != (0, 0):
            for k in range(1, abs(keo[0]) + abs(keo[1]) + 1):
                dx = int(np.sign(keo[0])) * min(k, abs(keo[0])); dy = int(np.sign(keo[1])) * min(k, abs(keo[1]))
                v |= doi(gian(m, max(r - 1, 0)), dx, dy) & (rng.random(m.shape) < 0.75)
        v &= trong & (rng.random(m.shape) >= thua)
        a[v] = (*mau, 255)
        trong &= ~v


def ten_doc(w, h, truc, dau, long, xa=0):
    """Mui ten chi xuong: truc go doc giua, long vu luc o tren, dau mui sang o duoi."""
    a = nen(w, h); cx = w // 2
    # truc
    for y in range(long // 2, h - dau):
        for dx in range(truc):
            cham(a, cx - truc // 2 + dx, y, GO[2] if dx < truc - 1 or truc == 1 else GO[3])
        cham(a, cx - truc // 2 - 1, y, GO[0]); cham(a, cx + (truc + 1) // 2, y, GO[0])
    # long vu: hai canh rong nhat o dau tren (phia sau), thu dan ve phia mui, vat xien ve sau
    rmax = w // 2 - 2 - xa - truc // 2
    for y in range(long):
        r = max(1, round(rmax * (1 - (y / long) ** 1.6))) if y < long - 1 else 1
        for dx in range(1, r + 1):
            m = LA[3] if dx == 1 else LA[2] if dx < r else LA[1]
            yy = y - dx // 2
            if yy < 0: continue
            cham(a, cx - truc // 2 - dx, yy, m); cham(a, cx + (truc - 1) // 2 + dx, yy, m)
    # dau mui: tam giac sang, rong hon truc ro rang
    for i in range(dau):
        y = h - dau + i; r = max(0, int((dau - 1 - i) * (truc * 1.2 + 3) / dau))
        for dx in range(-r - (truc // 2), r + (truc + 1) // 2):
            cham(a, cx + dx, y, LUC[5] if abs(dx + 0.5) < r * 0.45 + 0.5 else LUC[4])
    return a


def xoay_ngang(a):   # mui chi xuong -> mui chi sang phai (+x)
    return np.rot90(a, 1).copy()


def luu(a, ten):
    Image.fromarray(a).save(f'{RA}/{ten}.png'); print(ten, a.shape[1], 'x', a.shape[0])


def doi_luc(ten_goc, ten_moi):   # ve lai hinh kiem xanh lam thanh luc theo do sang
    a = np.array(Image.open(f'{RA}/{ten_goc}.png').convert('RGBA')).astype(float)
    m = a[..., 3] > 0
    sang = (0.3 * a[..., 0] + 0.55 * a[..., 1] + 0.15 * a[..., 2]) / 255.0
    bac = np.array(LUC, float)
    i = np.clip(sang * (len(LUC) - 1) + 0.25, 0, len(LUC) - 1).round().astype(int)
    o = a.copy(); o[..., :3] = bac[i]; o[~m] = 0
    luu(o.astype(np.uint8), ten_moi)


def vien(a, mau=LUC[0]):   # vien toi 1 pixel quanh hinh cho ro dang
    m = a[..., 3] > 0
    v = gian(m, 1) & ~m
    a[v] = (*mau, 255)


def dem(a, p):   # chua le p pixel moi phia
    o = nen(a.shape[1] + 2 * p, a.shape[0] + 2 * p); o[p:p + a.shape[0], p:p + a.shape[1]] = a
    return o


def ten(w, h, truc, dau, long, p, lop, keo, seed, xa=0):
    a = dem(ten_doc(w - 2 * p, h - 2 * p, truc, dau, long, xa), p)
    vien(a); hao_quang(a, lop, keo=keo, seed=seed)
    return a


if __name__ == '__main__':
    # ten nho roi tu troi (16x36) va ten lon (40x120): mui chi xuong, lua luc keo nguoc len
    luu(ten(16, 36, 2, 7, 9, 2, [(1, LUC[2], 0.2)], (0, -1), 3), 'ten_nho')
    luu(ten(40, 120, 4, 20, 24, 7, [(1, LUC[3], 0.0), (2, LUC[2], 0.3), (4, LUC[1], 0.6)], (0, -6), 5), 'ten_lon')
    # ten bay (mui chi sang phai): 48x16
    b = xoay_ngang(ten(16, 46, 2, 8, 10, 2, [(1, LUC[2], 0.45)], (0, -3), 7))
    o = nen(48, 16); o[:, 1:1 + b.shape[1]] = b
    luu(o, 'ten_bay')
    # ten tu luc (gong J roi buong): mui ten nang luong lon 96x40, vet sang keo dai phia sau
    b = xoay_ngang(ten(40, 90, 4, 16, 18, 5, [(1, LUC[4], 0.0), (2, LUC[3], 0.2), (3, LUC[2], 0.45), (5, LUC[1], 0.7)], (0, -8), 9))
    o = nen(96, 40); o[:, 96 - b.shape[1]:] = b
    rng = np.random.default_rng(2)
    for y in range(7, 34, 3):   # vet toc do phia sau
        dai = int(rng.integers(8, 22)); x0 = int(rng.integers(0, 10))
        for x in range(x0, x0 + dai):
            if o[y, x, 3] == 0: o[y, x] = (*(LUC[3] if x > x0 + dai // 2 else LUC[2]), 255)
    luu(o, 'ten_khi')
    # con: coc go nho roi xuong (16x36) - coc nhon, la non quan quanh
    a = nen(16, 36); cx = 8
    for y in range(2, 36):
        r = 3 if y < 24 else max(0, (35 - y) * 3 // 11)
        for dx in range(-r, r + 1):
            cham(a, cx + dx, y, GO[3] if dx == -r + 1 else GO[2] if dx < r else GO[1])
        if r: cham(a, cx - r - 1, y, GO[0]); cham(a, cx + r + 1, y, GO[0])
    for y in (6, 7, 13, 14, 20):
        cham(a, cx + 4, y, LA[2]); cham(a, cx + 5, y - 1, LA[3]); cham(a, cx - 4, y + 3, LA[2]); cham(a, cx - 5, y + 2, LA[3])
    hao_quang(a, [(1, LUC[2], 0.3)], keo=(0, -3), seed=4)
    luu(a, 'moc_nho')
    doi_luc('kiem_lon', 'moc_lon')
    doi_luc('kiem_khi', 'moc_khi')
