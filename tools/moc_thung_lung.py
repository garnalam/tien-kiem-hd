"""Bản đồ Mộc 06 - Thung Lũng Hoa, Bách Thảo Cốc (anh chọn Bản 3: gen_ai/ban_do/moc/y_tuong/thung_lung_hoa_chot.png,
   mặt bằng duyệt 29/12/2026: gen_ai/ban_do/moc/thung_lung_hoa/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/moc_thung_lung.py   ->  canh/moc/thung_lung_hoa/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đường đá thẳng từ bậc đá phía bắc qua cầu gỗ xuống nam. Tây bắc: ruộng thuốc ba bậc kè đá. Đông bắc: nhà chữa bệnh bước vào được, sân tập côn.
   Suối chảy từ khe đá phía đông sang tây. Tây nam: khoảnh rừng mới mở. Đông nam: ruộng thuốc hai bậc.
   Bắc: Đài Tuyển Người. Nam: Làng Tiều Phu (chưa có, khóa). Không quái. Mốc truyện: ngày tuyển người, trước khi cháy rừng."""
from moc_mai import *
import moc_mai, moc_chung, time
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
MOC = G + '/gen_ai/ban_do/moc/'; AIH = MOC + 'thung_lung_hoa/ai/'; ah = lambda k: anh(k, AIH); a4 = lambda k: anh(k, MOC + 'cho_thao_duoc/ai/'); a5 = lambda k: anh(k, MOC + 'thu_oc/ai/')
OUT = G + '/canh/moc/thung_lung_hoa/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/thung_lung_hoa/'
rng = np.random.default_rng(606); moc_chung.rng = rng
W0, D0, ZO = 128., 104., -2.; X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2     # nền x -64..64, z -54..50; phần đi được x -35..35, z -31..30
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
# ======================== bố cục ========================
HB, HP = 1.1, 3.3; ZP = -22.6                                                                 # cao một bậc ruộng, cao dải rừng phía bắc, mép dải rừng
BZ0, BSB, BR = -15.6, 7.4, 3.0                                                               # bậc đá: chân, bề sâu, nửa rộng
def goc(x, xk, zk, R, hs): return zk + .32 * math.sin(x * .33 + hs) if x < xk - R else zk + .32 * math.sin((xk - R) * .33 + hs) - R * (1 - math.sqrt(max(0, 1 - ((x - xk + R) / R) ** 2)))
TAY = [(-5.6, -1.6, 1), (-7.4, -8.6, 2), (-9.4, -15.4, 3)]                                    # ba bậc ruộng tây: x mép đông, z mép nam, bậc thứ
def mep_t(k, x): xk, zk, hs = TAY[k]; return goc(x, xk, zk, 2.4, hs * 1.7) if x <= xk else ZP      # đất cao nằm phía bắc đường này
HD_, HE = 1.6, .8; XD_, ZDN, ZDS = 14.0, 11.8, 18.2; XE, ZEN, ZES = 12.0, 17.2, 26.4              # ruộng đông nam: bậc trên D, bậc dưới E
def mep_d(x): u = min(1, max(0, (x - XD_) / 1.8)); e = 1.8 * (1 - math.sqrt(1 - (1 - u) ** 2)); return ZDN + e, ZDS - e + (.2 * math.sin(x * .4) if u == 1 else .2 * math.sin(6.32))
def mep_e(x): u = min(1, max(0, (x - XE) / 2.2)); e = 2.2 * (1 - math.sqrt(1 - (1 - u) ** 2)); return ZEN + e * .5, ZES - e + (.26 * math.sin(x * .36 + 1) if u == 1 else .26 * math.sin(14.2 * .36 + 1))
HF, XF, ZFN, ZFS = 2.2, 28.8, -7.0, 1.7                                                       # gò đá đông: nơi suối phun ra
def mep_f(x): u = min(1, max(0, (x - XF) / 1.8)); e = 1.8 * (1 - math.sqrt(1 - (1 - u) ** 2)); return ZFN + e * .6, ZFS - e + (.2 * math.sin(x * .5) if u == 1 else .2 * math.sin(15.3))
SUOI = [tuple(p) for p in cong_muot([(31.2, 1.9), (30.8, 4.2), (27, 6.4), (20, 7.6), (12, 8.5), (0, 8.6), (-10, 7.8), (-22, 6.5), (-34, 7.0), (-48, 8.4), (-68, 8.0)], .8)]
HWS = lambda x: 1.95 - .55 * max(0, min(1, (x - 26) / 5))
CAU_Z = (5.4, 11.8)
RUONG = [(-20.6, -19.6, -11.6, -17.4, 'vang'), (-31, -19.8, -24.6, -17.6, 'trang'), (-20.4, -13.0, -13.8, -10.6, 'trang'), (-12.4, -13.0, -8.8, -10.6, 'do'), (-29.4, -6.4, -20.4, -4.0, 'do'), (-12.4, -6.4, -6.9, -4.0, 'tim'), (-19.4, -6.4, -16.6, -4.0, 'vang'),
         (19.6, 13.4, 32.8, 16.2, 'trang'), (13.8, 20.8, 15.4, 24.2, 'vang'), (18.8, 21.2, 24.8, 24.2, 'tim'), (26.8, 21.2, 33.4, 24.2, 'do')]                     # luống: x0, z0, x1, z1, hoa
DOAN = [(-22.6, mep_t(2, -22.6), 3 * HB, 2 * HB, 2.1), (-14.6, mep_t(1, -14.6), 2 * HB, HB, 2.1), (-13.2, mep_t(0, -13.2), HB, 0, 2.1), (17.2, mep_d(17.2)[1], HD_, HE, 1.7), (17.2, mep_e(17.2)[1], HE, 0, 1.7)]     # x, z mép trên, cao trên, cao dưới, bề sâu
THD = (10.6, 14.0, 14.1)                                                                      # bậc gỗ lên bậc trên phía đông nam: x chân, x đỉnh, z
SAN = (17.4, -4.0, 9.6, 4.7); HALL = (6.8, 33.2, -16.7, -12.7); CN = .5
KHOANH = [(-30.4, 13.4), (-26, 12.4), (-17, 12.2), (-11.6, 12.8), (-10.6, 17.6), (-11.4, 23.4), (-18, 24.6), (-26, 24.2), (-30.4, 22)]
LUONG_DAT = [(-28.2, 16.2, -23.8, 21.8), (-22.6, 16.2, -18.2, 21.8), (-17.0, 16.2, -12.6, 21.8)]
O_DUONG = [(-3., 3., -60., 60.), (3., 21.4, -11.8, -9.9), (17.4, 22.6, -12.2, -11.0), (-14.6, -3., .9, 3.0), (-11.4, -3., 13.2, 15.0), (3., 10.8, 13.1, 15.1)]
CO_THU = [(-35.6, -5.4, 1.0, True, -1), (-21, -29.6, 1.05, True, -1), (11.6, -28.8, 1.1, False, 1), (27.6, -29.4, 1.0, False, 1), (38.2, 13.6, .9, False, 1)]
def cao(x, z):
    if abs(x) < 3.6 and BZ0 - BSB <= z <= BZ0: return HP * (BZ0 - z) / BSB
    if z < ZP: return HP
    for k in (2, 1, 0):
        if x <= TAY[k][0] and z < mep_t(k, x): return (k + 1) * HB
    if x >= XD_ and mep_d(x)[0] < z < mep_d(x)[1]: return HD_
    if x >= XE and mep_e(x)[0] < z < mep_e(x)[1]: return HE
    if x >= XF and mep_f(x)[0] < z < mep_f(x)[1]: return HF
    return CN if HALL[0] < x < HALL[1] and HALL[2] < z < HALL[3] else 0.
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 99., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / max(vx * vx + vz * vz, 1e-6), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
def dg_f(X, Z, P):                                                                          # khoảng cách tới mép đa giác, dương ở trong
    d = np.full(np.shape(X), 99., np.float32); tr = np.zeros(np.shape(X), bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / max(vx * vx + vz * vz, 1e-6), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz)); q = (b > Z) != (e > Z)
        if abs(vz) > 1e-6: tr ^= q & (X < a + (Z - b) * vx / vz)
    return np.where(tr, d, -d).astype(np.float32)
def o_f(X, Z, r): dx = np.maximum(r[0] - X, X - r[1]); dz = np.maximum(r[2] - Z, Z - r[3]); return np.where((dx > 0) & (dz > 0), np.hypot(dx, dz), np.maximum(dx, dz)).astype(np.float32)       # âm ở trong ô
def nuoc_f(X, Z): X = np.asarray(X, np.float32); return (1.95 - .55 * np.clip((X - 26) / 5, 0, 1) - gan_d(X, np.asarray(Z, np.float32), SUOI)).astype(np.float32)
nu1 = lambda x, z: float(nuoc_f(np.array([x]), np.array([z]))[0])
san_f = lambda X, Z: (1 - np.hypot((X - SAN[0]) / SAN[2], (Z - SAN[1]) / SAN[3])) * SAN[3]
# đường mép các kè, đi sao cho phía thấp nằm bên phải
def vien_t(k): xk = TAY[k][0]; xs = [-64] + list(np.arange(-63, xk - 2.4, 1.0)) + list(xk - 2.4 + 2.4 * np.sin(np.linspace(0, math.pi / 2, 9))); q = [(x, mep_t(k, x)) for x in xs]; return q + [(xk, ZP + .2)]
def vien_dn(f, x0, R, bac_): a = [x0 + R * (1 - math.cos(t)) for t in np.linspace(0, math.pi / 2, 9)]; q = [(x, f(x)[1]) for x in a] + [(x, f(x)[1]) for x in np.arange(x0 + R + .8, 64.1, 1.0)]; n = [(x, f(x)[0]) for x in a[::-1]]; return ([(64., f(64)[0]), (x0 + R + .8, f(x0 + R + .8)[0])] if bac_ else []) + n + q
VT = [vien_t(k) for k in range(3)]; VD, VE, VF = vien_dn(mep_d, XD_, 1.8, True), vien_dn(mep_e, XE, 2.2, False), vien_dn(mep_f, XF, 1.8, False)
VB = [[(TAY[2][0] - .2, ZP), (-3.7, ZP)], [(3.7, ZP), (64, ZP)]]

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + X0, (yy + .5) * U + Z0; r = np.random.default_rng(11)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((8, 12)), nh((2.6, 4)), nh((.9, 1.6)), nh((.7, 1.1), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32)
    thua = lambda f, k=4: nd.zoom(f(X[::k, ::k], Z[::k, ::k]).astype(np.float32), k, order=1)[:H_, :W_]
    g = lat_so(1 + (c0 - 1) * .8, H_, W_).astype(np.float32); TONG = np.array([(78, 108, 42), (96, 130, 48), (114, 148, 56), (132, 164, 64), (150, 180, 76), (170, 194, 90)], np.float32)
    k = n0 * .55 + n1 * .5 + n2 * .28 + n3 * .22 + (hat - .5) * .4; a = TONG[np.digitize(k, (-1.5, -.8, -.05, .75, 1.5))] * g[..., None]; moc('nen: co')
    # ---- đất rừng ngoài rìa và dải rừng phía bắc: nâu, lá khô ----
    kc = np.clip(np.maximum(np.maximum(np.abs(X) - 35.6, -30 - Z), Z - 31.5) / 3, 0, 1) * .95
    for x, z, tl, *_ in CO_THU: kc = np.maximum(kc, np.exp(-(np.hypot(X - x, (Z - z) * 1.15) / (5.4 * tl)) ** 2))
    v = kc + .16 * n1 + .12 * n2 + .1 * (hat - .5); TD = np.array([(92, 82, 46), (110, 96, 54), (130, 112, 62)], np.float32); s = v > .62; a[s] = TD[np.digitize(n2 * .6 + n3 * .5, (-.6, .6))][s] * g[s][:, None]; s = (v > .5) & (v <= .62) & (hat > .45); a[s] = a[s] * .5 + np.array((108, 98, 50), np.float32) * .5
    # ---- sân tập, khoảnh rừng mới mở: đất vàng ấm ----
    def dat_(f, le, bang, mep=.84):
        q = f + .42 * n1 + .22 * n2 + .22 * (hat - .5); B = np.array(bang, np.float32); s = q > le; kb = n0 * .5 + n1 * .5 + n2 * .3 + (hat - .5) * .5 + .4 * np.clip(f / 4, 0, 1); a[s] = B[np.digitize(kb, (-.9, 0., 1.0))][s]; s = (q > le - .3) & (q <= le); a[s] *= mep; return q
    dat_(san_f(X, Z), 0., [(176, 138, 86), (192, 154, 98), (206, 168, 110), (216, 180, 122)]); fk = thua(lambda x, z: dg_f(x, z, KHOANH)); q = dat_(fk, .1, [(150, 112, 70), (168, 128, 82), (184, 142, 92), (196, 156, 104)]); s = (q > .1) & (n3 * .7 + n1 * .5 > 1.6); a[s] = TONG[2] * g[s][:, None]
    d_ = np.abs(np.hypot((X - SAN[0]) / SAN[2], (Z - SAN[1]) / SAN[3]) - .62); s = (d_ < .012) & (n2 > -.6); a[s] = a[s] * .7 + np.array((236, 220, 180), np.float32) * .3                         # vòng vạch mờ giữa sân
    # ---- đất luống thuốc ----
    for x0, z0, x1, z1, _ in RUONG: f = -o_f(X, Z, (x0 - .5, x1 + .5, z0 - .4, z1 + .55)); q = f + .16 * n1; s = q > 0; a[s] = np.array([(98, 70, 44), (116, 84, 54), (132, 98, 62)], np.float32)[np.digitize(n2 + n3 * .6, (-.5, .7))][s]
    # ---- lối đất mòn trên các bậc ruộng ----
    MON = [([(-22.6, -13.4), (-20, -9.7), (-14.6, -9.4), (-9, -9.4)], .75), ([(-14.6, -6.2), (-14.0, -3.0), (-13.2, -2.2)], .75), ([(-30, -2.8), (-14, -2.8), (-7.4, -3.0)], .55), ([(-29, -16.4), (-22.6, -16.4), (-11.6, -16.4)], .6), ([(14.4, 14.1), (17.2, 15.2), (17.2, 17.6)], .8), ([(17.2, 20), (17, 23), (17.2, 25.6)], .8), ([(17, 25.2), (32, 25.2)], .5)]
    f = np.minimum.reduce([thua(lambda x, z: gan_d(x, z, ds) - w) for ds, w in MON]); q = f + .3 * n1 + .25 * n2 + .3 * (hat - .5); s = q < 0; a[s] = np.array([(150, 124, 76), (168, 140, 88)], np.float32)[(n2 > 0).astype(int)][s]; moc('nen: dat')
    # ---- đường đá lát: cùng loại với lối nam Đài Tuyển Người ----
    DA_ = da(H_, W_, .6).astype(np.float32) * (1.10, 1.08, 1.02); bien = np.minimum.reduce([o_f(X, Z, r_) for r_ in O_DUONG]); q = bien + .10 * n1 + .07 * n2; s = q < -.06; L = lum(DA_); a[s] = DA_[s]; s = (q >= -.06) & (q < .2); a[s] *= .74
    s = (bien < 0) & (bien > -.9) & (n1 * .6 + n2 * .4 + (L < 96) * .7 > 1.35); a[s] = TONG[2] * g[s][:, None]; s = (bien < -.5) & (n0 * .5 + n1 * .5 > .9) & (L > 96); a[s] *= (1.05, 1.04, 1.0); moc('nen: duong')
    # ---- bờ suối: đất ẩm, cuội; dưới nước khoét hẳn ----
    nu = thua(nuoc_f, 2) + .16 * n1 + .08 * n2; b = -nu; s = (b > 0) & (b < .8 + .25 * n1); a[s] = np.array([(116, 106, 70), (138, 126, 86), (98, 100, 60)], np.float32)[np.digitize(n3 + n2 * .4, (-.4, .7))][s]; s = (b > 0) & (b < .16); a[s] = (74, 78, 52); s = (b > .16) & (b < .32) & (n3 > -.3); a[s] = (188, 188, 152)
    # ---- bóng chân kè, dưới nhà, ngoài rìa ----
    bong = np.zeros((H_ // 4, W_ // 4), np.float32); xs, zs_ = X[::4, ::4], Z[::4, ::4]
    for ds, h in [(v, HB) for v in VT] + [(VD, HD_), (VE, HE), (VF, HF)] + [(v, HP) for v in VB]:
        ds = [p for p in ds if abs(p[0]) < 50]; d = gan_d(xs, zs_, ds[::2] + ds[-1:]); bong = np.maximum(bong, np.clip(1 - d / (.55 + .55 * h), 0, 1) * .8)
    bong = np.maximum(bong, np.clip(1 - o_f(xs, zs_, (6.6, 33.4, -17.5, -12.5)) / 1.3, 0, 1) * .8)
    s = nd.zoom(bong, 4, order=1)[:H_, :W_]; a *= (1 - .40 * nac(s + .05 * n2 * (s > 0), 6))[..., None]; ria = np.clip((np.maximum(np.abs(X) - 36.5, np.maximum(-32 - Z, Z - 32)) + .8 * n1) / 9, 0, 1); a *= (1 - .50 * nac(ria, 7))[..., None]
    # ---- nắng xuyên tán ----
    g_ = np.random.default_rng(4); s = np.zeros(xs.shape, np.float32)
    for _ in range(70): x, z, p, w = g_.uniform(-36, 36), g_.uniform(-32, 30), g_.uniform(1.0, 3.2), g_.uniform(.3, .7); dx, dz = xs - x, zs_ - z; s = np.maximum(s, g_.uniform(.5, 1) * np.exp(-((dx * .86 + dz * .5) / p) ** 2 - ((-dx * .5 + dz * .86) / w) ** 2))
    s = nac(nd.zoom(s, 4, order=1)[:H_, :W_] * .95 + .08 * n2 - .1, 4); a = a * (1 + s[..., None] * np.array((.16, .14, .05), np.float32)) + s[..., None] * np.array((10, 9, 0), np.float32)
    nen = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(nen); moc('nen: mau'); BT, NT_, ST, KT_ = bien[::4, ::4], nu[::4, ::4], san_f(X, Z)[::4, ::4], fk[::4, ::4]; tra = lambda A, x, z: A[int((z - Z0) / U / 4), int((x - X0) / U / 4)]
    trong_l = lambda x, z: any(x0 - .7 < x < x1 + .7 and z0 - .6 < z < z1 + .8 for x0, z0, x1, z1, _ in RUONG); co_ = lambda x, z: tra(BT, x, z) > .25 and tra(NT_, x, z) < -.5 and tra(ST, x, z) < -.3 and tra(KT_, x, z) < -.2 and not trong_l(x, z)
    for i in range(6400):                                                                    # túm cỏ
        x, z = g_.uniform(-44, 44), g_.uniform(-38, 36)
        if not co_(x, z) or math.sin(x * .5 + 2) * math.sin(z * .6 + x * .1) < -.15: continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U
        for j in range(int(g_.integers(3, 6))): u = X_ + j * 2 - 4; D.line([u, Y_, u + g_.uniform(-2, 2), Y_ - g_.uniform(3, 7)], fill=((86, 120, 44), (162, 192, 80), (134, 168, 62))[j % 3], width=1)
    MAU_H = [((246, 244, 230), (240, 200, 80)), ((236, 150, 190), (250, 226, 150)), ((250, 216, 96), (224, 160, 50)), ((190, 160, 230), (250, 236, 170))]
    for i in range(1500):                                                                    # hoa dại mọc từng đám
        x, z = g_.uniform(-40, 40), g_.uniform(-32, 32); m_ = math.sin(x * .31 + 1) * math.cos(z * .36 + x * .07)
        if m_ < .28 or not co_(x, z): continue
        c1, c2 = MAU_H[int(abs(math.sin(round(x / 6) * 3.1 + round(z / 6) * 5.7)) * 3.99)]; X_, Y_ = int((x - X0) / U), int((z - Z0) / U); [D.rectangle([X_ + p, Y_ + q, X_ + p + 1, Y_ + q + 1], fill=c1) for p, q in ((0, -2), (-2, 0), (2, 0), (0, 2))]; D.rectangle([X_, Y_, X_ + 1, Y_ + 1], fill=c2)
    for i in range(900):                                                                     # cánh hoa, lá rơi trên đường và sân
        x, z = g_.uniform(-36, 36), g_.uniform(-32, 32)
        if tra(NT_, x, z) > -.3: continue
        X_, Y_ = int((x - X0) / U), int((z - Z0) / U); c1 = ((238, 168, 200), (250, 214, 226), (150, 176, 70), (206, 176, 84))[int(g_.integers(4))]; D.line([X_, Y_, X_ + int(g_.integers(1, 4)), Y_ + int(g_.integers(-1, 2))], fill=c1, width=2)
    nen.putalpha(Image.fromarray(np.where(nu > 0, 0, 255).astype(np.uint8))); nen.save(OUT + 'nen.png')
    # ---- đáy suối và ảnh độ sâu ----
    r2_ = np.random.default_rng(8); h2, w2 = H_ // 2, W_ // 2; v1 = nd.gaussian_filter(r2_.standard_normal((h2, w2)), 1.5); v1 /= v1.std(); v2 = nd.gaussian_filter(r2_.standard_normal((h2, w2)), .8); v2 /= v2.std(); B = np.array([(92, 92, 66), (124, 118, 84), (156, 146, 106), (188, 178, 136)], np.float32); day = B[np.digitize(v1 + .4 * v2, (-.8, .2, 1.2))]; day[np.abs(v1) < .1] *= .72; Image.fromarray(day.clip(0, 255).astype(np.uint8)).save(OUT + 'day_nuoc.png')
    x, z = xs, zs_; nu = nuoc_f(x, z); sau = np.clip(nu / 1.7, 0, 1) * .62; bot = np.clip(1.6 - np.hypot((x - 31.1) / 1.5, (z - 3.0) / 1.0), 0, 1)
    for a_, b_, r_ in DA_SUOI: d = np.hypot(x - a_, z - b_); bot = np.maximum(bot, np.clip(1.2 - np.abs(d - r_) / .24, 0, 1) * .75)
    for a_ in (-3.1, 3.1): bot = np.maximum(bot, np.clip(1 - np.hypot(x - a_, z - 8.6) / .7, 0, 1) * .7)
    Image.fromarray(np.dstack([sau * 255, bot * 255, sau * 0]).clip(0, 255).astype(np.uint8)).save(OUT + 'do_sau.png'); Image.fromarray((co(384, 384) * np.array((.5, .62, .4))).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); moc('nen')
DA_SUOI = [(24.4, 7.2, .7), (15.2, 8.0, .55), (-8.2, 8.6, .6), (-17.4, 6.6, .75), (-27.6, 7.4, .6)]                         # hòn đá nhô giữa suối
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()
la_rung(OUT + 'la_rung.png'); here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('moc_thung_lung_do.py'); chay('moc_thung_lung_dat.py')
