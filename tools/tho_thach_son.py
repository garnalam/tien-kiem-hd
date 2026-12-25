"""Bản đồ Thổ 02 - Thạch Sơn Phái (ảnh chốt gen_ai/ban_do/tho/y_tuong/thach_son_phai_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/thach_son_phai/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_thach_son.py <thu-muc-project>   ->  canh/tho/thach_son_phai/
   Hai tầng: thềm trên cao 4,6 có nhà chính, dưới là sân đất có tảng đá bổ đôi, sáu nhà hang đào trong vách, Trường Thành chạy chéo góc đông nam;
   qua tháp canh thì tường bẻ sang đông, chạy song song mé nam con đường (đường nằm trong lòng tường, không được cắt vào tường).
   Sáng ngày tuyển người: chưởng môn đang ở Đài, trong phái chỉ còn thầy, bếp, đệ tử và lính gác. Cổng tây sang Đài Tuyển Người mở hai chiều."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)

OUT = G + '/canh/tho/thach_son_phai/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/thach_son_phai/'
AIS = G + '/gen_ai/ban_do/tho/thach_son_phai/ai/'; aS = lambda k: Image.open(AIS + k + '.png').convert('RGBA'); aS_ = lambda k: (lambda t: t.crop(t.getbbox()))(aS(k))
rng = np.random.default_rng(1202); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT, ZV = 4.6, -6.9                                                    # tầng trên cao 4,6; mép vách
ZB0, ZB1, BX = -1.2, -11.4, 3.8                                                            # bậc thang lớn: chân, đỉnh, nửa rộng
HANG = [s * x for s in (-1, 1) for x in (11.6, 20.6, 29.6)]                                # sáu nhà hang
TA_, TB = (14.4, 38.), (48., 16.6); _l = math.hypot(TB[0] - TA_[0], TB[1] - TA_[1]); UX, UZ = (TB[0] - TA_[0]) / _l, (TB[1] - TA_[1]) / _l; GOCQ = math.degrees(math.atan2(-UZ, UX))      # Trường Thành chéo: s dọc tường, t ngang (dương là phía ngoài)
tg = lambda s, t: (TA_[0] + UX * s - UZ * t, TA_[1] + UZ * s + UX * t); HW_, HWT, YN = 2.4, 4.1, -3.2      # mặt tường, nửa rộng, đất ngoài tường
S0, S1, TS = 11., 16., 11.2                                                                # bậc đá lên tường: s từ, tới; chân ở t = -TS
HX0, HX1, HTR, HTH = 22., 33., 5.2, 6.4                                                    # tháp canh: s từ, tới; nửa rộng; đỉnh tường tháp
XB2, ZT2 = 39., 20.6                                                                       # đoạn tường thứ hai: chui ra từ trong tháp canh ở x = XB2, tim z = ZT2, chạy thẳng về đông

# ======================== mặt đất ========================
tron_ = lambda dst, mau, t: dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
def gan_duong(X, Z, ds):
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(ds, ds[1:]): vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
def ke_bo(ds, seed, buoc=1.35, lech=.16):                                                   # đường mép gãy khúc tự nhiên: chia nhỏ, xê dịch
    g = np.random.default_rng(seed); o = []
    for (a, b), (c, d) in zip(ds, ds[1:]):
        L = math.hypot(c - a, d - b); k = max(1, round(L / buoc))
        for j in range(k): e = g.uniform(-lech, lech) if j else 0; t = j / k; o.append((a + (c - a) * t - (d - b) / L * e, b + (d - b) * t + (c - a) / L * e))
    return o + [ds[-1]]
RIA0 = ke_bo([(-68, 23.8), (-44, 24.2), (-36, 23.6), (-29, 23.4), (-20, 24.2), (-12.6, 25.2), (-7.4, 26.2), (-6.2, 27.4), (-5.2, 31), (-4.4, 36), (-3.6, 46)], 3)      # mép sân -> ruộng thứ nhất
RIA1 = ke_bo([(-68, 30.6), (-44, 30.2), (-30, 29.6), (-20, 29.4), (-11, 30.4), (-8.2, 31.6), (-7.2, 36), (-6.4, 46)], 4); RIA2 = ke_bo([(-68, 36.8), (-40, 36.2), (-20, 35.6), (-11.6, 37), (-10.4, 40), (-9.6, 46)], 6)
def bong_(san, X, Z, x0, x1, z0, z1, k=.28, r=.5): q = np.hypot(np.maximum(np.maximum(x0 - X, X - x1), 0), np.maximum(np.maximum(z0 - Z, Z - z1), 0)); return san * (1 - k * np.exp(-q / r) * (q < 4))[..., None]
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): chay('tho_thach_son_nen.py')
if os.environ.get('CHI_NEN'): sys.exit()

# ---- mặt sân: tấm phẳng khoét ruộng thấp ở tây nam và đất ngoài tường ở đông nam
class _A1: n = 1.
s2 = (TA_[1] - 46) / -UZ; SAN_ = [(-68., -52.), (68., -52.), (68., ZT2), tg((TA_[1] - ZT2) / -UZ, 0), tg(s2, 0)] + RIA0[::-1]; m = M(_A1); V = np.array(SAN_, float)
for t in tam_giac(V): p = [V[i] for i in t[::-1]]; p = p + p[2:]; _quad_dinh(m, [(x, 0, z) for x, z in p], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in p], [(0, 1, 0)] * 4)
MH['mat_san'] = m

# ======================== tầng trên, rừng thông trên dốc ========================
mt, mb = M(at2), M(at); BO = []
def dat_doi(P, y0, y1, f, seed, chan=True, **k): V, b = doi(mt, mb, P, y0, y1, f, seed, **k); BO.extend(b if chan else []); return V
TRAIN = [(-28, -26.6), (-12, -28.4), (14, -28.4), (27, -27), (31.6, -20), (27, -9.6), (-24, -9.6), (-31, -18)]
def ve_them(X, Z):                                                                         # thềm trên: sân đất nện, viền cỏ thu, bóng chân nhà
    a = co_dat(X, Z, 31, .12); n = on(5, 4, X.shape); n2 = on(2, 4, X.shape); d, _, _ = dat_vang(X, Z, SOIV * .97, 33); x0, z0 = X[0, 0] - U / 2, Z[0, 0] - U / 2; q = che(TRAIN, x0, z0, X.shape[1], X.shape[0]); r_ = np.kron(np.random.default_rng(3).random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]; s = q > .7 + .6 * n + .25 * n2 + (r_ - .5) * 1.1; a[s] = d[s]
    l = np.zeros(X.shape)
    for ds, r in (([(0, -10), (0, -17)], 2.6), ([(0, -14), (12, -16.4), (18, -21), (18, -28)], 2.3)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .2 * n2, 0, 1))
    a = tron_(a, d * 1.05, np.round(l * 3) / 3 * .8); a = bong_(a, X, Z, -9.4, 9.4, -29.4, -18.8, .30, .6); return bong_(a, X, Z, -2.8, 2.8, -18.8, -16.6, .25, .4)
dat_doi([(-68, -33.6, 0), (-68, ZV - .2, 1), (-46, ZV + .1, 1), (-36, ZV - .2, 1), (-33, ZV, 1), (-4.55, ZV, 0), (-4.55, ZB1 - .1, 0), (4.55, ZB1 - .1, 0), (4.55, ZV, 1), (33, ZV, 1), (37, ZV - .3, 1), (46, ZV, 1), (68, ZV - .3, 0), (68, -33.6, 0)], 0, HT, ve_them, 41, lech=.20)
rung_ = lambda s: (lambda X, Z: co_dat(X, Z, s, .42) * np.array((.88, .90, .82)))
Y1, Y2, Y3 = HT + 2.8, HT + 5.6, HT + 8.4; BXR = (14.5, 21.5)                               # ba nấc dốc rừng; khe bậc đá lên rừng
dat_doi([(-68, -22.4, 1), (-44, -24, 1), (-36, -25, 1), (-25, -29.8, 1), (-14, -31.4, 1), (BXR[0], -31, 1), (BXR[0], -43, 0), (-68, -43, 0)], HT, Y1, rung_(51), 51)
dat_doi([(BXR[1], -43, 1), (BXR[1], -30.6, 1), (25, -30, 1), (34, -26.2, 1), (44, -27.2, 1), (68, -25, 0), (68, -43, 0)], HT, Y1, rung_(52), 52)
dat_doi([(-68, -35.6, 1), (-44, -37, 1), (-28, -38.8, 1), (-8, -39.6, 1), (BXR[0], -38.6, 1), (BXR[0], -56, 0), (-68, -56, 0)], Y1, Y2, rung_(53), 53, False)
dat_doi([(BXR[1], -56, 1), (BXR[1], -38.4, 1), (36, -37.2, 1), (52, -36, 1), (68, -35, 0), (68, -56, 0)], Y1, Y2, rung_(54), 54, False)
dat_doi([(-68, -46, 1), (-30, -47.4, 1), (BXR[0] - .4, -46.6, 1), (BXR[0], -44, 1), (BXR[1], -44, 1), (BXR[1] + .4, -46.4, 1), (50, -45, 1), (68, -44, 0), (68, -60, 0), (-68, -60, 0)], Y2, Y3, rung_(55), 55, False); moc('tang tren')

# ======================== ruộng kê ba bậc thấp dần, bờ đá xếp ========================
RG1 = [(-70, 25.2), (-44, 25.4), (-30, 24.8), (-22.6, 25.6), (-22, 28.6), (-44, 29.2), (-70, 29.6)]; RG2 = [(-70, 31.8), (-44, 31.6), (-28, 31), (-13, 31.8), (-10.6, 33), (-10.4, 35.2), (-20, 34.6), (-44, 35.2), (-70, 35.8)]; RG3 = [(-70, 38), (-40, 37.6), (-20, 37), (-13.4, 38.2), (-12.4, 46), (-70, 46)]
def ve_ruong(P, s):
    def f(X, Z): a = co_dat(X, Z, s, .22); r = ruong_dat(X, Z, s + 3); q = che(P, X[0, 0] - U / 2, Z[0, 0] - U / 2, X.shape[1], X.shape[0]); k = q > np.maximum(.04, .14 + .12 * on(2, 4, X.shape)); a[k] = r[k]; return a
    return f
o0 = lambda V: [(x, z, 0) for x, z in V]; YR = (-.95, -1.9, -2.85)
for ria_a, y, P, s in ((RIA0, YR[0], RG1, 61), (RIA1, YR[1], RG2, 62), (RIA2, YR[2], RG3, 63)): doi(mt, mb, o0([(x, z - .35) for x, z in ria_a] + [(-68., 46.)]), y - 1, y, ve_ruong(P, s), s)
mk = M(at); nk = sum(ruong(mk, P, y, 90 + i, .32, 1.0, .82, (-3., 45.), .5) for i, (P, y) in enumerate(zip((RG1, RG2, RG3), YR))); print('khom ke', nk); MH['ruong_ke'] = mk
GBO = [gach(400, 26, c, 9, 21, s) for c, s in (((168, 152, 124), 4), ((178, 162, 134), 9))]; DAXEP = [phang(c) for c in ((188, 173, 146), (204, 189, 160), (172, 157, 130), (196, 178, 142))]
def bo_da_xep(m, ds, y0, y1, seed):                                                         # bờ ruộng: tường đá xếp thấp, hàng đá mũ to nhỏ không đều nằm trên mép
    g = np.random.default_rng(seed); n = len(ds); N = []
    for i in range(n): (a, b), (c, d) = ds[max(0, i - 1)], ds[min(n - 1, i + 1)]; L = math.hypot(c - a, d - b); N.append((-(d - b) / L, (c - a) / L))
    u = 0
    for i in range(n - 1):
        (a, b), (c, d) = ds[i], ds[i + 1]; w = math.hypot(c - a, d - b) / U; u = u if u + w + 1 < 400 else 0; T = GBO[int(g.integers(2))].crop((round(u), 0, round(u + w), max(3, round((y1 - y0) * .839 / U)))); u += w; e = .22; na, nb = N[i], N[i + 1]
        _qa(m, T, (a + na[0] * e, y0 - .02, b + na[1] * e), (c + nb[0] * e, y0 - .02, d + nb[1] * e), (c, y1, d), (a, y1, b), (na[0], .2, na[1])); t = 0.; L = w * U; tx, tz = (c - a) / L, (d - b) / L; goc_ = math.degrees(math.atan2(-tz, tx))
        while t < L - .2:
            r = min(L - t, g.uniform(.55, 1.15)); h, s = g.uniform(.10, .30), g.uniform(.24, .36); i0 = len(m.v); hop6(m, -r / 2 + .03, r / 2 - .03, y1 - .14, y1 + h, s * .62, -s, DAXEP[int(g.integers(4))], DAXEP[int(g.integers(4))]); xoay_m(m, goc_ + g.uniform(-5, 5), a + tx * (t + r / 2), b + tz * (t + r / 2), i0); t += r
m = M(at); bo_da_xep(m, RIA0, YR[0], 0, 11); bo_da_xep(m, RIA1, YR[1], YR[0], 12); bo_da_xep(m, RIA2, YR[2], YR[1], 13); MH['bo_ruong'] = m

# ======================== đất chết ngoài tường, bãi đá sau tháp ========================
from scipy.spatial import cKDTree
def dat_chet(X, Z):
    a, p, q = dat_vang(X, Z, (118., 100, 112), 21); hx, hz = X[::2, ::2] + .5 * q[::2, ::2], Z[::2, ::2] + .5 * p[::2, ::2]
    for co_o, day, sau, nguong in ((3.4, .085, .60, -9), (1.25, .06, .72, .25)):
        g_ = np.random.default_rng(int(co_o * 10)); gi, gj = np.mgrid[0:int(X.shape[0] * U / co_o) + 3, 0:int(X.shape[1] * U / co_o) + 3]; pt = np.stack([(gj + g_.uniform(.12, .88, gj.shape)).ravel() * co_o + X[0, 0] - co_o, (gi + g_.uniform(.12, .88, gi.shape)).ravel() * co_o + Z[0, 0] - co_o], 1)
        d_, _ = cKDTree(pt).query(np.stack([hx.ravel(), hz.ravel()], 1), 2, workers=4); k = ((d_[:, 1] - d_[:, 0]).reshape(hx.shape) < day * 2.4) & (p[::2, ::2] > nguong); k = np.kron(k, np.ones((2, 2), bool))[:X.shape[0], :X.shape[1]]; a[k] *= sau; k = np.roll(k, (2, 2), (0, 1)) & ~k; k[:2] = k[:, :2] = False; a[k] *= 1.07
    r = np.minimum((X - TA_[0]) * -UZ + (Z - TA_[1]) * UX, np.where(X > 41, Z - ZT2, 99)); return a * (1 - .40 * np.exp(-np.clip(r - HWT - .3, 0, 9) / .9))[..., None]
doi(mt, mb, o0([tg(-12, 3.6), tg((TA_[1] + UX * 3.6 - ZT2 - 3.6) / -UZ, 3.6), (68., ZT2 + 3.6), (68., 46.), (tg(-12, 3.6)[0], 46.)]), YN - 1, YN, dat_chet, 71)
P_DN = [(30.4, 22.6, 1), (29, 17, 1), (31, 11.4, 1), (37, 8.6, 1), (44, 8.2, 1), (52, 7.4, 1), (60, 7.8, 1), (68, 7.4, 0), (68, ZT2 - 3, 0), (*tg((TA_[1] - UX * 3 - ZT2 + 3) / -UZ, -3), 0), (tg(19.5, -3)[0], tg(19.5, -3)[1], 0)]; dat_doi(P_DN, 0, .8, lambda X, Z: co_dat(X, Z, 81, .15), 81); MH.update(mat_doi=mt, bo_dat=mb); moc('ruong, dat chet')

# ======================== Trường Thành, tháp canh (dựng thẳng theo trục x rồi xoay chéo) ========================
def mat_ngang(m, x0, x1, z0, z1, y, f, buoc=22.):
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); n = max(1, math.ceil((x1 - x0) / buoc)); e = np.linspace(0, ww, n + 1).round().astype(int)
    for a, b in zip(e, e[1:]): _qa(m, YS(t[:, a:b]), (x0 + a * U, y, z0), (x0 + b * U, y, z0), (x0 + b * U, y, z1), (x0 + a * U, y, z1), (0, 1, 0))
def ve_tuong(X, Z):                                                                        # mặt tường: đá phiến xếp so le dọc tường, giữa mòn sáng, chân răng tối
    i = np.floor(Z / 1.15).astype(int); g = np.random.default_rng(14).uniform(-.05, .05, (12, 300)); j = np.floor((X + (i % 2) * .8) / 1.6).astype(int); fz = Z / 1.15 - i; a = np.array((192., 177, 148)) * (1 + g[i % 12, j % 300])[..., None]; fx = (X + (i % 2) * .8) / 1.6 - j; m = (fx < .035) | (fz < .05); a[m] *= .80; m = ((fx > .035) & (fx < .07)) | ((fz > .05) & (fz < .10)); a[m] *= 1.05
    a *= (1 + .025 * np.round(on(5, 4, X.shape) * 1.5) / 1.5)[..., None]; a *= (1 + .05 * np.clip(1 - np.abs(Z) / 2.2, 0, 1))[..., None]; a *= (1 - .28 * np.exp(-np.clip(HWT - .5 - np.abs(Z), 0, 9) / .4))[..., None]; q = np.maximum(HX0 - X, X - HX1); return a * (1 - .30 * np.exp(-np.clip(q, 0, 9) / .6))[..., None]
SA, SB, L2 = -14., 30., 68. - XB2; m = M(at2); mat_ngang(m, SA, SB, HWT, -HWT, HW_, ve_tuong, 26.); xoay_m(m, GOCQ, *TA_); i0 = len(m.v)
mat_ngang(m, 0, L2, HWT, -HWT, HW_, lambda X, Z: ve_tuong(X + HX1 - 4, Z), 26.); xoay_m(m, 0, XB2, ZT2, i0); MH['mat_tuong'] = m
m = M(at); r_ = np.random.default_rng(5); L = 160 * U; RG_ = GT1.crop((0, 0, 44, 18)); RG2_ = GT[2].crop((40, 20, 84, 38))
def doan_tuong(m, SA, SB, rang, chan):                                                     # một đoạn tường dọc trục x: rang = các khoảng có răng thành (phía ngoài), chan = các khoảng có tường chắn thấp (phía sân)
    for i in range(math.ceil((SB - SA) / L)):                                              # mặt ngoài: hai đợt gạch, có gờ
        a, b = SA + L * i, SA + L * (i + 1); y1 = -.25; t = GT[r_.integers(3)]; _qa(m, t.crop((0, 0, 160, round((y1 - YN) * .839 / U))), (a, YN, HWT + .62), (b, YN, HWT + .62), (b, y1, HWT + .28), (a, y1, HWT + .28), (0, .07, 1)); t = GT[r_.integers(3)]; _qa(m, t.crop((0, 30, 160, 30 + round((HW_ - y1) * .839 / U))), (a, y1, HWT + .16), (b, y1, HWT + .16), (b, HW_, HWT), (a, HW_, HWT), (0, .07, 1))
        hop6(m, a, b, YN, YN + .5, HWT + .86, HWT + .4, DTT, DTB); hop6(m, a, b, y1 - .10, y1 + .16, HWT + .40, HWT, DTB, DTN); hop6(m, a, b, HW_ - .46, HW_ - .24, HWT + .16, HWT - .1, DTB, DTN); _qa(m, t, (b, 0, -HWT - .2), (a, 0, -HWT - .2), (a, HW_, -HWT), (b, HW_, -HWT), (0, .05, -1))
    for a, b in rang:                                                              # răng thành phía ngoài
        k = round((b - a) / 1.9); d = (b - a) / k
        for j in range(k): c = a + d * (j + .5); hop6(m, c - d / 2, c + d / 2, HW_ - .02, HW_ + .52, HWT + .02, HWT - .52, RG2_, DTB); hop6(m, c - .58, c + .58, HW_ + .5, HW_ + 1.32, HWT + .02, HWT - .52, RG_, DTB); hop6(m, c - .64, c + .64, HW_ + 1.32, HW_ + 1.46, HWT + .08, HWT - .58, DTB, DTN)
    for a, b in chan: hop6(m, a, b, HW_ - .02, HW_ + .56, -HWT + .5, -HWT, RG2_, DTB); hop6(m, a, b, HW_ + .56, HW_ + .70, -HWT + .56, -HWT - .06, DTB, DTN)      # phía sân: tường chắn thấp
doan_tuong(m, SA, SB, [(SA, HX0 - .1)], [(SA, S0 - .55), (S1 + .55, HX0 - .1)]); xoay_m(m, GOCQ, *TA_); i0 = len(m.v); doan_tuong(m, 0, L2, [(5.2, L2)], [(.2, L2)]); xoay_m(m, 0, XB2, ZT2, i0); MH['tuong_thanh'] = m
m = M(at); w = S1 - S0; dz = TS - HWT; nb = 12                                               # bậc đá từ sân lên mặt tường: lên về phía máy quay nên kẻ rõ mép từng bậc trên mặt bậc
for i in range(nb):
    t = np.array(lat2(GT[i % 3].crop((0, 20 + i * 5, 160, 52 + i * 5)), w / U, dz / nb / U + 1)).astype(float); t[..., :3] *= 1.10; t[-3:, :, :3] *= .58; t[-5:-3, :, :3] *= 1.12; t[:2, :, :3] *= .82; y, z = (i + 1) * HW_ / nb, -i * dz / nb
    _qa(m, Image.fromarray(t.clip(0, 255).astype(np.uint8)), (-w / 2, y, z), (w / 2, y, z), (w / 2, y, z - dz / nb), (-w / 2, y, z - dz / nb), (0, 1, 0)); _qa(m, DTB.crop((0, 0, 120, 6)), (-w / 2, y - HW_ / nb, z), (w / 2, y - HW_ / nb, z), (w / 2, y, z), (-w / 2, y, z), (0, 0, 1))
for e in (-1, 1): a, b = sorted((e * w / 2, e * (w / 2 + .55))); xien(m, a, b, .1, 0, -dz - .1, HW_, .62, GT1, DTN); c_ = (a + b) / 2; hop6(m, c_ - .42, c_ + .42, 0, 1.25, .6, -.24, GT1, DTB); hop6(m, c_ - .52, c_ + .52, 1.25, 1.44, .7, -.34, DTN)
xoay_m(m, 180); xoay_m(m, GOCQ, *tg((S0 + S1) / 2, -TS)); MH['bac_tuong'] = m

m = M(at)
def mat_gach(m, a, b, y0, y1, n):                                                          # mặt gạch lớn từ a tới b, chia ô đúng cỡ ảnh gạch
    L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, round(L / (160 * U))); y = y0
    while y < y1 - .01:
        h = min(100 * U / .839, y1 - y); hp = max(1, round(h * .839 / U))
        for j in range(k): w = round(L / k / U); s = r_.integers(0, 2) * (160 - min(160, w)); t = lat2(GT[r_.integers(3)], max(w, 160), 100).crop((s, 100 - hp, s + w, 100)); p, q = [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f) for f in (j / k, (j + 1) / k)]; _qa(m, t, (p[0], y, p[1]), (q[0], y, q[1]), (q[0], y + h, q[1]), (p[0], y + h, p[1]), n)
        y += h
mat_gach(m, (HX0, HTR), (HX1, HTR), YN, HTH, (0, 0, 1)); mat_gach(m, (HX0, -HTR), (HX0, HTR), YN, HTH, (-1, 0, 0)); mat_gach(m, (HX1, HTR), (HX1, -HTR), YN, HTH, (1, 0, 0)); mat_gach(m, (HX1, -HTR), (HX0, -HTR), 0, HTH, (0, 0, -1))
for y0, y1, e in ((YN, YN + .6, .26), (-.36, -.10, .12), (HTH - .9, HTH - .66, .10), (HTH - .3, HTH, .2)): hop6(m, HX0 - e, HX1 + e, y0, y1, HTR + e, -HTR - e, DTT if y0 == YN else DTB, DTN)
for x in (HX0 + .34, HX1 - .34):                                                           # đá góc so le
    for j in range(11):
        a = .42 if j % 2 else .3; y = YN + .62 + j * .86
        if y + .78 < HTH - .9: hop6(m, x - a, x + a, y, y + .78, HTR + .10, HTR - .2, DTB, DTN)
CUAT = aT_('cua_thap'); kd = min(.62, (HTH - 1.05 - HW_) / (CUAT.height * U * DOC)); wd, hd = CUAT.width * U * kd / 2, CUAT.height * U * DOC * kd; i0 = len(m.v); dun_khoi(m, CUAT, .3, 0, HW_, .22, kd); hop6(m, -wd - .2, wd + .2, HW_, HW_ + .14, .8, 0, DTB, DTN)
for x in (-3.4, 3.4): hop6(m, x - .55, x + .55, HW_ + 1.35, HW_ + 2.6, .12, -.1, DTN); _qa(m, phang((46, 36, 40)), (x - .37, HW_ + 1.52, .13), (x + .37, HW_ + 1.52, .13), (x + .37, HW_ + 2.42, .13), (x - .37, HW_ + 2.42, .13), (0, 0, 1)); hop6(m, x - .05, x + .05, HW_ + 1.52, HW_ + 2.42, .18, .1, GN)
xoay_m(m, -90, HX0, 0, i0); print('cua thap', CUAT.size, round(kd, 2), round(hd, 2))
for x in (24.6, 27.5, 30.4): hop6(m, x - .62, x + .62, 3.0, 4.6, HTR + .12, HTR - .1, DTN); _qa(m, phang((46, 36, 40)), (x - .42, 3.2, HTR + .13), (x + .42, 3.2, HTR + .13), (x + .42, 4.4, HTR + .13), (x - .42, 4.4, HTR + .13), (0, 0, 1)); hop6(m, x - .05, x + .05, 3.2, 4.4, HTR + .18, HTR + .1, GN)      # lỗ châu mai nhìn ra ngoài
for x in np.linspace(HX0 + .5, HX1 - .5, 9): hop6(m, x - .13, x + .13, HTH + .02, HTH + .36, HTR + .8, HTR - .3, GN)
for z in np.linspace(-HTR + .5, HTR - .5, 8): hop6(m, HX0 - .8, HX0 + .3, HTH + .02, HTH + .36, z + .13, z - .13, GN)
hop6(m, HX0 - .1, HX1 + .1, HTH + .32, HTH + .56, HTR + .16, -HTR - .1, GNN); xoay_m(m, GOCQ, *TA_); MH['thap_canh'] = m
m = M(at); YM = mai_lon(m, HX0 - 1.1, HX1 + 1.1, 0, HTR + 1.0, HTH + .74, 2.6, (3.4, 3.4), .95, kt=1.35); xoay_m(m, GOCQ, *TA_); print('noc thap', YM); MH['mai_thap'] = m; moc('tuong, thap')

# ======================== bậc thang lớn, bậc đá lên rừng thông ========================
m = M(at); thang(m, BX * 2, HT, ZB0 - ZB1, 0, ZB0)
for e in (-1, 1):
    a, b = sorted((e * BX, e * (BX + .8))); xien(m, a, b, ZB0 + .1, 0, ZB1, HT, .62, GT1, DTN); c_ = e * (BX + .4)
    hop6(m, c_ - .58, c_ + .58, 0, 1.5, ZB0 + .8, ZB0 - .36, GT1, DTB); hop6(m, c_ - .70, c_ + .70, 1.5, 1.74, ZB0 + .92, ZB0 - .48, DTN); hop6(m, c_ - .56, c_ + .56, HT, HT + 1.36, ZB1 + .5, ZB1 - .62, GT1, DTB); hop6(m, c_ - .68, c_ + .68, HT + 1.36, HT + 1.58, ZB1 + .62, ZB1 - .74, DTN)
MH['bac_lon'] = m
NX, NZ = 18., -27.6; NC = Y3 - HT; NN = NC / .52; m = M(at); thang(m, 5.6, NC, NN, HT, NZ, NX)
for e in (-1, 1):
    a, b = sorted((e * 2.8, e * 3.42)); i0 = len(m.v); xien(m, a, b, .1, 0, -NN, NC, .55, GT1, DTN); c_ = e * 3.11; hop6(m, c_ - .48, c_ + .48, 0, 1.3, .62, -.34, GT1, DTB); hop6(m, c_ - .58, c_ + .58, 1.3, 1.5, .72, -.44, DTN); m.v[i0:] = [np.asarray(p) + np.array((NX, HT, NZ)) for p in m.v[i0:]]
MH['bac_rung'] = m
chay('tho_thach_son_do.py')                                                               # nhà chính, nhà hang, tảng đá, đồ sân, cây
chay('tho_thach_son_dat.py')                                                              # đặt vật, người, cổng
