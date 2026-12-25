"""Bản đồ Thổ 04 - Phố Bậc Thang (ảnh chốt gen_ai/ban_do/tho/y_tuong/pho_bac_thang_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/pho_bac_thang/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_pho_bac.py <thu-muc-project>   ->  canh/tho/pho_bac_thang/
   Ba tầng sân, mỗi tầng cao hơn 4,6; sân nhà trên là mái nhà dưới. Đường lát liền: Cổng Đá -> bậc phải -> phố giữa -> bậc trái -> phố trên -> bậc phải lên Hoàng Thổ Cung.
   Ngoài Cổng Đá là đầu trên của bậc đá bắc bên Đài Tuyển Người, hai bên ruộng kê bậc thang. Ngày thường, trước khi lúa tăng giá."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/pho_bac_thang/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/pho_bac_thang/'
AIP = G + '/gen_ai/ban_do/tho/pho_bac_thang/ai/'; aP = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); aP_ = lambda k: (lambda t: t.crop(t.getbbox()))(aP(k)); AIS = G + '/gen_ai/ban_do/tho/thach_son_phai/ai/'; aS_ = lambda k: (lambda t: t.crop(t.getbbox()))(Image.open(AIS + k + '.png').convert('RGBA'))
rng = np.random.default_rng(1204); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT = 4.6; V1, V2, V3 = 8., -10., -27.; Y1, Y2, Y3, Y4 = HT, HT * 2, HT * 3, HT * 3 + 2.6      # mặt vách và cao độ các tầng
BT = [(24., 13.7, 3.5, 0.), (-24., -4.3, -14.5, Y1), (25., -21.3, -31.5, Y2)]; BX = 4.; KH_ = BX + .75      # ba bậc thang: tim x, chân z, đỉnh z, cao độ chân
ZNB, LNB, HNB = 34.4, 17.6, 7.04                                                            # bậc nam xuống Đài Tuyển Người: đỉnh z, dài, sâu
ZR = [35.2, 39.6, 44.0, 48.4]; YR = [-1.76, -3.52, -5.28, -7.04]                             # ruộng ngoài thành: mép và cao độ từng bậc, thấp dần theo bậc đá
WZ0, WZ1, HW, CGX = 27.2, 30., 3.1, 6.5                                                    # tường thành thấp; nửa bề ngang Cổng Đá
tho_chung.VDAT[:] = [toi(van_da(aT('vach_dat').resize((160, 100), Image.LANCZOS), (104, 64, 40), (168, 112, 66), (212, 156, 96), .78), (k, k, k * .98)) for k in (.92, 1.0, 1.06)]      # vách ở đây ngả nâu như ảnh chốt, tách khỏi nền sân vàng
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())

# ======================== mặt đất từng tầng ========================
def cum_co(a, X, Z, seed, ds):                                                              # cỏ mọc ven: ds = [(khoảng cách, bề rộng)]
    n0, n1 = on(18, 4, X.shape), on(6, 4, X.shape); k = np.zeros(X.shape, bool)
    for q, r in ds: k |= q + .75 * n1 + .5 * n0 < r
    if k.any(): c = co_dat(X, Z, seed, .35); a[k] = c[k]
    return a
def san_tang(seed, duong, mon, co=(), khoi_=(), mau=DATV):
    def f(X, Z):
        a, n0, n1 = dat_vang(X, Z, mau, seed); l = np.zeros(X.shape)
        for ds, r in mon: l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
        a = tron_(a, SOIV, np.round(l * 4) / 4 * .5); a = cum_co(a, X, Z, seed + 2, [(gan_duong(X, Z, ds), r) for ds, r in co]); a = lat_duong(a, X, Z, duong, 70 + seed)
        for b in khoi_: a = bong_(a, X, Z, *b)
        return a
    return f
bt_ = lambda i: (BT[i][0] - BX, BT[i][0] + BX)
LD0 = [(-3.6, 3.6, 13.9, 34.6), (-3.6, 28., 13.9, 20.1), (*bt_(0), 13.0, 15)]
LD1 = [(-99, 99, -2.7, 3.5), (*bt_(0), 0, 4.4), (*bt_(1), -5.0, 0)]
LD2 = [(-28., 29., -20.7, -14.5), (*bt_(1), -16, -13.6), (*bt_(2), -22, -18)]
LD3 = [(*bt_(2), -60, -30.6)]
vt = lambda y: [(-68, y), (68, y)]
f0 = san_tang(5, LD0, [([(0, 17), (-8, 15), (-34, 12.4)], 2.3), ([(-34, 12.4), (-36, 24)], 1.8)], [(vt(V1 + .5), 1.0), (vt(26.9), 1.1), ([(-44, 12), (-44, 26)], 2.6), ([(42, 10), (42, 26)], 2.6), (vt(35.4), 1.7), (vt(33), .5)],
              [(-68, 19.2, V1 - 4, V1 + .5, .30, .7), (28.8, 68, V1 - 4, V1 + .5, .30, .7), (19.4, 28.6, 9, 13.7, .3, .45), (-68, -CGX, WZ0, WZ1 + .4, .30, .7), (CGX, 68, WZ0, WZ1 + .4, .30, .7), (-CGX - .4, -3.3, 26.2, 31, .34, .6), (3.3, CGX + .4, 26.2, 31, .34, .6), (-3.3, 3.3, 27.4, 29.8, .20, .8), (-22, -12, 8.4, 12.2, .16, .8)])
yy, xx = np.mgrid[0:round(33 / U), 0:round(W0 / U)]; san = np.zeros((round(D0 / U), round(W0 / U), 3)); san[:] = DATV; r0 = round((3 + D0 / 2) / U)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): san[r0:r0 + yy.shape[0]] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + r0 + .5) * U - D0 / 2).astype(np.float32)); YS(san).save(OUT + 'nen.png')
moc('nen')
class _A1: n = 1.
m = M(_A1)
for x0, x1, z0, z1 in ((-68, -4.5, 3.4, ZR[0]), (4.5, 68, 3.4, ZR[0]), (-4.5, 4.5, 3.4, ZNB)): _quad_dinh(m, [(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in ((x0, z1), (x1, z1), (x1, z0), (x0, z0))], [(0, 1, 0)] * 4)
MH['mat_san'] = m
mt, mb = M(at2), M(at); BO = []
def dat_doi(P, y0, y1, f, seed, chan=True, **k): V, b = doi(mt, mb, P, y0, y1, f, seed, **k); BO.extend(b if chan else []); return V
def mep_tang(zv, bt, zn):                                                                   # mép tầng: vách thẳng nhấp nhô nhẹ, khoét chỗ bậc thang
    g = np.random.default_rng(int(abs(zv) * 7)); o = [(-68., zn, 0), (-68., zv - .1, 1)]; x0, _, zt, _ = bt
    for x in np.arange(-58., 60., 9.6):
        if x0 - KH_ - 5 < x < x0 + KH_ + 5: continue
        o.append((float(x + g.uniform(-1.5, 1.5)), zv + float(g.uniform(-.22, .16)), 1))
    k = next((i for i, p in enumerate(o) if i > 1 and p[0] > x0), len(o)); o[k:k] = [(x0 - KH_ - 1.4, zv, 1), (x0 - KH_, zv, 0), (x0 - KH_, zt - .1, 0), (x0 + KH_, zt - .1, 0), (x0 + KH_, zv, 1), (x0 + KH_ + 1.4, zv, 1)]; return o + [(68., zv - .1, 0), (68., zn, 0)]
f1 = san_tang(11, LD1, [([(-24, .4), (-32, -4), (-38, -5)], 2.0), ([(6, 0), (8, -5)], 2.0), ([(20.4, -2), (20.4, -5)], 2.4), ([(32.4, 0), (32.4, -8)], 1.6)], [(vt(V2 + .5), 1.0), (vt(V1 + .2), .7), ([(-42, 5.6), (42, 5.6)], 0.1)],
              [(-68, BT[1][0] - KH_, V2 - 4, V2 + .5, .30, .7), (BT[1][0] + KH_, 68, V2 - 4, V2 + .5, .30, .7), (*bt_(1), -9, BT[1][1], .3, .45), (3, 11, -9.6, -5.8, .18, .8)])
f2 = san_tang(17, LD2, [([(-24, -17.6), (-34, -21), (-35, -25)], 2.2), ([(-15, -18), (-15, -21.6)], 2.4), ([(10.6, -18), (10.6, -22)], 2.2), ([(29, -18), (40, -19)], 1.8)], [(vt(V3 + .5), 1.0), (vt(V2 + .2), .7)],
              [(-68, BT[2][0] - KH_, V3 - 4, V3 + .5, .30, .7), (BT[2][0] + KH_, 68, V3 - 4, V3 + .5, .30, .7), (*bt_(2), -26, BT[2][1], .3, .45), (4, 17, V3, -22.4, .24, .7), (-21, -9.4, V3, -22.6, .16, .8)])
def f3(X, Z):                                                                               # đồi kê: đất đồi lẫn cỏ, ruộng luống ngang, đường lát lên cung
    a = co_dat(X, Z, 31, .10); n = on(2, 4, X.shape)
    for x0, x1, z0, z1 in RK3:
        d = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Z - z0, z1 - Z)); k = d > .12 * n; r = ruong_dat(X, Z, 34); a[k] = r[k]
    return lat_duong(a, X, Z, LD3, 91)
RK3 = [(-66, 17.2, -41.6, -29.2), (33.2, 66, -41.6, -29.2)]; RK4 = [(-66, 18.6, -58, -47.4), (31.6, 66, -58, -47.4)]
dat_doi(mep_tang(V1, BT[0], -15.), 0, Y1, f1, 41, lech=.16); dat_doi(mep_tang(V2, BT[1], -32.), Y1, Y2, f2, 42, lech=.16); dat_doi(mep_tang(V3, BT[2], -47.), Y2, Y3, f3, 43, lech=.16)
def f4(X, Z):
    a = co_dat(X, Z, 36, .25); n = on(2, 4, X.shape)
    for x0, x1, z0, z1 in RK4: d = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Z - z0, z1 - Z)); k = d > .12 * n; r = ruong_dat(X, Z, 37); a[k] = r[k]
    return lat_duong(a, X, Z, LD3, 92)
dat_doi([(-68, -61, 0), (-68, -43.4, 1), (-30, -42.8, 1), (0, -43.6, 1), (25 - KH_, -43.0, 0), (25 - KH_, -46.4, 0), (25 + KH_, -46.4, 0), (25 + KH_, -43.0, 1), (48, -43.4, 1), (68, -43, 0), (68, -61, 0)], Y3, Y4, f4, 44, False); moc('ba tang')

# ======================== ruộng kê: trên đồi và ngoài thành ========================
mk = M(at); nk = 0; hc = lambda b: [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]
for i, b in enumerate(RK3): nk += ruong(mk, hc(b), Y3, 90 + i, .55, 1.0, .84, (99, 99), .5)
for i, b in enumerate(RK4): nk += ruong(mk, hc(b), Y4, 94 + i, .55, 1.15, 1.1, (99, 99), .5)
mbr = M(at); RIA = []
for i, (z, y) in enumerate(zip(ZR, YR)):
    z2 = ZR[i + 1] if i + 1 < len(ZR) else 58.; y_ = 0. if i == 0 else YR[i - 1]
    for e in (-1, 1):
        ks = ke_bo([(-68., z + .3), (-46., z - .2), (-24., z + .25), (-9., z), (-4.7, z)] if e < 0 else [(4.7, z), (9., z), (26., z + .25), (46., z - .2), (68., z + .3)], 20 + i * 2 + (e > 0), 1.35, .13); RIA.append((i, ks)); bo_da_xep(mbr, ks, y, y_, 50 + i * 2 + (e > 0))
        P = [(ks[0][0], z - .5), (ks[-1][0], z - .5), (ks[-1][0], z2 + .35), (ks[0][0], z2 + .35)]; RG = [(P[0][0], z + .75), (P[1][0], z + .75), (P[1][0], z2 - .55), (P[0][0], z2 - .55)]; RG = [(max(-67, min(67, x if abs(x) > 5 else math.copysign(6.3, x))), q) for x, q in RG]
        def fr(X, Z, RG=RG, s=60 + i):
            a = co_dat(X, Z, s, .22); r = ruong_dat(X, Z, s + 3); q = che(RG, X[0, 0] - U / 2, Z[0, 0] - U / 2, X.shape[1], X.shape[0]); k = q > np.maximum(.04, .14 + .12 * on(2, 4, X.shape)); a[k] = r[k]; return a
        doi(mt, mb, [(x, q, 0) for x, q in P], y - 1, y, fr, 60 + i); nk += ruong(mk, RG, y, 97 + i * 2 + (e > 0), .32, 1.0, .82, (99., 57.), .5)
print('khom ke', nk); MH.update(mat_doi=mt, bo_dat=mb, ruong_ke=mk, bo_ruong=mbr); moc('ruong ke')

# ======================== bậc thang ========================
m = M(at)
def bac_lon(m, x, zc, zd, y, cao, nua=BX, tru=(1, 1)):                                       # bậc đá: chân ở zc, đỉnh ở zd, hai má dốc, trụ chân và đỉnh
    i0 = len(m.v); L = zc - zd; thang(m, nua * 2, cao, L, 0, 0)
    for e in (-1, 1):
        a, b = sorted((e * nua, e * (nua + .8))); xien(m, a, b, .1, 0, -L, cao, .62, GT1, DTN); c_ = e * (nua + .4)
        if tru[0]: hop6(m, c_ - .58, c_ + .58, 0, 1.5, .8, -.36, GT1, DTB); hop6(m, c_ - .70, c_ + .70, 1.5, 1.74, .92, -.48, DTN)
        if tru[1]: hop6(m, c_ - .56, c_ + .56, cao, cao + 1.3, -L + .5, -L - .62, GT1, DTB); hop6(m, c_ - .68, c_ + .68, cao + 1.3, cao + 1.52, -L + .62, -L - .74, DTN)
    m.v[i0:] = [np.asarray(p) + np.array((x, y, zc)) for p in m.v[i0:]]
for x, zc, zd, y in BT: bac_lon(m, x, zc, zd, y, HT)
bac_lon(m, 25., -40.8, -46.3, Y3, Y4 - Y3); bac_lon(m, 0., ZNB + LNB, ZNB, -HNB, HNB, 3.6, (0, 1))
for x, za, zb, y, h in [(b[0], zv, b[2], b[3], HT) for b, zv in zip(BT, (V1, V2, V3))] + [(25., -43., -46.4, Y3, Y4 - Y3)]:      # má đất hai bên khe bậc: xây đá cho kín
    for e in (-1, 1): hop6(m, *sorted((x + e * (KH_ - .03), x + e * (KH_ + .10))), y, y + h - .02, za - .12, zb - .05, GT1, DTB)
for z0_, z1_, y in [(ZNB, ZR[0], 0.)] + [(ZR[i], ZR[i + 1] if i + 1 < len(ZR) else 58., YR[i]) for i in range(len(ZR))]:
    for e in (-1, 1): hop6(m, *sorted((e * 4.36, e * 4.74)), -HNB - .4, y + .03, z1_, z0_, GT1, DTB)
MH['bac_da'] = m; moc('bac thang')

# ======================== tường thành thấp ========================
r_ = np.random.default_rng(5); RG_, RG2_ = GT1.crop((0, 0, 40, 22)), GT[2].crop((40, 20, 84, 38)); ZT = (WZ0 + WZ1) / 2
def ve_tuong(X, Z):                                                                         # mặt tường: phiến xếp so le, giữa mòn sáng
    i = np.floor((Z - WZ0) / .95).astype(int); g = np.random.default_rng(14).uniform(-.05, .05, (12, 300)); xs = X + 70 + (i % 2) * .8; j = np.floor(xs / 1.6).astype(int); fz = (Z - WZ0) / .95 - i; fx = xs / 1.6 - j; a = np.array((196., 181, 152)) * (1 + g[i % 12, j % 300])[..., None]; q = (fx < .035) | (fz < .06); a[q] *= .80
    a *= (1 + .025 * np.round(on(5, 4, X.shape) * 1.5) / 1.5)[..., None]; return a * (1 - .30 * np.exp(-np.clip(WZ1 - .5 - Z, 0, 9) / .4))[..., None]
m = M(at2); [mat_ngang(m, *sorted((e * 68, e * (CGX - .3))), WZ1, WZ0, HW, ve_tuong, 26.) for e in (-1, 1)]; MH['mat_tuong'] = m; m = M(at); L = 160 * U
for e in (-1, 1):
    xa, xb = sorted((e * 68., e * (CGX - .3))); x = xa
    while x < xb - .01:
        b = min(xb, x + L); w = round((b - x) / U); h = round(HW * .839 / U); t = GT[r_.integers(3)].crop((0, 0, w, h)); _qa(m, t, (x, 0, WZ1 + .22), (b, 0, WZ1 + .22), (b, HW, WZ1), (x, HW, WZ1), (0, .07, 1)); _qa(m, GT[r_.integers(3)].crop((0, 20, w, 20 + h)), (b, 0, WZ0 - .16), (x, 0, WZ0 - .16), (x, HW, WZ0), (b, HW, WZ0), (0, .05, -1)); x = b
    hop6(m, xa, xb, 0, .46, WZ1 + .46, WZ1, DTT, DTB); hop6(m, xa, xb, 0, .36, WZ0, WZ0 - .34, DTT, DTB); hop6(m, xa, xb, HW - .40, HW - .18, WZ1 + .14, WZ1 - .1, DTB, DTN); hop6(m, xa, xb, HW - .02, HW + .20, WZ0 + .30, WZ0 - .10, DTB, DTN)
    n = round((xb - xa) / 2.15); d = (xb - xa) / n; hop6(m, xa, xb, HW - .02, HW + .34, WZ1 + .02, WZ1 - .50, RG2_, DTB)
    for j in range(n): c_ = xa + d * (j + .5); hop6(m, c_ - .60, c_ + .60, HW + .32, HW + 1.10, WZ1 + .04, WZ1 - .56, RG_, DTB); hop6(m, c_ - .67, c_ + .67, HW + 1.10, HW + 1.26, WZ1 + .10, WZ1 - .62, DTB, DTN)
MH['tuong_thanh'] = m

# ======================== Cổng Đá ========================
RO, YS0, HC = 3.3, 1.75, 5.7; ZC0, ZC1 = 26.3, 30.9; ti = .839 / U                           # nửa khẩu độ vòm, chân vòm, cao thân cổng; mép bắc, nam
def mat_cong():                                                                             # ảnh mặt cổng khoét vòm: gạch đá, viền vòm xếp múi, đá góc và chân sẫm
    w, h = round(2 * CGX / U), round(HC * ti); v, u = np.mgrid[0:h, 0:w]; x, y = (u + .5) * U - CGX, (h - v - .5) / ti; a = np.zeros((h, w, 3)); s = np.array(GT1).astype(float)[..., :3]
    for i in range(0, w, 160): a[:, i:i + 160] = np.vstack([s, s])[:h, :min(160, w - i)]
    a *= np.array((1.06, 1.0, .88)); r = np.hypot(x, np.maximum(0, y - YS0)); goc = np.degrees(np.arctan2(np.maximum(0, y - YS0), x)); mui = np.floor(goc / 15).astype(int); vien = (r > RO) & (r < RO + .72)
    k = np.where(y < YS0, np.floor(y / .62), mui + 5); a[vien] = (np.array((212., 196, 164)) * (1 + .06 * ((k.astype(int) * 7 % 5) - 2) / 2)[..., None])[vien]; f = np.where(y < YS0, (y / .62) % 1, (goc / 15) % 1); a[vien & (f < .10)] *= .70; a[vien & (f > .10) & (f < .20)] *= 1.05; a[(r > RO + .72) & (r < RO + .82)] *= .66
    c_ = np.abs(x) > CGX - np.where(np.floor(y / .72).astype(int) % 2, .95, .62); a[c_] = (np.array((204., 188, 156)) * (1 + .03 * (np.floor(y / .72).astype(int) % 3 - 1))[..., None])[c_]; a[c_ & ((y / .72) % 1 < .09)] *= .70; a[y < .55] *= .82
    a[(r > RO) & (r < RO + .06)] *= .72; return Image.fromarray(np.dstack([a.clip(0, 255), np.where(r > RO, 255., 0)]).astype(np.uint8))
MCG = mat_cong(); m = M(at); dun_khoi(m, MCG, .7, 0, 0, ZC1, 1.); dun_khoi(m, toi(MCG, (.86, .86, .86)), .5, 0, 0, ZC0 + .5, 1.)
for e in (-1, 1):
    a, b = sorted((e * RO, e * (CGX - .02))); hop6(m, a, b, 0, HC - .2, ZC1 - .5, ZC0 + .3, GT1.crop((0, 0, 100, 100)), DTB); a, b = sorted((e * (RO - .02), e * (CGX + .26))); hop6(m, a, b, 0, .62, ZC1 + .28, ZC0 - .24, DTT, DTB)
n = 14
for i in range(n):                                                                         # lòng vòm: các dải đá cong nối mặt trước với mặt sau
    g0, g1 = [math.radians(180 * k / n) for k in (i, i + 1)]; p, q = [(RO * math.cos(g), YS0 + RO * math.sin(g)) for g in (g0, g1)]; nn = (-math.cos((g0 + g1) / 2), -math.sin((g0 + g1) / 2), 0); w = (ZC1 - ZC0) / U; _qa(m, lat2(toi(GT1, (.72, .70, .68)), w, max(3, round(math.pi * RO / n / U))), (p[0], p[1], ZC1 - .1), (p[0], p[1], ZC0 + .1), (q[0], q[1], ZC0 + .1), (q[0], q[1], ZC1 - .1), nn)
hop6(m, -CGX - .10, CGX + .10, HC - .02, HC + .26, ZC1 + .10, ZC0 - .10, DTB, DTN); hop6(m, -CGX - .02, CGX + .02, HC - .62, HC - .42, ZC1 + .10, ZC1 - .2, DTB, DTN)
YE = HC + 1.15; ZCM = (ZC0 + ZC1) / 2
for x in (-5.9, -2.6, 2.6, 5.9):                                                           # cột ngắn đỡ mái
    for z in (ZC1 - .5, ZC0 + .5): hop6(m, x - .17, x + .17, HC + .2, YE, z + .17, z - .17, GN)
for z in (ZC1 - .5, ZC0 + .5): hop6(m, -6.5, 6.5, YE - .34, YE + .02, z + .22, z - .22, GNN, GNT)
hop6(m, -5.9, 5.9, HC + .2, YE - .3, ZC1 - .56, ZC1 - .66, GNS, GNT)
for x in np.linspace(-6.4, 6.4, 13): hop6(m, x - .11, x + .11, YE - .02, YE + .24, ZC1 + .75, ZC0 - .75, GN)
_h = aP_('huy_ke').resize((30, 30), Image.LANCZOS); _a = np.array(_h); _a[..., 3] = np.where(_a[..., 3] > 128, 255, 0); HUY = Image.fromarray(_a); hop6(m, -1.05, 1.05, HC - .05, HC + 1.32, ZC1 + .26, ZC1 + .06, GNT); hop6(m, -.90, .90, HC + .08, HC + 1.19, ZC1 + .32, ZC1 + .2, GNS); dun_khoi(m, HUY, .08, 0, HC + .07, ZC1 + .40, .72)      # biển gỗ khắc bông kê
for x in (-4.3, 4.3): den_treo(m, x, YE - .20, ZC1 + .55, .46, .16, .06, DEN)
MH['cong_da'] = m; m = M(at); YM = mai_lon(m, -8.3, 8.3, ZCM, 3.7, YE + .34, 2.5, (2.6, 2.6), .95, kt=1.3); print('noc cong', round(YM, 2)); MH['mai_cong'] = m; moc('tuong, cong')
chay('tho_pho_bac_do.py')                                                                  # nhà hang, quán, lò rèn, cối, đồ treo, cây
chay('tho_pho_bac_dat.py')                                                                 # đặt vật, người, cổng
