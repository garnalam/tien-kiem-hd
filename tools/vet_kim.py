"""Hieu ung don danh he Kim (nam giao / nu kiem), lam tu dong theo tung hoat canh moi:
tim mui vu khi (diem thep xa than nhat) o moi khung roi phat hat sang vang kim theo duong mui do.
- vet: dai sang quet tu mui khung truoc toi mui khung trung, sau do co ngan va tan dan
- tia lua vang bay ra tu mui luc trung, chop sang + vong toa
- dap (JJJ nam): vong chan bau duc tren mat dat + manh vang bat len
- xoay (JJJ nu): vong sang quanh nguoi
- bach diem (K nam): nhieu mui dam ao lien hoan, nhat cuoi chop lon
- kim quang (K nu): hat sang tu lai mui kiem khi gio cao, cot sang giang xuong luc bo, vong chan lon, hat bay len
Doc day khung / khung trung tu BO trong tools/nhan_vat_pixellab.py; ghi gen_ai/ket_qua/kim/vfx/kimv_<bo>_<don>_<huong>/game.
Hieu ung khung e = i - tr + kt (giong nhan_vat_pixellab.py).

  python tools/vet_kim.py            (o thu muc project)  roi  python tools/nhan_vat_pixellab.py kim_giao kim_kiem
"""
import json
import math
import os
import sys
import zlib

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhan_vat_pixellab import BO  # noqa: E402

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
VANG = np.array([(255, 253, 236), (255, 236, 150), (246, 198, 72), (206, 142, 38), (140, 88, 26)])
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
PAD = 56
KIEU = {'kim_giao': {'j1': 'dam', 'dam': 'dam', 'j2': 'quet', 'hat': 'quet', 'j3': 'dap', 'chieu': 'bach'},
        'kim_kiem': {'j1': 'quet', 'dam': 'quet', 'j2': 'quet', 'hat': 'quet', 'j3': 'xoay', 'chieu': 'quang'}}
TEN = {'kim_giao': 'giao', 'kim_kiem': 'kiem'}


def thu_muc(B, a, h):
    for s in (B['trang_thai'], 'Idle'):
        p = f"{GOC}/{B['dl']}/{s}/animations/{a}/{h}"
        if os.path.isdir(p):
            return p
    raise FileNotFoundError(a)


def phan_tich(im):
    """(tam than, mui vu khi) trong toa do khung."""
    x = np.array(im).astype(int)
    A = x[..., 3] > 127
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
    L = r * 0.3 + g * 0.59 + b * 0.11
    thep = A & ((mx - mn) / np.maximum(mx, 1) < 0.22) & (L > 140)
    ys, xs = np.nonzero(A & ~thep)
    P = (float(np.median(xs)), float(np.median(ys)))
    ys, xs = np.nonzero(thep if thep.sum() > 3 else A)
    d = np.hypot(xs - P[0], ys - P[1]); j = int(np.argmax(d))
    return P, (float(xs[j]), float(ys[j]))


class Ve:
    def __init__(s, W, H):
        s.W, s.H = W, H
        s.a = np.zeros((H, W)); s.n = np.zeros((H, W))
        s.yy, s.xx = np.mgrid[:H, :W]

    def cham(s, x, y, r, a, n):
        x += PAD; y += PAD
        x0, x1 = int(max(0, x - r - 1)), int(min(s.W, x + r + 2))
        y0, y1 = int(max(0, y - r - 1)), int(min(s.H, y + r + 2))
        if x0 >= x1 or y0 >= y1:
            return
        m = (s.xx[y0:y1, x0:x1] - x) ** 2 + (s.yy[y0:y1, x0:x1] - y) ** 2 <= max(r, 0.5) ** 2
        s.a[y0:y1, x0:x1][m] = np.maximum(s.a[y0:y1, x0:x1][m], a)
        s.n[y0:y1, x0:x1][m] = np.maximum(s.n[y0:y1, x0:x1][m], n)

    def dai(s, pts, w, a, n, tu=0.0):
        """dai sang theo duong pts (duoi -> dau); tu: bo phan duoi (0..1)."""
        k = len(pts)
        for j, (x, y) in enumerate(pts):
            t = j / max(k - 1, 1)
            if t < tu:
                continue
            tt = (t - tu) / max(1 - tu, 1e-6)
            s.cham(x, y, 0.6 + w * tt ** 0.8, a * (0.3 + 0.7 * tt), n * (0.25 + 0.75 * tt))

    def vong(s, cx, cy, rx, ry, day, a, n):
        cx += PAD; cy += PAD
        d = np.sqrt(((s.xx - cx) / max(rx, 1)) ** 2 + ((s.yy - cy) / max(ry, 1)) ** 2)
        m = np.abs(d - 1) * min(rx, ry * 2.5) <= day / 2
        s.a[m] = np.maximum(s.a[m], a); s.n[m] = np.maximum(s.n[m], n)

    def anh(s):
        on = s.a > BAYER[s.yy % 4, s.xx % 4] * 0.95 + 0.02
        ci = np.clip(((1 - s.n) * 4.6).astype(int), 0, 4)
        o = np.zeros((s.H, s.W, 4), np.uint8)
        o[..., :3] = VANG[ci]; o[..., 3] = np.where(on, 255, 0)
        return Image.fromarray(o)


def duong(P, A, B, so=40):
    """mui A -> mui B vong quanh tam P (noi suy goc va ban kinh)."""
    ga, gb = math.atan2(A[1] - P[1], A[0] - P[0]), math.atan2(B[1] - P[1], B[0] - P[0])
    ra, rb = math.hypot(A[0] - P[0], A[1] - P[1]), math.hypot(B[0] - P[0], B[1] - P[1])
    dg = (gb - ga + math.pi) % (2 * math.pi) - math.pi
    return [(P[0] + (ra + (rb - ra) * t) * math.cos(ga + dg * t), P[1] + (ra + (rb - ra) * t) * math.sin(ga + dg * t))
            for t in np.linspace(0, 1, so)]


def tia(rng, goc, so, toc, xoe=1.2, nang=0.5):
    """hat bay: (goc phat, van toc x/y, tuoi)"""
    out = []
    for _ in range(so):
        g = goc + rng.uniform(-xoe, xoe); v = rng.uniform(*toc)
        out.append((v * math.cos(g), v * math.sin(g) - rng.uniform(0, 2), int(rng.integers(3, 7)), nang))
    return out


def lam_mot(B, ten_bo, don, h, kieu):
    d = B[don]; a = d[1][h] if isinstance(d[1], dict) else d[1]
    ks, _, tr, kt = d[2][h]
    p = thu_muc(B, a, h); fs = sorted(os.listdir(p))
    ims = [Image.open(f'{p}/{f}').convert('RGBA') for f in fs]
    W, H = ims[0].size
    hop = None
    for im in ims:
        b = im.getchannel('A').getbbox()
        if b:
            hop = b if hop is None else (min(hop[0], b[0]), min(hop[1], b[1]), max(hop[2], b[2]), max(hop[3], b[3]))
    PT = [phan_tich(ims[k]) for k in ks]
    P = [x[0] for x in PT]; M = [x[1] for x in PT]
    n = len(ks); rng = np.random.default_rng(zlib.crc32(f'{ten_bo}{don}{h}'.encode()))
    Pt, Mt = P[tr], M[tr]
    huong = math.atan2(Mt[1] - Pt[1], Mt[0] - Pt[0])
    ra = [math.hypot(M[i][0] - P[i][0], M[i][1] - P[i][1]) for i in range(n)]
    vet = duong(Pt, M[tr - 1], Mt) if tr > 0 else [Mt]
    if kieu == 'dam':                       # dam thang: luong sang doc than giao, tu sau mui ra mui
        L = max(ra[tr] * 0.9, 26.0)
        vet = [(Mt[0] - math.cos(huong) * L * (1 - t), Mt[1] - math.sin(huong) * L * (1 - t)) for t in np.linspace(0, 1, 40)]
    hat = tia(rng, huong, 16, (2.5, 6.5))
    dat = tia(rng, -math.pi / 2, 14, (2.0, 5.5), xoe=1.3) if kieu in ('dap', 'quang') else []
    khung = []
    for i in range(n):
        v = Ve(W + 2 * PAD, H + 2 * PAD); s = i - tr
        if kieu == 'bach' and s < 0:          # mui dam ao lien hoan truoc nhat cuoi
            i0 = next((j for j in range(1, n) if ra[j] > 0.8 * max(ra)), tr)
            if i >= i0:
                for _ in range(2):
                    lech = rng.uniform(-11, 11); r0 = ra[tr] * rng.uniform(0.35, 0.6); r1 = ra[tr] * rng.uniform(0.95, 1.25)
                    c, sn = math.cos(huong), math.sin(huong)
                    x0, y0 = Pt[0] + c * r0 - sn * lech, Pt[1] + sn * r0 + c * lech
                    x1, y1 = Pt[0] + c * r1 - sn * lech, Pt[1] + sn * r1 + c * lech
                    v.dai([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t) for t in np.linspace(0, 1, 30)], 1.6, 0.9, 0.9)
                    v.cham(x1, y1, 1.8, 1, 1)
        if kieu == 'quang' and -7 <= s < 0:   # hat sang tu lai mui kiem
            for j in range(7):
                g = rng.uniform(0, 2 * math.pi); r = 26 * (1 + s / 8) * rng.uniform(0.6, 1.1) + 4
                v.cham(M[i][0] + r * math.cos(g), M[i][1] + r * math.sin(g), 1.0, 0.85, 0.7)
            v.cham(M[i][0], M[i][1], 2 + (7 + s) * 0.4, 0.9, 1)
        if s == -1 and tr > 1 and kieu != 'dam':   # vet mo truoc trung
            v.dai(duong(P[i], M[i - 1], M[i]), 2.0, 0.45, 0.5)
        if 0 <= s <= 3 and kieu != 'bach':    # vet chinh, co ngan dan
            w = (5.5 if kieu in ('quet', 'xoay') else 4.0) * (1, 0.75, 0.5, 0.3)[s]
            v.dai(vet, w, (1, 0.8, 0.55, 0.3)[s], (1, 0.75, 0.5, 0.3)[s], tu=(0, 0.35, 0.6, 0.8)[s])
        if kieu == 'bach' and 0 <= s <= 2:    # nhat cuoi: luong sang dai
            r0, r1 = ra[tr] * 0.2, ra[tr] * (1.9 + 0.3 * s)
            c, sn = math.cos(huong), math.sin(huong)
            v.dai([(Pt[0] + c * (r0 + (r1 - r0) * t), Pt[1] + sn * (r0 + (r1 - r0) * t)) for t in np.linspace(0, 1, 60)],
                  (4.5, 3, 1.6)[s], (1, 0.7, 0.4)[s], (1, 0.7, 0.45)[s], tu=(0, 0.4, 0.7)[s])
        if 0 <= s <= 2:                       # chop o mui
            if s == 0:
                v.cham(Mt[0], Mt[1], 4.5, 1, 1)
                for g in range(4):
                    gg = huong + g * math.pi / 2 + math.pi / 4
                    v.dai([(Mt[0] + math.cos(gg) * r, Mt[1] + math.sin(gg) * r) for r in np.linspace(12, 0, 14)], 1.2, 1, 1)
            else:
                v.vong(Mt[0], Mt[1], 5 + 5 * s, 5 + 5 * s, 2.2 - 0.6 * s, 0.9 - 0.3 * s, 0.8 - 0.25 * s)
        if s >= 0:                            # tia lua vang
            for vx, vy, tuoi, g in hat:
                if s <= tuoi:
                    x, y = Mt[0] + vx * s * 1.4, Mt[1] + vy * s * 1.4 + g * s * s
                    v.cham(x, y, 1.2 if s < tuoi - 1 else 0.6, 1 - s / (tuoi + 1) * 0.6, 1 - s / (tuoi + 1))
        if kieu in ('dap', 'quang') and s >= 0:   # vong chan tren mat dat + manh bat len
            to = 1.5 if kieu == 'quang' else 1.0
            rx = (10 + 9 * s) * to
            if s <= 6:
                v.vong(Mt[0], Mt[1], rx, rx * 0.32, max(3.2 - 0.4 * s, 1.2), 1 - 0.13 * s, 1 - 0.14 * s)
            for vx, vy, tuoi, g in dat:
                if s <= tuoi + 1:
                    v.cham(Mt[0] + vx * s * 1.6, Mt[1] + vy * s * 1.8 + 0.55 * s * s, 1.3, 1 - s * 0.12, 0.8 - s * 0.1)
        if kieu == 'quang' and 0 <= s <= 3:   # cot sang giang xuong
            w = (8, 6, 3.5, 1.5)[s]
            v.dai([(Mt[0], y) for y in np.linspace(-PAD, Mt[1], 260)], w, (1, 0.85, 0.6, 0.35)[s], (1, 0.85, 0.6, 0.4)[s])
        if kieu == 'xoay' and 0 <= s <= 2:    # vong sang quanh nguoi
            r = ra[tr] * (0.95 + 0.12 * s)
            v.vong(Pt[0], Pt[1] + 6, r, r * 0.42, 2.6 - 0.6 * s, 0.85 - 0.25 * s, 0.85 - 0.25 * s)
        khung.append(v.anh())
    ten = f'kimv_{TEN[ten_bo]}_{don}'
    ra_ = f"{GOC}/gen_ai/ket_qua/kim/vfx/{ten}_{h}/game"; os.makedirs(ra_, exist_ok=True)
    sh = Image.new('RGBA', ((W + 2 * PAD) * n, H + 2 * PAD))
    for i, f in enumerate(khung):
        sh.alpha_composite(f, (i * (W + 2 * PAD), 0))
    sh.save(f'{ra_}/whole.png')
    cx = (hop[0] + hop[2] - 1) / 2
    M_ = {'app': 'tools/vet_kim.py', 'name': f'{ten} {h}', 'fps': 16, 'frames': kt - tr + n, 'loop': False,
          'anchor': {'kind': 'feet'},
          'clips': [{'name': 'whole', 'depth': 'both', 'loop': False, 'start_frame': kt - tr, 'frames': n,
                     'frame': {'w': W + 2 * PAD, 'h': H + 2 * PAD},
                     'sheets': [{'file': 'whole.png', 'first_frame': 0, 'frames': n, 'columns': n, 'rows': 1}],
                     'offset': {'x': -PAD - int(math.floor(cx + 0.5)), 'y': -PAD - (hop[3] - 1)}}]}
    json.dump(M_, open(f'{ra_}/manifest.json', 'w'), indent=1)
    return ten


if __name__ == '__main__':
    for tb in ('kim_giao', 'kim_kiem'):
        B = BO[tb]
        for don, kieu in KIEU[tb].items():
            for h in ('west', 'south', 'north'):
                print(lam_mot(B, tb, don, h, kieu), h, kieu)
