# Ve hinh dan cho nuoc Hoa (chien_dau/): khi lua bay (hoa_khi), phi tieu bay (tieu_bay, tieu_khi),
# cau lua roi tu troi (hoa_nho, hoa_lon) va phi tieu lua roi tu troi (tieu_nho, tieu_lon).
# Chay: ~/anaconda3/python.exe -I tools/ve_hoa.py   (tu thu muc goc du an)
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ve_ten_moc import nen, cham, hao_quang, vien, luu, dem, xoay_ngang, RA

LUA = [(0x4a, 0x0c, 0x06), (0x9a, 0x1e, 0x0c), (0xe0, 0x46, 0x1a), (0xff, 0x8a, 0x2a), (0xff, 0xcf, 0x5a), (0xff, 0xf6, 0xd0)]
THEP = [(0x1a, 0x16, 0x1c), (0x4a, 0x46, 0x52), (0x8a, 0x88, 0x96), (0xc8, 0xc8, 0xd4), (0xf4, 0xf4, 0xfa)]
DO = [(0x5a, 0x0e, 0x12), (0xb8, 0x24, 0x28)]      # khuyen do o duoi chuoi (giong phi tieu cam tay)


def tieu_doc(w, h):
    """Phi tieu (kunai) chi xuong: khuyen tron do o tren, chuoi quan vai, chan nho, luoi hinh la sang o duoi."""
    a = nen(w, h); cx = w // 2
    rk = max(2, w // 4)                         # ban kinh khuyen
    ky = rk                                     # tam khuyen
    for y in range(0, 2 * rk + 1):
        for x in range(cx - rk, cx + rk + 1):
            d = np.hypot(x - cx, y - ky)
            if rk - 1.1 <= d <= rk + 0.4:
                cham(a, x, y, DO[1] if y < ky else DO[0])
    chuoi0, chuoi1 = 2 * rk + 1, 2 * rk + 1 + int(h * 0.26)
    for y in range(chuoi0, chuoi1):             # chuoi quan vai do/den xen ke
        c = DO[0] if (y - chuoi0) % 3 == 0 else THEP[0]
        cham(a, cx, y, c); cham(a, cx - 1, y, c if w > 8 else THEP[0])
    for dx in range(-2, 2):                     # chan
        cham(a, cx + dx, chuoi1, THEP[2]); cham(a, cx + dx, chuoi1 + 1, THEP[1])
    l0 = chuoi1 + 2; L = h - l0; rmax = max(2, w // 2 - 1)
    for i in range(L):                          # luoi: rong nhat o 30%, thu nhon ve mui
        t = i / max(L - 1, 1)
        r = rmax * (t / 0.3) ** 0.7 if t < 0.3 else rmax * ((1 - t) / 0.7) ** 0.9
        r = max(0, round(r)); y = l0 + i
        for dx in range(-r - 1, r + 1):
            sang = 4 if dx == -1 else 3 if dx < 0 else 2 if dx < r else 1
            cham(a, cx + dx, y, THEP[sang])
    return a


def tieu(w, h, p, lop, keo, seed):
    a = dem(tieu_doc(w - 2 * p, h - 2 * p), p)
    vien(a, THEP[0]); hao_quang(a, lop, keo=keo, seed=seed)
    return a


def cau_lua(w, h, p):
    """Cau lua dang roi: dau tron o duoi, duoi lua nhon keo len tren; ruot trang nong, mep do."""
    a = nen(w, h); W, H = w - 2 * p, h - 2 * p
    cx = w / 2 - 0.5; r = W / 2; cy = p + H - r
    rng = np.random.default_rng(w * 7 + h)
    for y in range(h):
        for x in range(w):
            dx = x - cx
            if y >= cy:
                d = np.hypot(dx, y - cy) / r
            elif y >= p:
                k = (y - p) / max(cy - p, 1)
                ro = r * k ** 1.3 * (1 + 0.18 * np.sin(y * 0.9))   # mep lua lay dong
                d = abs(dx) / ro if ro > 0.3 else 9
            else:
                continue
            if d > 1: continue
            s = 0.25 + 0.9 * (1 - d) ** 0.8 + (0.25 if y >= cy else 0.0) - (0.2 if y < cy - r * 1.5 else 0)
            s += rng.normal(0, 0.06)
            a[y, x] = (*LUA[int(np.clip(round(s * 5), 1, 5))], 255)
    return a


def doi_lua(ten_goc, ten_moi):   # ve lai hinh kiem khi xanh lam theo bang mau lua
    a = np.array(Image.open(f'{RA}/{ten_goc}.png').convert('RGBA')).astype(float)
    m = a[..., 3] > 0
    sang = (0.3 * a[..., 0] + 0.55 * a[..., 1] + 0.15 * a[..., 2]) / 255.0
    i = np.clip(sang * (len(LUA) - 1) + 0.25, 0, len(LUA) - 1).round().astype(int)
    o = a.copy(); o[..., :3] = np.array(LUA, float)[i]; o[~m] = 0
    luu(o.astype(np.uint8), ten_moi)


if __name__ == '__main__':
    doi_lua('kiem_khi', 'hoa_khi')
    # cau lua roi tu troi: nho 16x36, lon 40x120
    a = cau_lua(16, 36, 2); vien(a, LUA[0]); hao_quang(a, [(1, LUA[2], 0.35)], keo=(0, -3), seed=4)
    luu(a, 'hoa_nho')
    a = cau_lua(40, 120, 7); vien(a, LUA[0])
    hao_quang(a, [(1, LUA[4], 0.0), (2, LUA[3], 0.3), (4, LUA[2], 0.6)], keo=(0, -6), seed=5)
    luu(a, 'hoa_lon')
    # phi tieu lua roi tu troi: nho 16x36, lon 40x120 (mui chi xuong, lua keo nguoc len)
    luu(tieu(16, 36, 2, [(1, LUA[3], 0.2)], (0, -2), 3), 'tieu_nho')
    luu(tieu(40, 120, 7, [(1, LUA[4], 0.0), (2, LUA[3], 0.25), (4, LUA[2], 0.55)], (0, -7), 5), 'tieu_lon')
    # phi tieu bay (mui chi sang phai): 48x16, lua keo ve sau
    b = xoay_ngang(tieu(14, 44, 2, [(1, LUA[3], 0.35)], (0, -4), 7))
    o = nen(48, 16); o[(16 - b.shape[0]) // 2:(16 - b.shape[0]) // 2 + b.shape[0], 48 - b.shape[1]:] = b
    luu(o, 'tieu_bay')
    # phi tieu tu luc (phan cong / don lon): 96x40, lua day va vet toc do phia sau
    b = xoay_ngang(tieu(34, 88, 6, [(1, LUA[4], 0.0), (2, LUA[3], 0.2), (3, LUA[2], 0.45), (5, LUA[1], 0.7)], (0, -9), 9))
    o = nen(96, 40); o[(40 - b.shape[0]) // 2:(40 - b.shape[0]) // 2 + b.shape[0], 96 - b.shape[1]:] = b
    rng = np.random.default_rng(2)
    for y in range(8, 33, 3):
        dai = int(rng.integers(8, 22)); x0 = int(rng.integers(0, 10))
        for x in range(x0, x0 + dai):
            if o[y, x, 3] == 0: o[y, x] = (*(LUA[3] if x > x0 + dai // 2 else LUA[2]), 255)
    luu(o, 'tieu_khi')
