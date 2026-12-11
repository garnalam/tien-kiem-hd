# Ve hinh dan cho nuoc Thuy (chien_dau/): khi nuoc bay (thuy_khi), giot nuoc roi tu troi (thuy_nho, thuy_lon).
# Chay: ~/anaconda3/python.exe -I tools/ve_thuy.py   (tu thu muc goc du an)
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ve_ten_moc import nen, hao_quang, vien, luu, RA

NUOC = [(0x0a, 0x23, 0x50), (0x14, 0x50, 0x9e), (0x2a, 0x86, 0xd8), (0x5c, 0xc4, 0xfa), (0xb6, 0xec, 0xff), (0xff, 0xff, 0xff)]


def giot(w, h, p):
    """Giot nuoc dang roi: dau tron o duoi, duoi nhon keo len tren; sang o mep trai-duoi, lan bot trang."""
    a = nen(w, h); W, H = w - 2 * p, h - 2 * p
    cx = w / 2 - 0.5; r = W / 2; cy = p + H - r      # tam phan tron
    for y in range(h):
        for x in range(w):
            dx = x - cx
            if y >= cy:
                d = np.hypot(dx, y - cy) / r
            elif y >= p:
                k = (y - p) / max(cy - p, 1)                  # 0 o dinh, 1 o tam
                ro = r * k ** 1.6
                d = abs(dx) / ro if ro > 0.3 else 9
            else:
                continue
            if d > 1: continue
            # do sang: toi o mep phai-tren, sang o giua-trai; vet sang nho gan dau tron
            s = 0.62 + 0.45 * (1 - d) ** 0.7 - 0.22 * (dx / r)
            i = int(np.clip(round(s * 4.4), 1, 5))
            a[y, x] = (*NUOC[i], 255)
    # chop sang trang
    hx, hy = int(cx - r * 0.35), int(cy - r * 0.15)
    for yy in range(hy - max(1, h // 30), hy + max(1, h // 30) + 1):
        for xx in range(hx - max(0, w // 20), hx + max(0, w // 20) + 1):
            if 0 <= yy < h and 0 <= xx < w and a[yy, xx, 3]: a[yy, xx] = (*NUOC[5], 255)
    return a


def doi_nuoc(ten_goc, ten_moi):   # ve lai hinh kiem khi xanh lam theo bang mau nuoc
    a = np.array(Image.open(f'{RA}/{ten_goc}.png').convert('RGBA')).astype(float)
    m = a[..., 3] > 0
    sang = (0.3 * a[..., 0] + 0.55 * a[..., 1] + 0.15 * a[..., 2]) / 255.0
    i = np.clip(sang * (len(NUOC) - 1) + 0.25, 0, len(NUOC) - 1).round().astype(int)
    o = a.copy(); o[..., :3] = np.array(NUOC, float)[i]; o[~m] = 0
    luu(o.astype(np.uint8), ten_moi)


if __name__ == '__main__':
    a = giot(16, 36, 2); vien(a, NUOC[0]); hao_quang(a, [(1, NUOC[3], 0.3)], keo=(0, -3), seed=4)
    luu(a, 'thuy_nho')
    a = giot(40, 120, 7); vien(a, NUOC[0])
    hao_quang(a, [(1, NUOC[4], 0.0), (2, NUOC[3], 0.3), (4, NUOC[2], 0.6)], keo=(0, -6), seed=5)
    luu(a, 'thuy_lon')
    doi_nuoc('kiem_khi', 'thuy_khi')
