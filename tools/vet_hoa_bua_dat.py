"""Hiệu ứng đòn JJJ của nam đại đao Hỏa (nhảy bổ đao xuống đất): lửa bùng ở chỗ lưỡi đao cắm đất.
- chớp sáng lúc trúng + cột lửa phụt lên
- vòng sóng lửa loang trên mặt đất (bầu dục dẹt), lưỡi lửa mọc dọc vòng
- vết nứt đất đỏ rực toả ra, nguội dần
- tàn lửa văng lên rồi rơi
Lớp: phần nằm phía xa (sau điểm trúng, y < y trúng) -> 'behind' (bị người che); phần phía gần -> 'front'.
Khung e = kt + (i - tr) theo dãy khung đang dùng; toạ độ trên khung gốc trong Ghep (tools/j3_dai_dao.py).

  python tools/vet_hoa_bua_dat.py [ngang|xuong|len ...] [--xem thu_muc]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vet_hoa_dai_dao import LUA, BAYER  # noqa: E402

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOAT = os.path.join(GOC, 'gen_ai/ket_qua/hoa/nam_dai_dao/dl/Ghep/animations')
VFX = os.path.join(GOC, 'gen_ai/ket_qua/hoa/vfx')
PAD = 56          # khung hiệu ứng rộng hơn khung nhân vật (vòng lửa loang ra ngoài)

DON = {
    'ngang': dict(a='J3_dd_ngang/west', ks=(0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12), kt=7, DIEM=(48, 123)),
    'xuong': dict(a='J3_dd_xuong/south', ks=(0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12), kt=8, DIEM=(140, 150)),
    'len':   dict(a='J3_dd_len/north', ks=(0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12), kt=8, DIEM=(124, 122)),
}
DET = 0.38        # mặt đất nhìn chéo: bán kính dọc = 0.38 bán kính ngang


class Lop:
    """Hai lớp sau/trước; điểm có chân (y mặt đất) >= y trúng thì nằm trước."""
    def __init__(self, W, H, cy):
        self.s = np.zeros((H, W, 4), np.uint8); self.t = np.zeros((H, W, 4), np.uint8)
        self.W, self.H, self.cy = W, H, cy

    def cham(self, x, y, c, chan=None):
        x, y = int(x), int(y)
        if 0 <= x < self.W and 0 <= y < self.H:
            (self.t if (y if chan is None else chan) >= self.cy else self.s)[y, x] = LUA[min(max(c, 0), 4)] + (255,)


def ngon_lua(L, bx, by, h, w, gia, hat):
    """Ngọn lửa hình giọt nước ngược, chân ở (bx, by): lõi trắng-vàng, ngọn đỏ, mép lăn tăn, đỉnh chấm thưa."""
    if h < 2:
        return
    for y in range(int(by - h) - 1, int(by) + 2):
        dy = by - y
        t = dy / h
        if t < -0.08 or t > 1:
            continue
        mo = (1 - max(t, 0)) ** 0.75 * min(1.0, 0.55 + max(t, 0) * 4)
        lan = 1 + 0.22 * math.sin(y * 0.9 + hat) + 0.12 * math.sin(y * 2.3 + hat * 1.7)
        nua = w / 2 * mo * lan
        lech = 1.2 * math.sin(t * 5 + hat) * t           # ngọn lửa uốn nhẹ
        for x in range(int(bx - nua - 2), int(bx + nua + 3)):
            u = abs(x + 0.5 - bx - lech) / max(nua, 0.5)
            if u > 1:
                continue
            ng = BAYER[y % 4, x % 4]
            if t > 0.62 and ng > (1 - t) / 0.38:
                continue
            c = 0 if (u < 0.35 and t < 0.45) else 1 if u < 0.62 else 2 if u < 0.86 else 3
            c += (t > 0.55) + (t > 0.82) + gia
            L.cham(x, y, c, chan=by)


def lam_khung(W, H, cf, j):
    cx, cy = cf['DIEM'][0] + PAD, cf['DIEM'][1] + PAD
    L = Lop(W, H, cy)
    rng = np.random.default_rng(31)
    # 1) vết nứt đất (vẽ trước, nằm dưới cùng)
    goc_nut = [rng.uniform(0, 2 * math.pi) for _ in range(7)]
    if j <= 4:
        for n, g in enumerate(goc_nut):
            dai = rng.uniform(18, 34) * (0.6 if j == 0 else 1.0)
            x, y = cx, cy
            buoc = int(dai / 3)
            for s in range(buoc):
                gg = g + rng.uniform(-0.5, 0.5)
                nx, ny = x + 3 * math.cos(gg), y + 3 * math.sin(gg) * DET
                for q in range(4):
                    px, py = x + (nx - x) * q / 4, y + (ny - y) * q / 4
                    c = [1, 1, 2, 3, 4][j] + (s > buoc * 0.7)
                    if j == 4 and BAYER[int(py) % 4, int(px) % 4] > 0.5:
                        continue
                    L.cham(px, py, c)
                    if j <= 1:
                        L.cham(px, py + 1, c + 2)
                x, y = nx, ny
    # 2) vòng sóng lửa loang
    if j <= 5:
        rx = [11, 25, 37, 47, 55, 61][j]; ry = rx * DET
        day = [8, 8, 7, 5, 4, 3][j]; nen = [0, 1, 2, 2, 3, 3][j]; giu = [1, 1, .9, .7, .5, .32][j]
        pha = rng.uniform(0, 6.28)
        for y in range(int(cy - ry - day - 2), int(cy + ry + day + 3)):
            for x in range(int(cx - rx - day - 2), int(cx + rx + day + 3)):
                dx, dy = x + 0.5 - cx, (y + 0.5 - cy) / DET
                r = math.hypot(dx, dy); g = math.atan2(dy, dx)
                rr = rx * (1 + 0.07 * math.sin(5 * g + pha) + 0.04 * math.sin(11 * g + 2 * pha))
                d = rr - r                                   # >0 ở phía trong vòng
                if d > day:                                  # nền đất cháy bên trong vòng: chấm thưa
                    if j <= 3 and BAYER[y % 4, x % 4] < [0.55, 0.45, 0.3, 0.16][j] * (1 - 0.5 * r / rr):
                        L.cham(x, y, [1, 2, 3, 4][j] + (r < rr * 0.5 and j < 2) * -1)
                    continue
                if d < -1:
                    continue
                if BAYER[y % 4, x % 4] > giu:
                    continue
                u = (d + 1) / (day + 1)
                L.cham(x, y, nen + (u > 0.35) + (u > 0.75))
    # 3) cột lửa ở điểm trúng
    cot = {0: (50, 20, 0), 1: (64, 24, 0), 2: (58, 21, 1), 3: (42, 16, 1), 4: (24, 10, 2)}
    if j in cot and cf.get('COT', True):      # COT=False: bỏ cột lửa (dùng cho phi tiêu nữ cắm đất)
        h, w, gia = cot[j]
        ngon_lua(L, cx, cy + 2, h, w, gia, j * 1.9)
        ngon_lua(L, cx - 10, cy + 1, h * 0.6, w * 0.7, gia + (j > 1), j * 2.7 + 1)
        ngon_lua(L, cx + 10, cy + 1, h * 0.55, w * 0.7, gia + (j > 1), j * 3.1 + 2)
    # 4) lưỡi lửa mọc dọc vòng (sinh ở khung 1-2, cao lên rồi tàn)
    for n in range(13):
        g = n / 13 * 2 * math.pi + rng.uniform(-0.25, 0.25)
        sinh = 1 + (n % 2)
        tuoi = j - sinh
        if not 0 <= tuoi <= 3:
            continue
        rx = [25, 37][sinh - 1] * rng.uniform(0.85, 1.05)
        bx, by = cx + rx * math.cos(g), cy + rx * DET * math.sin(g)
        h = [22, 30, 21, 11][tuoi] * rng.uniform(0.8, 1.2)
        ngon_lua(L, bx, by, h, [10, 11, 9, 6][tuoi], [0, 1, 1, 2][tuoi], n * 1.3 + j)
    # 5) chớp sáng lúc trúng
    if j == 0:
        for y in range(cy - 12, cy + 9):
            for x in range(cx - 16, cx + 17):
                e = ((x - cx) / 15) ** 2 + ((y - cy) / 8) ** 2
                if e < 1:
                    L.cham(x, y, 0 if e < 0.45 else 1, chan=cy + 1)
        for k in range(10):
            g = k / 10 * 2 * math.pi + 0.3
            dai = 30 if math.sin(g) < -0.5 else 22
            for s in range(8, dai):
                x, y = cx + s * math.cos(g), cy + s * math.sin(g) * (0.55 if math.sin(g) > 0 else 1.0)
                if BAYER[int(y) % 4, int(x) % 4] < 1 - s / dai:
                    L.cham(x, y, 0 if s < 14 else 1, chan=cy + 1)
    # 6) tàn lửa văng lên rồi rơi
    rt = np.random.default_rng(5)
    for _ in range(130):
        g = rt.uniform(0, 2 * math.pi); v = rt.uniform(1.2, 4.5); vz = rt.uniform(2.5, 7.5)
        sinh = int(rt.integers(0, 2)); song = int(rt.integers(3, 6))
        tuoi = j - sinh
        if not 0 <= tuoi < song:
            continue
        t = tuoi + 1
        gx, gy = cx + math.cos(g) * v * t, cy + math.sin(g) * v * t * DET
        z = vz * t - 0.9 * t * t
        if z < 0:
            continue
        c = min(int(tuoi * 4 / song) + (vz < 4), 4)
        for ox, oy in ((0, 0), (1, 0), (0, 1), (1, 1)) if tuoi == 0 else ((0, 0), (0, 1)) if tuoi < 2 else ((0, 0),):
            L.cham(gx + ox, gy - z + oy, c, chan=gy)
    return L.s, L.t


def lam(ten):
    cf = DON[ten]
    d = os.path.join(HOAT, cf['a'])
    fs = sorted(os.listdir(d))
    w0, h0 = Image.open(os.path.join(d, fs[0])).size
    W, H = w0 + 2 * PAD, h0 + 2 * PAD
    hop = None
    for f in fs:
        bb = Image.open(os.path.join(d, f)).getchannel('A').getbbox()
        if bb:
            hop = bb if hop is None else (min(hop[0], bb[0]), min(hop[1], bb[1]), max(hop[2], bb[2]), max(hop[3], bb[3]))
    neo_x, neo_y = (hop[0] + hop[2] - 1) / 2 + PAD, hop[3] - 1 + PAD
    tr = cf['ks'].index(cf['kt'])
    so = len(cf['ks']) - tr
    ks = list(range(cf['kt'], cf['kt'] + so))
    kq = [lam_khung(W, H, cf, j) for j in range(so)]
    sau, truoc = [k[0] for k in kq], [k[1] for k in kq]
    huong = cf['a'].split('/')[1]
    ra = os.path.join(VFX, f'dd_bua_{huong}', 'game')
    os.makedirs(ra, exist_ok=True)
    for lop, fr in (('behind', sau), ('front', truoc)):
        S = Image.new('RGBA', (W * so, H))
        for i, a in enumerate(fr):
            S.paste(Image.fromarray(a), (i * W, 0))
        S.save(os.path.join(ra, lop + '.png'))
    clip = lambda lop: {"name": lop, "depth": "back" if lop == 'behind' else "front", "loop": False,
                        "start_frame": ks[0], "frames": so, "frame": {"w": W, "h": H},
                        "sheets": [{"file": lop + ".png", "first_frame": 0, "frames": so, "columns": so, "rows": 1}],
                        "offset": {"x": int(round(-neo_x)), "y": int(round(-neo_y))}}
    M = {"app": "tools/vet_hoa_bua_dat.py", "name": f"Hoa dai dao JJJ {huong} - lua bung mat dat", "fps": 16,
         "frames": ks[-1] + 1, "loop": False, "anchor": {"kind": "feet"}, "clips": [clip('behind'), clip('front')]}
    json.dump(M, open(os.path.join(ra, 'manifest.json'), 'w'), indent=1)
    print(ten, '->', ra, 'e', ks[0], '..', ks[-1])
    hinh = []
    for i, k in enumerate(cf['ks']):
        nen = Image.new('RGBA', (W, H)); nen.paste(Image.open(os.path.join(d, 'frame_%03d.png' % k)).convert('RGBA'), (PAD, PAD))
        c = Image.new('RGBA', (W, H))
        e = cf['kt'] + (i - tr)
        if e in ks:
            s = sau[ks.index(e)].copy()
            s[np.array(nen)[..., 3] > 0, 3] = 0
            c.alpha_composite(Image.fromarray(s))
        c.alpha_composite(nen)
        if e in ks:
            c.alpha_composite(Image.fromarray(truoc[ks.index(e)]))
        hinh.append(c)
    return hinh


if __name__ == '__main__':
    xem = None
    if '--xem' in sys.argv:
        i = sys.argv.index('--xem'); xem = sys.argv[i + 1]; del sys.argv[i:i + 2]
    for t in (sys.argv[1:] or DON):
        h = lam(t)
        if xem:
            W, H = h[0].size
            o = Image.new('RGBA', (W * len(h), H), (60, 72, 60, 255))
            for i, c in enumerate(h):
                o.alpha_composite(c, (i * W, 0))
            o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(os.path.join(xem, f'vet_bua_{t}.png'))
