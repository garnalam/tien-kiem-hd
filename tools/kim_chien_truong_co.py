"""Bản đồ Kim 12 - Chiến Trường Cổ, MAP CÓ QUÁI (ảnh user gửi gen_ai/ban_do/kim/y_tuong/chien_truong_co_chot_moi.png,
   bố cục duyệt 28/12/2026: gen_ai/ban_do/kim/chien_truong_co/ban_phac_bo_cuc.png).
   py -X utf8 tools/kim_chien_truong_co.py <thu-muc-project>   ->  canh/kim/chien_truong_co/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Tây bắc: bậc đá lên Kiếm Trủng Chân Núi, đông: lối ven hồ sang Băng Hồ (cả hai chưa có, khóa). Bắc: thành cổ, lò lửa, tháp canh chỉ để nhìn.
   Khe nứt hai đoạn là lỗ thật như Đồng Tuyết Trắng, hở ở giữa để băng qua; 16 quỷ nhỏ nhảy từ khe lên. Hồ băng là mặt băng thấp hơn mặt tuyết."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; AIC = KIM + 'chien_truong_co/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox())
OUT = G + '/canh/kim/chien_truong_co/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/chien_truong_co/'
rng = np.random.default_rng(1212); moc_chung.rng = rng; at = Atlas(4096); atk = Atlas(4096)
CS = .839; W0, D0 = 132., 96.; ZO = 6.                                                              # nền x -66..66, z -42..54; phần đi được x -45..45, z -25..29
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
LOI = [[cong_muot(d, .8), w] for d, w in (([(72, -3), (45, -3), (38, -3.4), (32.4, -5.6), (29, -12), (27, -18)], 2.3), ([(38, -3.4), (32.6, 4), (27.4, 11), (18, 13.4), (6, 11.6)], 2.0), ([(-34.7, -14.4), (-34.2, -11), (-29.4, -8.6), (-20, -11.6)], 2.3))]      # lối mòn, nửa bề rộng
HO = [(31.4, -17), (32.4, -19.6), (35.4, -21), (50, -21.4), (72, -21), (72, -7.8), (50, -7.2), (44, -7.8), (39, -7.4), (34.6, -9.4), (32., -12.6)]      # hồ băng
def _gay(a, b, g, lech, n=3):                                                               # đường gãy khúc răng cưa giữa hai điểm
    P = [np.array(a, float), np.array(b, float)]
    for _ in range(n):
        Q = [P[0]]
        for p, q in zip(P, P[1:]): d = q - p; L = np.hypot(*d); Q += [p + d * g.uniform(.38, .62) + np.array((-d[1], d[0])) / L * g.uniform(-lech, lech) * L, q]
        P = Q; lech *= .92
    return P
def _khe(ds, w, seed, so, to=()):                                                          # khe dài theo các điểm ds, nhánh nhỏ toả hai bên; to: nhánh lớn (điểm đầu, điểm cuối, bề rộng)
    g = np.random.default_rng(seed); ds = np.array(ds, float); c = tuple((ds.min(0) + ds.max(0)) / 2); G0 = [ds[0] - c]
    for a, b in zip(ds, ds[1:]): G0 += _gay(a - c, b - c, g, .17, 3)[1:]
    N = [(w, G0)] + [(r, _gay(np.array(a) - c, np.array(b) - c, g, .22, 3)) for a, b, r in to]
    for i in range(so):
        k = int((.06 + .88 * (i + g.uniform(.2, .8)) / so) * (len(G0) - 1)); p = G0[k]; d0 = G0[min(k + 3, len(G0) - 1)] - G0[max(k - 3, 0)]; go = math.atan2(d0[1], d0[0]) + (1 if i % 2 else -1) * g.uniform(.65, 1.2); L = g.uniform(2.0, 4.4); q = p + np.array((math.cos(go), math.sin(go) * .85)) * L; Pn = _gay(p, q, g, .27, 3); N.append((g.uniform(.28, .5), Pn))
        for _ in range(2): j = int(g.integers(2, 6)); gg = go + g.choice((-1, 1)) * g.uniform(.5, .9); N.append((.13, _gay(Pn[j], Pn[j] + np.array((math.cos(gg), math.sin(gg) * .85)) * g.uniform(.7, 1.5), g, .22, 2)))
    A = np.concatenate([np.array(p) for _, p in N]); return dict(c=c, nhanh=N, bk=(float(np.abs(A[:, 0]).max()) + 2.7, float(np.abs(A[:, 1]).max()) + 2.7))
KHE = [_khe([(-40.6, 10.2), (-33, 6.4), (-27.4, 3.8), (-24, .8), (-17.4, -1.4), (-14, -4.4), (-9.2, -6.2)], 2.5, 5, 13, [((-24.6, 1.2), (-28.6, -2.6), .9), ((-14, -4.4), (-12.6, -8.4), .8)]),
       _khe([(-3.6, -9), (1.4, -12.4), (4.6, -15.2), (10, -16.6), (15.4, -19)], 2.1, 8, 9, [((-2.6, -9.6), (5.6, -8.2), .95), ((4.4, -15), (2.4, -18.6), .8)])]
VET = [([(41, -2.6), (35, .4), (28, 6.6), (18, 9.8), (8, 9.4), (1.6, 6), (-3.4, 1.4), (-5.8, -5.4), (-7.4, -12), (-14, -14.8), (-24, -14), (-33, -11.4)], .46, .15, 1), ([(1.4, 6.6), (1.0, 13), (-1.4, 19), (-4, 25)], .46, .15, 1), ([(-22, 5.4), (-15, 9.6), (-7, 10.8), (0, 9.4)], .4, .12, 0)]

# ======================== khe nứt, hồ: dương = trong lỗ ========================
def khe_f(X, Z, k, lon=0):                                                                   # lon=1: chỉ khe chính (quầng tím quanh miệng)
    g = np.random.default_rng(40 + k); n = nd.gaussian_filter(g.standard_normal((X.shape[0] // 3 + 2, X.shape[1] // 3 + 2)), 1.0); n = np.kron(n / n.std(), np.ones((3, 3)))[:X.shape[0], :X.shape[1]]; f = np.full(X.shape, -9.); cx, cz = KHE[k]['c']
    for w, ps in KHE[k]['nhanh'][:1 if lon else None]:
        ps = np.array(ps, float); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(ps, axis=0).T)))); goc = w == KHE[k]['nhanh'][0][0]
        for (a, b), (la, lb) in zip(zip(ps, ps[1:]), zip(L, L[1:])):
            d = b - a; r0, r1, c0, c1 = [int(np.clip(round(v / U), 0, s_)) for v, s_ in ((min(a[1], b[1]) + cz - 3.4 - Z[0, 0], Z.shape[0]), (max(a[1], b[1]) + cz + 3.4 - Z[0, 0], Z.shape[0]), (min(a[0], b[0]) + cx - 3.4 - X[0, 0], Z.shape[1]), (max(a[0], b[0]) + cx + 3.4 - X[0, 0], Z.shape[1]))]; o = np.s_[r0:r1, c0:c1]; X_, Z_ = X[o] - cx, Z[o] - cz; t = np.clip(((X_ - a[0]) * d[0] + (Z_ - a[1]) * d[1]) / (d @ d), 0, 1); u = (la + (lb - la) * t) / L[-1]; rong = w * (np.sin(np.clip(u, .02, .98) * math.pi) ** .55 if goc else (1 - u) ** .9); f[o] = np.maximum(f[o], rong / 2 + .07 * n[o] * np.minimum(.8, rong) - np.hypot(X_ - a[0] - d[0] * t, Z_ - a[1] - d[1] * t))
    return f
def ho_f(X, Z):                                                                              # khoảng cách tới mép hồ, dương ở trong, mép lởm chởm
    d = np.full(X.shape, 99., np.float32); tr = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(HO, HO[1:] + HO[:1]):
        vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz)); q = (b > Z) != (e > Z)
        if abs(vz) > 1e-6: tr ^= q & (X < a + (Z - b) * vx / vz)
    gx, gz = np.round(X * 8) / 8, np.round(Z * 8) / 8; return np.where(tr, d, -d) + .34 * np.sin(gx * 1.7 + 1.3 * np.sin(gz * 1.1)) + .22 * np.sin(gz * 3.1 + gx * 2.3) + .10 * np.sin(gx * 7.3 - gz * 5.1)

# ======================== mặt đất ========================
def st(X, Z, ds):                                                                          # lệch khỏi lối mòn
    D = np.full(X.shape, 99., np.float32)
    for (a, b), (c, e) in zip(ds, ds[1:]):
        vx, vz = c - a, e - b; L2 = vx * vx + vz * vz; m_ = (np.abs(X - (a + c) / 2) < 7) & (np.abs(Z - (b + e) / 2) < 7); xx, zz = X[m_] - a, Z[m_] - b; t = np.clip((xx * vx + zz * vz) / L2, 0, 1); D[m_] = np.minimum(D[m_], np.hypot(xx - t * vx, zz - t * vz))
    return D
def cua_so(X, Z, x, z, a, b): r0, r1 = round((z - b - ZO + D0 / 2) / U), round((z + b - ZO + D0 / 2) / U); c0, c1 = round((x - a + W0 / 2) / U), round((x + a + W0 / 2) / U); return np.s_[max(0, r0):max(0, r1), max(0, c0):max(0, c1)]
def f0(X, Z):
    sh = X.shape; r = np.random.default_rng(12); on_ = lambda sg, c=4: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:sh[0], :sh[1]])(nd.gaussian_filter(r.standard_normal((sh[0] // c + 1, sh[1] // c + 1)), sg)).astype(np.float32)
    hat = np.kron(r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); n0, n1, n2, n3 = on_((8, 26)), on_((3.0, 9)), on_((1.1, 3)), on_((5, 9))
    k = n0 * .62 + n1 * .46 + n2 * .20 + (hat - .5) * .42; TONG = np.array([(160, 158, 184), (175, 172, 196), (189, 186, 206), (202, 198, 214), (213, 208, 221), (226, 221, 230)], np.float32); a = TONG[np.digitize(k, (-1.35, -.75, -.1, .55, 1.4))]
    b_ = (n3 + .35 * n2 + .5 * (hat - .5)) > 2.45; a[b_] = np.array((134, 126, 146), np.float32) + (hat[b_, None] - .5) * 26; b2 = np.roll(b_, -2, 0) & ~b_; a[b2] = (234, 230, 240)       # đất đen lộ ra dưới lớp tuyết mỏng
    a[hat > .997] = (244, 242, 250)
    for ds, w in LOI:                                                                       # lối mòn: tuyết giẫm bẩn, ngả vàng xám, mép loang
        D = st(X, Z, ds) + .30 * n1 + .20 * n2; t = nac((w + .5 - D) / 1.3, 5)[..., None]; g_ = np.where((n2 + 1.6 * (hat - .5) > .9)[..., None], np.array((194, 184, 194), np.float32), np.array((220, 211, 215), np.float32)); a = a * (1 - .86 * t) + g_ * .86 * t
    xam_ = lambda a, k, c=(118, 122, 164): a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]
    bac_ = np.where(X < -28, -15.4, np.where(X < 23, -23.2, -24.0)); a = xam_(a, .62 * nac(np.clip((bac_ - Z + .4 * n1) / 2.6, 0, 1), 6))              # chân vách bắc khuất nắng
    for ds, buoc, rg, kieu in VET:
        q = np.array(cong_muot(ds, .3)); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))))
        for i, s_ in enumerate(np.arange(.5, L[-1], buoc)):
            x, z = np.interp(s_, L, q[:, 0]), np.interp(s_, L, q[:, 1]); j = min(max(1, np.searchsorted(L, s_)), len(q) - 1); t = (q[j] - q[j - 1]) / np.hypot(*(q[j] - q[j - 1])); e = (1 if i % 2 else -1) * rg; cx, cz = x - t[1] * e, z + t[0] * e
            w_ = cua_so(X, Z, cx, cz, .34, .34); dx, dz = X[w_] - cx, Z[w_] - cz; u, v = dx * t[0] + dz * t[1], -dx * t[1] + dz * t[0]; lun = (u / .18) ** 2 + (v / .11) ** 2 < 1; b = a[w_]; b[lun] = (146, 150, 190); b[np.roll(lun, 1, 0) & ~lun] = (232, 229, 240); a[w_] = b
    for x, z, a_, b_, s in BONG: w_ = cua_so(X, Z, x, z, a_ * 1.7, b_ * 1.9); q = np.hypot((X[w_] - x) / a_, (Z[w_] - z) / b_) + .10 * n2[w_]; a[w_] = xam_(a[w_], s * nac(1.25 - q, 5), (112, 114, 156))                       # bóng đất dưới xương, đá to
    al = np.full(sh, 255, np.uint8)
    for i in range(len(KHE)):
        m_ = cua_so(X, Z, *KHE[i]['c'], *KHE[i]['bk']); f = khe_f(X[m_], Z[m_], i); b = a[m_]
        fl = khe_f(X[m_], Z[m_], i, 1); t = nac((fl + 2.2) / 2.6, 8) * (f < 0); b *= 1 - t[..., None] * np.array((.26, .36, .08)); v = f > -.16; b[v] = b[v] * .36 + np.array((104, 82, 158)) * .64; v = f > -.06; b[v] = (66, 48, 108); s = (f > -.28) & (f <= -.16) & (np.roll(f, -3, 0) < f); b[s] = (236, 226, 248); a[m_] = b; al[m_] = np.where(f > 0, 0, 255)
    m_ = np.s_[:, round((28 + W0 / 2) / U):]; f = ho_f(X[m_], Z[m_]) + .05 * n2[m_]; b = a[m_]; v = (f > -.62) & (f <= 0); b[v] = (232, 230, 241); v = (f > -.16) & (f <= 0); b[v] = (176, 184, 214); a[m_] = b; al[m_] = np.where(f > 0, 0, al[m_])
    x_ = np.clip((np.abs(X) - 45) / 8, 0, 1) * (np.abs(Z + 3) > 4) + np.clip((Z - 29) / 6, 0, 1); a = xam_(a, .34 * np.clip(x_ + .06 * n1 * (x_ > 0), 0, 1), (140, 144, 186)); return np.dstack([a.clip(0, 255), al]).astype(np.uint8)
BONG = [(-15.6, -20.4, 7.4, 2.4, .5), (-4.4, -21.8, 5.6, 2.2, .34), (17.6, -5.6, 6.2, 3.0, .34), (25.6, -1.4, 4.4, 1.5, .4), (-31.6, 16.6, 4.4, 2.6, .34), (-14.6, 18.2, 5.4, 1.5, .4), (19.4, 22.8, 2.4, 1.3, .5), (-37.8, 15.4, 2.2, 1.4, .4)]
if os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png'): pass
else: yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; Image.fromarray(f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2 + ZO).astype(np.float32))).save(OUT + 'nen.png'); del yy, xx
moc('nen')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z - ZO + D0 / 2) / D0); X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2; _quad_dinh(m, [(X0, 0, Z1), (X1, 0, Z1), (X1, 0, Z0), (X0, 0, Z0)], [uv0(*p) for p in ((X0, Z1), (X1, Z1), (X1, Z0), (X0, Z0))], [(0, 1, 0)] * 4); MH['mat_san'] = m
def tam(m, a, x0, x1, z0, z1, y): _qa(m, Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), (0, 1, 0))
m = M(atk); LOPK = ((-.10, 0, (74, 60, 104)), (-.26, .04, (54, 40, 88)), (-.44, .09, (44, 28, 84)), (-.64, .15, (58, 30, 112)), (-.84, .23, (92, 46, 164)))      # vách trong khe: từng lớp đá lùi dần
for i, k_ in enumerate(KHE):
    (cx, cz), (a_, b_) = k_['c'], k_['bk']; h_, w_ = round(2 * b_ / U), round(2 * a_ / U); v, u = np.mgrid[0:h_, 0:w_]; X_, Z_ = cx - a_ + (u + .5) * U, cz - b_ + (v + .5) * U; f = khe_f(X_.astype(np.float32), Z_.astype(np.float32), i); g = np.random.default_rng(i)
    for y, e, c in LOPK: n = np.kron(g.random((h_ // 2 + 1, w_ // 2 + 1)), np.ones((2, 2)))[:h_, :w_]; al = (f < e + .05 * n) & (f > -.6); t = np.array(c, float) * (1 + .22 * (n > .8) - .16 * (n < .2))[..., None]; tam(m, np.dstack([t, al * 255.]), cx - a_, cx - a_ + w_ * U, cz - b_, cz - b_ + h_ * U, y)
MH['khe_vach'] = m; moc('khe')
# mặt hồ: băng xanh xám, đường nứt trắng, tuyết đọng ven bờ
hx0, hx1, hz0, hz1 = 29.5, 66., -23., -5.5; h_, w_ = round((hz1 - hz0) / U), round((hx1 - hx0) / U); v, u = np.mgrid[0:h_, 0:w_]; X_, Z_ = (hx0 + (u + .5) * U).astype(np.float32), (hz0 + (v + .5) * U).astype(np.float32); f = ho_f(X_, Z_); g = np.random.default_rng(77)
nn = lambda sg, c=3: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:h_, :w_])(nd.gaussian_filter(g.standard_normal((h_ // c + 1, w_ // c + 1)), sg)); q0, q1 = nn((5, 16)), nn((1.6, 6)); ice = np.array([(78, 104, 138), (92, 122, 154), (108, 140, 170), (130, 162, 188), (158, 186, 206)], float)[np.digitize(q0 * .7 + q1 * .45 + .9 * np.clip(1 - f / 2.2, 0, 1), (-.9, -.1, .75, 1.5))]
diem = np.stack([g.uniform(hx0, hx1, 46), g.uniform(hz0, hz1, 46)], 1); dd = np.sort(np.hypot(X_[..., None] + .25 * q1[..., None] - diem[:, 0], (Z_[..., None] - diem[:, 1]) * 1.35), -1); nut = dd[..., 1] - dd[..., 0]; giu = nn((14, 14)) > -.35; ice[(nut < .13) & giu] = (206, 226, 238); ice[(np.roll(nut, -2, 0) < .10) & (nut >= .13) & giu] = (66, 90, 124)
ice[(f < .75 + .3 * q1)] = (214, 218, 234); ice[(f >= .75 + .3 * q1) & (f < 1.05 + .3 * q1)] = (176, 194, 218); ice[(q1 + .6 * q0 > 2.2)] = (206, 214, 232)
m = M(atk); tam(m, np.dstack([ice, np.full((h_, w_), 255.)]), hx0, hx1, hz0, hz1, -.46)
for y, e, c in ((-.10, 0., (150, 158, 196)), (-.22, .05, (122, 132, 174)), (-.34, .10, (98, 110, 154))): n = np.kron(g.random((h_ // 2 + 1, w_ // 2 + 1)), np.ones((2, 2)))[:h_, :w_]; tam(m, np.dstack([np.array(c, float) * (1 + .12 * (n > .75))[..., None], ((f < e + .06 * n) & (f > -.7)) * 255.]), hx0, hx1, hz0, hz1, y)
MH['mat_ho'] = m; moc('ho')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
chay('kim_chien_truong_co_do.py'); chay('kim_chien_truong_co_dat.py')
