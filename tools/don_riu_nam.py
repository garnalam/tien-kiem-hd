"""Đòn thường J, JJ, JJJ của rìu nam, làm lại 23/12 theo cách của Trọng Sơn / Tứ Diện: AI vẽ thân người tay không, rìu thật (p_riu_1) xoay liền mạch theo tay.
   J: vác rìu lên vai, bước tới bổ chéo, đà kéo rìu ra sau hông. JJ: từ thế đó xoay người trọn vòng quét ngang, đà lại đưa rìu ra sau. JJJ: rìu từ sau vút lên đỉnh đầu, chồm tới bổ xuống đất.
   python tools/don_riu_nam.py ve        -> gen_ai/don_moi/tho_riu/{j1,j2,j3}/{sach,vet}/<hướng>/NN.png (ô 264, chân (132,200); vệt ô 240, chân (120,157))
   python tools/don_riu_nam.py soat ra.png [đòn]   |   gif
   rồi python tools/don_ghep.py tho_riu"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d as gf
import gif_chieu_riu_nam as g
import chieu_riu_tay as crt
G = 'gen_ai/don_moi/tho_riu/'; HU = ('east', 'south', 'north'); O, OX, OY = 264, 132, 200; VO, VX, VY = 240, 120, 157
# giờ từng khung; khung trúng; khung vào khi nối nhanh
from don_riu_nam_gio import GIO
TRUNG = {'j1': 7, 'j2': 11, 'j3': 11}; VAO = {'j2': 4, 'j3': 3}
P1, P2, PJ = 'kn1_trong_son2', 'kn2_tu_dien2', 'jjj2'
# (bộ, đoạn, bản, khung): khung âm = lật; ('x', k) = dáng vươn tay quay k phần tám vòng
_ = lambda bo, d, ban, ks: [(bo, d, ban, k) for k in ks]
X_ = [('x', k) for k in range(1, 8)]
KH = {('j1', 'east'): _(PJ, 'a', 11, [1, 2, 4, 7]) + _(PJ, 'b', 11, [1, 2, 3]) + _(PJ, 'c', 11, [2, 3, 5, 8]) + _(PJ, 'd', 11, [7, 4, 2, 1]),
      ('j1', 'south'): _(PJ, 'a', 12, [2, 3, 5, 8]) + _(PJ, 'b', 11, [1, 2, 4]) + _(PJ, 'c', 12, [-2, -3, -5, -8]) + _(PJ, 'd', 12, [-7, -4, -2, 1]),
      ('j1', 'north'): _(PJ, 'a', 11, [1, 2, 4, 7]) + _(PJ, 'b', 11, [3, 6, 8]) + _(PJ, 'c', 11, [1, 2, 5, 8]) + _(PJ, 'd', 12, [7, 5, 3, 1]),
      ('j2', 'east'): _(PJ, 'd', 11, [2, 3, 6]) + X_ + [('x', 0)] + _(P1, 'e', 11, [2, 3, 6, 8]) + _(PJ, 'd', 12, [6, 4, 1]),
      ('j2', 'south'): _(PJ, 'd', 11, [1, -2, -5]) + X_ + [('x', 0)] + _(P1, 'e', 12, [-2, -3, -6, -8]) + _(PJ, 'd', 12, [-6, -3, 1]),
      ('j2', 'north'): _(PJ, 'd', 12, [2, 4, 7]) + X_ + [('x', 0)] + _(P1, 'e', 13, [2, 4, 6, 8]) + _(PJ, 'd', 12, [6, 4, 1]),
      ('j3', 'east'): _(PJ, 'd', 12, [1, 5]) + _(P1, 'g', 11, [1, 2, 3, 5]) + _(P1, 'h', 11, [3]) + _(P1, 'i', 11, [1, 2, 3, 4, 6, 7, 8]) + _(P2, 'h', 12, [3, 4, 6, 7]),
      ('j3', 'south'): _(PJ, 'd', 12, [-2, -6]) + _(P1, 'g', 11, [-1, -2, 3, 5]) + _(P1, 'h', 12, [3]) + _(P1, 'i', 11, [1, 2, 3, 4, 6, 7, 8]) + _(P2, 'h', 12, [2, 3, 5, 7]),
      ('j3', 'north'): _(PJ, 'd', 12, [3, 7]) + _(P1, 'g', 13, [1, 2, 4, 5]) + _(P1, 'h', 11, [3]) + _(P1, 'i', 14, [1, 2, 3, 4, 6, 7, 8]) + _(P2, 'h', 13, [5, 6, 7]) + _(P2, 'h', 14, [8])}
NAY = {7: 8, 8: 13, 9: 11, 10: 5}      # JJJ: chồm lên khỏi đất (điểm ảnh)
_n = {}


def _keo(h):      # nhiều tiến trình cùng đọc: chỉ dựng tệp một lần (tat_ca làm trước)
    q = f'{G}khoa/c_keoT_{h}.png'; return q if os.path.exists(q) else crt._o('keoT', h)


def than(don, h):
    """khung thân người tay không, khung 0 và khung cuối = đứng yên có rìu"""
    if (don, h) in _n: return _n[don, h]
    the = Image.open(f'{G}{P1}/lan30/{h}/000.png').convert('RGBA'); L = [the]; i = crt.H8.index(h)
    for v in KH[don, h]:
        if v[0] == 'x': L.append(Image.open(_keo(crt.H8[(i - v[1]) % 8])).convert('RGBA')); continue
        bo, d, ban, k = v; a = crt._nguoi(Image.open(f'{G}{bo}/doan/{d}/{h}_{ban}/{abs(k):02d}.png').convert('RGBA')); L.append(ImageOps.mirror(a) if k < 0 else a)
    L.append(the); assert len(L) == len(GIO[don]), (don, h, len(L), len(GIO[don])); _n[don, h] = L; return L


def duong(don, h):
    """bảng 2 ms: tay, chỗ cầm, hướng, ngẩng, độ nảy"""
    if ('d', don, h) in _n: return _n['d', don, h]
    L = than(don, h); s0 = np.r_[0, np.cumsum(GIO[don])][:-1]; n = len(s0); F = g.FH[h]; N = 0 if h == 'east' else 34; V = {'east': 0, 'south': 38, 'north': 42}[h]; B, GB = {'east': (0, 34), 'south': (60, 18), 'north': (34, 34)}[h]; a0 = {'east': F, 'south': 0., 'north': 360.}[h]
    T = {**g.TAY2[h], **g.TAY1[h]}; keo = tuple(g._tay8(g.TAYX, F)); thap = tuple(g._tay8(g.TAYY, F))
    if don == 'j1':
        K = [(0, 34, a0, 50), (1, 20, (a0 + F + N) / 2, 78), (2.4, 24, F + N, 116), (4, 20, F + N, 140), (4.6, 19, F + N, 134), (6, 16, F + (N + V) / 2, 32), (7, 16, F + V, -12), (8, 28, F + max(N, V), -100), (9, GB, F + B, -160), (11, GB, F + B, -184), (12, GB, F + B, -204), (14.3, 20, (a0 + F + N) / 2, -276), (16, 34, a0, -310)]
        H = [(0, 'the'), (1, 'the'), (2.4, 'vai'), (4.6, 'vai'), (6, thap), (7.2, thap), (9, 'gio'), (12, 'gio'), (15.5, 'the'), (16, 'the')]
    elif don == 'j2':
        K = [(0, 34, a0, 50), (1, 20, (a0 + F + N) / 2, 90), (3, GB, F + B, 184), (4, 24, F - 85, 188), (5, 18, F - 170, 188), (6, 14, F - 250, 187), (7, 12, F - 322, 187), (8, 10, F - 384, 186), (9, 10, F - 440, 186), (10, 10, F - 492, 186), (11, 10, F - 540, 186), (12, 14, F - 610, 187), (13, GB, F - 712 + B, 188), (15, GB, F - 720 + B, 184), (17.5, 20, (a0 + F + N) / 2 - 720, 92), (19, 34, a0 - 720, 50)]
        H = [(0, 'the'), (.5, 'the'), (3, 'gio')] + [(3 + k, tuple(g._tay8(g.TAYX, F - 45 * k))) for k in range(1, 9)] + [(13, 'gio'), (15.3, 'gio'), (18.5, 'the'), (19, 'the')]
    else:
        K = [(0, 34, a0, 50), (1, 20, (a0 + F + N) / 2, 110), (2, GB, F + B, 190), (3, GB, F + B, 178), (4, 20, F + (N + B) / 2, 150), (5, 20, F + N, 124), (6, 16, F + N, 106), (7, 16, F + N * .6, 100), (8, 16, F + N * .5, 92), (9, 15, F + V * .5, 56), (10, 14, F + V, 14), (11, 14, F + V, -18), (14, 14, F + V, -20), (15.5, 22, F + V * .8, -4), (18, 34, a0 * .8 + F * .2, 44), (19, 34, a0, 50)]
        H = [(0, 'the'), (.5, 'the'), (2, 'gio'), (3, 'gio'), (6, 'cao'), (8, 'cao'), (10.4, 'bo'), (14.4, 'bo'), (17.6, 'the'), (19, 'the')]
    ti = lambda i: float(np.interp(i, np.arange(n), s0)); ts = np.arange(0, s0[-1] + .1, .002); K = np.array([(ti(k[0]), *k[1:]) for k in K], float)
    ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]; H = [(ti(i), T[x] if isinstance(x, str) else x) for i, x in H]
    tay = np.stack([np.interp(ts, [x[0] for x in H], [x[1][i] for x in H]) for i in (0, 1)], -1)
    if h != 'north':      # bám nắm tay thật trong khung; lúc xoay người giữ bảng 8 hướng
        tm, le = [0.], [np.zeros(2)]
        for i in range(1, n - 1):
            q = None if don == 'j2' and 3 < i <= 11 else g._do_tay(L[i], tay[int(s0[i] / .002)], h); tm.append(s0[i]); le.append(np.zeros(2) if q is None else q - tay[int(s0[i] / .002)])
        tay = tay + np.stack([np.interp(ts, tm + [ts[-1]], [x[i] for x in le] + [0.]) for i in (0, 1)], -1)
    tay = gf(tay, 5, axis=0, mode='nearest'); nay = np.interp(ts, s0, [NAY.get(i, 0) if don == 'j3' else 0 for i in range(n)])
    _n['d', don, h] = (s0, ts, tay, *ga, nay); return _n['d', don, h]


def _nua(P): return Image.fromarray(np.array(P)[::2, ::2])      # các hàm vẽ của bộ chiêu dán phóng 2 lần: lấy lại đúng một điểm mỗi điểm


def mot(don, h, i):
    """trả (người + rìu ô 264, vệt ô 240): vệt phía sau lưng đã khoét chỗ người và rìu che"""
    L = than(don, h); s0, ts, TAY, GR, AZ, EL, NA = duong(don, h); n = len(L); P = Image.new('RGBA', (2 * O, 2 * O)); X, Y = 2 * OX, 2 * OY; t = s0[i]; j = int(round(t / .002)); na = 2 * int(round(NA[j])); vet = Image.new('RGBA', (VO, VO))
    nguoi = lambda: g.dan(P, L[i], X - g.CH[0] * 2, Y - g.CH[1] * 2 - na)
    if i in (0, n - 1): nguoi(); return _nua(P), vet
    def huong(j): a, e = np.radians(AZ[j]), np.radians(EL[j]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    chieu = lambda d: np.array([d[0], d[1] * g.KVR - d[2] * g.C / g.NG]); lop = lambda dy: (1 if dy > 0 else -1) if abs(dy) > .12 else (1 if h != 'north' else -1)
    d = huong(j); D = chieu(d); m = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / m; R = g.riu_that(); G_ = GR[j]; a, e = np.radians(AZ[j]), np.radians(EL[j])
    ngang = don == 'j2' and 3 <= i <= 14; e_ = np.array([-np.sin(a), np.cos(a), 0]) if ngang else np.array([-np.sin(e) * np.cos(a), -np.sin(e) * np.sin(a), np.cos(e)]); w = max(.72, abs(float(chieu(e_) @ p)))
    MT = np.stack([D * g.ZR * (1 if m > .5 else .5 / m), p * g.ZR * min(1., w)], -1); lop_ = []
    for x0, x1, sg in ((0, int(G_), -1), (int(G_), R.width, 1)):
        z = np.array(R); z[:, :x0] = 0; z[:, x1:] = 0; im, bx, by = g.nam(Image.fromarray(z), X + 2 * TAY[j][0], Y + 2 * TAY[j][1] - na, 0, 1, 1, (G_, R.height / 2), M=MT); lop_.append((-1 if h == 'north' and lop(d[1]) < 0 else lop(sg * d[1]), im, bx, by))
    for l, im, bx, by in lop_:
        if l < 0: g.dan(P, im, bx, by)
    nguoi()
    for l, im, bx, by in lop_:
        if l > 0: g.dan(P, im, bx, by)
    ra = _nua(P); tr = TRUNG[don]; dau = {'j1': 4, 'j2': 4, 'j3': 4}[don]
    if dau <= i <= tr + (1 if don == 'j3' else 2):
        sau = s0[i] if i <= tr or don != 'j3' else s0[tr]; j1 = int(round(sau / .002)); J_ = np.arange(max(int(s0[max(dau - 1, 1)] / .002), j1 - (62 if don == 'j2' else 55)), j1 + 1); mo = {1: .7 if don == 'j3' else 1., 2: .6}.get(i - tr, 1.)
        if len(J_) > 6:
            Q, sl = [], []
            for q in J_: dq = huong(q); v = TAY[q] + chieu(dq) * (84 - GR[q]) * g.ZR; Q.append((2 * VX + 2 * v[0], 2 * VY + 2 * v[1] - 2 * NA[q])); sl.append(lop(dq[1]) < 0 or h == 'south' and don != 'j2' and np.sin(np.radians(EL[q])) > -.1)
            Q = np.array(Q); Q_ = gf(Q, 6, axis=0, mode='nearest'); Q = Q_ + (Q[-1] - Q_[-1]) * np.linspace(0, 1, len(Q))[:, None] ** 3; b = g._dai((2 * VO, 2 * VO), Q, sl, t, .8, mo)
            if b:
                xa = np.array(b[0]); che = np.array(ra.crop((OX - VX, OY - VY, OX - VX + VO, OY - VY + VO)))[..., 3] > 0; xa[che] = 0; vet = Image.fromarray(xa); vet.alpha_composite(b[1])
    return ra, vet


def _viec(v): return v, mot(*v)


def tat_ca():
    from concurrent.futures import ProcessPoolExecutor
    for h in crt.H8: crt._o('keoT', h)
    V = [(d, h, i) for d in GIO for h in HU for i in range(len(GIO[d]))]
    with ProcessPoolExecutor(6) as ex: return dict(ex.map(_viec, V, chunksize=6))


if __name__ == '__main__':
    A = tat_ca() if sys.argv[1] != 'gif' else {}
    if sys.argv[1] == 've':
        for d in GIO:
            for h in HU:
                for k, ten in enumerate(('sach', 'vet')):
                    q = f'{G}{d}/{ten}/{h}'; os.makedirs(q, exist_ok=True); [os.remove(f'{q}/{f}') for f in os.listdir(q)]
                    for i in range(len(GIO[d])): A[d, h, i][k].save(f'{q}/{i:02d}.png')
        print('xong', len(A))
    elif sys.argv[1] == 'soat':      # bảng khung: mỗi hướng một hàng
        ds = sys.argv[3].split(',') if len(sys.argv) > 3 else list(GIO); w, hh = 236, 200; W = Image.new('RGB', (10 * w, sum(-(-len(GIO[d]) // 10) for d in ds) * 3 * hh), (64, 78, 60)); y = 0; D = ImageDraw.Draw(W)
        for d in ds:
            for h in HU:
                for i in range(len(GIO[d])):
                    a, v = A[d, h, i]; c = Image.new('RGBA', (O, O)); c.alpha_composite(a); c.alpha_composite(v, (OX - VX, OY - VY)); c = c.crop((14, 48, 250, 248)); x = i % 10 * w; W.paste(c, (x, y + i // 10 * hh), c); D.text((x + 3, y + i // 10 * hh + 3), f'{d} {i}' + (' TRUNG' if i == TRUNG[d] else ''), fill='yellow')
                y += -(-len(GIO[d]) // 10) * hh
        W.save(sys.argv[2])
    elif sys.argv[1] == 'gif':      # J -> JJ -> JJJ đọc thẳng từ tấm của game, cắt ở khung trúng + 2 như trong game, 3 hướng

        sh = Image.open('chien_dau/tho_riu_combo.png').convert('RGBA'); ve_ = Image.open('chien_dau/tho_riu_combo_vet.png').convert('RGBA')
        SO = {'east': (300, 260), 'south': (250, 330), 'north': (250, 330)}; di_ = {'east': (1, 0), 'south': (0, .55), 'north': (0, -.55)}; g0 = {'east': (70, 200), 'south': (125, 130), 'north': (125, 280)}
        def day(noi):      # (đòn, khung, giây)
            R = []
            for a, d in enumerate(noi):
                n = len(GIO[d]); i0 = VAO[d] if a else 0; i1 = min(n - 3, TRUNG[d] + 2) if a < len(noi) - 1 else n - 1
                for i in range(i0, i1 + 1): R.append((d, i, GIO[d][i] + ({'j1': .05, 'j2': .06, 'j3': .11}[d] if i == TRUNG[d] else 0)))
            return R + [('j1', 0, .5)]
        L_ = day(['j1', 'j2', 'j3']); K_ = []; x = 0.
        for d, i, gi in L_:
            tr = TRUNG[d]; lao = (2 <= i <= tr) if d == 'j3' else (tr - 3 <= i <= tr + 1); x += gi * 200 * (1 if lao and gi < .1 else .0); K_.append((d, i, gi, x))
        for ten, cham in (('riu_nam_jjj', 1), ('riu_nam_jjj_cham', 3)):
            ra, du = [], []
            for d, i, gi, x in K_:
                W = Image.new('RGBA', (800, 330), (64, 78, 60, 255)); xo = 0
                for h in HU:
                    w, hh = SO[h]; cx, cy = g0[h][0] + di_[h][0] * x, g0[h][1] + di_[h][1] * x; c = Image.new('RGBA', (w, 330))
                    hang = {'east': 0, 'south': 3, 'north': 6}[h] + int(d[1]) - 1; a = sh.crop((i * O, hang * O, i * O + O, hang * O + O)); v = ve_.crop((i * VO, hang * VO, i * VO + VO, hang * VO + VO))
                    if h == 'east': a, v = ImageOps.mirror(a), ImageOps.mirror(v)
                    t = Image.new('RGBA', (w, 330)); t.paste(a, (int(cx) - OX, int(cy) - OY)); c.alpha_composite(t); t = Image.new('RGBA', (w, 330)); t.paste(v, (int(cx) - VX, int(cy) - VY)); c.alpha_composite(t); W.alpha_composite(c, (xo, 0)); xo += w
                dd = ImageDraw.Draw(W); dd.text((8, 6), {'j1': 'J', 'j2': 'JJ', 'j3': 'JJJ'}[d] if gi < .5 else '', fill='white'); ra.append(W.convert('RGB').resize((1600, 660), 0)); du.append(max(20, int(round(gi * cham * 100)) * 10))
            ra[0].save(f'gen_ai/tong_hop/{ten}.gif', save_all=True, append_images=ra[1:], duration=du, loop=0); print(ten, len(ra), sum(du))
        W = Image.new('RGB', (800 * 3, 330 * -(-len(ra) // 3)))
        for k, a in enumerate(ra): W.paste(a.resize((800, 330), 0), (k % 3 * 800, k // 3 * 330))
        if len(sys.argv) > 2: W.save(sys.argv[2])
