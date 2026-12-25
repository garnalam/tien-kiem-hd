"""Bản đồ Thổ 05 - Chợ Gốm (ảnh chốt gen_ai/ban_do/tho/y_tuong/cho_gom_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/cho_gom/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_cho_gom.py <thu-muc-project>   ->  canh/tho/cho_gom/     (GIU_NEN=1: khỏi vẽ lại mặt quảng trường)
   Tầng dưới (y = 0) là quảng trường mảnh sành, tầng trên cao 4,6; vách giữa xếp bằng chum cũ nằm. Mé nam bịt bằng tường chum, dưới đó là tầng dưới của phố, tường thành thấp chạy tiếp từ Phố Bậc Thang.
   Đường phía tây khớp đầu đông Phố Bậc Thang: vách bắc cách tim đường 10,4, mép nam 7,6. Ngày thường, sáng ngày tuyển người."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/cho_gom/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/cho_gom/'
cat_ = lambda t: t.crop(t.getbbox()); AIP = G + '/gen_ai/ban_do/tho/cho_gom/ai/'; aP = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); aP_ = lambda k: cat_(aP(k)); AIS = G + '/gen_ai/ban_do/tho/thach_son_phai/ai/'; aS_ = lambda k: cat_(Image.open(AIS + k + '.png').convert('RGBA')); AIB = G + '/gen_ai/ban_do/tho/pho_bac_thang/ai/'; aB_ = lambda k: cat_(Image.open(AIB + k + '.png').convert('RGBA'))
rng = np.random.default_rng(1205); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT = 4.6; YT, YD, YN, YR = HT, HT * 2, HT * 2 + 2.6, -HT               # cao độ: tầng trên, đồi, đồi sau, tầng dưới phố
ZD, TC, RC = 9., (0., 9.3), 8.4      # cả vành đá phải nằm trước chân bậc (z > 0)
#                                                            # tim đường; tâm và bán kính sân mảnh sành
V1 = [(-68., -1.6), (-44., -1.6), (-38., -3.), (-32., -6.), (32., -6.), (38., -4.6), (44., -3.), (68., -3.)]      # vách giữa (đoạn -38..38 xếp chum)
V2 = [(-68., -22.6), (-44., -22.6), (-30., -24.), (30., -24.), (44., -22.6), (68., -22.6)]  # vách đất có nhà hang
NAM = [(-68., 16.6), (-44., 16.6), (-37., 18.4), (-31., 26.6), (31., 26.6), (37., 21.), (44., 18.4), (68., 18.4)]      # mép nam quảng trường
BT = (0., -1., -11.2); BX = 4.2; KH_ = BX + .75; WZ0, WZ1, HW = 30.2, 32.8, 3.1             # bậc giữa: tim x, chân z, đỉnh z; tường thành thấp
tho_chung.VDAT[:] = [toi(van_da(aT('vach_dat').resize((160, 100), Image.LANCZOS), (104, 64, 40), (168, 112, 66), (212, 156, 96), .78), (k, k, k * .98)) for k in (.92, 1.0, 1.06)]      # vách nâu, cùng Phố Bậc Thang
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
def tai_x(ds, x): return float(np.interp(x, [p[0] for p in ds], [p[1] for p in ds]))        # z của đường gãy khúc tại x

# ======================== mặt đất ========================
def cum_co(a, X, Z, seed, ds):                                                              # cỏ mọc ven: ds = [(khoảng cách, bề rộng)]
    n0, n1 = on(18, 4, X.shape), on(6, 4, X.shape); k = np.zeros(X.shape, bool)
    for q, r in ds: k |= q + .75 * n1 + .5 * n0 < r
    if k.any(): c = co_dat(X, Z, seed, .35); a[k] = c[k]
    return a
SAC_SANH = np.array([(192., 126, 86), (178., 112, 76), (206., 142, 98), (164., 102, 72), (214., 156, 110), (186., 132, 98)]); SAC_LA = np.array([(226., 200, 154), (216., 164, 76), (106., 68, 54), (232., 212, 172), (126., 138, 100), (84., 66, 62)])
def san_sanh(a, X, Z, R0=0., R1=RC):                                                        # sân mảnh sành: mảnh vỡ cong xếp thành vòng, vài vòng viền màu men
    dx, dz = X - TC[0], Z - TC[1]; R = np.hypot(dx, dz); T = np.arctan2(dz, dx) % (2 * math.pi); g = np.random.default_rng(55); S = R < R1 + .55; n1 = on(6, 4, X.shape); n0 = on(24, 4, X.shape); hat = np.kron(g.random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]
    a[S] = (112., 74, 52); r = max(R0, .01); i = 0
    while r < R1 - .1:
        h = min(g.uniform(.40, .60), R1 - r); b = (R >= r) & (R < r + h); rm = r + h / 2; vien = abs(rm - 4.6) < .28 or abs(rm - 8.2) < .28 or rm > R1 - .62; dai_ = (.34, .52) if vien else (.44, 1.0)
        e = [0.]
        while e[-1] < 2 * math.pi: e.append(e[-1] + g.uniform(*dai_) / rm)
        e = np.array(e[:-1]) * 1.; e = e * (2 * math.pi) / (e[-1] + g.uniform(*dai_) / rm); e = np.append(e, 2 * math.pi); n = len(e) - 1; xien_ = g.uniform(-.32, .32)
        t = (T[b] + xien_ * (R[b] - rm) / rm) % (2 * math.pi); j = np.clip(np.searchsorted(e, t, 'right') - 1, 0, n - 1); d = np.minimum(np.minimum(t - e[j], e[j + 1] - t) * rm - .035, np.minimum(R[b] - r, r + h - R[b]) - .03) + .018 * np.round(n1[b] * 2) / 2
        la = g.random(n) < (.92 if vien else .13); m1, m2 = SAC_SANH[g.integers(0, 6, n)], SAC_LA[(np.arange(n) % 2 if rm < 6 or rm > R1 - .62 else np.where(np.arange(n) % 3 == 0, 2, 0)) if vien else g.integers(0, 6, n)]; mau = np.where(la[:, None], m2, m1) * g.uniform(.93, 1.07, (n, 1)); c = mau[j] * (1 + .03 * np.round(n1[b] * 1.6) / 1.6)[:, None]
        q = d > 0; phia = np.sin(T[b]) * np.sign(R[b] - rm); c[(d < 1.5 * U) & (phia < 0)] *= 1.10; c[(d < 1.8 * U) & (phia > 0)] *= .80; w = a[b]; c[hat[b] < .02] *= .88; w[q] = c[q]; a[b] = w; r += h; i += 1
    v = (R >= R1) & (R < R1 + .55); k_ = np.floor(T * (R1 + .3) / 1.35); m_ = T * (R1 + .3) / 1.35 - k_; c = np.array((206., 190, 160)) * (.95 + .10 * np.random.default_rng(3).random(200)[k_.astype(int) % 200])[..., None]; c[(m_ < .03) | (R < R1 + .05)] *= .70; c[(R > R1 + .5)] *= .82; a[v] = c[v]      # bó vỉa đá xám vàng nối với đường lát
    bui = S & (n0 * .55 + n1 * .5 > .95) & (R > 4.2); a[bui] = a[bui] * .55 + np.array((214., 170, 112)) * .45; return a
DLAT = [(-99, 99, ZD - 3.1, ZD + 3.1), (-BX, BX, BT[1] - 1, 3)]
SAP = dict(bat=(-17., -19.4, 4.4, YT), tho=(17., -19.4, 4.4, YT), hat=(-26.5, -1., 4.2, 0.), chao=(26.5, -1., 4.2, 0.), vai=(-23., 21., 4.4, 0.), binh=(23., 21., 4.4, 0.))      # sạp: tâm x, z, nửa rộng, cao độ
def f0(X, Z):                                                                               # quảng trường
    a, n0, n1 = dat_vang(X, Z, DATV, 5); l = np.zeros(X.shape)
    for ds, r in (([(-26.5, 8), (-26.5, 2)], 2.8), ([(26.5, 8), (26.5, 2)], 2.8), ([(-12, 13), (-18, 24), (-27, 24)], 2.2), ([(12, 13), (18, 24), (27, 24)], 2.2), ([(-4, -2), (-20, 1.4), (-34, 3)], 1.7), ([(4, -2), (20, 1.4), (34, 3)], 1.7)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, SOIV, np.round(l * 4) / 4 * .5); a = cum_co(a, X, Z, 7, [(gan_duong(X, Z, V1), 1.5), (gan_duong(X, Z, NAM), 1.5), (gan_duong(X, Z, [(-60, 3), (-39, 3)]), 1.4), (gan_duong(X, Z, [(39, 2.4), (60, 2.4)]), 1.4), (gan_duong(X, Z, [(-60, 15), (-39, 15.6)]), 1.2)]); a = lat_duong(a, X, Z, DLAT, 75); a = san_sanh(a, X, Z, 3.0)
    for b in [(-32, -KH_, -9, -5.0, .34, .7), (KH_, 32, -9, -5.0, .34, .7), (-68, -44, -5, -1.2, .3, .7), (44, 68, -6, -2.6, .3, .7), (-KH_, KH_, -6, BT[1], .3, .45)] + [(x - w, x + w, z - 2.2, z + 1.4, .16, .8) for x, z, w, y in SAP.values() if y == 0] + [(-31, 31, 25.3, 27, .30, .6)]: a = bong_(a, X, Z, *b)
    a *= (1 - .26 * np.exp(-np.clip(np.hypot(X - TC[0], Z - TC[1]) - 3.2, 0, 9) / .5))[..., None]; return a
yy, xx = np.mgrid[0:round(41 / U), 0:round(W0 / U)]; san = np.zeros((round(D0 / U), round(W0 / U), 3)); san[:] = DATV; r0 = round((-12 + D0 / 2) / U)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): san[r0:r0 + yy.shape[0]] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + r0 + .5) * U - D0 / 2).astype(np.float32)); YS(san).save(OUT + 'nen.png')
moc('nen')
class _Bo: n = 4096; patch = lambda s, im: (0, 0)                                           # atlas bỏ đi: chỉ cần bờ, mặt sân lấy ở nen.png
class _A1: n = 1.
mt, mb = M(at2), M(at); BO = []
VS, b_ = doi(M(_Bo()), mb, [(-68., -11.8, 0), (68., -11.8, 0)] + [(x, z, 1) for x, z in NAM[::-1][:-1]] + [(*NAM[0], 0)], YR, 0, lambda X, Z: np.zeros(X.shape + (3,)), 41, lech=.14); BO += b_
m = M(_A1)
for t in tam_giac(VS): p = [VS[i] for i in t[::-1]]; p = p + p[2:]; _quad_dinh(m, [(x, 0, z) for x, z in p], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in p], [(0, 1, 0)] * 4)
MH['mat_san'] = m
LD1 = [(-37.6, 37.6, -15.8, -11.2), (-37.6, -33., -22.4, -14.), (33., 37.6, -22.4, -14.)]
def f1(X, Z):                                                                               # tầng trên
    a, n0, n1 = dat_vang(X, Z, DATV, 11); l = np.zeros(X.shape)
    for ds, r in (([(-17, -15), (-17, -17)], 3.4), ([(17, -15), (17, -17)], 3.4), ([(-24, -12), (-29, -9)], 2.2), ([(24, -12), (29, -9)], 2.2)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, SOIV, np.round(l * 4) / 4 * .5); a = cum_co(a, X, Z, 13, [(gan_duong(X, Z, V2), 1.4), (gan_duong(X, Z, [(-68, -14), (-42, -14)]), 2.4), (gan_duong(X, Z, [(42, -14), (68, -14)]), 2.4)]); a = lat_duong(a, X, Z, LD1, 81)
    for b in [(-68, 68, -28, -23.2, .30, .7)] + [(x - w, x + w, z - 2.2, z + 1.4, .16, .8) for x, z, w, y in SAP.values() if y] + [(-34.6, -26.2, -9.6, -7.2, .24, .5), (28., 37, -9.6, -7.2, .24, .5)]: a = bong_(a, X, Z, *b)
    return a
P1 = [(-68., -30., 0)] + [(x, z, int(not -38.5 < x < 37.5)) for x, z in V1[:4]] + [(-KH_, -6., 0), (-KH_, BT[2] - .1, 0), (KH_, BT[2] - .1, 0), (KH_, -6., 0)] + [(x, z, int(not -38.5 < x < 37.5)) for x, z in V1[4:-1]] + [(*V1[-1], 0), (68., -30., 0)]; VT, b_ = doi(mt, mb, P1, 0, YT, f1, 42, lech=.14); BO += b_
f2 = lambda X, Z: co_dat(X, Z, 31, .16)
_, b_ = doi(mt, mb, [(-68., -47., 0)] + [(x, z, 1) for x, z in V2[:-1]] + [(*V2[-1], 0), (68., -47., 0)], YT, YD, f2, 43, lech=.2); BO += b_
doi(mt, mb, [(-68, -61, 0), (-68, -41.6, 1), (-34, -40.4, 1), (-6, -41.8, 1), (26, -40.6, 1), (50, -41.6, 1), (68, -41, 0), (68, -61, 0)], YD, YN, lambda X, Z: co_dat(X, Z, 36, .3), 44)
def f3(X, Z): a, n0, n1 = dat_vang(X, Z, (204., 160, 104), 17); a = cum_co(a, X, Z, 19, [(np.abs(Z - 27.6), 1.3), (np.abs(Z - 34.2), 1.0)]); a = bong_(a, X, Z, -68, 68, WZ0, WZ1 + .3, .3, .7); return a
doi(mt, mb, [(-68, 15, 0), (68, 15, 0), (68, 35.2, 0), (-68, 35.2, 0)], YR - 1, YR, f3, 45)
mk, mbr = M(at), M(at); ks = ke_bo([(-68., 35.3), (-40., 34.9), (-12., 35.4), (18., 34.9), (46., 35.3), (68., 35.)], 24, 1.35, .13); bo_da_xep(mbr, ks, YR - 1.8, YR, 52)
def f4(X, Z): a = co_dat(X, Z, 60, .22); k = (Z > 36.2) & (Z < 48.6); r = ruong_dat(X, Z, 63); a[k] = r[k]; return a
doi(mt, mb, [(-68, 34.6, 0), (68, 34.6, 0), (68, 49.4, 0), (-68, 49.4, 0)], YR - 2.8, YR - 1.8, f4, 46); print('khom ke', ruong(mk, [(-67, 36.4), (67, 36.4), (67, 48.4), (-67, 48.4)], YR - 1.8, 97, .32, 1.05, .9, (99., 60.), .5))
MH.update(mat_doi=mt, bo_dat=mb, ruong_ke=mk, bo_ruong=mbr); moc('hai tang')

# ======================== bậc đá giữa ========================
m = M(at); L = BT[1] - BT[2]; thang(m, BX * 2, HT, L, 0, 0)
for e in (-1, 1):
    a, b = sorted((e * BX, e * (BX + .8))); xien(m, a, b, .1, 0, -L, HT, .62, GT1, DTN); c_ = e * (BX + .4)
    hop6(m, c_ - .58, c_ + .58, 0, 1.5, .8, -.36, GT1, DTB); hop6(m, c_ - .70, c_ + .70, 1.5, 1.74, .92, -.48, DTN); hop6(m, c_ - .56, c_ + .56, HT, HT + 1.3, -L + .5, -L - .62, GT1, DTB); hop6(m, c_ - .68, c_ + .68, HT + 1.3, HT + 1.52, -L + .62, -L - .74, DTN)
m.v = [np.asarray(p) + np.array((0, 0, BT[1])) for p in m.v]
for e in (-1, 1): hop6(m, *sorted((e * (KH_ - .03), e * (KH_ + .10))), 0, HT - .02, -6.12, BT[2] - .05, GT1, DTB)
MH['bac_da'] = m

# ======================== tường thành thấp ở tầng dưới phố ========================
r_ = np.random.default_rng(5); RG_, RG2_ = GT1.crop((0, 0, 40, 22)), GT[2].crop((40, 20, 84, 38))
def ve_tuong(X, Z):                                                                         # mặt tường: phiến xếp so le
    i = np.floor((Z - WZ0) / .95).astype(int); g = np.random.default_rng(14).uniform(-.05, .05, (12, 300)); xs = X + 70 + (i % 2) * .8; j = np.floor(xs / 1.6).astype(int); fz = (Z - WZ0) / .95 - i; fx = xs / 1.6 - j; a = np.array((196., 181, 152)) * (1 + g[i % 12, j % 300])[..., None]; q = (fx < .035) | (fz < .06); a[q] *= .80; return a * (1 - .30 * np.exp(-np.clip(WZ1 - .5 - Z, 0, 9) / .4))[..., None]
m = M(at2); mat_ngang(m, -68, 68, WZ1, WZ0, YR + HW, ve_tuong, 26.); MH['mat_tuong'] = m; m = M(at); L = 160 * U; x = xa = -68.; xb = 68.
while x < xb - .01:
    b = min(xb, x + L); w = round((b - x) / U); h = round(HW * .839 / U); t = GT[r_.integers(3)].crop((0, 0, w, h)); _qa(m, t, (x, YR, WZ1 + .22), (b, YR, WZ1 + .22), (b, YR + HW, WZ1), (x, YR + HW, WZ1), (0, .07, 1)); _qa(m, GT[r_.integers(3)].crop((0, 20, w, 20 + h)), (b, YR, WZ0 - .16), (x, YR, WZ0 - .16), (x, YR + HW, WZ0), (b, YR + HW, WZ0), (0, .05, -1)); x = b
hop6(m, xa, xb, YR, YR + .46, WZ1 + .46, WZ1, DTT, DTB); y = YR + HW; hop6(m, xa, xb, y - .40, y - .18, WZ1 + .14, WZ1 - .1, DTB, DTN); hop6(m, xa, xb, y - .02, y + .20, WZ0 + .30, WZ0 - .10, DTB, DTN); n = round((xb - xa) / 2.15); d = (xb - xa) / n; hop6(m, xa, xb, y - .02, y + .34, WZ1 + .02, WZ1 - .50, RG2_, DTB)
for j in range(n): c_ = xa + d * (j + .5); hop6(m, c_ - .60, c_ + .60, y + .32, y + 1.10, WZ1 + .04, WZ1 - .56, RG_, DTB); hop6(m, c_ - .67, c_ + .67, y + 1.10, y + 1.26, WZ1 + .10, WZ1 - .62, DTB, DTN)
MH['tuong_thanh'] = m; moc('bac, tuong thanh')
chay('tho_cho_gom_do.py')                                                                  # chum, vách chum, sạp, nhà hang, cây
chay('tho_cho_gom_dat.py')                                                                 # đặt vật, người, cổng
