"""Ghep nguoi ngoi cuoi len ngua (thu nghiem 13/12).
   python tools/cuoi_ngua.py <ngua_dir> <nguoi_dir> <out.png>
   ngua_dir/nguoi_dir: thu muc rotations (south/east/north.png). O 160x176, chan ngua o giua ngang."""
import sys
from PIL import Image
O = 160; OH = 176                    # o rong 160, cao 176 (nhin truoc nguoi cuoi cao)
# huong: (lech nguoi so voi ngua x, y) ; lop phu cua ngua len tren nguoi: vung (x0, y0, x1, y1) trong anh ngua
CHO = {'south': ((6, -46), (50, 0, 78, 62)), 'east': ((6, -22), None), 'north': ((2, -30), (40, 66, 88, 128))}


CO_NGUOI = {"kim_giao": 1.2, "kim_kiem": 1.15, "moc_cung": 1.22, "moc_gay": 1.18, "thuy_truong": 1.15, "thuy_quat": 1.17,
            "hoa_tieu4": 1.05, "tho_dan_nam": 0.95, "kim_kiem_nam": 1.03, "moc_gay_nam": 0.9, "thuy_truong_nu": 0.96,
            "thuy_quat_nam": 1.04, "hoa_tieu4_nam": 0.85, "tho_riu_nu": 1.08}      # = nhan_vat.gd CO_NGUOI (mac dinh 1)
MAU = 'kim_giao_nu'                                                                # nguoi mau da canh tay


def chuan(nguoi, ten, mau_day=None):
    """Phong nguoi theo co trong game (so voi nguoi mau), quanh diem chan (56, 88) cua o 112,
       roi dich doc cho day hinh (ban dap) trung day hinh nguoi mau."""
    k = CO_NGUOI.get(ten, 1.0) / CO_NGUOI.get(MAU, 1.0)
    if abs(k - 1) > .01:
        w = round(nguoi.width * k); n = nguoi.resize((w, w), Image.NEAREST)
        c = Image.new('RGBA', nguoi.size); c.paste(n, (round(56 - 56 * k), round(88 - 88 * k)), n); nguoi = c
    if mau_day is not None:
        b = nguoi.getbbox(); c = Image.new('RGBA', nguoi.size); c.paste(nguoi, (0, mau_day - b[3]), nguoi); nguoi = c
    return nguoi


def giua(a, tu=.35, den=.8):
    """Tam ngang than (khong tinh vu khi): moi hang lay doan lien dai nhat, lay trung vi cac tam doan."""
    import numpy as np
    m = np.array(a)[..., 3] > 0; ys = np.nonzero(m.any(1))[0]; y0, y1 = ys[0], ys[-1]
    v = []
    for y in range(int(y0 + (y1 - y0) * tu), int(y0 + (y1 - y0) * den)):
        d = np.diff(np.concatenate([[0], m[y].astype(int), [0]])); bd, kt = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
        if len(bd):
            i = int(np.argmax(kt - bd)); v.append((bd[i] + kt[i] - 1) / 2)
    return float(np.median(v))


def ghep(ngua, nguoi, h, lx=0, ly=0):
    (dx, dy), phu = CHO[h]
    if h in ('south', 'north'):          # nhin truoc / sau: than nguoi dung giua lung ngua (13/12, user thay nguoi lech trai)
        dx = round(giua(ngua, .3, .7) - giua(nguoi))
    o = Image.new('RGBA', (O, OH))
    ox, oy = (O - 128) // 2, OH - 10 - 118
    o.alpha_composite(ngua, (ox, oy))
    o.alpha_composite(nguoi, (ox + dx + lx + (128 - 112) // 2 - 8, oy + dy + ly))
    if phu:
        o.alpha_composite(ngua.crop(phu), (ox + phu[0], oy + phu[1]))
    return o


if __name__ == '__main__':
    a, b, out = sys.argv[1:4]
    S = Image.new('RGBA', (3 * O, O), (90, 90, 90, 255))
    for i, h in enumerate(['south', 'east', 'north']):
        S.alpha_composite(ghep(Image.open(f'{a}/{h}.png').convert('RGBA'), Image.open(f'{b}/{h}.png').convert('RGBA'), h), (i * O, 0))
    S.resize((S.width * 3, S.height * 3), Image.NEAREST).save(out)


def vai_yen(a):
    """Tam tam vai yen do (x, y) trong anh ngua: moc de canh khung ngua phi dung yen mot cho."""
    import numpy as np
    A = np.array(a).astype(int); r, g, b = A[..., 0], A[..., 1], A[..., 2]
    m = (A[..., 3] > 0) & (r > 120) & (r > g * 2.2) & (r > b * 2.2)
    ys, xs = np.nonzero(m)
    return (float(xs.mean()), float(ys.mean())) if len(ys) else (64.0, 50.0)


def bo_xanh(a):
    """Xoa cham xanh la lot vao khung ngua phi cua PixelLab (mau la, khong co tren ngua)."""
    import numpy as np
    A = np.array(a); r, g, b = A[..., 0].astype(int), A[..., 1].astype(int), A[..., 2].astype(int)
    A[(g > 150) & (g > r + 60) & (g > b + 60), 3] = 0
    return Image.fromarray(A)


NHUN = .35        # giu lai bao nhieu do nhun len xuong cua lung ngua


def hoat_anh(ngua_dir, nguoi_dir, h, ten='phi'):
    """Khung ngua phi + nguoi ngoi: canh moi khung theo vai yen (ngua khong troi trong o), nguoi nhun theo lung ngua."""
    import glob
    x0, y0 = vai_yen(Image.open(f'{ngua_dir}/rotations/{h}.png').convert('RGBA'))
    nguoi = Image.open(f'{nguoi_dir}/{h}.png').convert('RGBA')
    ds = [bo_xanh(Image.open(f).convert('RGBA')) for f in sorted(glob.glob(f'{ngua_dir}/animations/{ten}/{h}/frame_*.png'))]
    v = [vai_yen(a) for a in ds]; ym = sum(y for _, y in v) / len(v)
    ra = []
    for a, (x, y) in zip(ds, v):
        nhun = round((y - ym) * NHUN)
        c = Image.new('RGBA', a.size); c.alpha_composite(a, (round(x0 - x), round(y0 - y) + nhun))
        ra.append(ghep(c, nguoi, h, 0, nhun))
    return ra
