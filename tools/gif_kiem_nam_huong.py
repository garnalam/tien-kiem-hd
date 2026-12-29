"""Kiếm nam, 5 chiêu làm lại, hướng xuống (south) và lên (north): cùng nhịp, cùng hiệu ứng với bản ngang đã duyệt (tools/gif_kiem_nam_b3.py chiêu 1, gif_kiem_nam_b3b.py chiêu 2-5).
NHAN=6 python tools/gif_kiem_nam_huong.py <1..5> [south|north khung,.. ảnh soi]     dáng: tools/chieu_kiem_nam_huong.py + don_kiem_nam_huong.py; ra gen_ai/tong_hop/kiem_nam_b3_chieu<n>_doc.gif (trái: xuống, phải: lên)"""
import os, sys, math, json; sys.path.insert(0, 'tools')
import gif_kiem_nam_b3 as b3, gif_kiem_nam_b3b as bb
from gif_kiem_nam_b3b import *
from gif_kiem_nam_b3b import _P, _m, _bong, _nhuom, _khung_dt, _dau, _vang
import chieu_kiem_nam_huong as ch
KY, HS, XG = 30., .82, 640; CATD = (XG - 272, 24, XG + 272, 650); NGUOC = {'south': 'north', 'north': 'south'}; SG = {'south': 1, 'north': -1}; LE = 24
YC = {1: 430, 2: 440, 3: 440, 4: 440, 5: 430}; LEDT = {1: 70, 2: 70, 3: 70, 4: 60, 5: 64}; CUOI = {'u1', 'e'}
def dat_cat(c): b3.CAT = bb.CAT = c; b3.W_ = bb.W_ = c[2] - c[0]; b3.H_ = bb.H_ = c[3] - c[1]


# ---- khung người theo giờ. A: tên động tác -> theo hướng (đoạn, các khung). Mỗi nhát: (khung lấy đà, khung vung, khung từ lúc trúng)
R = range
DA = {'south': {'vao': ('a1', [0, 3], [4], [5, 7, 9, 11, 13]), 'ngang': ('a2', [0, 1, 2], [3], [5, 6, 7, 8, 10, 12, 14, 16]), 'keo': ('a8', [0, 1], [2], [6, 7, 9, 11, 13, 15, 17, 19]), 'hat': ('a4', [0, 1], [2, 5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]),
                'bo': ('a5', [0, 1, 2, 4], [6], [7, 8, 9, 10, 11, 13, 15, 17, 19]), 'vai': ('a11', [1, 3, 4], [5, 6], [8, 10]), 'cheo': ('a7', [0, 1], [3], [4, 5, 6, 7, 9, 11, 13]), 'dam': ('a9', [0], [1], [2, 3, 4, 5, 6, 8, 10]), 'rut': ('a10', [0, 2], [4], [5, 6, 7, 8, 9, 10, 12, 14, 16, 18]), 'damv': ('a12', [0, 1], [2, 3], [4, 5, 6, 7, 8, 10]),
                'gio': ('a13', [0, 3, 4], [5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]), 'khien': ('a17', [0, 1, 2], [4], [6, 7, 8, 9]), 'ha': ('a18', [1], [2], [3, 4, 5]), 'len': ('u0', [0, 1], [2, 3], [5, 7, 9]), 'bat': ('u2', [1, 2, 3], [4], [6, 14, 15, 16, 17]), 'nhay': ('u3', [0, 1], [2], [3, 4, 5, 6, 7, 8, 9, 10, 11]), 'giang': ('u4', [0, 1, 2, 3], [5, 6], [7, 8, 9, 10, 11, 13, 15, 17, 19]),
                'k1': ('u5', [1], [2], [5, 6, 7]), 'k2': ('u5', [6], [7], [8, 9, 10]), 'k3': ('u5', [11], [12], [15, 16]), 'k4': ('u5', [28], [29], [31, 32]), 've': ('a14', [0, 1, 2], [], []), 've2': ('a16', [7, 8, 9, 10, 12, 14, 16, 18, 20], [], []), 'veq': ('a15', [0, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20], [], []), 'ved': ('a16', [0, 2, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20], [], [])},
      'north': {'vao': ('a1', [0], [0], [2, 3, 4, 5, 6, 7, 8]), 'ngang': ('a2', [0, 1], [2], [4, 5, 6, 7, 8, 9, 10, 12, 14]), 'keo': ('a8', [0, 2, 4], [5], [14, 15, 16, 17, 18, 19]), 'hat': ('a4', [0, 2], [4, 5, 6], [7, 8, 9, 10, 11, 12, 13, 14, 15, 16]),
                'bo': ('a5', [0, 2, 4, 5], [7], [9, 10, 11, 12, 13, 14, 15, 17, 19]), 'vai': ('a11', [1, 2, 3], [5, 6], [7, 8, 9]), 'cheo': ('a7', [0, 4], [6, 7], [8, 9, 10, 11, 12, 13, 15]), 'dam': ('a9', [0, 1], [2], [3, 4, 5, 6, 7, 8, 9]), 'rut': ('a10', [0, 2], [3, 4], [5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18]), 'damv': ('a12', [0, 1], [2, 4], [5, 6, 7, 8, 9, 10]),
                'gio': ('a13', [0, 2, 3, 4], [5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]), 'khien': ('a17', [0, 1, 2], [4], [6, 7, 8, 9]), 'ha': ('a18', [0], [1], [2, 3, 4]), 'len': ('u0', [0, 2], [3, 5], [7, 8, 10]), 'bat': ('u2', [1, 2, 3], [4, 5], [6, 7, 8, 9, 10]), 'nhay': ('u3', [0, 1], [2], [3, 4, 5, 6, 7, 8, 9, 10, 11]), 'giang': ('u4', [0, 1, 2, 3, 4], [6, 7], [8, 9, 10, 11, 12, 13, 15, 17, 19]),
                'k1': ('a10', [2], [3, 4], [5, 6, 7]), 'k2': ('a2', [1], [2], [4, 5, 6]), 'k3': ('a10', [3], [4], [5, 6, 7]), 'k4': ('a4', [4], [5, 6], [7, 8, 9]), 've': ('a14', [0, 2, 4], [], []), 've2': ('a14', [7, 8, 9, 10, 12, 14, 16, 17, 18, 19, 20], [], []), 'veq': ('a15', [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20], [], []), 'ved': ('a16', [0, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20], [], [])}}
GONG = {'south': ('a1', [6, 8, 10, 12, 14, 16, 18, 20]), 'north': ('a1', [4, 6, 8, 10, 12, 14, 16, 18, 20])}      # thủ thấp, tóc và áo bay
# lịch múa: (giờ trúng, tên động tác); giờ là số hoặc hàm của z
def lich(z):
    T = z.T
    if z.so == 1: return [(.09, 'vao', .0), (T[0], 'ngang', .1), (T[1], 'nhay', .27), (T[2], 'giang', .47), (T[3], 'keo', .7), (T[4], 'dam', .9), (T[5], 'rut', 1.08), (1.42, 'gong', 1.38), (z.TL, 'ngang', z.TL - .13), (z.TL + .75, 'veq', z.TL + .72)]
    if z.so == 2: return [(.17, 'vao', .0), (T[0], 'hat', .24), (T[1], 'bo', .66), (1.33, 'keo', 1.2), (T[2], 'ngang', 1.46), (1.96, 'nhay', 1.8), (T[3], 'giang', 2.04), (2.8, 'keo', 2.62), (T[4], 'dam', 3.04), (3.72, 'ved', 3.7)]
    if z.so == 3: return [(.06, 'vao', .0), (T[0], 'ngang', .08), (.33, 'vai', .24), (T[1], 'cheo', .36), (T[2], 'keo', .54), (T[3], 'ngang', .77), (1.1, 'ha2', .99), (1.2, 'gong', 1.18), (T[4], 'hat', 1.52), (T[5], 'bo', 1.98), (2.85, 've', 2.8), (2.96, 've2', 2.95)]
    if z.so == 4: S = z.S; return [(.26, 'len', .0), (.42, 'luot', .4), (T[1], 'bat', 1.45), (T[2], 'k1', 1.68), (T[3], 'k2', 1.86), (T[4], 'k3', 2.04), (T[5], 'k4', 2.16), (T[6], 'giang', 2.3), (3.12, 've', 3.08), (3.22, 've2', 3.2)]
    return [(T[0], 'khien', .2), (.62, 'ha', .57), (T[1], 'ngang', .64), (.87, 'vai', .79), (T[2], 'damv', .88), (1.42, 'gio', 1.18), (T[-1], 'bo', 1.98), (2.95, 've', 2.92), (3.05, 've2', 3.04)]
def xep_khung(z, h):
    L = []; K = lich(z)
    for j, (th, ten, t0) in enumerate(K):
        t1 = K[j + 1][2] if j + 1 < len(K) else z.S[-1] + .2; L = [q for q in L if q[0] < t0 - 1e-6]
        if ten == 'gong': c, F = GONG[h]; n = int((t1 - t0) / .06) + 1; L += [(t0 + .06 * i, c, F[min(i, 2 * len(F) - 2 - i) % len(F)] if i < 2 * len(F) else F[0], ten) for i in range(n)]; continue
        if ten == 'luot': n = int((t1 - t0) / .045) + 1; L += [(t0 + .045 * i, 'u1', i % 20, ten) for i in range(n)]; continue
        if ten == 'ha2': c, da, vu, tr = {'south': ('a3', [1], [4], [5, 6, 8]), 'north': ('a10', [3], [4], [5, 6, 8])}[h]
        else: c, da, vu, tr = DA[h][ten]
        if not vu: L += [(t0 + i * .055, c, k, ten) for i, k in enumerate(da)]; continue
        dv = min(.034, (th - t0) / (len(vu) + len(da) * .6)); tv = th - dv * len(vu); L += [(t0 + (tv - t0) * i / len(da), c, k, ten) for i, k in enumerate(da)] + [(tv + dv * i, c, k, ten) for i, k in enumerate(vu)]; ke = min(.06, max(.034, (t1 - th) / max(1, len(tr)))); L += [(th + ke * i, c, k, ten) for i, k in enumerate(tr)]
    L = sorted((q for q in L), key=lambda q: q[0]); return L
# vệt: tên -> (chiều, dẹt, góc đầu ép, góc cuối ép); chiều -1 ngược kim đồng hồ
VET = {'south': {'ngang': (-1, .62, 285, 78), 'hat': (-1, .9, 265, 25), 'bo': (-1, 1., 25, 232), 'keo': (1, .6, 130, 279), 'cheo': (-1, 1., 40, 234), 'rut': (1, .7, 165, 279), 'nhay': (1, .8, 95, 365), 'giang': (-1, 1., 62, 232), 'bat': (1, .9, 190, 368), 'k1': (1, 1., -8, 108), 'k2': (1, .5, 105, 268), 'k3': (-1, .5, 268, 85), 'k4': (1, .9, 118, 352)},
       'north': {'ngang': (-1, .8, 100, -80), 'hat': (-1, .85, 112, -55), 'bo': (-1, 1., 60, -118), 'keo': (1, .6, 243, 440), 'cheo': (-1, 1., 75, -118), 'rut': (1, .8, -60, 78), 'nhay': (1, .9, 278, 368), 'giang': (-1, 1., 90, -118), 'bat': (-1, .85, 130, 3), 'k1': (1, .8, -60, 78), 'k2': (-1, .8, 100, -80), 'k3': (1, .8, -60, 78), 'k4': (-1, .85, 112, -55)}}
# từng nhát: (thứ tự trúng, tên, dày, dài)
CHEM = {1: [(0, 'ngang', .8, 1.25), (1, 'nhay', .85, 1.3), (2, 'giang', .95, 1.5), (3, 'keo', .85, 1.4), (5, 'rut', .85, 1.35), (-1, 'ngang', .9, 1.75)], 2: [(0, 'hat', .9, 1.42), (1, 'bo', 1., 1.5), (2, 'ngang', .95, 1.5), (3, 'giang', 1., 1.65)],
        3: [(0, 'ngang', .9, 1.4), (1, 'cheo', .95, 1.5), (2, 'keo', .9, 1.45), (3, 'ngang', .9, 1.4), (4, 'hat', .95, 1.65), (5, 'bo', 1., 1.68)], 4: [(1, 'bat', .85, 1.45), (2, 'k1', .9, 1.45), (3, 'k2', .85, 1.35), (4, 'k3', .85, 1.4), (5, 'k4', .85, 1.35), (6, 'giang', 1., 1.68)], 5: [(1, 'ngang', .85, 1.35), (8, 'bo', 1., 1.68)]}
DAM_ = {1: [(4, 1.5)], 2: [(4, 2.6)], 3: [], 4: [], 5: [(2, 1.4)]}


def kiemd(c, k, h):
    if ('kd', c, h) not in _m: _m[('kd', c, h)] = json.load(open(f'{G}{c}/sach_{h}/kiem.json'))
    v = _m[('kd', c, h)][str(k)]; return v[0], v[1], v[2]
def nguoid(c, k, h):
    if ('nd', c, k, h) not in _m: _m[('nd', c, k, h)] = Image.open(f'{G}{c}/sach_{h}/{k:02d}.png').convert('RGBA')
    return _m[('nd', c, k, h)]
class Mot: pass      # chiêu 1 của bản ngang gói lại cùng dạng với Chieu
def goc(so):
    if so > 1: return Chieu(so)
    z = Mot(); z.so = 1; z.S, z.DI, z.DOI, z.CAO, z.PA, z.TL, z.TB = b3.S, b3.DI, b3.DOI, b3.CAO, b3.PA, b3.TL, b3.TB; z.T = list(b3.T_) + [b3.TB]; z.that = b3.that; z.het = b3.HET
    z.H = [(t, 'hat' if j == 1 else 'khuyu' if j == 2 else 'nga' if j == 6 else 'nhe', 0, int(j in (2, 6)), 1, 0, (74, 130, 40, 74, 74, 74, 90)[j]) for j, t in enumerate(z.T)]; return z
NHAYD = {1: [(.3, .45, .6, 62)], 2: [(1.84, 2.1, 2.42, 84)], 3: [(1.6, 1.72, 1.86, 16)], 4: [], 5: []}      # nhảy: rời đất, đỉnh, chạm đất, cao
class BaiD:
    def __init__(z, so, h):
        z.g = g = goc(so); z.so, z.h, z.sg = so, h, SG[h]; z.S, z.T, z.H, z.PA, z.het, z.that = g.S, g.T, g.H, g.PA, g.het, g.that; z.TL = getattr(g, 'TL', 0); z.L = xep_khung(z, h); z.LT = [q[0] for q in z.L]; U = np.linspace(0, z.S[-1], 90)
        z.giu_ = float(np.mean([min(z.X(u) for u in U), max(max(z.X(u), float(g.DOI(u))) for u in U)]))
        if so == 4: z.giu_ = z.g.xe
    def X(z, u): return float(z.g.DI(u))
    def dat(z, m): return YC[z.so] + z.sg * KY * (m - z.giu_)
    def cho(z, u):      # (x, chân y trên màn, chỗ đứng trên đất, cao, hướng nhìn lúc cưỡi kiếm)
        x, dn = XG - LEDT[z.so] / 2, z.dat(z.X(u)); S = z.S
        if z.so == 4:
            a0, a1 = S[7], S[31]; cx, cy = XG, z.dat(z.g.xe); p0 = -math.pi / 2 * z.sg
            if S[4] < u < S[32]:
                q = min(1, max(0, (u - a0) / (a1 - a0))); ph = p0 - 2 * math.pi * (q * .85 + .15 * em(q)); ex, ey = cx + 186 * math.cos(ph), cy + 84 * math.sin(ph); w = em((u - S[4]) / (a0 - S[4])) if u < a0 else 1 - em((q - .78) / .22); cao = 44 * w; lx, ly = math.sin(ph) * 186, -math.cos(ph) * 84; nh = z.h if u < a0 + .06 or q > .93 else ('east' if lx > 0 else 'west') if abs(lx) > abs(ly) * 1.25 else ('south' if ly > 0 else 'north')
                return x + (ex - x) * w, dn + (ey - dn) * w - cao, dn + (ey - dn) * w, cao, nh
            if u >= S[32]: c = HS * max(0, float(np.interp(u, [S[32], S[32] + .1, z.T[5], z.T[5] + .12, z.T[6]], [10, 96, 104, 122, 0]))) if u < z.T[6] else 0; return x, dn - c, dn, c, None
            return x, dn, dn, 0, None
        c = 0
        for a, b, d, cao in NHAYD[z.so]:
            if a < u < d: c = cao * math.sin(math.pi / 2 * em((u - a) / (b - a))) if u < b else cao * (1 - ((u - b) / (d - b)) ** 2)
        return x, dn - c, dn, c, None
    def dcho(z, u): return XG + LEDT[z.so] / 2, HS * max(0, float(z.g.CAO(u)))
    def ddat(z, u): return z.dat(float(z.g.DOI(u)))
    def khung(z, u): return z.L[max(0, int(np.searchsorted(z.LT, u + 1e-9, 'right')) - 1)]


def ve_nguoi(z, u):      # -> (khóa, ảnh, neo)
    _, c, k, ten = z.khung(u); nh = z.cho(u)[4]
    if ten == 'luot' and nh in ('east', 'west'): im = nguoi(CB, LUON[k % 9]); la = nh == 'west'; return ('e', LUON[k % 9], la), im.transpose(Image.FLIP_LEFT_RIGHT) if la else im, (im.width - FX if la else FX, FY - 17)
    h = nh if ten == 'luot' and nh else z.h; return (c, k, h), nguoid(c, k, h), (ch.CHAN[h][0] + LE, ch.CHAN[h][1] + LE)
def canhd(so, h, k):
    z = _m.get(('zd', so, h)) or _m.setdefault(('zd', so, h), BaiD(so, h)); g = z.g; t = k * DT; tau, dung = rn._warp(t, z.PA); S, T = z.S, z.T; key, im, (ax, ay) = ve_nguoi(z, tau); x, yh, dn, cao, nh = z.cho(tau); ox, oc = z.dcho(tau); dd_ = z.ddat(tau); r_ = 3 * (-1) ** k if dung else 0; rung = 0; w = lambda u: t - z.that(u - 1e-5); TC = T[-1]; wC = w(TC); sg = z.sg
    hd = NGUOC[nh] if nh in ('south', 'north') else {'east': 'east', 'west': 'west'}.get(nh, NGUOC[h]); hd = (('west' if x > ox else 'east') if abs(x - ox) > 110 else ('north' if dn < dd_ else 'south')) if so == 4 and nh else NGUOC[h]
    d, q = b3.dt(tau, hd) if so == 1 else bb.dt(g, tau, hd); d = d.copy()
    toi = (.34 * em(tau / .3) + .28 * em((tau - (S[23] if so == 1 else TC - .55)) / .35)) * (1 - em((wC - .2) / .5)); tam = (x * .45 + ox * .55, (dn + dd_) / 2 - 70)
    quang, nen, sau, giu, mat, truoc, tren, vb = [], [], [], [], [], [], [], []; L = dict(quang=quang, nen=nen, sau=sau, giu=giu, mat=mat, truoc=truoc, tren=tren, vb=vb)
    rung = globals()[f'hinhd{so}'](z, t, tau, w, x, yh, ox, oc, L, h, k) or 0
    GIO = [T[j] if j >= 0 else z.TL + .02 for j, *_ in CHEM[so]]
    for m, (j, ten, day, dai) in enumerate(CHEM[so]):
        t0 = GIO[m] - .034; v = w(t0 + .001); cuoi = m == len(CHEM[so]) - 1; dd = em((v - (.11 if cuoi else .08)) / (.3 if cuoi else .2)); ke = GIO[m + 1] - .034 if m + 1 < len(GIO) else 99
        if so == 4 and tau >= ke: dd = max(dd, .5 + .5 * (tau - ke) / .075)      # nhát sau đã vung thì vệt trước tan nhanh, không tắt phụt
        if v < 0 or dd >= .97 or (tau >= ke and so not in (1, 4)): continue
        n1, n2, ch_, det, xa, ya = net(z, ten, GIO[m]); e, of = b3.vetb(n1, n2, ch_, min(1, .45 + .55 * v / .05), dd * .96, det, day * (1 - .85 * dd), dai); sau.append((e, xa - 2 * (ch.CHAN[h][0] + of), ya - 2 * (ch.CHAN[h][1] + of), 1.12 * (1 - em((dd - .45) / .4)), .55))
    for j, dai in DAM_[so]:
        v = w(T[j]); e_ = .42 if dai > 2 else .26
        if 0 <= v < e_: n = kiemd(*z.khung(T[j] + .001)[1:3], h); e, of = b3.dam_sang((n[0], n[1], 180 if h == 'south' else 0), v / e_, dai * .85); xa, ya = z.cho(T[j])[:2]; (truoc if h == 'south' else sau).append((e, xa - 2 * (ch.CHAN[h][0] + of), ya - 2 * (ch.CHAN[h][1] + of), 1.1, .6))
    for j, h_ in enumerate(z.H):
        t0, kieu, lon, hy_ = h_[0], h_[1], h_[3], h_[6]; v = w(t0); hx, hc = z.dcho(t0); hy = z.ddat(t0 + .003) - hy_ * .9 - hc; cuoi = j == len(z.H) - 1
        if 0 <= v < .055: d = _nhuom(d, (255, 236, 170), .2)
        if 0 <= v < .15: s = co(sao(lon), (.8 if lon else .5) * (.7 + .3 * min(1, v / .05))); tren.append(lambda s=s, hx=hx, hy=hy, v=v: giua(P_(), s, hx, hy, 1 - em((v - .06) / .09)))
        tia(tren, z.that(t0 - 1e-5), t, hx, hy, 60 if cuoi else 34 if lon else 18, 21 + j, 1.7 if cuoi else 1.3 if lon else 1., .55 if cuoi else .32)
        if v >= 0: rung = max(rung, (20 if cuoi else 12 if lon else 5) * math.exp(-v / (.1 if cuoi else .07)))
    bong = [lambda: giua(P_(), _bong(im, .34 * (1 - .5 * min(1, cao / 120))), x + 2 * (im.width / 2 - ax), dn + 8 - .44 * (ay - im.height / 2)), lambda: giua(P_(), _bong(d, .32 - .12 * min(1, oc / 90)), ox, dd_ + 8 - .44 * (q[1] - d.height / 2))]; D_ = ('dich', [lambda: dan(P_(), d, ox + r_ - 2 * q[0], dd_ - oc - 2 * q[1])]); N_ = ('nguoi', [lambda: dan(P_(), im, x - 2 * ax, yh - 2 * ay)]); hai = [D_, ('hinh', giu), N_] if dn >= dd_ - 4 else [N_, D_, ('hinh', giu)]
    return dict(lop=[('bong', bong), ('hinh', vb), ('sang', quang), ('hinh', nen), ('sang', sau)] + hai + [('hinh', mat), ('sang', truoc), ('hinh', tren)], toi=toi, tam=tam, mk=(330, 230), rung=rung, nguoi=(key, im, x, yh, dn, (ax, ay)), dich=(ox + r_, dd_, oc))
def net(z, ten, th):      # hai đầu vệt chém: chỗ chắn tay lúc trúng, góc theo bảng
    c, k = z.khung(th + .001)[1:3]; n = kiemd(c, k, z.h); ch_, det, g1, g2 = VET[z.h][ten]; xa, ya = z.cho(th)[:2]; cx = (n[0] + ch.CHAN[z.h][0]) / 2; cy = n[1]; return (cx, cy, g1), (n[0], n[1], g2), ch_, det, xa, ya
def khungd(a): so, h, k = a; dat_cat(CATD); return in_ra(canhd(so, h, k), k)
def quay(e, lan): return np.rot90(e, lan)      # xoay mảng sáng 90 độ (ngược kim đồng hồ)


def mui_kiem(z, tau):      # chỗ mũi kiếm trên màn
    c, k = z.khung(tau)[1:3]; n = kiemd(c, k, z.h); u = math.radians(n[2]); x, yh = z.cho(tau)[:2]; return x + 2 * (n[0] + math.sin(u) * 54 - ch.CHAN[z.h][0]), yh + 2 * (n[1] - math.cos(u) * 54 - ch.CHAN[z.h][1])
def hinhd1(z, t, tau, w, x, yh, ox, oc, L, h, k):
    TL, TB = z.TL, z.T[-1]; hut0 = b3.S[b3.CUON]; hut = em((tau - hut0) / .4); hx, hy = mui_kiem(z, max(hut0 + .04, min(tau, TL - .14))); r = 0
    for j, ten, day, dai in CHEM[1][:-1]:      # mép sáng ở lại, bị hút về lưỡi kiếm
        v = w(z.T[j])
        if v < .1 or hut >= 1: continue
        n1, n2, ch_, det, xa, ya = net(z, ten, z.T[j]); e, of = b3.vetb(n1, n2, ch_, 1, .06, det, day, dai, 1.); px, py = xa - 2 * (ch.CHAN[h][0] + of), ya - 2 * (ch.CHAN[h][1] + of)
        if hut > 0: s = 1 - .92 * hut; cx_, cy_ = xa + 2 * (n2[0] - ch.CHAN[h][0]), ya + 2 * (n2[1] - ch.CHAN[h][1]); e = nd.zoom(e, (s, s, 1), order=0) if s < .99 else e; px, py = (px - cx_) * s + cx_ + (hx - cx_) * hut, (py - cy_) * s + cy_ + (hy - cy_) * hut
        L['sau'].append((e, px, py, .62 * em((v - .1) / .15) * (1 - .3 * hut), .9))
    v, w2 = tau - hut0 + .03, tau - TL
    if v >= 0 and w2 < 0:
        e = vien(den(f'd_hut_2/{int(v / .035) % 18 + 1:02d}.png'), 34, 70, 40, 24); la = h == 'north'; e = e[:, ::-1] if la else e; L['sau'].append((e, hx - 2 * (255 - 54 if la else 54), hy - 2 * 113, em(v / .16) * (.75 + .35 * em(v / .5)), .6))
    if v >= 0 and w2 < .3:      # lưỡi kiếm nóng lên
        a_ = em((tau - hut0) / .4) * (1 - em((w2 - .05) / .25)); c, k_ = z.khung(tau)[1:3]; n = kiemd(c, k_, h); u = math.radians(n[2]); s_ = np.zeros((420, 420, 3)); T = b3.lua_kiem()
        for s in np.linspace(2, 58, 190):
            b = (7 + 3 * math.sin(t * 40)) * min(1, (60 - s) / 14)
            for q in np.linspace(-b, b, 36): s_[int(round(n[1] - math.cos(u) * s + math.sin(u) * q + 100)), int(round(n[0] + math.sin(u) * s + math.cos(u) * q + 100))] = T[min(55, int(abs(q) / 11 * 30)), 150]
        L['truoc'].append((s_, x - 2 * (ch.CHAN[h][0] + 100), yh - 2 * (ch.CHAN[h][1] + 100), a_ * .8, .8))
    wL = w(TL)
    if 0 <= wL < 1.2:      # đường lướt: vệt sáng dọc
        mo = 1 - em((t - z.that(TB)) / .12); ya, yb = z.dat(z.X(TL - .1)), z.dat(z.X(TL + .3)); y0, y1 = min(ya, yb) - 60, max(ya, yb) - 20; n = int((y1 - y0) / 2); T = b3.lua_kiem(); da = min(1, wL / .05); hh = 9 if wL < .1 else 9 - 6 * em((wL - .1) / .2); e = np.zeros((44, n, 3)); uu = np.arange(n) / n; jj = (60 + uu * 130).astype(int)
        for v_ in range(44): be = hh * np.minimum(1, np.minimum(uu, 1 - uu) / .16) + .3; q_ = abs(v_ - 22) / be; e[v_] = np.where(((q_ < 1) & (uu < da))[:, None], T[np.clip((q_ * 30).astype(int), 0, 55), jj], 0)
        e = np.transpose(e, (1, 0, 2)); e = e if h == 'south' else e[::-1]
        if mo > 0: L['sau'].append((e, x - 44, y0, 1.15 * mo, 1.))
        for j in range(3):
            mo2 = .5 * (1 - em((wL - .03 - .04 * j) / .16)); yj = z.dat(z.X(TL - .06)) + (z.dat(z.X(TL + .02)) - z.dat(z.X(TL - .06))) * (.2 + .3 * j)
            if mo2 > .03: im = nguoid(*z.khung(TL + .001)[1:3], h); L['vb'].append(lambda im=im, yj=yj, mo2=mo2: dan(P_(), _vang(im, 1., mo2), x - 2 * (ch.CHAN[h][0] + LE), yj - 2 * (ch.CHAN[h][1] + LE)))
        r = 8 * math.exp(-wL / .07) if wL < .3 else 0
    wB = w(TB)
    if 0 <= wB < .62: kf = 0 if wB < .1 else min(20, 1 + int((wB - .1) / .05)); e = den('ta3_1_0.png') if kf == 0 else den(f'd_bung_1/{kf:02d}.png'); s = 1.18; e = nd.zoom(vien(e[:168], 24, 24, 46, 0), (s, s, 1), order=0); L['sau'].append((e, ox - 2 * 111 * s, z.ddat(TB) + 10 - 2 * 164 * s, 1.1 * em((wB + .03) / .05), .7))
    return r


def hinhd2(z, t, tau, w, x, yh, ox, oc, L, h, k):      # cây mai đứng sau cả hai người, bên trái; đóa mai khổng lồ sau lưng địch
    T = z.T; TC = T[-1]; wC = w(TC); TCt = z.that(TC - 1e-5); yc = min(z.dat(z.X(0)), z.ddat(TC)) + (30 if h == 'south' else 60); ax, ay = XG - 262, yc - 6 - 2 * 189
    if tau >= T[0] - .09 and wC < .75:
        if tau < T[1] - .1: cay = mai('moc_2', [1, 6, 7, 8, 9, 10, 11, 12, 13][min(8, int((tau - T[0] + .09) / .05))])
        elif wC < 0: cay = mai('no_1', int(round(np.interp(tau, [T[1], T[1] + .3, T[2], T[2] + .3, T[3], T[3] + .3], [2, 8, 8, 14, 14, 20]))))
        else: cay = mai('rung_1', [1, 6, 14, 15, 16, 17, 18][min(6, int(wC / .05))])
        mo = 1 - em((wC - .4) / .35); L['nen'].append(ve_rieng(cay, mo, ax, ay)); w_ = min([t - z.that(v - 1e-5) for v in T if t >= z.that(v - 1e-5)] or [9]); hq = np.array(cay).astype(float); L['quang'].append(SangRieng((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .72, .4]), ax, ay, (.1 + .3 * math.exp(-w_ / .12)) * mo, 1.5)))
    for j, q in enumerate(z.H):
        hy = z.ddat(q[0]) - q[6] * .9 - HS * float(z.g.CAO(q[0])); tj = z.that(q[0] - 1e-5)
        if j < 4: canh_to(L['giu'], t, tj, ox, hy, (10, 16, 16, 34)[j], 31 + j, (120, 150, 160, 230)[j], (.9, .9, .9, 1.1)[j], (0, 0, 120, 0)[j], (40, 0, 20, 70)[j])
    fy = z.ddat(TC + .003) - 116
    for m, (u_, v_) in enumerate(((52, 50), (92, 22), (104, 36), (140, 22), (152, 38), (98, 78), (160, 64), (190, 52), (166, 100), (196, 92), (222, 104), (206, 122))): canh_to(L['giu'], t, TCt + .02 * (m % 5), ax + 2 * u_, ay + 2 * v_, 5, 91 + m, 46, .95, 210 - .5 * u_, 40 if h == 'north' else -150)
    if 0 <= wC < 1.15: hoa = mai('bong_2', int(np.interp(wC, [0, .18], [9, 16]))) if wC < .5 else mai('tan_1', int(np.interp(wC, [.5, .85], [14, 20]))); mo = 1 - em((wC - .9) / .25); L['nen'].append(ve_rieng(hoa, mo, ox - 160, fy - 160)); hq = np.array(hoa).astype(float); L['quang'].append(SangRieng((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .75, .55]), ox - 160, fy - 160, (.2 + .5 * math.exp(-wC / .12)) * mo, 2.)))
    canh_to(L['giu'], t, TCt + .5, ox, fy, 40, 77, 290, 1.2)
    v = w(T[3])
    if 0 <= v < .55: L['sau'].append((clip('an_1', min(14, 1 + int(v / .038))), (x + ox) / 2 - 2 * 130, z.dat(z.X(T[3])) + sg_(z) * 40 - 2 * 128, .95, .6))
def sg_(z): return z.sg


def hinhd3(z, t, tau, w, x, yh, ox, oc, L, h, k):      # kéo lê kiếm tóe lửa; hất lên ba lớp trăng khuyết trượt về phía trước; nhát chốt nứt sáng dọc mặt sân
    S, T, sg = z.S, z.T, z.sg
    if S[21] <= tau < T[4] - .1:
        hx, hy = mui_kiem(z, tau); a_ = em((tau - S[21]) / .15)
        for j in range(9): tia(L['truoc' if False else 'tren'], t - .02 - .035 * j, t, hx, hy - sg * 9 * j, 20, (k - j) * 7, 1.5, .34, -math.pi / 2 * sg)
        yy, xx = np.mgrid[-26:27, -26:27]; q_ = np.exp(-(xx ** 2 + yy ** 2) / (2 * (6 + 1.5 * math.sin(t * 45)) ** 2)); L['truoc'].append((q_[..., None] * np.array([255, 214, 120.]) * a_, hx - 52, hy - 52, .9, .8))
    v0 = w(T[4]); yb = z.dat(z.X(T[4]))
    for tre, s, lui in ((.13, .52, 1.7), (.07, .67, .85), (0, .84, 0)):
        v = v0 - tre
        if 0 <= v < .85: kf = 0 if v < .12 else min(20, 1 + int((v - .12) / .042)); e = vien(clip('trang_1', max(1, kf))[:140], 30, 0, 10, 14); e = quay(e, -1 if sg > 0 else 1); e = nd.zoom(e, (s * .9, s, 1), order=0); y_ = yb + sg * (34 + 150 * em(v / .5) - lui * 34) - 58; L['sau'].append((e, (x + ox) / 2 - e.shape[1], y_ - e.shape[0], 1.1 if s > .8 else .8, .6))
    wC = w(T[-1])
    if 0 <= wC < 1.: e = den('nut_2_0.png')[5:43]; n_ = int(150 * em(wC / .1 + .3)); mo = 1 - em((wC - .4) / .5); e = vien(e[:, 20:20 + max(8, n_)], 20, 20, 0, 0); e = quay(e, -1 if sg > 0 else 1); y_ = z.dat(z.X(T[-1])) + sg * 20; L['sau'].append((e, ox - 14 - e.shape[1], y_ if sg > 0 else y_ - 2 * e.shape[0], 1.05 * mo, .9))


def hinhd4(z, t, tau, w, x, yh, ox, oc, L, h, k):      # dòng sáng vòng quanh địch, mây đỡ chân, vỡ sóng
    S, T, sg = z.S, z.T, z.sg; TC = T[-1]; wC = w(TC); cy = z.dat(z.g.xe); mo = em((tau - S[6]) / .35) * (1 - em((tau - S[32]) / .3))
    if mo > .02: L['sau'].append((clip('vong_1', (int(t / .035) % 20) + 1), XG - 256, cy - 40 - 172, .95 * mo, .5))
    if tau >= S[32] and wC < .1:
        mo = em((tau - S[32]) / .2) * (1 - em(wC / .1)); e = clip('song_1', (int(t / .04) % 20) + 1); L['sau'].append((vien(e, 40, 50, 10, 14), (x + ox) / 2 - 2 * 130, (z.dat(z.X(tau)) + z.ddat(tau)) / 2 - 96 - 2 * 74, .9 * mo, .45))
    elif S[4] <= tau < S[13]: mo = em((tau - S[4]) / .12) * (1 - em((tau - S[9]) / .18)); e = quay(vien(clip('song_1', (int(t / .04) % 20) + 1), 60, 50, 10, 14), -1 if sg > 0 else 1); L['sau'].append((e, x - e.shape[1], yh - 20 - e.shape[0] * (1.5 if sg > 0 else .5), .85 * mo, .45))
    if 0 <= wC < .75: kf = 1 if wC < .1 else min(20, 1 + int((wC - .1) / .042)); L['sau'].append((vien(clip('vo_1', kf), 22, 22, 8, 0), ox - 2 * 118, z.ddat(TC + .003) + 16 - 2 * 158, 1.1, .6))


def hinhd5(z, t, tau, w, x, yh, ox, oc, L, h, k):      # năm người thầy đứng quanh địch như bản ngang; chừa chỗ anh đứng
    S, T = z.S, z.T; TT = z.g.TT; TC = T[-1]; wC = w(TC); hien = em((tau - S[2]) / .3); ye = z.ddat(TT[3]); xe = ox; nen_ = []
    for j, (dx, dy, lt, _t, k0, k1, (chv, det, loai)) in THAY.items():
        if h == 'south': dx, dy = {3: (-2.9, -84), 4: (2.7, -92), 2: (3.4, -28), 5: (2.7, 48), 1: (-3.3, -8)}[j]
        else: dx, dy = {3: (-1.6, -96), 4: (1.6, -100), 2: (3.4, -48), 5: (3.0, 22), 1: (-3.3, -34)}[j]
        tm = TT[j]; v = tau - tm; sx_, sy_ = dx, dy; hx_ = (2.45 if lt else -2.45) * (1.12 if loai else 1); hy_ = dy * .42; vao = em((v + .15) / .13); gx_, gy_ = xe + (sx_ + (hx_ - sx_) * vao) * MX, ye + sy_ + (hy_ - sy_) * vao; tan = em((v - .17) / .16)
        if hien <= .02 or tan >= .98: continue
        g_ = thay(j, 0 if v < -.15 else k0 if v < 0 else k1); mo = .97 * hien * (1 - tan); g_ = rn_mo(g_.transpose(Image.FLIP_LEFT_RIGHT) if lt else g_, mo); hq = np.array(g_).astype(float); L['quang'].append((hq[..., :3] * (hq[..., 3:] > 0) * np.array([1, .8, .4]), gx_ - 2 * (256 - FX if lt else FX), gy_ - 60 * tan - 2 * FY, .16 * mo, 1.8)); nen_.append((gy_, lambda g_=g_, gx_=gx_, gy_=gy_ - 60 * tan, l_=256 - FX if lt else FX: dan(P_(), g_, gx_ - 2 * l_, gy_ - 2 * FY)))
        wt = w(tm)
        if 0 <= wt < .3:
            n1, n2 = kiem(TM[j], k0), kiem(TM[j], k1)
            if loai == 'dam': e, of = dam_sang(n2, wt / .3, 1.6)
            else: dd = em((wt - .06) / .2); e, of = vetb(n1, n2, chv, min(1, .6 + wt / .05), dd * .96, det, .85 * (1 - .8 * dd), 1.4)
            if lt: e = e[:, ::-1]
            L['sau'].append((e, gx_ - 2 * (e.shape[1] - FX - of if lt else FX + of), gy_ - 2 * (FY + of), .95, .5))
        if v > .24:
            u = em((v - .24) / .3); tx, ty = ox + 6, ye - 330
            for m in range(16): vv = max(0, u - m * .025); px, py = gx_ + (tx - gx_) * vv, gy_ - 90 + (ty - gy_ + 90) * vv - 60 * math.sin(vv * math.pi); s = Image.new('RGBA', (max(1, 5 - m // 3), max(1, 5 - m // 3)), ((255, 250, 220) if m < 3 else (255, 214, 110)) + (255,)); L['tren'].append(lambda s=s, px=px, py=py: giua(P_(), s, px, py)) if .04 < vv < 1 else None
    L['nen'] += [g_ for y_, g_ in sorted(nen_, key=lambda q: q[0]) if y_ <= ye]; L['giu'] += [g_ for y_, g_ in sorted(nen_, key=lambda q: q[0]) if y_ > ye]
    gom = em((tau - TT[3] - .3) / .6); xk = xe + 10; r = 0; yk = z.ddat(TC)
    if gom > .02 and wC < .75:
        K = dac('cukiem_2_0.png').crop((0, 0, 112, 216)); cao = yk + 8 if wC >= 0 else yk - 330 + 130 * em(gom) if tau < TC - .07 else yk - 200 + 208 * ((tau - TC + .07) / .07) ** 2; mo = gom * .98 * (1 - em((wC - .35) / .35)); s2 = rn_mo(K, mo); L['nen'].append(lambda: dan(P_(), s2, xk - 112, cao - 2 * 211)); qg = np.array(K)[..., :3].astype(float) * (np.array(K)[..., 3:] > 0) * np.array([1, .85, .5]); L['quang'].append((qg, xk - 112, cao - 422, .22 * mo, 1.6 + (1.4 * math.exp(-wC / .1) if wC >= 0 else 0)))
    if 0 <= wC < .6:
        kf = min(11, 1 + int(wC / .05)); L['sau'].append((clip('an_1', kf), xk - 2 * 130, yk - 2 * 128, 1.05, .6))
        if wC < .3: e = den('ta3_1_0.png') if wC < .08 else clip('bung_2', min(20, 2 + int((wC - .08) / .045))); L['sau'].append((vien(e[:168], 24, 24, 46, 0), xk - 2 * 113, yk + 10 - 2 * 164, .55, .4))


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); z = BaiD(so, 'south'); n = int(z.het / DT); N = int(os.environ.get('NHAN', 6)); W, H = CATD[2] - CATD[0], CATD[3] - CATD[1]
    if len(sys.argv) > 2:
        h = sys.argv[2]; I = list(range(*[int(v) for v in sys.argv[3].split(':')])) if ':' in sys.argv[3] else [int(v) for v in sys.argv[3].split(',')]
        with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, min(v, n - 1)) for v in I]))
        k = 1 if len(I) <= 6 else .5; c = 3 if len(I) <= 6 else 8; w_, h_ = int(W * k), int(H * k); V = Image.new('RGB', (c * w_, -(-len(I) // c) * h_))
        for j, a in enumerate(A): V.paste(a.resize((w_, h_), Image.LANCZOS) if k < 1 else a, (j % c * w_, j // c * h_)); ImageDraw.Draw(V).text((j % c * w_ + 4, j // c * h_ + 4), str(I[j]), fill='red')
        V.save(sys.argv[4]); print(so, h, n, 'khung; trúng', [round(z.that(v) / DT) for v in z.T]); sys.exit()
    with ProcessPoolExecutor(N) as ex: A = list(ex.map(khungd, [(so, h, k) for k in range(n) for h in ('south', 'north')], chunksize=4))
    T = [Image.new('RGB', (2 * W + 6, H), (20, 18, 24)) for _ in range(n)]; [T[i // 2].paste(a, (i % 2 * (W + 6), 0)) for i, a in enumerate(A)]
    rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W * H, size=1600)] for a in A[::3]]); s = np.concatenate([(lambda v: v[v[:, 3] > 0][:, :3])(np.array(v).reshape(-1, 4)) for v in (nguoid('a1', 0, 'south'), nguoid('a1', 12, 'south'), nguoid('a5', 13, 'south'), nguoid('a1', 12, 'north'), _khung_dt('j1', 3, 'south')[0], _khung_dt('j1', 3, 'north')[0], _dau('nga2', 5, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]
    bm = Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3); B_ = [a.quantize(palette=bm, dither=0) for a in T]; rn.luu((B_, f'gen_ai/tong_hop/kiem_nam_b3_chieu{so}_doc.gif', 30)); print(so, n, 'khung', round(z.het, 2), 'giây')
