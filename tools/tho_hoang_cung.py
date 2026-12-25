"""Bản đồ Thổ 06 - Hoàng Thổ Cung (ảnh chốt gen_ai/ban_do/tho/y_tuong/hoang_tho_cung_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/tho/hoang_tho_cung/ban_phac_bo_cuc.png). Đồ nghề: tools/tho_chung.py.
   py -X utf8 tools/tho_hoang_cung.py <thu-muc-project>   ->  canh/tho/hoang_tho_cung/     (GIU_NEN=1: khỏi vẽ lại mặt sân)
   Sân cung y = 0; điện chính trên nền cao 2,2 ở phía bắc, gian phái Rìu mé tây, gian phái Đàn mé đông (nền cao 0,9). Lối duy nhất là bậc nam xuống Phố Bậc Thang.
   Hai ghế kê xa nhau, giữa nền còn vết chỗ hai ghế từng kê sát. Sáng ngày tuyển người nên hai đoàn trưởng vắng, ghế trống."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/hoang_tho_cung/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/hoang_tho_cung/'
cat_ = lambda t: t.crop(t.getbbox()); AIP = G + '/gen_ai/ban_do/tho/hoang_tho_cung/ai/'; aP = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); aP_ = lambda k: cat_(aP(k)); AIG = G + '/gen_ai/ban_do/tho/cho_gom/ai/'
rng = np.random.default_rng(1206); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HN, HB, HD = 2.2, .9, 4.6                                              # cao: nền điện, nền hai gian, bậc nam
YB_, ZB_ = -26.4, 18.6                                                                     # mép bắc (chân đồi) và mép nam sân
SANP = [(-24., -7.), (24., -7.), (24., 13.), (18.6, 18.2), (-18.6, 18.2), (-24., 13.)]      # sân lát, hai góc nam vát chéo
BT = (0., 27.8, 18.2); BX = 4.; KH_ = BX + .75                                              # bậc nam: tim x, chân z, đỉnh z
ZR, YR = [18.6, 25.6, 33.0], [-1.6, -3.1, -4.6]                                             # ruộng kê hai bên bậc: mép và cao độ từng bậc
NX, NZ0, NZ1 = 15., -8.6, -21.4                                                             # nền điện chính: nửa rộng, mép nam, mép bắc
GX0, GX1, GZ0, GZ1 = 25.6, 37.6, 6.6, -1.6                                                  # nền hai gian bên (x tính theo |x|)
TX, TZ, HT_ = 40., -23., 3.5                                                                # tường cung: tim tường bên, tim tường bắc, cao thân tường
tho_chung.VDAT[:] = [toi(van_da(aT('vach_dat').resize((160, 100), Image.LANCZOS), (104, 64, 40), (168, 112, 66), (212, 156, 96), .78), (k, k, k * .98)) for k in (.92, 1.0, 1.06)]
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())

# ======================== mặt đất ========================
def cum_co(a, X, Z, seed, ds):                                                              # cỏ mọc ven: ds = [(khoảng cách, bề rộng)]
    n0, n1 = on(18, 4, X.shape), on(6, 4, X.shape); k = np.zeros(X.shape, bool)
    for q, r in ds: k |= q + .75 * n1 + .5 * n0 < r
    if k.any(): c = co_dat(X, Z, seed, .35); a[k] = c[k]
    return a
def trong_san(X, Z, lui=0.):                                                                # khoảng cách vào trong mép sân lát (dương = ở trong)
    d = np.minimum(np.minimum(X + 24, 24 - X), np.minimum(Z + 7, 18.2 - Z)); q = (5.4 * (24 - np.abs(X)) + 5.2 * (18.2 - Z) - 5.4 * 5.2 / 1.) / math.hypot(5.4, 5.2); return np.minimum(d, q) - lui
def nui(X, Z, cx, cz, s=1.):                                                                # nét núi khắc ba đỉnh: khoảng cách tới đường gãy
    p = [(-1.7, .55), (-.95, -.35), (-.5, .15), (.1, -.75), (.7, .1), (1.05, -.25), (1.7, .55)]; return gan_duong(X, Z, [(cx + a * s, cz + b * s) for a, b in p])
KHAC = [(-6.3, -1.0), (6.3, -1.0), (0, -1.2), (-6.6, 4.4), (6.6, 4.4), (-6.3, 9.8), (6.3, 9.8), (0, 10.)]; KX, KZ0, KZ1 = 8.6, -2.8, 11.4      # hoa văn núi và khung quanh bệ
def san_cung(a, X, Z):                                                                      # sân lát liền một mạch, bó vỉa quanh mép, khung khắc núi quanh bệ đỉnh
    d = trong_san(X, Z); S = d > 0; t = lat_vuong(X, Z, (202., 187, 154), 1.5, 21, .05, .80); n0, n1 = on(16, 4, X.shape), on(4, 4, X.shape)
    t *= (1 + .035 * np.round(n0 * 2) / 2 + .02 * np.round(n1 * 1.5) / 1.5)[..., None]; g = np.random.default_rng(12); mon = np.zeros(X.shape)
    for ds, r in (([(0, 18), (0, 11), (-5.6, 9), (-5.6, 0), (0, -4)], 2.0), ([(0, 11), (5.6, 9), (5.6, 0), (0, -4)], 2.0), ([(-23, 4.4), (-9, 4.4)], 1.3), ([(23, 4.4), (9, 4.4)], 1.3)): mon = np.maximum(mon, np.clip(1.2 - gan_duong(X, Z, ds) / r + .2 * np.round(n1 * 2) / 2, 0, 1))
    t *= (1 + .07 * np.round(mon * 3) / 3)[..., None]                                        # lối đi nhiều nên đá sáng hơn
    vien = (d > 0) & (d < .62); doc = np.abs(X) > 23.3; s_ = np.where(doc, Z, X); k_ = np.floor(s_ / 1.9); m_ = s_ / 1.9 - k_; c = np.array((214., 199, 168)) * (.95 + .09 * np.random.default_rng(8).random(97)[(k_.astype(int) * 7) % 97])[..., None]; c[m_ < .024] *= .72; c[d > .56] *= .80; c[d < .07] *= 1.06; t[vien] = c[vien]
    e = np.minimum(KX - np.abs(X), np.minimum(Z - KZ0, KZ1 - Z)); khung = ((e > 0) & (e < .20)) | ((e > .42) & (e < .52)); vet = np.full(X.shape, 99.)
    for x, z in KHAC: vet = np.minimum(vet, nui(X, Z, x, z)); q = nui(X, Z, x, z + .42, .62); vet = np.minimum(vet, np.where(np.abs(X - x) < 1.2, q + .03, 99))
    k = khung | (vet < .085); t[k] *= .66; sang = (np.roll(k, 2, 0) | np.roll(k, 2, 1)) & ~k; t[sang] *= 1.07; a[S] = t[S]
    co_ = S & (d > .7) & (n0 > .9) & (n1 > 1.0); a[co_] = a[co_] * .6 + np.array((176., 158, 92)) * .4; bui = S & (n0 * .5 + n1 * .5 < -.95); a[bui] = a[bui] * .72 + np.array((214., 172, 112)) * .28; ngoai = (d <= 0) & (d > -.16); a[ngoai] *= .74; return a
RUX = [(-68., -26.4, 9.4, 18.6), (26.4, 68., 9.4, 18.6)]                                    # ruộng kê cùng mặt sân, phía nam hai gian
def f0(X, Z):
    a, n0, n1 = dat_vang(X, Z, DATV, 5); l = np.zeros(X.shape); ngo = (np.abs(X) > TX + .2) | (Z < TZ)
    for ds, r in (([(-17, -7), (-20, -12), (-30, -14.6), (-36, -10)], 2.0), ([(17, -7), (20.6, -11.6), (30, -14)], 2.0), ([(-20.6, -12), (-22, -6)], 1.6), ([(20.6, -12), (22, -6)], 1.6)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, SOIV, np.round(l * 4) / 4 * .5); a = cum_co(a, X, Z, 7, [(np.abs(Z - TZ - .9), 1.5), (np.abs(np.abs(X) - TX + .9), 1.3), (np.where(np.abs(X) > 25, np.abs(Z - 8.6), 9), 1.1), (np.hypot(np.abs(X) - 27, (Z + 19.4)), 2.0), (np.where(np.abs(X) > 25.4, np.abs(Z + 2.2), 9), .9)])
    c = co_dat(X, Z, 9, .16); a[ngo] = c[ngo]
    for x0, x1, z0, z1 in RUX: k = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Z - z0, z1 - Z)) > .12 * n1 + .1; r = ruong_dat(X, Z, 34); a[k] = r[k]
    a = san_cung(a, X, Z)
    for b in [(-NX, NX, NZ1, NZ0, .32, .7), (-TX - .8, TX + .8, TZ - .6, TZ + .6, .34, .8), (-3.4, 3.4, 1.4, 7.6, .30, .45), (-4.3, 4.3, NZ0, -4.9, .24, .4), (17.4, 23.8, -14.7, -13.9, .22, .6)] + [(*sorted((e * GX0, e * GX1)), GZ1, GZ0, .30, .6) for e in (-1, 1)] + [(*sorted((e * TX - .8, e * TX + .8)), TZ, 9., .3, .7) for e in (-1, 1)] + [(x - 1.7, x + 1.7, z - 1.45, z + 1.45, .26, .45) for x, z in BON]: a = bong_(a, X, Z, *b)
    return a
BON = [(-12.4, -5.0), (12.4, -5.0), (-20.2, 13.0), (20.2, 13.0)]                           # bốn bồn trắc bách trong sân (đặt trước điện nhưng lệch khỏi tầm nhìn hai ghế)
yy, xx = np.mgrid[0:round(46 / U), 0:round(W0 / U)]; san = np.zeros((round(D0 / U), round(W0 / U), 3)); san[:] = DATV; r0 = round((-27 + D0 / 2) / U)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): san[r0:r0 + yy.shape[0]] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + r0 + .5) * U - D0 / 2).astype(np.float32)); YS(san).save(OUT + 'nen.png')
moc('nen')
class _A1: n = 1.
m = M(_A1)
for x0, x1, z0, z1 in ((-68, -KH_, YB_ - .6, ZB_), (KH_, 68, YB_ - .6, ZB_), (-KH_, KH_, YB_ - .6, BT[2])): _quad_dinh(m, [(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in ((x0, z1), (x1, z1), (x1, z0), (x0, z0))], [(0, 1, 0)] * 4)
MH['mat_san'] = m; mt, mb = M(at2), M(at)
_, b_ = doi(mt, mb, [(-68, -44, 0), (-68, YB_, 1), (-40, YB_ + .2, 1), (-14, YB_ - .3, 1), (16, YB_ + .1, 1), (42, YB_ - .1, 1), (68, YB_, 0), (68, -44, 0)], 0, 2.4, lambda X, Z: co_dat(X, Z, 31, .2), 43, lech=.2)      # đồi sau cung
doi(mt, mb, [(-68, -56, 0), (-68, -36.4, 1), (-34, -35.4, 1), (-6, -36.8, 1), (26, -35.6, 1), (50, -36.6, 1), (68, -36, 0), (68, -56, 0)], 2.4, 5.4, lambda X, Z: co_dat(X, Z, 36, .3), 44); moc('doi')

# ======================== ruộng kê thấp dần xuống phố ========================
mk, mbr = M(at), M(at); nk = 0
for i, (x0, x1, z0, z1) in enumerate(RUX):
    nk += ruong(mk, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], 0, 90 + i, .8, 1.0, .86, (99, 99), .5); e = -1 if i == 0 else 1; c = 26.2 * e
    ds = [(c, 9.3), (c, 13.4), (c, 18.2)] if e > 0 else [(c, 18.2), (c, 13.4), (c, 9.3)]; bo_da_xep(mbr, ke_bo(ds, 30 + i, 1.35, .10), 0, .26, 60 + i)
    ds = [(-68., 9.3), (-44., 9.2), (-26.2, 9.3)] if e < 0 else [(26.2, 9.3), (44., 9.2), (68., 9.3)]; bo_da_xep(mbr, ke_bo(ds, 34 + i, 1.35, .10), 0, .26, 64 + i)
for i, (z, y) in enumerate(zip(ZR, YR)):
    z2 = ZR[i + 1] if i + 1 < len(ZR) else 47.; y_ = 0. if i == 0 else YR[i - 1]
    for e in (-1, 1):
        ks = ke_bo([(-68., z + .3), (-46., z - .2), (-24., z + .2), (-9., z), (-KH_, z)] if e < 0 else [(KH_, z), (9., z), (26., z + .2), (46., z - .2), (68., z + .3)], 20 + i * 2 + (e > 0), 1.35, .11); bo_da_xep(mbr, ks, y, y_, 50 + i * 2 + (e > 0))
        P_ = [(ks[0][0], z - .5), (ks[-1][0], z - .5), (ks[-1][0], z2 + .35), (ks[0][0], z2 + .35)]; RG = [(max(-67, min(67, x if abs(x) > 5 else math.copysign(6.2, x))), q) for x, q in ((P_[0][0], z + .75), (P_[1][0], z + .75), (P_[1][0], z2 - .55), (P_[0][0], z2 - .55))]
        def fr(X, Z, RG=RG, s=60 + i): a = co_dat(X, Z, s, .22); r = ruong_dat(X, Z, s + 3); q = che(RG, X[0, 0] - U / 2, Z[0, 0] - U / 2, X.shape[1], X.shape[0]); k = q > np.maximum(.04, .14 + .12 * on(2, 4, X.shape)); a[k] = r[k]; return a
        doi(mt, mb, [(x, q, 0) for x, q in P_], y - 1, y, fr, 60 + i); nk += ruong(mk, RG, y, 97 + i * 2 + (e > 0), .32, 1.0, .82, (99., 45.), .5)
def fd(X, Z): return lat_duong(co_dat(X, Z, 71, .2), X, Z, [(-BX, BX, 20, 60)], 93)          # đường lát dưới chân bậc, nối cảnh đầu trên Phố Bậc Thang
doi(mt, mb, [(-KH_, 27.2, 0), (KH_, 27.2, 0), (KH_, 47., 0), (-KH_, 47., 0)], -HD - 1, -HD, fd, 72)
print('khom ke', nk); MH.update(mat_doi=mt, bo_dat=mb, ruong_ke=mk, bo_ruong=mbr); moc('ruong ke')

# ======================== bậc nam ========================
m = M(at); L = BT[1] - BT[2]; thang(m, BX * 2, HD, L, 0, 0)
for e in (-1, 1):
    a, b = sorted((e * BX, e * (BX + .8))); xien(m, a, b, .1, 0, -L, HD, .62, GT1, DTN); c_ = e * (BX + .4)
    hop6(m, c_ - .58, c_ + .58, 0, 1.5, .8, -.36, GT1, DTB); hop6(m, c_ - .70, c_ + .70, 1.5, 1.74, .92, -.48, DTN); hop6(m, c_ - .56, c_ + .56, HD, HD + 1.3, -L + .5, -L - .62, GT1, DTB); hop6(m, c_ - .68, c_ + .68, HD + 1.3, HD + 1.52, -L + .62, -L - .74, DTN)
m.v = [np.asarray(p) + np.array((0, -HD, BT[1])) for p in m.v]
for i, y in enumerate(YR[:2]):                                                              # má đá hai bên khe bậc
    for e in (-1, 1): hop6(m, *sorted((e * (KH_ - .03), e * (KH_ + .26))), -HD - .4, y + .06, ZR[i + 1], ZR[i], GT1, DTB)
KNAM = gach(460, 24, (176, 161, 132), 12, 34, 14)
for e in (-1, 1): hop6(m, *sorted((e * KH_, e * 18.8)), -1.7, -.02, ZB_ + .10, ZB_ - .4, KNAM, DTB); hop6(m, *sorted((e * (KH_ + .1), e * 18.9)), -.10, .10, ZB_ + .22, ZB_ - .36, DTB, DTN)      # kè đá dưới mép nam sân
MH['bac_da'] = m; moc('bac nam')

# ======================== tường cung: chân đá, thân trát kem, mũ ngói ========================
TRAT = gach(400, 80, (214, 200, 170), 81, 401, 6); _a = np.array(TRAT).astype(float); _n = np.kron(np.random.default_rng(3).standard_normal((40, 200)), np.ones((2, 2))); _v = np.linspace(1.03, .90, 80)[:, None]; _a[..., :3] = np.array((222., 206, 172)) * (_v * (1 + .022 * _n))[..., None]; TRAT = Image.fromarray(_a.clip(0, 255).astype(np.uint8)); CDA = gach(400, 26, (166, 151, 124), 13, 30, 12)
def tuong_cung(m, L, h=HT_):                                                                # dựng ngang quanh gốc, mặt ngoài hai phía như nhau
    n = max(1, round(L / 15.)); d = L / n
    for i in range(n): a = -L / 2 + d * i; hop6(m, a, a + d, .9, h, .42, -.42, TRAT.crop((0, 0, min(400, round(d / U)), 80)), DTB)
    hop6(m, -L / 2, L / 2, 0, .92, .56, -.56, CDA, DTB); hop6(m, -L / 2, L / 2, .90, 1.02, .60, -.60, DTB, DTN); hop6(m, -L / 2, L / 2, h - .22, h, .54, -.54, GNN, GNT)
    for x in np.arange(-L / 2 + 2.5, L / 2 - 1, 5.): hop6(m, x - .30, x + .30, .9, h, .52, -.52, CDA, DTB)
def mu_ngoi(m, L, h=HT_): mai_lon(m, -L / 2 - .1, L / 2 + .1, 0, 1.25, h + .30, .85, (0, 0), 0, kt=1.1, sung=False)
m, mm = M(at), M(at); LB = TX - NX + .4
for e in (-1, 1):
    x = e * (NX + LB / 2 + .2); i0, j0 = len(m.v), len(mm.v); tuong_cung(m, LB); mu_ngoi(mm, LB); xoay_m(m, 0, x, TZ, i0); xoay_m(mm, 0, x, TZ, j0)
    Ld = 9. - TZ + .4; i0, j0 = len(m.v), len(mm.v); tuong_cung(m, Ld); mu_ngoi(mm, Ld); xoay_m(m, 90, e * TX, (9. + TZ) / 2, i0); xoay_m(mm, 90, e * TX, (9. + TZ) / 2, j0)
    hop6(m, e * TX - .72, e * TX + .72, 0, HT_ + .5, 9.7, 8.3, CDA, DTB); hop6(m, e * TX - .86, e * TX + .86, HT_ + .5, HT_ + .74, 9.84, 8.16, DTB, DTN); hop6(m, e * TX - .5, e * TX + .5, HT_ + .74, HT_ + .94, 9.5, 8.5, DTN)      # trụ đá chặn đầu tường
MH['tuong_cung'] = m; MH['mai_tuong'] = mm; moc('tuong cung')
chay('tho_hoang_cung_do.py')                                                               # điện, hai gian, đỉnh kê, khánh, đá dựng, cây
chay('tho_hoang_cung_dat.py')                                                              # đặt vật, người, cổng
