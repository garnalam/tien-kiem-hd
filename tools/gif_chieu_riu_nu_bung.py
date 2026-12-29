"""Rìu nữ chiêu 4 "Búng Rìu", bản dựng ba hướng (24/12, user duyệt bản phác hướng ngang: "Đạt, dựng thật, nhưng mong sự lực hơn về mặt hiệu ứng và hình ảnh").
   Năm viên đá khảm dần vào rìu qua năm nhát, đủ thì cô búng ngón tay vào lưỡi rìu: một nửa của địch tan thành bụi sáng. Lực: vụ nổ lớn riêng từng viên (rnu10, đặt SAU người), vệt chém to, khựng khung + rung ở mỗi nhát.
   Người: rnu9/gen.py nguoi (ngang), tools/chieu_riu_nu_bung.py (xuống / lên). python tools/gif_chieu_riu_nu_bung.py [khung,.. ảnh soi east|south|north]"""
import sys; sys.path.insert(0, 'tools')
from PIL import ImageFilter
import phac_riu_nu_map3 as m3, phac_riu_nu_bung as pb
from phac_riu_nu_bung import *
from phac_riu_nu_bung import _k, _nhuom, _khung_dt, _ma
R10 = 'gen_ai/ket_qua/tho/rnu10/'
def _nap(t): return [Image.open(f'{R10}d_{t}/{f}').convert('RGBA') for f in sorted(os.listdir(f'{R10}d_{t}'))]
for _t in ('do', 'lam', 'trang', 'luc', 'vang', 'no5', 'cot', 'ran'): _k[('h8', 'L' + _t)] = _nap(_t)
_k[('h8', 'Lran')] = _k[('h8', 'Lran')][:7]
def _to2(a, c): q = np.array(a).astype(float); s = q[..., :3].mean(-1, keepdims=True) / 255; c = np.array(c, float); q[..., :3] = c * (.45 + .6 * s) + (255 - c) * np.clip((s - .8) / .2, 0, 1) * .75; return Image.fromarray(q.clip(0, 255).astype('uint8'))
_v = _nap('vetn'); _v = [_v[i] for i in (0, 5, 6, 7, 8)]
for _c in MAU4: _k[('h8', 'Vn_' + _c)] = [_to2(a, MAU4[_c]) for a in _v]
for _c in ('do', 'vang'): _k[('h8', 'Vd_' + _c)] = [_to2(Image.open(f'{R8}d_vetl/{i:02d}.png').convert('RGBA'), MAU4[_c]) for i in range(1, 9)]


def nhuom_am(a): q = np.array(a).astype(float); L = q[..., :3].mean(-1, keepdims=True); w = np.clip((150 - L) / 120, 0, 1) * .7; q[..., :3] = q[..., :3] * (1 - w) + np.array([244, 168, 52]) * w; yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; q[..., 3] *= np.clip((1 - np.hypot((xx - 128) / 126, (yy - 226) / 222)) / .3, 0, 1); return Image.fromarray(q.clip(0, 255).astype('uint8'))
_k[('h8', 'Lvang')] = [nhuom_am(a) for a in _k[('h8', 'Lvang')]]
def noi2(ten, k):      # nối khung mà không nhạt giữa chừng: khung cũ giữ đặc tới khi khung mới đã đặc
    F = _k[('h8', ten)]; k = float(np.clip(k, 0, len(F) - 1)); i = int(k); f = round((k - i) * 8) / 8
    if f == 0 or i + 1 >= len(F): return F[i]
    if ('n2', ten, i, f) not in _k:
        a, b = F[i].copy(), F[i + 1].copy(); u, v = min(1, 2 * (1 - f)), min(1, 2 * f); a.putalpha(a.split()[3].point(lambda q: int(q * u))); b.putalpha(b.split()[3].point(lambda q: int(q * v))); _k[('n2', ten, i, f)] = Image.alpha_composite(a, b)
    return _k[('n2', ten, i, f)]
def lon(P, ten, w, x, y, dai, k1=None, mo=1., lat=0, mu=.75, sang=.5):      # hiệu ứng lớn vẽ đúng cỡ: chạy khung mượt, mép khung mờ dần
    if not 0 <= w < dai: return
    n = len(_k[('h8', ten)]); a = noi2(ten, (k1 or n - 1) * (w / dai) ** mu); a = ImageOps.mirror(a) if lat else a
    if ('mep2', a.size) not in _k: yy, xx = np.mgrid[:a.height, :a.width]; _k[('mep2', a.size)] = Image.fromarray((255 * np.clip(np.minimum(np.minimum(xx, a.width - 1 - xx), np.minimum(yy + 4, a.height - 1 - yy + 14)) / 18, 0, 1)).astype('uint8'))
    a = a.copy(); a.putalpha(ImageChops.multiply(a.split()[3], _k[('mep2', a.size)])); m = mo * tron(w, -.03, .03) * (1 - tron(w, dai * .62, dai)); quang(P, a, round(x), round(y), sang * m, 8); giua(P, a, round(x), round(y), m)


# ---- khựng khung: thời gian thật u -> thời gian trong bài t
DUNG = [(H5[0] + .05, .05), (H5[1] + .04, .05), (H5[2] + .04, .04), (H5[3] + .05, .06), (H5[4] + .05, .11), (KENG + .03, .13)]; TE = 4.92; T6 = round(TE + sum(d for _, d in DUNG), 2)
def bai(u):
    for h, d in DUNG:
        if u <= h: return u
        if u <= h + d: return h
        u -= d
    return u
def that(t): return t + sum(d for h, d in DUNG if h < t)
RUNG6 = [(H5[0], 2), (H5[1], 2), (H5[2], 2), (H5[3], 3), (H5[4], 5), (KENG, 5)]
def rung6(u):      # nện một nhịp: dằn xuống nhanh rồi về êm, không lắc qua lại (lắc = cả màn nhấp nháy)
    y = 0.
    for h, a in RUNG6:
        w = u - that(h); y += a * tron(w, -.01, .08) * (1 - tron(w, .1, .2 + .03 * a)) if 0 <= w < .5 else 0
    return 0, round(y)


# ---- dáng ba hướng
S1, S2, S3, SB = '../kn4/k_lien/south_1', '../kn4/k_lien2/south_1', '../kn4/k_lien2/south_2', '../kn4/k_bung/south_1'
M1, M2, N1, NB, BN = '../kn4/k_lien2/north_1', '../kn4/k_lien2/north_2', '../kn4/k_lien/north_1', '../kn4/k_bung/north_2', 'm_leo3/north_2'
def noi_(*L):      # [(bắt đầu, kết thúc, bộ, [khung])]: chia đều
    o = []
    for a, b, bo, ks in L: o += [(round(a + (b - a) * i / len(ks), 4), bo, k) for i, k in enumerate(ks)]
    return o
_h = H5; _bung = lambda bo, tr, sau: noi_((H5[4] + .44, KENG - .02, bo, tr), (KENG - .02, KENG + 1.05, bo, sau))
NU6 = {'east': NU5,
       'south': noi_((0, .32, 'm_chay/south_1', range(2, 10)), (.32, MO, S1, [8, 10, 11, 12]), (MO, _h[0] - .01, S1, [14, 15, 15]), (_h[0] - .01, _h[0] + .15, S1, [18, 18, 19]), (_h[0] + .15, _h[1] - .02, S1, [20, 21, 22, 24, 26, 28]), (_h[1] - .02, _h[2] - .05, S1, [31, 32]), (_h[2] - .05, _h[2], S2, [8]), (_h[2], _h[2] + .16, S2, [10, 11, 12]), (_h[2] + .16, _h[3], S3, [3, 4, 5, 6]), (_h[3], _h[3] + .2, S3, [9, 10, 11, 12]), (_h[3] + .2, _h[4] - .3, S3, [15, 16]), (_h[4] - .3, _h[4], S2, [18, 19, 20]), (_h[4], _h[4] + .44, S2, [25, 26, 27, 28, 29, 30])) + _bung(SB, [2, 3, 4, 6, 8, 9, 10, 11], [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 28]) + [(KENG + 1.05, SB, 30), (4.62, SB, 34), (4.7, SB, 35), (4.78, SB, 38)],
       'north': noi_((0, .32, 'm_chay/north_1', range(2, 10)), (.32, MO, BN, [3, 5, 7, 8]), (MO, _h[0] - .1, BN, [10, 11, 12]), (_h[0] - .1, _h[0], M2, [20, 21]), (_h[0], _h[0] + .24, M2, [26, 27, 28, 29]), (_h[0] + .24, _h[1], M1, [5, 6, 7]), (_h[1], _h[2], N1, [18, 21]), (_h[2], _h[2] + .16, M1, [4, 5, 8]), (_h[2] + .16, _h[3], M1, [10, 11, 12, 14]), (_h[3], _h[3] + .2, M1, [16]), (_h[3] + .2, _h[4], M1, [17, 18, 19, 19, 20]), (_h[4], _h[4] + .44, M1, [25, 26, 27, 28, 29, 30])) + _bung(NB, [2, 3, 4, 5, 8, 9, 10, 11], [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28]) + [(KENG + 1.05, NB, 30), (4.62, NB, 33), (4.7, NB, 34), (4.78, NB, 38)]}
A1, DN, TN, D1, DS, TS = 'd_do/north_2', '../kn4/e_day/north_1', '../kn4/e_tan/north_1', 'd_do/south_2', '../kn4/e_day/south_1', '../kn4/e_tan/south_1'
def _di(D, do, chem, day, tan, kd, kt): return [(0, 'chay', 0)] + noi_((MO - .02, _h[0] - .05, D, [2, 3]), (_h[0] - .05, _h[1] - .13, D, do), (_h[1] - .13, _h[2] + .02, D, chem), (_h[2] + .02, _h[3], D, kt[0]), (_h[3], _h[4], day, kt[1]), (_h[4], _h[4] + .54, day, kd)) + [(_h[4] + .54, 'chay', 0)] + noi_((KENG - .1, KENG + .02, tan, [1, 2]), (KENG + .02, KENG + .6, tan, range(5, 15)), (KENG + .6, 4.9, tan, list(range(16, 34))))
DI6 = {'east': DI5, 'south': _di(A1, [6, 7, 8, 9, 10], [11, 12, 13, 16, 17, 18], DN, TN, range(23, 34), ([23, 24, 25, 28, 29], [15, 14, 13, 12, 17, 19, 21, 22])), 'north': _di(D1, [6, 7, 8, 9, 10], [11, 12, 15, 16, 20, 21], DS, TS, range(23, 34), ([23, 25, 28, 29, 30], [10, 12, 14, 16, 18, 19, 20, 21]))}
for L in (*NU6.values(), *DI6.values()): assert all(a[0] < b[0] + 1e-9 for a, b in zip(L, L[1:])), [x[0] for x in L]
# vệt chém gốc của dáng: (lúc, bộ, khung, màu, lật, dx, dy điểm ảnh gốc)
VET6 = {'east': [(*v, 0, 0, 0) for v in VET5],
        'south': [(MO, S1, 13, None, 0, 0, 0), (_h[0], S1, 16, 'do', 0, 0, 0), (_h[1], S1, 30, 'lam', 0, 0, 0), (_h[2], S2, 9, 'trang', 0, 0, 0), (_h[3], S3, 7, 'luc', 0, 0, 0), (_h[4], S2, 21, 'vang', 0, 0, 0)],
        'north': [(MO, 'm_leo/south_1', 9, None, 0, 0, 8), (_h[0], M2, 22, 'do', 0, 0, 0), (_h[1], N1, 27, 'lam', 0, 0, 0), (_h[2], N1, 27, 'trang', 1, 0, 0), (_h[3], M1, 15, 'luc', 0, 0, 0), (_h[4], M1, 21, 'vang', 0, 0, 0)]}
NEO = {'east': (104, 208), 'south': (128, 184), 'north': (128, 216)}


def cho_nu(H, t): return (XN5(t), GY) if H == 'east' else (596, (374 + .3 * (XN5(t) - 404)) if H == 'south' else 600 - .3 * (XN5(t) - 404))
def cho_di(H, t):
    if H == 'east': return XD5(t), GY
    y = cho_nu(H, t)[1]; c = .6 * (XD5(t) - XN5(t)); return 684, y + c if H == 'south' else y - c
def ria6(t): return max([(1 - tron(t - h, .3, .5)) * tron(t - h, -.01, .02) for h in H5] + [(1 - tron(t - KENG, .4, .7)) * tron(t - KENG, -.01, .03)])
def ria(P, a, x, y, m):
    if m < .03: return
    e = a.split()[3].point(lambda v: 255 if v > 90 else 0); g = Image.new('L', (a.width + 4, a.height + 4)); g.paste(e, (2, 2)); d = g.filter(ImageFilter.MaxFilter(3)); w = Image.new('RGBA', g.size, (255, 248, 226, 255)); w.putalpha(d); dan(P, w, x - 4, y - 4, .95 * m)
def nguoi6(P, bo, k, x, y, neo, lat=0, am_=0., mau=VANG, ri=0.): a = tach(bo, k)[0]; ax, ay = neo; a, ax = (ImageOps.mirror(a), a.width - 105) if lat else (a, ax); a = _nhuom(a, mau, am_) if am_ > .02 else a; ria(P, a, round(x) - 2 * ax, round(y) - 2 * ay, ri); dan(P, a, round(x) - 2 * ax, round(y) - 2 * ay)
def dau6(H, t): b, k = tai(NU6[H], t); q = dau_riu(b, k); x, y = cho_nu(H, t); ax, ay = NEO[H]; return x + 2 * (q[1] - ax), y + 2 * (q[0] - ay)
def vet6(P, H, t):
    for i, (s, b, k, mau, lat, dx, dy) in enumerate(VET6[H]):
        if not 0 <= t - s < .32 or tach(b, k)[1] is None: continue
        if ('v6', H, i) not in _k: v = tach(b, k)[1]; v = ImageOps.mirror(v) if lat else v; _k[('v6', H, i)] = to(v, mau)
        v = _k[('v6', H, i)]; m = 1 - tron(t - s, .07, .32); x, y = cho_nu(H, s); ax, ay = NEO[H]; ay = 184 if b == 'm_leo/south_1' else ay; x, y = round(x) - 2 * ax + 2 * dx, round(y) - 2 * ay + 2 * dy; quang(P, v, x + v.width, y + v.height, .9 * m, 8); dan(P, v, x, y, m)
def vet_lon(P, H, t):      # vệt chém khổng lồ quét qua cả hai người
    x, y = cho_nu(H, t); xs = lambda i: cho_nu(H, H5[i])
    g = 1 if H == 'east' else 0
    for i, c, ten, lat, dx, dy, dai in ((0, 'do', 'Vd_do', 0, 70, -120, .3), (1, 'lam', 'Vn_lam', 0, 70, -64, .3), (2, 'trang', 'Vn_trang', 1, 70, -70, .28), (3, 'luc', 'Vn_luc', 0, 80, -44, .32), (4, 'vang', 'Vd_vang', 0, 60, -170, .36)):
        a, b = xs(i); a += dx if g else 40; b += dy + (0 if g else (40 if H == 'south' else -36) * (i in (1, 2, 3))); lon(P, ten, t - H5[i], a, b, dai, mo=.88, lat=lat, sang=.9)
def kham6(P, H, t):
    x, y = dau6(H, t); n = [i for i in range(5) if t >= KHAM[i]]; tap = tron(t, KENG - .5, KENG) * (1 - tron(t, KENG + .1, KENG + .5))      # dồn sáng trước lúc búng
    if not n or t > KENG + 1.4: return
    for i in n:
        a = _k.setdefault(('nho', i), NG[MAU5[i]].crop(NG[MAU5[i]].getbbox()).resize((9, 9), Image.LANCZOS)); b = Image.new('RGBA', (30, 30)); b.paste(a, (10, 10)); m = 1 - tron(t, KENG + .9, KENG + 1.4); w = t - KHAM[i]; quang(P, _nhuom(b, MAU4[MAU5[i]], .8), x + GOC5[i][0], y + GOC5[i][1], (.8 + 1.4 * np.exp(-w / .1) + 1.6 * tap + .15 * np.sin(6 * t + i)) * m, 4 + int(4 * tap)); giua(P, b, round(x + GOC5[i][0]), round(y + GOC5[i][1]), m)
    if tap > .02 and t < KENG:      # năm dòng hạt sáng hút về lưỡi rìu
        D = ImageDraw.Draw(P)
        for i in range(60): v = (t * 1.9 + i * .618) % 1; r = 150 * (1 - v) ** 1.4 + 12; g = i * 2.399 + 2.2 * v; c = MAU4[MAU5[i % 5]]; px, py = x + r * np.cos(g), y + .8 * r * np.sin(g); s = 1 + int(2 * v); D.rectangle((px, py, px + s + 1, py + s + 1), fill=tuple(int(q) for q in np.array(c) * .7 + 255 * .3) + (255,)) if v < tap * 1.3 else None
def da6(P, H, t):
    for i, c in enumerate(MAU5):
        a, b = min(ROI[i], KHAM[i] - .2) if i else MO + .06, KHAM[i]; p = (CX + (-60, 70, -20, 96, 10)[i], CY + (22, 20, 26, 14, 30)[i])
        if not a <= t <= b + .25: continue
        q = dau6(H, b); f = lambda w: bez(p, (p[0] + (q[0] - p[0]) * .1, q[1] - 40), q, float(np.clip((w - a) / (b - a), 0, 1)) ** 1.5); duong(P, c, f, t, a, b, .14)
        if a <= t < b: vien(P, c, *f(t), sang=.7 * (1 - tron(t, a, a + .12)), mo=tron(t, a, a + .06))
        lua3(P, 'no', t - b, *q, .22, .8, 4)
def no_sau(P, H, t, x, y):      # vụ nổ lớn từng viên, nằm SAU lưng người; x, y = chân địch lúc trúng
    a = [t - h - .01 for h in H5]; X = [cho_di(H, h)[0] if x is None else x + 8 * i for i, h in enumerate(H5)]; Y = [cho_di(H, h)[1] if y is None else y for h in H5]
    lon(P, 'Ldo', a[0], X[0] + 62, Y[0] - 96, .5, 9, .92); lon(P, 'Llam', a[1], X[1] + 40, Y[1] - 60, .46, 9, .95); lon(P, 'Ltrang', a[2], X[2], Y[2] - 62, .42, 7, 1.); lon(P, 'Lluc', a[3], X[3] + 20, Y[3] - 92, .55, 9, .95)
    lon(P, 'Lran', a[4], X[4], Y[4] - 4, .95, 5.4, .95, mu=.9); lon(P, 'Lvang', a[4], X[4] + 6, Y[4] - 208, .62, 11, .96)
def bung_sau(P, H, t):      # cú búng: đất nứt sáng, cột sáng năm màu, năm lưỡi sáng quét ra; tất cả sau lưng cô
    x, y = cho_nu(H, KENG); bx, by = dau6(H, KENG); w = t - KENG; lon(P, 'Lran', w, x + 20, y - 2, 1.15, 5.4, 1., mu=.9); lon(P, 'Lcot', w - .03, bx, by - 196, .8, 9, .95); lon(P, 'Lno5', w - .01, bx, by, .56, 10, .97)
    for i, c in enumerate(MAU5):
        v = w - .02 - .06 * i
        if 0 <= v < .75: a = _nhuom(noi('vong', 9 * (v / .75) ** .7), MAU4[c], .6); m = tron(v, 0, .04) * (1 - tron(v, .42, .75)); quang(P, a, x + 20, y - 4, 1.3 * m, 8); giua(P, a, round(x + 20), round(y - 4), m)
def bong6(P, x, y, r=1.): bong_dat(Image.new('RGBA', (8, 8)), 0, 0) if 'bd' not in _k else None; giua(P, _k['bd'].resize((int(60 * r), int(20 * r)), 0), x, y + 2, .8)


def chan6(H, b, k, cao):
    if H != 'north' or cao or 'kn4' not in b: return 0
    if ('c6', b, k) not in _k: q = np.array(tach(b, k)[0])[..., 3][:, 114:143] > 128; v = np.nonzero(q.any(1))[0]; _k[('c6', b, k)] = min(0, 2 * (int(v.max()) - 215)) if len(v) else 0
    return _k[('c6', b, k)]


Q6 = {'east': [(0, 742, 0, .42), (1, 806, 0, 1.), (2, 872, 0, .46), (1, 930, 0, 1.)], 'south': [(0, 640, 4, .42), (1, 700, 26, 1.), (2, 766, 4, .46), (1, 826, 26, 1.)], 'north': [(0, 640, 0, .42), (1, 700, -22, 1.), (2, 766, 0, .46), (1, 826, -22, 1.)]}
def bay_quai(H, t):      # bốn con: hai con yếu tan hẳn, hai con khỏe còn một nửa
    o = []
    for j, (loai, x0, dy, hp) in enumerate(Q6[H]):
        ngang = H == 'east'; ch = (1 - tron(t, 0, .62)); lui = 0; z = 0; pu = None; n_ = 0; mau = VANG; mat = 0
        for i, h in enumerate(H5):
            w = t - h - .025 * j
            if j > 2 and i < 3 or j == 2 and i == 0: continue
            if w >= 0: lui += (12, 16, 12, 24, 40)[i] * tron(w, 0, .16) * (1 if i == 4 else 1 - tron(w, .24, .5)); z += (0, 6, 20, 26, 56)[i] * np.sin(np.pi * np.clip(w / .34, 0, 1)); pu = 2 + min(2, int(w / .09)) if w < .3 else None; n_ = .6 * np.exp(-w / .08); mau = MAU4[MAU5[i]]; mat += .025
        lui -= 40 * tron(t, H5[4] + .5, KENG); yd = 0 if ngang else (cho_nu(H, 1.)[1] + (112 if H == 'south' else -112)); x = x0 + (ch * (90 + 26 * j) + lui if ngang else 0) + 5 * np.sin(3 * t + j); y = GY if ngang else yd + dy + (1 if H == 'south' else -1) * (ch * 90 + .7 * lui)
        w = t - KENG - .08 - .04 * j; yeu = hp < .5; hien = 1 - tron(w, .02, .2) if yeu else 1; pu = (2 + min(2, int(w / .1)) if w < 1.1 else None) if w > 0 and not yeu else pu; h_ = hp - mat * hp; d = h_ if w < 0 else 0 if yeu else h_ * .5; o.append((loai, x, y, z, pu, n_, mau, hien, yeu, w, d, h_ if w < .45 else d if w > .9 else h_ - (h_ - d) * tron(w, .45, .9), j))
    return o


def tran(P, t, H, quai_):
    x, y = cho_nu(H, t); xd, yd = cho_di(H, t); L = []; them = lambda d, f: L.append((d, f)); b, k = tai(NU6[H], t); cao = 40 if (b in (L2, S2, M1, S3) and H5[3] + .2 <= t < H5[4]) else 0; bong6(P, x, y + chan6(H, b, k, cao), 1 - .3 * (cao > 0))
    if H == 'north': them(0, lambda: xe(P, t - MO + .44, x + 60))
    else: them(y - 1, lambda: xe(P, t - MO + .44, x + 62))
    them(y, lambda: nguoi6(P, b, k, x, y, NEO[H], ri=ria6(t))); sau = min(y, yd) - 40; them(sau, lambda: (no_sau(P, H, t, None if not quai_ else {'east': 756}.get(H, 690), None if not quai_ else GY if H == 'east' else cho_nu(H, 1.)[1] + (118 if H == 'south' else -112)), bung_sau(P, H, t)))
    if not quai_:
        bong6(P, xd, yd); e, j = tai(DI6[H], t); n_, mau = (.34 * tron(t, KENG + .08, KENG + .13) * np.exp(-(t - KENG - .08) / .14), (255, 240, 214)) if t > KENG + .08 else (0, VANG)
        for i in range(5):
            if 0 <= t - H5[i] - .02 < .3: n_, mau = .34 * np.exp(-(t - H5[i] - .02) / .06), (255, 236, 206)
        if H == 'east':
            for s, b_, k_ in DI5:
                if b_ == DA and 0 <= t - s < .2 and k_ not in (13, 18) and tach(b_, k_)[1] is not None: them(yd - .5, lambda v=ImageOps.mirror(tach(b_, k_)[1]), s=s: dan(P, v, round(XD5(s)) - 2 * (v.width - 105), GY - 416, .85 * (1 - tron(t - s, .03, .2))))
        if t >= KENG + .06: b2, k2 = tai(DI6[H], KENG + .12); a = tach(b2, k2)[0]; a = ImageOps.mirror(a) if H == 'east' else a; x2, y2 = (round(xd) - 2 * (a.width - 105), GY - 416) if H == 'east' else (round(xd) - 256, round(yd) - 416); them(yd - .4, lambda: tan_bui(P, a, x2, y2, t - KENG - .06, 1.3, 72))
        if e == 'chay': c, q = _khung_dt('chay', int(t * 24), {'east': 'west', 'south': 'north', 'north': 'south'}[H]); them(yd, lambda: dan(P, c, round(xd) - 2 * q[0], round(yd) - 2 * q[1]))
        else: them(yd, lambda: nguoi6(P, e, j, xd, yd, NEO['east'] if H == 'east' else (128, 208), H == 'east', n_, mau, ria6(t)))
        con = 1 - .05 * sum(t >= h for h in H5[:2]) - .07 * sum(t >= h for h in H5[2:]); d = con * (1 - .5 * tron(t, KENG + .08, KENG + .14)); them(9999, lambda: mau_(P, xd, yd - 172, d, con * (1 - .5 * tron(t, KENG + .55, KENG + 1.05)) if t > KENG else con))
    else:
        for loai, qx, qy, z, pu, n_, mau, hien, yeu, w, d, m_, j in bay_quai(H, t):
            if hien > .15: bong6(P, qx, qy, .9 * hien)
            a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, mau, n_) if n_ > .03 else a; X0, Y0 = round(qx) - 96, round(qy - z) - 130
            if hien > .02: them(qy, lambda a=a, X0=X0, Y0=Y0, hien=hien: (ria(P, a, X0, Y0, ria6(t) * hien), dan(P, a, X0, Y0, hien)))
            if w > 0: them(qy - .4, lambda l=loai, X0=X0, Y0=Y0, w=w, yeu=yeu: tan_bui(P, quai(l, 2, True), X0, Y0, w, lech=0 if yeu else 36))
            if not yeu or hien > .5: them(9999, lambda qx=qx, qy=qy, z=z, d=d, m_=m_: mau_(P, qx, qy - z - 104, d, m_, 48))
    tr = max(y, yd) + 60; them(y + .3, lambda: (vet_lon(P, H, t), vet6(P, H, t))); them(tr, lambda: (kham6(P, H, t), da6(P, H, t)))
    for i in range(5):
        if 0 <= t - H5[i] < .3: hx, hy = cho_di(H, H5[i]) if not quai_ else ((760, GY) if H == 'east' else (690, cho_nu(H, 1.)[1] + (112 if H == 'south' else -112))); them(tr + 1, lambda i=i, hx=hx, hy=hy: lua3(P, 'no', t - H5[i], hx - 10, hy - (84, 66, 62, 44, 56)[i], .24, .9, 4))
    them(tr + 1, lambda: lua3(P, 'no', t - KENG, *dau6(H, KENG), .3, 1., 5))
    for _, f in sorted(L, key=lambda q: q[0]): f()


def khung_h6(k, H):
    v = k * D3; hai = v >= T6; u = v - T6 if hai else v; t = bai(u); m = nen_map(); P = m.copy()
    if H == 'east': khach(P, 'moc_gay_nam', 5, int(v * 12), round(386 + 32 * u), 430, 1); khach(P, 'tho_dan_nu', 5, int(v * 12), round(862 + 36 * u), 470, 1)
    elif H == 'south': khach(P, 'tho_dan_nu', 5, int(v * 12), round(880 - 26 * u), 346)
    else: khach(P, 'tho_dan_nu', 5, int(v * 12), round(404 + 16 * u), 380, 1)
    troi5(P, t); tran(P, t, H, hai); dx, dy = rung6(u)
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((20, 20), (20, 20), (0, 0)), mode='edge')[20 - dy:740 - dy, 20 - dx:1300 - dx])
    return P.convert('RGB')
O6 = {'east': (394, 1014), 'south': (380, 880), 'north': (380, 880)}; TEN = {'east': 'ngang', 'south': 'xuống', 'north': 'lên'}
def khung_ba6(k):
    W = Image.new('RGB', (620 + 500 + 500, 620)); x = 0
    for H, (a, b) in O6.items(): W.paste(khung_h6(k, H).crop((a, 20, b, 640)), (x, 0)); ImageDraw.Draw(W).text((x + 12, 8), ('Đánh quái, ' if k * D3 >= T6 else 'Đánh người, ') + TEN[H], font=F2, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); x += b - a
    return W
BM6 = R10 + 'bang_mau_ba.png'
def khung_q6(k): return khung_ba6(k).quantize(palette=_k['bm6'] if 'bm6' in _k else _k.setdefault('bm6', Image.open(BM6)), dither=0)
def _soi(v): return khung_h6(*v)


if __name__ == '__main__':
    n = int(round(2 * T6 / D3)); soi = len(sys.argv) > 2
    if soi:
        I = [int(x) for x in sys.argv[1].split(',')]; H = sys.argv[3]; a_, b_ = O6[H]; w_ = (b_ - a_) * 2 // 3
        with ProcessPoolExecutor(4) as ex: L = list(ex.map(_soi, [(k, H) for k in I]))
        c = 5 if H == 'east' else 6; V = Image.new('RGB', (c * (w_ + 6), -(-len(L) // c) * 418))
        for j, a in enumerate(L): V.paste(a.crop((a_, 20, b_, 640)).resize((w_, 413), Image.LANCZOS), (j % c * (w_ + 6), j // c * 418)); ImageDraw.Draw(V).text((j % c * (w_ + 6) + 4, j // c * 418 + 2), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        m3.BM3 = BM6; g = int(T6 / D3); C = [int(that(t) / D3) + 1 for t in (.62, H5[0] + .03, H5[1] + .04, H5[2] + .05, H5[3] + .08, H5[4] + .04, H5[4] + .2, KENG + .05, KENG + .25, KENG + .7)]
        with ProcessPoolExecutor(12) as ex:
            M = list(ex.map(khung_ba6, C + [g + c for c in C[1::2]])); V = Image.new('RGB', (1620, 620 * len(M))); [V.paste(a, (0, 620 * j)) for j, a in enumerate(M)]; m3.luu_bang(V); L = list(ex.map(khung_q6, range(n), chunksize=3))
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu4_3huong{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
