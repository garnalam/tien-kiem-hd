"""Hiệu ứng chiêu K của nam đại đao Hỏa – "Hỏa long trảm":
1) tụ lực: lửa bọc lấy lưỡi đao đang giơ cao (dò lưỡi đao từng khung), tàn lửa xoáy hút vào lưỡi, mạnh dần
2) chém: vệt lửa lớn từ trên đầu bổ xuống chỗ trúng (dùng ve_cung của vet_hoa_dai_dao), chớp sáng ở chỗ trúng
3) hỏa long: hàng cột lửa nối nhau chạy dọc mặt đất về phía trước, để lại vệt đất cháy
Khung cuối của người được lặp lại (dãy ks) để hàng lửa kịp chạy hết.
Khung e = kt + (i - tr); toạ độ trên khung gốc trong Ghep (tools/j3_dai_dao.py K).

  python tools/vet_hoa_long.py [ngang|xuong|len ...] [--xem thu_muc]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vet_hoa_dai_dao import LUA, BAYER, ve_cung  # noqa: E402
from vet_hoa_bua_dat import Lop, ngon_lua, DET  # noqa: E402

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOAT = os.path.join(GOC, 'gen_ai/ket_qua/hoa/nam_dai_dao/dl/Ghep/animations')
VFX = os.path.join(GOC, 'gen_ai/ket_qua/hoa/vfx')
PAD = 96

# ks: day khung (lap khung cuoi), kt: khung trung, tu: khung bat dau tu luc, TAM/R/cung: vet chem (goc duoi -> dau),
# DIEM: cho trung tren dat, HUONG: chieu hang lua chay (tren man hinh), BUOC: khoang cach giua cac cot lua
DON = {
    'ngang': dict(a='K_dd_ngang/west', ks=tuple(range(11)) + (13, 14, 15, 16, 16, 16, 16), kt=13, tu=3,
                  TAM=(88, 82), R=53, cung=(80, 220), DIEM=(47, 117), HUONG=(-1, 0), BUOC=12, CO=0.0),
    'xuong': dict(a='K_dd_xuong/south', ks=tuple(range(9)) + (12, 13, 14, 15, 16, 16, 16), kt=12, tu=2,
                  TAM=(88, 95), R=56, cung=(90, 232), DIEM=(54, 140), HUONG=(-0.75, 0.6), BUOC=11, CO=0.003),
    'len':   dict(a='K_dd_len/north', ks=tuple(range(13)) + (15, 16, 16, 16, 16, 16, 16), kt=15, tu=4,
                  TAM=(85, 78), R=47, cung=(95, -17), DIEM=(118, 110), HUONG=(0.45, -1), BUOC=12, CO=-0.004),
}
SAU_TRUNG = 7


def luoi_dao(im):
    """Mặt nạ lưỡi đao đang giơ: điểm ảnh xám bạc ở 40 hàng trên cùng của hình."""
    x = np.array(im.convert('RGBA')).astype(int)
    r, g, b, al = x[..., 0], x[..., 1], x[..., 2], x[..., 3]
    ys = np.nonzero(al)[0]
    m = (al > 0) & (abs(r - g) < 20) & (abs(g - b) < 20) & (r > 110)
    m[ys.min() + 40:] = False
    return m


def tu_luc(L, im, c, j, P):
    """c: 0 -> 1 mạnh dần. Lửa bọc lưỡi đao + ngọn lửa liếm lên + tàn lửa xoáy hút vào."""
    m = luoi_dao(im)
    if not m.any():
        return
    H, W = m.shape
    day = 1 + int(round(3.5 * c))
    to = ndimage.binary_dilation(m, iterations=day)
    vien = to & ~m
    ys, xs = np.nonzero(vien)
    rng = np.random.default_rng(200 + j)
    for y, x in zip(ys, xs):
        ng = BAYER[(y + j) % 4, x % 4]
        if ng > 0.35 + 0.6 * c:
            continue
        mau = 1 if c > 0.6 and rng.random() < 0.5 else 2 if rng.random() < 0.6 else 3
        L.cham(x + P, y + P, mau, chan=10 ** 6)
    # ngọn lửa liếm lên từ đầu lưỡi đao
    yb, xb = np.nonzero(m)
    dinh = yb.min()
    for n in range(3 + int(5 * c)):
        k = rng.integers(len(yb))
        ngon_lua(L, xb[k] + P, yb[k] + P + 2, (6 + 14 * c) * rng.uniform(0.7, 1.2), 3 + 3 * c, 0 if c > 0.5 else 1, j * 1.7 + n)
    # tàn lửa xoáy hút vào tâm lưỡi
    tx, ty = xb.mean() + P, yb.mean() + P
    for n in range(int(10 + 20 * c)):
        g = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(10, 34) * (1 - 0.3 * c)
        for s in range(3):                                        # vệt ngắn hướng vào tâm
            rr = r - s * 2.5; gg = g + s * 0.12
            L.cham(tx + rr * math.cos(gg), ty + rr * math.sin(gg) * 0.8, 1 + s, chan=10 ** 6)


def chop(L, cx, cy):
    for y in range(cy - 9, cy + 7):
        for x in range(cx - 13, cx + 14):
            e = ((x - cx) / 12) ** 2 + ((y - cy) / 6) ** 2
            if e < 1:
                L.cham(x, y, 0 if e < 0.45 else 1, chan=cy + 1)
    for k in range(10):
        g = k / 10 * 2 * math.pi + 0.3
        dai = 26 if math.sin(g) < -0.5 else 18
        for s in range(7, dai):
            x, y = cx + s * math.cos(g), cy + s * math.sin(g) * (0.55 if math.sin(g) > 0 else 1.0)
            if BAYER[int(y) % 4, int(x) % 4] < 1 - s / dai:
                L.cham(x, y, 0 if s < 12 else 1, chan=cy + 1)


def hoa_long(L, cf, j, P):
    """j = số khung sau trúng. Cột lửa thứ i mọc ở khung int(0.7 i), sống 5 khung rồi còn lửa âm ỉ; đất cháy nối các cột."""
    sx, sy = cf['DIEM'][0] + P, cf['DIEM'][1] + P
    hx, hy = cf['HUONG']; n = math.hypot(hx, hy); hx, hy = hx / n, hy / n
    rng = np.random.default_rng(77)
    so = 9
    for i in (range(so) if hy >= 0 else range(so - 1, -1, -1)):   # vẽ cột xa trước, gần sau
        d = 8 + cf['BUOC'] * i
        bx, by = sx + hx * d + rng.uniform(-2, 2), sy + hy * d
        s = max(0.6, 1 + cf['CO'] * d) if hy else 1.0
        tuoi = j - int(i * 0.7)
        # đất cháy: đốm đỏ sẫm ở chỗ cột lửa đã qua
        if tuoi >= 0:
            mo = max(0.0, 0.7 - 0.12 * tuoi)
            for k in range(40):
                ox, oy = rng.uniform(-7, 7) * s, rng.uniform(-3, 3) * s
                x, y = bx + ox, by + oy
                if BAYER[int(y) % 4, int(x) % 4] < mo:
                    L.cham(x, y, 3 if tuoi < 2 else 4, chan=by)
        if tuoi < 0:
            continue
        if tuoi > 4:                                              # lửa âm ỉ còn lại trên vệt cháy
            ngon_lua(L, bx, by, 7 * s * (1 + 0.3 * math.sin(j * 2.1 + i)), 6 * s, 2, i * 1.1 + j)
            continue
        h = [26, 40, 34, 22, 11][tuoi] * s * (1.2 if i == so - 1 else 1)
        w = [14, 17, 15, 11, 7][tuoi] * s
        gia = [0, 0, 0, 1, 2][tuoi]
        ngon_lua(L, bx, by, h, w, gia, i * 2.1 + j)
        ngon_lua(L, bx - 5 * s, by + 1, h * 0.55, w * 0.6, gia + 1, i * 3.3 + j)
        ngon_lua(L, bx + 5 * s, by + 1, h * 0.5, w * 0.6, gia + 1, i * 1.7 + j)
        # tàn lửa bắn lên quanh cột
        for k in range(10):
            g = rng.uniform(0, 2 * math.pi); v = rng.uniform(1, 3); vz = rng.uniform(4, 9)
            t = tuoi + 1
            z = vz * t - 1.2 * t * t
            if z > 0:
                L.cham(bx + math.cos(g) * v * t, by + math.sin(g) * v * t * DET - z, min(tuoi + 1, 4), chan=by)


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
    ks = cf['ks']; tr = ks.index(cf['kt']); i0 = ks.index(cf['tu'])
    e0 = cf['kt'] - (tr - i0)
    es = list(range(e0, cf['kt'] + SAU_TRUNG))
    tx, ty = cf['TAM']
    g0, g1 = cf['cung']; dau = 1 if g1 > g0 else -1
    vet = dict(TAM=(tx + PAD, ty + PAD), R=cf['R'], AX=1.0, BY=1.0,
               KHUNG={0: (g0, g1, 24.0, 1.0, 0), 1: (g0 + 30 * dau, g1 + 2 * dau, 19.0, 0.95, 1),
                      2: (g0 + 70 * dau, g1 + 2 * dau, 12.0, 0.8, 2), 3: (g0 + 110 * dau, g1 + 2 * dau, 6.0, 0.6, 3)})
    sau, truoc = [], []
    for e in es:
        i = tr + (e - cf['kt'])
        L = Lop(W, H, cf['DIEM'][1] + PAD)
        if e < cf['kt']:
            c = (i - i0 + 1) / (tr - i0)
            tu_luc(L, Image.open(os.path.join(d, 'frame_%03d.png' % ks[i])), c, e, PAD)
        else:
            j = e - cf['kt']
            if j in vet['KHUNG']:
                a, b = ve_cung(W, H, vet, j)
                m = a[..., 3] > 0; L.s[m] = a[m]
            hoa_long(L, cf, j, PAD)
            if j == 0:
                chop(L, cf['DIEM'][0] + PAD, cf['DIEM'][1] + PAD)
        sau.append(L.s); truoc.append(L.t)
    huong = cf['a'].split('/')[1]
    ra = os.path.join(VFX, f'dd_hoa_long_{huong}', 'game')
    os.makedirs(ra, exist_ok=True)
    so = len(es)
    for lop, fr in (('behind', sau), ('front', truoc)):
        S = Image.new('RGBA', (W * so, H))
        for k, a in enumerate(fr):
            S.paste(Image.fromarray(a), (k * W, 0))
        S.save(os.path.join(ra, lop + '.png'))
    clip = lambda lop: {"name": lop, "depth": "back" if lop == 'behind' else "front", "loop": False,
                        "start_frame": es[0], "frames": so, "frame": {"w": W, "h": H},
                        "sheets": [{"file": lop + ".png", "first_frame": 0, "frames": so, "columns": so, "rows": 1}],
                        "offset": {"x": int(round(-neo_x)), "y": int(round(-neo_y))}}
    M = {"app": "tools/vet_hoa_long.py", "name": f"Hoa dai dao K {huong} - hoa long tram", "fps": 16,
         "frames": es[-1] + 1, "loop": False, "anchor": {"kind": "feet"}, "clips": [clip('behind'), clip('front')]}
    json.dump(M, open(os.path.join(ra, 'manifest.json'), 'w'), indent=1)
    print(ten, '->', ra, 'e', es[0], '..', es[-1])
    hinh = []
    for i, k in enumerate(ks):
        nen = Image.new('RGBA', (W, H)); nen.paste(Image.open(os.path.join(d, 'frame_%03d.png' % k)).convert('RGBA'), (PAD, PAD))
        c = Image.new('RGBA', (W, H))
        e = cf['kt'] + (i - tr)
        if e in es:
            s = sau[es.index(e)].copy()
            s[np.array(nen)[..., 3] > 0, 3] = 0
            c.alpha_composite(Image.fromarray(s))
        c.alpha_composite(nen)
        if e in es:
            c.alpha_composite(Image.fromarray(truoc[es.index(e)]))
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
            o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(os.path.join(xem, f'vet_hl_{t}.png'))
