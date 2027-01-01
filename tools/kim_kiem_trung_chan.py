"""Bản đồ Kim 13 - Kiếm Trủng: Chân Núi, MAP CÓ QUÁI (user chọn Bản 1, ảnh gen_ai/ban_do/kim/y_tuong/kiem_trung_chan_chot.png,
   bố cục duyệt 28/12/2026: gen_ai/ban_do/kim/kiem_trung_chan_nui/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/kim_kiem_trung_chan.py   ->  canh/kim/kiem_trung_chan_nui/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đêm tuyết. Đông: về Chiến Trường Cổ. Bắc: bậc đá lên chiếu nghỉ, nhịp trên lên Đỉnh còn khóa; cầu treo sang đảo đá nổi.
   Đông bắc là vực sâu: mặt đất khoét hẳn, nền núi đêm dựng phía sau thấp hơn mặt đất. 17 bóng kiếm vàng hóa điên ở bãi nam và trên đảo."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; AIC = KIM + 'chien_truong_co/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox()); aN = lambda k: aK('kiem_trung_chan_nui/ai/' + k)
OUT = G + '/canh/kim/kiem_trung_chan_nui/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/kiem_trung_chan_nui/'
rng = np.random.default_rng(1313); moc_chung.rng = rng; at = Atlas(4096)
CS = .839; W0, D0 = 132., 92.; ZO = 2.                                                              # nền x -66..66, z -44..48; phần đi được x -44..44, z -38..29
HL, ZB, SB = 6.0, -15.4, 11.6                                                                       # chiếu nghỉ cao, chân bậc, bề sâu bậc
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
SAN = [(-24, -6), (-12, -8), (-6, -15), (7, -15), (12, -10), (26, -11), (44, -11), (72, -11), (72, -2), (44, -2), (30, -1), (22, 3), (12, 6), (10, 12), (12, 16), (14, 21), (9, 26), (0, 26.6), (-6, 22), (-4, 16), (-1, 11), (-4, 7), (-16, 6), (-27, 3), (-29, -3)]
VU = [(5, -60), (90, -60), (90, -15), (44, -15), (36, -15.4), (28, -17), (20, -17), (13, -18), (9, -17), (5, -17.4)]
DAO = [(20, -33.4), (24, -36), (30, -36), (34.6, -33.6), (35, -28.6), (31, -25), (25, -24.6), (20.6, -27)]
TANG = [(-31, 13, 2.6), (-20, 13.4, 2.2), (-27, 21, 2.6), (-13.6, 20, 1.7), (18.4, -13, 2.4), (20, 11.6, 2.4), (31.4, 11, 2.6), (24, 20, 2.4), (34.6, 18.4, 2.2), (-36, 6, 1.8)]
LOI = [([(43, -6), (30, -6), (14, -5), (2, -7), (0, -15)], 1.6), ([(2, -7), (-14, -3), (-27.8, -4.6)], 1.6), ([(2, -5), (4, 8), (4, 20)], 1.6), ([(4, 20), (-9, 17), (-17, 17), (-23.6, 16.8), (-25, 9.6), (-29, 4.6), (-28, 0)], 1.1), ([(4, 20), (17, 17), (22, 16.5), (30, 15.4), (36, 14.6), (36.4, 8), (26, 6), (24, 0)], 1.1)]
VET = [([(12, 14), (17, 17), (22, 16.5), (30, 15.4), (36, 14.6), (36.4, 8), (27, 5)], .46, .15), ([(-5, 17), (-17, 17), (-23.6, 16.8), (-25, 9.6), (-28, 4)], .46, .15), ([(-27.9, -5.4), (-24, -8.4), (-15, -11), (-9, -13)], .42, .13)]
BONG = [(x, z + .5, a * 1.25, a * .8, .5) for x, z, a in TANG] + [(27.2, 13.8, 2.2, 1.2, .5), (-29.8, -6.8, 9.6, 1.6, .5)]

# ======================== mặt đất ========================
def dg_f(X, Z, P):                                                                           # khoảng cách tới mép đa giác, dương ở trong
    d = np.full(X.shape, 99., np.float32); tr = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz)); q = (b > Z) != (e > Z)
        if abs(vz) > 1e-6: tr ^= q & (X < a + (Z - b) * vx / vz)
    return np.where(tr, d, -d).astype(np.float32)
def cua_so(x, z, a, b): r0, r1 = round((z - b - ZO + D0 / 2) / U), round((z + b - ZO + D0 / 2) / U); c0, c1 = round((x - a + W0 / 2) / U), round((x + a + W0 / 2) / U); return np.s_[max(0, r0):max(0, r1), max(0, c0):max(0, c1)]
def f0(X, Z):
    sh = X.shape; r = np.random.default_rng(13); on_ = lambda sg, c=4: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:sh[0], :sh[1]])(nd.gaussian_filter(r.standard_normal((sh[0] // c + 1, sh[1] // c + 1)), sg)).astype(np.float32); doi2 = lambda f: np.kron(f(X[::2, ::2], Z[::2, ::2]), np.ones((2, 2), np.float32))[:sh[0], :sh[1]]
    hat = np.kron(r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); n0, n1, n2, n3 = on_((8, 26)), on_((3.0, 9)), on_((1.1, 3)), on_((5, 9))
    k = n0 * .62 + n1 * .46 + n2 * .20 + (hat - .5) * .42; TONG = np.array([(150, 152, 186), (166, 168, 198), (182, 183, 209), (197, 197, 218), (210, 209, 226), (224, 222, 236)], np.float32); a = TONG[np.digitize(k, (-1.35, -.75, -.1, .55, 1.4))]
    f = doi2(lambda x, z: dg_f(x, z, SAN)); b_ = ((n3 + .35 * n2 + .5 * (hat - .5)) > 2.6) & (f < -1.5); a[b_] = np.array((112, 108, 134), np.float32) + (hat[b_, None] - .5) * 24; b2 = np.roll(b_, -2, 0) & ~b_; a[b2] = (232, 230, 242); a[hat > .997] = (242, 242, 252)
    # ---- sân đá lát: viên vuông, khe đọng tuyết, mép bị tuyết lấn ----
    T = 36; xi, zi = np.mgrid[0:sh[0], 0:sh[1]][::-1]; px, pz = xi + 4000 + np.round(n1).astype(int), zi + 4000 + np.round(np.roll(n1, 99, 1)).astype(int); ix, iz = px // T, pz // T; mx, mz = px % T, pz % T; hs = r.random((260, 260)).astype(np.float32); hb = r.random((260, 260)).astype(np.float32); h_ = hs[iz % 260, ix % 260]; q_ = hb[iz % 260, ix % 260]
    da = np.array((146., 142, 164), np.float32) * (1 + .20 * (h_ - .5) + .05 * n2.clip(-2, 2) + .07 * (hat - .5))[..., None]; da[..., 2] *= 1 + .05 * (q_ - .5); da[(mx == 3) | (mz == 3)] *= 1.12; da[(mx == T - 1) | (mz == T - 1)] *= .90
    nut = (q_ > .93) & (np.abs((mx - 6) * (.5 + h_) + 4 * np.round(np.sin(mx * .5)) - mz + 4) < 1.2); da[nut] *= .70; ke = (mx < 3) | (mz < 3); da[ke] = np.where((n1 + n3 * .6 + .8 * (hat - .5))[ke][:, None] > .55, np.array((186, 186, 208), np.float32), np.array((92, 88, 116), np.float32))
    phu = f + 1.0 * n0 + .8 * n1 + .22 * n2; la = (f > -.4) & (phu > .7) & ~((n3 * .8 + n1 * .5 + .2 * n2) > 1.42 + .10 * f.clip(0, 7)); vien = (f > -.4) & ~la & np.roll(la, 3, 0); a = np.where(la[..., None], da, a); a[vien] = (232, 230, 243); mong = la & ((phu < 1.1) | ((n3 * .8 + n1 * .5 + .2 * n2) > 1.24 + .10 * f.clip(0, 7))) & (hat > .5); a[mong] = a[mong] * .45 + np.array((200, 200, 220), np.float32) * .55
    for ds, w in LOI[3:]:                                                                   # lối tuyết giẫm quanh bãi kiếm
        D = np.full(sh, 99., np.float32); q = np.array(cong_muot(ds, 1.2))
        for (x0, z0), (x1, z1) in zip(q, q[1:]): w_ = cua_so((x0 + x1) / 2, (z0 + z1) / 2, 4, 4); vx, vz = x1 - x0, z1 - z0; t = np.clip(((X[w_] - x0) * vx + (Z[w_] - z0) * vz) / (vx * vx + vz * vz), 0, 1); D[w_] = np.minimum(D[w_], np.hypot(X[w_] - x0 - t * vx, Z[w_] - z0 - t * vz))
        t = (nac((w + .4 - D - .3 * n1 - .2 * n2) / 1.2, 5) * ~la)[..., None]; a = a * (1 - .6 * t) + np.array((170, 168, 194), np.float32) * .6 * t
    xam_ = lambda a, k, c=(96, 98, 146): a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]
    bac_ = np.where(X < -39, -9.5, np.where(X < 5, -17.2, -90)); a = xam_(a, .6 * nac(np.clip((bac_ - Z + 1.6 + .4 * n1) / 3, 0, 1), 6))                         # chân vách khuất trăng
    for ds, buoc, rg in VET:
        q = np.array(cong_muot(ds, .3)); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))))
        for i, s_ in enumerate(np.arange(.5, L[-1], buoc)):
            x, z = np.interp(s_, L, q[:, 0]), np.interp(s_, L, q[:, 1]); j = min(max(1, np.searchsorted(L, s_)), len(q) - 1); t = (q[j] - q[j - 1]) / np.hypot(*(q[j] - q[j - 1])); e = (1 if i % 2 else -1) * rg; cx, cz = x - t[1] * e, z + t[0] * e; w_ = cua_so(cx, cz, .34, .34); dx, dz = X[w_] - cx, Z[w_] - cz; u, v = dx * t[0] + dz * t[1], -dx * t[1] + dz * t[0]; lun = (u / .18) ** 2 + (v / .11) ** 2 < 1; b = a[w_]; b[lun & ~la[w_]] = (128, 134, 178); a[w_] = b
    for x, z, a_, b_, s in BONG: w_ = cua_so(x, z, a_ * 1.7, b_ * 1.9); q = np.hypot((X[w_] - x) / a_, (Z[w_] - z) / b_) + .10 * n2[w_]; a[w_] = xam_(a[w_], s * nac(1.25 - q, 5), (90, 92, 138))
    al = np.full(sh, 255, np.uint8); w_ = np.s_[:round((-13 - ZO + D0 / 2) / U), round((4 + W0 / 2) / U):]; f = dg_f(X[w_], Z[w_], VU) + .30 * np.sin(np.round(X[w_] * 8) / 8 * 1.9) + .16 * np.sin(np.round(X[w_] * 8) / 8 * 5.3) + .06 * n2[w_]; b = a[w_]; v = (f > -.9) & (f <= 0); b[v] = (226, 226, 242); v = (f > -.18) & (f <= 0); b[v] = (150, 156, 200); a[w_] = b; al[w_] = np.where(f > 0, 0, 255)      # vực: khoét hẳn
    x_ = np.clip((np.abs(X) - 45) / 8, 0, 1) * (np.abs(Z + 6.5) > 5) + np.clip((Z - 29) / 6, 0, 1); a = xam_(a, .40 * np.clip(x_ + .06 * n1 * (x_ > 0), 0, 1), (110, 114, 166)); return np.dstack([a.clip(0, 255), al]).astype(np.uint8)
if os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png'): pass
else: yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; Image.fromarray(f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2 + ZO).astype(np.float32))).save(OUT + 'nen.png'); del yy, xx
moc('nen')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z - ZO + D0 / 2) / D0); X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2; _quad_dinh(m, [(X0, 0, Z1), (X1, 0, Z1), (X1, 0, Z0), (X0, 0, Z0)], [uv0(*p) for p in ((X0, Z1), (X1, Z1), (X1, Z0), (X0, Z0))], [(0, 1, 0)] * 4); MH['mat_san'] = m
# ======================== núi đêm dưới vực: tấm dựng phía sau, 9 điểm ảnh = 1 đơn vị, y từ -60 đến 20 ========================
def vuc():
    g = np.random.default_rng(3); w, h = 1530, 720; y = np.arange(h)[:, None] / h; a = np.zeros((h, w, 3)); M_ = [(0, (30, 32, 74)), (.25, (44, 48, 100)), (.42, (66, 72, 134)), (.62, (54, 58, 116)), (1, (28, 30, 70))]
    for i in range(3): a[..., i] = np.interp(np.round(y * 44) / 44, [p for p, _ in M_], [c[i] for _, c in M_])
    for n in range(260): x_, y_ = g.integers(0, w - 2), int(g.integers(0, h * .55)); a[y_:y_ + 2, x_:x_ + 2] = np.array((150, 156, 212)) * g.uniform(.6, 1.15)
    for t, (goc_, cao, c, mu) in enumerate(((.30, .13, (60, 66, 126), (88, 96, 158)), (.40, .15, (50, 54, 110), (78, 84, 146)), (.52, .16, (42, 44, 96), (68, 72, 132)), (.66, .17, (34, 36, 82), (56, 60, 116)))):      # bốn lớp núi, chân núi chìm trong sương
        x = 0; P_ = [(0, goc_)]
        while x < w: x += int(g.integers(26, 74)); P_.append((x, goc_ - (len(P_) % 2) * cao * g.uniform(.35, 1.) - g.uniform(0, .02)))
        d = np.interp(np.arange(w), [p[0] for p in P_], [p[1] for p in P_]) * h + nd.gaussian_filter1d(g.standard_normal(w), 1.4) * 5; d = np.round(d / 2) * 2; s = np.arange(h)[:, None] - d[None]; nui = s >= 0; tan_ = np.round(np.clip((s - 34 - t * 6) / 90, 0, 1) * 8) / 8; cc = np.array(c, float) * (1 - tan_[..., None]) + a * tan_[..., None]; sn = nui & (s < 12 + 9 * np.sin(np.arange(w) * .31 + t)[None] + 5 * np.sin(np.arange(w) * .83)[None]) ; cc[sn] = mu; a[nui] = cc[nui]
    n = nd.gaussian_filter(g.standard_normal((h // 6, w // 6)), (2.2, 14)); n = np.kron(n / n.std(), np.ones((6, 6))); n = np.pad(n, ((0, h - n.shape[0]), (0, w - n.shape[1])), mode='edge'); s = nac((n - .5) / 1.6, 4)[..., None] * np.interp(y, (.25, .5, .9), (0, .34, .2))[..., None]; a = a * (1 - s) + np.array((98, 106, 172)) * s
    L_ = (a @ np.array((.3, .5, .2)))[..., None]; a = (L_ + (a - L_) * .62) * np.array((.86, .86, .90))                       # trời đêm xám xanh như ảnh gốc
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
vuc().save(OUT + 'vuc.png'); moc('vuc')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
CU = open(os.path.join(here, 'kim_chien_truong_co_do.py'), encoding='utf8').read()
def khuc(a, b): i = CU.index(a); exec(CU[i:CU.index(b, i)], globals())                        # dùng lại từng khúc của Chiến Trường Cổ: đá phủ tuyết, kiếm, tùng, cỏ
chay('kim_kiem_trung_chan_do.py'); chay('kim_kiem_trung_chan_dat.py')
