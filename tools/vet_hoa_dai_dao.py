"""Vệt lửa đòn J của nam đại đao Hỏa (J1_dd_ngang/xuong/len): lưỡi liềm lửa bám đường mũi đao,
lúc trúng sáng nhất, sau đó tan thành lưỡi lửa liếm lên + tàn lửa bay.
- lớp 'behind': vệt lửa (bị người che, không đè lên người)
- lớp 'front' : tàn lửa, chớp lửa ở mũi đao lúc trúng (đè lên người)
Khung hiệu ứng e: e = kt + (i - tr) theo dãy khung đang dùng (xem nhan_vat_pixellab.py, dg()).
Toạ độ tính trên khung gốc của hoạt cảnh (ô PixelLab), góc theo chiều toán học (y hướng lên).

  python tools/vet_hoa_dai_dao.py [ngang|xuong|len|JJ_ngang|JJ_xuong|JJ_len ...] [--xem thu_muc]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOAT = os.path.join(GOC, 'gen_ai/ket_qua/hoa/nam_dai_dao/dl/Dao_sau_lung/animations')
VFX = os.path.join(GOC, 'gen_ai/ket_qua/hoa/vfx')
# lửa: 0 trắng nóng, 1 vàng, 2 cam, 3 đỏ cam, 4 đỏ sẫm
LUA = [(255, 250, 222), (255, 214, 92), (255, 146, 40), (222, 70, 22), (140, 30, 14)]
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0

# huong: hoat canh, day khung dung, khung trung (file), tam cung, ban kinh, AX/BY (det theo truc), chieu quet
#   KHUNG e: (goc duoi, goc dau, do day, do dam, tan) ; tan 0 = moi chem, >0 = dang tan (so khung sau trung)
DON = {
    'ngang': dict(a='J1_dd_ngang/west', ks=(0, 2, 4, 5, 6, 7, 9, 10, 11, 12), kt=9,
                  TAM=(68.0, 72.0), R=47.0, AX=1.0, BY=1.0,
                  KHUNG={8: (40, 80, 3.0, 0.6, 0), 9: (78, 221, 17.0, 1.0, 0), 10: (100, 224, 14.0, 0.95, 1),
                         11: (140, 224, 10.0, 0.8, 2), 12: (180, 224, 6.0, 0.6, 3)},
                  MUI=(31, 104)),
    'xuong': dict(a='J1_dd_xuong/south', ks=(0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12), kt=8,
                  TAM=(95.0, 85.0), R=57.0, AX=1.0, BY=0.92,
                  KHUNG={7: (100, 145, 3.0, 0.6, 0), 8: (145, -37, 19.0, 1.0, 0), 9: (110, -40, 15.0, 0.95, 1),
                         10: (60, -40, 10.0, 0.8, 2), 11: (15, -40, 6.0, 0.6, 3)},
                  MUI=(142, 121)),
    'len':   dict(a='J1_dd_len/north', ks=(0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12), kt=6,
                  TAM=(95.0, 80.0), R=58.0, AX=1.0, BY=0.92,
                  KHUNG={5: (88, 108, 3.0, 0.6, 0), 6: (108, -29, 19.0, 1.0, 0), 7: (80, -32, 15.0, 0.95, 1),
                         8: (40, -32, 10.0, 0.8, 2), 9: (5, -32, 6.0, 0.6, 3)},
                  MUI=(146, 108)),
    # JJ: quet ngang -> cung bau duc det (vong nam ngang nhin cheo); TRUOC = khoang goc ve de len nguoi (nua vong gan may quay)
    'JJ_ngang': dict(a='J2_dd_ngang/west', ks=(0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12), kt=7, TEN='dd_quet',
                  TAM=(100.0, 98.0), R=55.0, AX=1.0, BY=0.26, TRUOC=(-175, -5),
                  KHUNG={6: (20, -10, 8.0, 0.6, 0), 7: (10, -200, 36.0, 1.0, 0), 8: (-40, -203, 30.0, 0.95, 1),
                         9: (-100, -203, 20.0, 0.8, 2), 10: (-150, -203, 11.0, 0.6, 3)},
                  MUI=(47, 92)),
    'JJ_xuong': dict(a='J2_dd_xuong/south', ks=(0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12), kt=9, TEN='dd_quet',
                  TAM=(106.0, 100.0), R=60.0, AX=1.0, BY=0.42, TRUOC=(-175, -5),
                  KHUNG={8: (8, -60, 16.0, 0.85, 0), 9: (5, -194, 30.0, 1.0, 0), 10: (-50, -197, 25.0, 0.95, 1),
                         11: (-110, -197, 17.0, 0.8, 2), 12: (-155, -197, 10.0, 0.6, 3)},
                  MUI=(48, 94)),
    'JJ_len':   dict(a='J2_dd_len_c/north', ks=tuple(range(13)), kt=9, TEN='dd_quet',
                  TAM=(95.0, 88.0), R=62.0, AX=1.0, BY=0.48, TRUOC=(-175, -5),
                  KHUNG={8: (-178, -95, 15.0, 0.85, 0), 9: (-180, -4, 28.0, 1.0, 0), 10: (-130, -2, 23.0, 0.95, 1),
                         11: (-75, -2, 16.0, 0.8, 2), 12: (-35, -2, 9.0, 0.6, 3)},
                  MUI=(155, 92)),
}


def goc_trong(g, duoi, dau):
    """g nằm giữa đuôi và đầu (đi theo chiều quét); trả về t 0 đuôi -> 1 đầu, hoặc None."""
    tong = dau - duoi
    d = g - duoi
    if tong > 0:
        d %= 360
    else:
        d = -((-d) % 360)
    t = d / tong if tong else 0
    return t if 0 <= t <= 1 else None


def ve_cung(W, H, cf, k):
    duoi, dau, day, dam, tan = cf['KHUNG'][k]
    tx, ty = cf['TAM']; R = cf['R']; AX, BY = cf['AX'], cf['BY']
    a = np.zeros((H, W, 4), np.uint8)
    b = np.zeros((H, W, 4), np.uint8)
    tr = cf.get('TRUOC')
    rng = np.random.default_rng(100 + k)
    pha = rng.uniform(0, 6.28, 3)
    for y in range(H):
        for x in range(W):
            dx, dy = (x + 0.5 - tx) / AX, -(y + 0.5 - ty) / BY
            g = math.degrees(math.atan2(dy, dx))
            t = goc_trong(g, duoi, dau)
            if t is None:
                continue
            r = math.hypot(dx, dy)
            # mep lua lem nhem: day dao dong theo goc, nhay theo khung
            gr = math.radians(g)
            song = 1 + 0.30 * math.sin(gr * 11 + pha[0]) + 0.22 * math.sin(gr * 23 + pha[1]) + 0.14 * math.sin(gr * 41 + pha[2])
            d = day * (t ** 0.75) * (1 - max(t - 0.88, 0) * 7) * song
            if tan:
                d *= 1 - 0.12 * tan
            if d < 0.7:
                continue
            u = (R + 1.5 - r) / d          # 0 mep ngoai (duong mui dao) -> 1 mep trong
            if tan:                         # lua liem len: mep trong bi day ra ngoai theo chieu dung
                u -= 0.15 * tan * max(dy / max(r, 1), 0)
            if not (0 <= u <= 1):
                continue
            nguong = BAYER[y % 4, x % 4]
            if t < 0.4 and nguong > (t / 0.4) * dam:      # duoi tan bang cham thua
                continue
            if tan and nguong < 0.18 * tan * (1 - t):      # dang tan: thung lo cho dut khuc
                continue
            c = 0 if u < 0.12 else 1 if u < 0.3 else 2 if u < 0.55 else 3 if u < 0.8 else 4
            if u > 0.8 and nguong < (u - 0.8) * 4:          # mep trong: cham thua cho mem
                continue
            c = min(c + tan, 4) if not (tan == 1 and u < 0.15) else c
            if dam < 0.6:
                c = min(c + 1, 4)
            (b if tr and tr[0] <= g <= tr[1] else a)[y, x] = LUA[c] + (255,)
    return a, b


def diem_cung(cf, g, r_them=0.0):
    tx, ty = cf['TAM']
    gr = math.radians(g)
    return tx + (cf['R'] + r_them) * cf['AX'] * math.cos(gr), ty - (cf['R'] + r_them) * cf['BY'] * math.sin(gr)


def tan_lua(W, H, cf):
    """Tàn lửa: sinh dọc vệt lúc trúng, bay văng theo hướng quét + bốc lên, nhạt dần. Trả về {e: mảng}."""
    k0 = cf['kt']
    duoi, dau = cf['KHUNG'][k0][:2]
    rng = np.random.default_rng(7)
    ra = {k: np.zeros((H, W, 4), np.uint8) for k in cf['KHUNG'] if k >= k0}
    chieu = 1 if dau > duoi else -1
    for _ in range(70):
        t = rng.uniform(0.35, 1.0)
        g = duoi + (dau - duoi) * t
        x, y = diem_cung(cf, g, rng.uniform(-6, 2))
        tg = math.radians(g + 90 * chieu)                       # tiếp tuyến theo chiều quét
        v = rng.uniform(1.5, 4.5)
        vx, vy = math.cos(tg) * v * cf['AX'], -math.sin(tg) * v * cf['BY']
        vx += rng.uniform(-1, 1); vy += rng.uniform(-1.5, 0.5)
        sinh = k0 + (0 if t > 0.7 else 1)
        song = int(rng.integers(2, 5))
        for k in ra:
            tuoi = k - sinh
            if tuoi < 0 or tuoi >= song:
                continue
            px, py = x + vx * (tuoi + 1), y + vy * (tuoi + 1) - 1.2 * tuoi * tuoi
            c = min(int(tuoi * 4 / song) + (0 if t > 0.8 else 1), 4)
            xi, yi = int(px), int(py)
            for ox, oy in ((0, 0), (1, 0), (0, 1), (1, 1)) if tuoi == 0 and t > 0.8 else ((0, 0), (1, 0)) if tuoi < 2 else ((0, 0),):
                if 0 <= xi + ox < W and 0 <= yi + oy < H:
                    ra[k][yi + oy, xi + ox] = LUA[c] + (255,)
    # chop lua o mui dao luc trung va khung sau
    mx, my = cf['MUI']
    for k, n, ban, c0 in ((k0, 16, 9, 0), (k0 + 1, 12, 12, 1), (k0 + 2, 6, 14, 2)):
        if k not in ra:
            continue
        for i in range(n):
            g = rng.uniform(0, 2 * math.pi)
            for s in range(int(rng.uniform(3, ban))):
                d = s + (k - k0) * 3
                xi, yi = int(mx + math.cos(g) * d), int(my - abs(math.sin(g)) * d * 0.9)
                if 0 <= xi < W and 0 <= yi < H and BAYER[yi % 4, xi % 4] < 1 - s / 14:
                    ra[k][yi, xi] = LUA[min(c0 + s // 4, 4)] + (255,)
    return ra


def lam(ten, xem=None):
    cf = dict(DON[ten]); cf.setdefault('kt', cf['kt'])
    d = os.path.join(HOAT, cf['a'])
    fs = sorted(os.listdir(d))
    W, H = Image.open(os.path.join(d, fs[0])).size
    hop = None
    for f in fs:
        bb = Image.open(os.path.join(d, f)).getchannel('A').getbbox()
        if bb:
            hop = bb if hop is None else (min(hop[0], bb[0]), min(hop[1], bb[1]), max(hop[2], bb[2]), max(hop[3], bb[3]))
    neo_x, neo_y = (hop[0] + hop[2] - 1) / 2, hop[3] - 1
    ks = list(range(min(cf['KHUNG']), max(cf['KHUNG']) + 1))
    tl = tan_lua(W, H, cf)
    rong = np.zeros((H, W, 4), np.uint8)
    cung = [ve_cung(W, H, cf, k) if k in cf['KHUNG'] else (rong, rong) for k in ks]
    sau = [c[0] for c in cung]
    truoc = []
    for c, k in zip(cung, ks):
        t = c[1].copy(); e = tl.get(k, rong); m = e[..., 3] > 0; t[m] = e[m]; truoc.append(t)
    huong = cf['a'].split('/')[1]
    ra = os.path.join(VFX, f"{cf.get('TEN', 'dd_chem')}_{huong}", 'game')
    os.makedirs(ra, exist_ok=True)
    cot = len(ks)
    for lop, fr in (('behind', sau), ('front', truoc)):
        S = Image.new('RGBA', (W * cot, H))
        for i, a in enumerate(fr):
            S.paste(Image.fromarray(a), (i * W, 0))
        S.save(os.path.join(ra, lop + '.png'))
    clip = lambda lop: {"name": lop, "depth": "back" if lop == 'behind' else "front", "loop": False,
                        "start_frame": ks[0], "frames": cot, "frame": {"w": W, "h": H},
                        "sheets": [{"file": lop + ".png", "first_frame": 0, "frames": cot, "columns": cot, "rows": 1}],
                        "offset": {"x": int(round(-neo_x)), "y": int(round(-neo_y))}}
    M = {"app": "tools/vet_hoa_dai_dao.py", "name": f"Hoa dai dao {ten} {huong} - vet lua", "fps": 16,
         "frames": ks[-1] + 1, "loop": False, "anchor": {"kind": "feet"}, "clips": [clip('behind'), clip('front')]}
    json.dump(M, open(os.path.join(ra, 'manifest.json'), 'w'), indent=1)
    print(ten, '->', ra, 'e', ks[0], '..', ks[-1])
    # xem: cac khung dang dung, hieu ung theo e = kt + (i - tr)
    tr = cf['ks'].index(cf['kt'])
    hinh = []
    for i, k in enumerate(cf['ks']):
        nen = Image.open(os.path.join(d, 'frame_%03d.png' % k)).convert('RGBA')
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
            o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(os.path.join(xem, f'vet_dd_{t}.png'))
