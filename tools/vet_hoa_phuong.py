"""Hiệu ứng chiêu K của nữ phi tiêu 4 cánh Hỏa – "Phượng hỏa tiêu vũ":
1) phi tiêu tung thẳng lên trời: xoay trong vòng lửa, nhanh dần rồi ra khỏi khung (lớp front)
2) cánh phượng lửa: hai cánh lông vũ bằng lửa xoè ra sau lưng lúc nàng dang tay, vỗ nhẹ, cuối cùng tan thành tàn lửa
   (hướng ngang/xuống: sau lưng, bị người che; hướng lên: lưng quay về máy quay nên cánh vẽ đè lên)
3) vòng lửa dưới chân lúc dang cánh
Mưa phi tiêu rơi xuống chỗ địch do game vẽ (tha_kiem), không nằm trong tệp này.
Khung e = số tệp của hoạt cảnh Ghep/K_t4m_* (dùng đủ 17 khung, không bỏ khung).

  python tools/vet_hoa_phuong.py [ngang|xuong|len ...] [--xem thu_muc]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vet_hoa_dai_dao import LUA, BAYER  # noqa: E402
from vet_hoa_bua_dat import Lop, ngon_lua  # noqa: E402

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOAT = os.path.join(GOC, 'gen_ai/ket_qua/hoa/nu_tieu4/dl/Ghep/animations')
VFX = os.path.join(GOC, 'gen_ai/ket_qua/hoa/vfx')
TIEU = os.path.join(GOC, 'chien_dau/tieu4_bay.png')
XOAY = os.path.join(GOC, 'chien_dau/tieu4_lua.png')
PAD = 110

# tha: khung phi tieu roi tay (bay len tu TAY), canh: khung bat dau / ket thuc dang canh, LUNG: goc canh (giua vai),
# CHAN: tam vong lua duoi chan, NGANG: canh nhin nghieng (huong trai), TRUOC: canh ve de len nguoi
DON = {
    'ngang': dict(a='K_t4m_ngang/west', tha=6, TAY=(50, 28), canh=(6, 14), LUNG=(70, 54), CHAN=(64, 96), NGANG=True),
    'xuong': dict(a='K_t4m_xuong/south', tha=5, TAY=(76, 30), canh=(9, 15), LUNG=(66, 56), CHAN=(66, 95)),
    'len':   dict(a='K_t4m_len/north', tha=6, TAY=(77, 22), canh=(9, 14), LUNG=(65, 46), CHAN=(65, 95), TRUOC=True),
}


def long_vu(L, ax, ay, goc, dai, rong, gia, hat, lop_truoc):
    """Một chiếc lông vũ lửa: dải thon từ gốc ra ngọn, hơi cong lên; gốc vàng, ngọn đỏ chấm thưa."""
    if dai < 3:
        return
    buoc = int(dai * 1.6)
    for q in range(buoc + 1):
        u = q / buoc
        g = math.radians(goc + 14 * u * u * (1 if math.cos(math.radians(goc)) >= 0 else -1))
        cx, cy = ax + math.cos(g) * dai * u, ay - math.sin(g) * dai * u
        nua = rong * (1 - u) ** 0.6 * (1 + 0.25 * math.sin(u * 9 + hat)) + 0.6
        nx, ny = -math.sin(g), -math.cos(g)
        for o in np.arange(-nua, nua + 0.01, 0.7):
            x, y = cx + nx * o, cy + ny * o
            xi, yi = int(x), int(y)
            ng = BAYER[yi % 4, xi % 4]
            if u > 0.7 and ng > (1 - u) / 0.3:
                continue
            c = 1 if u < 0.25 else 2 if u < 0.55 else 3 if u < 0.8 else 4
            if abs(o) < 0.8 and u < 0.6:
                c -= 1
            if abs(o) > nua - 0.8:
                c += 1
            L.cham(x, y, c + gia, chan=10 ** 6 if lop_truoc else -1)


def canh(L, cf, f, P):
    c0, c1 = cf['canh']
    if f < c0 or f > c1 + 2:
        return
    mo = min(1.0, (f - c0 + 1) / 3)                     # xoè dần trong 3 khung
    tan = max(0, f - c1)                                # 1, 2: đang tan
    vo = 7 * math.sin((f - c0) * 1.3)                   # vỗ nhẹ
    ax, ay = cf['LUNG'][0] + P, cf['LUNG'][1] + P
    truoc = cf.get('TRUOC', False)
    if cf.get('NGANG'):
        bo = [(1, 0.82, 1, 18), (1, 1.0, 0, 0)]          # (phía, cỡ, già thêm, lệch góc): cánh xa trước, cánh gần sau
    else:
        bo = [(-1, 1.0, 0, 0), (1, 1.0, 0, 0)]
    for phia, co, gia0, lech in bo:
        # xương cánh: từ vai chếch lên ra ngoài; lông vũ mọc dọc xương, chĩa xuống-ra ngoài, dài dần về mép ngoài
        goc_xuong = 28 + vo + lech
        B = 30 * mo * co * (1 - 0.2 * tan)
        gx = ax + phia * (8 if not cf.get('NGANG') else 2)
        gr = math.radians(goc_xuong)
        so = 9
        for k in range(so - 1, -1, -1):                 # lông ngoài vẽ trước, lông trong đè lên
            t = k / (so - 1)
            bx = gx + phia * math.cos(gr) * B * t
            by = ay - math.sin(gr) * B * t
            goc = -62 + 80 * t ** 1.3 + vo * 0.5 + lech * 0.5
            dai = (12 + 26 * t ** 1.2) * mo * co * (1 - 0.25 * tan)
            g = goc if phia > 0 else 180 - goc
            long_vu(L, bx, by, g, dai, (2.6 + 1.6 * t) * co, gia0 + tan, k * 1.7 + f, truoc)
        # lông phủ dọc xương cánh (sáng nhất)
        long_vu(L, gx, ay, goc_xuong if phia > 0 else 180 - goc_xuong, B * 1.05, 4.0 * co, gia0 + tan - 1, f * 0.7, truoc)
    # tàn lửa bay ra khi cánh tan
    if tan:
        rng = np.random.default_rng(9 + f)
        for _ in range(60):
            phia = rng.choice([-1, 1]) if not cf.get('NGANG') else 1
            g = math.radians(rng.uniform(-10, 95))
            r = rng.uniform(8, 44)
            x = ax + phia * math.cos(g) * r + rng.uniform(-2, 2)
            y = ay - math.sin(g) * r - 3 * tan
            if BAYER[int(y) % 4, int(x) % 4] < 0.8 - 0.3 * tan:
                L.cham(x, y, 2 + tan, chan=10 ** 6 if truoc else -1)


def vong_chan(L, cf, f, P):
    c0, c1 = cf['canh']
    if f < c0 or f > c1 + 1:
        return
    cx, cy = cf['CHAN'][0] + P, cf['CHAN'][1] + P
    mo = min(1.0, (f - c0 + 1) / 2)
    rx, ry = 24 * mo + 4, (24 * mo + 4) * 0.36
    for y in range(int(cy - ry - 3), int(cy + ry + 4)):
        for x in range(int(cx - rx - 3), int(cx + rx + 4)):
            dx, dy = x + 0.5 - cx, (y + 0.5 - cy) / 0.36
            d = rx - math.hypot(dx, dy)
            if 0 <= d <= 3 and BAYER[y % 4, x % 4] < 0.85 - 0.3 * (f > c1):
                L.cham(x, y, 2 + (d > 1.5) + (f > c1), chan=y)
    for n in range(8):
        g = n / 8 * 2 * math.pi + f * 0.5
        bx, by = cx + rx * math.cos(g), cy + ry * math.sin(g)
        ngon_lua(L, bx, by, (7 + 3 * math.sin(f + n)) * mo, 5, 1 + (f > c1), n + f)


def quay(im, g):
    return im.rotate(g, resample=Image.NEAREST, expand=True)


def mo_dan(im, a):
    x = np.array(im).copy(); h, w = x.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    x[BAYER[yy % 4, xx % 4] > a, 3] = 0
    return Image.fromarray(x)


def bay_len(cf, f, W, H, P):
    """Phi tiêu tung lên: khung tha .. tha+3, nhanh dần, có hai bóng mờ phía dưới."""
    n = f - cf['tha']
    if not 0 <= n <= 3:
        return None
    T = Image.open(TIEU).convert('RGBA'); X = Image.open(XOAY).convert('RGBA')
    tx, ty = cf['TAY'][0] + P, cf['TAY'][1] + P
    cao = [10, 28, 56, 92]
    o = Image.new('RGBA', (W, H))
    for lag, al in ((2, 0.3), (1, 0.55)):
        if n - lag >= 0:
            im = mo_dan(quay(X, -(n - lag) * 55), al)
            o.alpha_composite(im, (tx - im.width // 2, ty - cao[n - lag] - im.height // 2))
    for im in (quay(X, -n * 55), quay(T, -n * 40)):
        o.alpha_composite(im, (tx - im.width // 2, ty - cao[n] - im.height // 2))
    return np.array(o)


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
    es = list(range(cf['tha'], len(fs)))
    sau, truoc = [], []
    for f in es:
        L = Lop(W, H, cf['CHAN'][1] + PAD)
        canh(L, cf, f, PAD)
        vong_chan(L, cf, f, PAD)
        b = bay_len(cf, f, W, H, PAD)
        if b is not None:
            m = b[..., 3] > 0; L.t[m] = b[m]
        sau.append(L.s); truoc.append(L.t)
    huong = cf['a'].split('/')[1]
    ra = os.path.join(VFX, f't4_phuong_{huong}', 'game')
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
    M = {"app": "tools/vet_hoa_phuong.py", "name": f"Hoa phi tieu K {huong} - phuong hoa tieu vu", "fps": 16,
         "frames": es[-1] + 1, "loop": False, "anchor": {"kind": "feet"}, "clips": [clip('behind'), clip('front')]}
    json.dump(M, open(os.path.join(ra, 'manifest.json'), 'w'), indent=1)
    print(ten, '->', ra, 'e', es[0], '..', es[-1])
    hinh = []
    for f in range(len(fs)):
        nen = Image.new('RGBA', (W, H)); nen.paste(Image.open(os.path.join(d, fs[f])).convert('RGBA'), (PAD, PAD))
        c = Image.new('RGBA', (W, H))
        if f in es:
            s = sau[es.index(f)].copy()
            s[np.array(nen)[..., 3] > 0, 3] = 0
            c.alpha_composite(Image.fromarray(s))
        c.alpha_composite(nen)
        if f in es:
            c.alpha_composite(Image.fromarray(truoc[es.index(f)]))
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
            o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(os.path.join(xem, f'vet_ph_{t}.png'))
