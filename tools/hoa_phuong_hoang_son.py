"""Bản đồ Hỏa 05 - Phượng Hoàng Sơn, nhà phái Đại đao (ảnh chốt gen_ai/ban_do/hoa/y_tuong/phuong_hoang_son_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hoa/phuong_hoang_son/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_do.py, tools/hoa_dien.py.
   py -X utf8 tools/hoa_phuong_hoang_son.py <thu-muc-project>   ->  canh/hoa/phuong_hoang_son/
   Hẻm núi đỏ hai tầng: sân tập ở dưới (cọc chém bên trái, đài đấu bên phải, đảo chỗ theo lời anh 22/12/2026), thềm đá cao 4 có nhà phái và trống lớn; bậc thang giữa, dốc thoải phía đông đi vòng được.
   Cửa tây nối Phố Đá Đỏ, đường bắc lên Biển Lửa còn khóa. Sáng ngày tuyển người: Viêm Bá đang ở Đấu Trường nên ghế trống."""
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas
from scipy.spatial import cKDTree
import moc_chung

OUT = G + '/canh/hoa/phuong_hoang_son/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/phuong_hoang_son/'
rng = np.random.default_rng(1105); moc_chung.rng = rng
AIP = G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/'; ap = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); ap_ = lambda k: (lambda t: t.crop(t.getbbox()))(ap(k))
W0, D0 = 112., 96.; T1, TN = 4.0, 4.6; ZT1, ZB, BW = -12., -3.4, 4.8                      # thềm cao 4, nền nhà phái 4,6; bậc thang giữa z -12..-3,4
XR0, XR1, ZR0, ZR1 = 31., 38., -14., 12.                                                   # dốc đông
at2 = Atlas(4096); px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
DOC_Y = lambda z: T1 * np.clip((ZR1 - z) / (ZR1 - ZR0), 0, 1)                              # cao độ dốc đông

# ======================== vân đất ========================
SAN, THEM_, KEM_ = (226., 142, 104), (234., 156, 116), (240., 210, 166); CAT = np.array((240., 176, 130))


def dat_do(X, Z, mau, seed, o=3.6):                                                        # nền đá đỏ: loang màu, vết nứt đứt quãng, sỏi
    h, w = X.shape; g = np.random.default_rng(seed); nz = lambda s: on(s, 4, (h, w)); a, b, c = nz(16), nz(6), nz(2)
    k = 1 + .045 * np.round(a * 1.5) / 1.5 + .028 * np.round(b * 1.5) / 1.5 + .012 * np.round(c); im = np.array(mau) * k[..., None]
    x0, x1, z0, z1 = X.min() - 6, X.max() + 6, Z.min() - 6, Z.max() + 6; gx, gz = np.meshgrid(np.arange(x0, x1, o), np.arange(z0, z1, o * .85)); P = np.stack([gx.ravel(), gz.ravel()], 1) + g.uniform(-.44, .44, (gx.size, 2)) * o
    Xs, Zs = X[::2, ::2] + .16 * np.round(b[::2, ::2]), Z[::2, ::2] + .16 * np.round(c[::2, ::2]); d, _i = cKDTree(P).query(np.stack([Xs.ravel(), Zs.ravel()], 1), k=2, workers=2); d = ((d[:, 1] ** 2 - d[:, 0] ** 2) / (2 * np.linalg.norm(P[_i[:, 0]] - P[_i[:, 1]], axis=1) + .01)).reshape(Xs.shape); co_ = b[::2, ::2] + .5 * a[::2, ::2] > -.35
    nut = (d < .062) & co_; sang = np.roll(nut, (1, 1), (0, 1)) & ~nut; up = lambda q: np.kron(q, np.ones((2, 2), bool))[:h, :w]; im[up(nut)] *= .80; im[up(sang)] *= 1.055
    so = g.random((h // 2 + 1, w // 2 + 1)); so = np.kron(so, np.ones((2, 2)))[:h, :w]; im[so < .0022] *= .82; im[so > .9978] *= 1.10; return im, a, b


H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); san, n0, n1 = dat_do(XX, ZZ, SAN, 5)
def tron_(dst, mau, t): return dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
def gan_duong(X, Z, ds):                                                                   # khoảng cách tới một đường gấp khúc
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(ds, ds[1:]): vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
lt = np.zeros((H_, W_))                                                                    # lối mòn sáng màu do người đi nhiều
for ds, r in (([(-52, 18.4), (-30, 18.4), (-6, 14), (0, 5), (0, -3)], 2.6), ([(0, 5), (-8, 9), (-18, 5)], 2.2), ([(6, 12), (17.4, 14.8)], 1.8), ([(0, 9), (18, 18.4), (34.5, 14)], 2.4)): lt = np.maximum(lt, np.clip(1.25 - gan_duong(XX, ZZ, ds) / r + .22 * np.round(n1 * 2) / 2, 0, 1))
san = tron_(san, CAT * 1.02, np.round(lt * 4) / 4 * .42)
kem = lat_vuong(XX, ZZ, KEM_, 1.5, 9, .05, .82); s_ = (np.abs(ZZ - 18.4) < 2.9 + .2 * np.round(n1)) & (XX < -33 + 1.6 * np.round(n1 * 1.5) / 1.5); san[s_] = kem[s_]                                # đường lát từ Phố Đá Đỏ vào
s_ = (np.abs(XX) < BW + .1) & (ZZ > -4) & (ZZ < -1.7 + .5 * np.round(n1 * 2) / 2); san[s_] = kem[s_]; s_ = (XX > XR0 + .5) & (XX < XR1) & (ZZ > 11.5) & (ZZ < 14 + 1.1 * np.round(n1 * 1.5) / 1.5); san[s_] = kem[s_]
VC = (XX > -38.6) & (XX < 38.6) & (ZZ > ZT1 - .2) & (ZZ < 31.4) & (ZZ < 23.6 + (38.6 - np.abs(XX)) * 1.0); d = nd.distance_transform_edt(VC[::2, ::2]) * U * 2; d = np.kron(d, np.ones((2, 2)))[:H_, :W_]; san *= (1 - .30 * np.exp(-d / .9))[..., None]; san = tron_(san, CAT * .96, np.clip(1 - d / 2.4 + .3 * np.round(n1 * 1.5) / 1.5, 0, 1) * (d > .5) * .35)      # chân vách: bóng và cát dồn
for a, b, c_, e in ((9.4, 25.4, -1.6, 11.), (14.8, 20., 11, 13.6)): q = np.hypot(np.maximum(np.maximum(a - XX, XX - b), 0), np.maximum(np.maximum(c_ - ZZ, ZZ - e), 0)); san *= (1 - .28 * np.exp(-q / .5) * (q < 4))[..., None]
COC = [(x, z) for x in (-22.4, -13.4) for z in (-3., 2.4, 7.8, 13.2)]
for x, z in COC: q = np.hypot(XX - x, ZZ - z); san = np.where((q < 3)[..., None], san * (1 - .26 * np.exp(-np.clip(q - .5, 0, 9) / .35))[..., None], san); s_ = (q > .8) & (q < 1.7) & (n1 > .3); san[s_] *= 1.05
CAYV = [(-32.4, -6.8, 0., 'ho_duong_g'), (-20.0, 30.0, 0., 'ho_duong_g'), (33.2, 26.6, 0., 'ho_duong_g'), (-25.6, -26.6, T1, 'ho_duong')]
LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((244, 190, 50), (222, 150, 30), (252, 214, 96)) for w, h in ((3, 2), (2, 3), (2, 2))]
nen = YS(san)
for x, z, y, _k in CAYV:
    if y == 0:
        for _ in range(150): X, Y = px(x + rng.normal(.8, 3.0), z + 1.0 + rng.normal(0, 1.9)); nen.paste(LAV[rng.integers(9)], (X, Y))
nen.save(OUT + 'nen.png')

# ======================== thềm trên, dốc đông ========================
def mat_ngang(m, x0, x1, z0, z1, y, f, buoc=22.):                                          # mặt phẳng ngang chia mảnh, vẽ bằng hàm f(X, Z)
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); n = max(1, math.ceil((x1 - x0) / buoc)); e = np.linspace(0, ww, n + 1).round().astype(int)
    for a, b in zip(e, e[1:]): _qa(m, YS(t[:, a:b]), (x0 + a * U, y, z0), (x0 + b * U, y, z0), (x0 + b * U, y, z1), (x0 + a * U, y, z1), (0, 1, 0))


def ve_them(X, Z):
    a, n0_, n1_ = dat_do(X, Z, THEM_, 8, 3.2); k = lat_vuong(X, Z, KEM_, 1.5, 9, .05, .82); s = (np.abs(X) < BW + .3) & (Z > -19.6); a[s] = k[s]
    d_ = np.minimum(np.minimum(ZT1 - Z, X + 36), Z + 31.4); a *= (1 - .24 * np.exp(-np.clip(d_, 0, 9) / .8))[..., None]; lm = np.clip(1.3 - gan_duong(X, Z, [(0, -15.6), (31, -15.6)]) / 2.2 + .22 * np.round(n1_ * 2) / 2, 0, 1); a = np.where((s | (lm <= 0))[..., None], a, tron_(a, CAT * 1.03, np.round(lm * 4) / 4 * .42))
    q = np.hypot(np.maximum(np.abs(X) - 15.2, 0), np.maximum(-31.2 - Z, np.maximum(Z + 20.4, 0))); a *= (1 - .26 * np.exp(-q / .5) * (q < 4))[..., None]; im = YS(a); x0, z0 = X[0, 0], Z[0, 0]
    for x, z, y, _k in CAYV:
        if y:
            for _ in range(170): im.paste(LAV[rng.integers(9)], (round((x + rng.normal(.8, 2.6) - x0) / U), round((z + 1. + rng.normal(0, 1.9) - z0) / U)))
    return np.array(im)[..., :3].astype(float)


m = M(at2); mat_ngang(m, -37., XR0, ZT1, -34., T1, ve_them)
def ve_doc(X, Z):                                                                         # đường đá lát trên dốc, hai mép lở ra đất đỏ
    a, n0_, n1_ = dat_do(X, Z, THEM_, 9, 3.2); k = lat_vuong(X, Z, KEM_, 1.3, 12, .06, .80); s = np.abs(X - 34.5) < 2.7 + .35 * np.round(n1_ * 1.5) / 1.5; a[s] = k[s]; a *= (1 - .22 * np.exp(-np.clip(np.minimum(X - XR0, XR1 - X), 0, 9) / .6) * ((Z > ZR0) | (X > 36)))[..., None]; return a
mat_ngang(m, XR0, XR1 + .6, ZR0, -36., T1, ve_doc)
L_D = math.hypot(ZR1 - ZR0, T1); hh, ww = round((ZR1 - ZR0) / U), round((XR1 + .6 - XR0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = YS(ve_doc((XR0 + (u + .5) * U).astype(np.float32), (ZR0 + (v + .5) * U).astype(np.float32))); nn = np.array((0, ZR1 - ZR0, T1)) / L_D
_qa(m, t, (XR0, .02, ZR1), (XR1 + .6, .02, ZR1), (XR1 + .6, T1, ZR0), (XR0, T1, ZR0), tuple(nn))
hh, ww = round(14 / U), round((XR1 + .6 - XR0) / U); v, u = np.mgrid[0:hh, 0:ww]; Xq, Zq = (XR0 + (u + .5) * U).astype(np.float32), (-50 + (v + .5) * U).astype(np.float32); t, _a, _b = dat_do(Xq, Zq, (196., 104, 78), 17, 2.0); q = np.kron(np.random.default_rng(9).uniform(-.7, .7, (hh // 4 + 1, ww // 4 + 1)), np.ones((4, 4)))[:hh, :ww]; k = np.clip((-36.5 + q - Zq) / 9, 0, 1)[..., None]; g_ = lum(t); nut_ = g_ < .86 * nd.median_filter(g_[::4, ::4], 5).repeat(4, 0).repeat(4, 1)[:hh, :ww]; t = t * (1 - .52 * np.round(k * 5) / 5); t[nut_ & (Zq < -37.5)] = (255, 158, 56); _qa(m, YS(t), (XR0, T1, -36), (XR1 + .6, T1, -36), (XR1 + .6, 10.5, -50), (XR0, 10.5, -50), (0, .9, .44))      # đường leo tiếp lên Biển Lửa
MH['mat_them'] = m

# ======================== vách núi ========================
VT = [van_da(ap('vach_2')), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (120., 52, 52), (194., 90, 68), (230., 142, 102))]; DINH = (212., 124, 90); V_ = Vach(VT, DINH, 21); vr = np.random.default_rng(31)
def hang(m, ds, buoc, r, cao, y0=0., lech=.35, bo=lambda x, z: False, dao=(.80, 1.14), phu=True):
    """một hàng cột đá theo đường gấp khúc; cao(x, z) trả về chiều cao đỉnh (tính từ y = 0)"""
    for (a, b), (c, e) in zip(ds, ds[1:]):
        L = math.hypot(c - a, e - b); n = max(1, round(L / buoc))
        for i in range(n):
            t = (i + .5) / n; x, z = a + (c - a) * t + vr.uniform(-lech, lech), b + (e - b) * t + vr.uniform(-lech, lech)
            if bo(x, z): continue
            h = cao(x, z) * vr.uniform(*dao) - y0
            if h > .3: V_.cot(m, x, z, r * vr.uniform(.82, 1.2), h, y0, phu)


# vách mặt nam của thềm: tường phẳng phía sau, cột đá phía trước, trừ bậc thang và chân dốc
m = M(at)
for e0, e1 in ((-38.6, -BW - .9), (BW + .9, XR0 + .3)): _qa(m, lat2(VT[0], 256, 160).crop((0, 20, 256, 116)), (e0, 0, ZT1 - .1), (e1, 0, ZT1 - .1), (e1, T1, ZT1 - .1), (e0, T1, ZT1 - .1), (0, 0, 1))
for a, b in ((-38.4, -BW - 1.7), (BW + 1.7, XR0 - .2)):
    hang(m, [(a, -11.75), (b, -11.75)], 1.55, 1.0, lambda x, z: 4.25, 0, .2, dao=(.86, 1.13), phu=False); hang(m, [(a + .8, -11.0), (b - .4, -11.0)], 2.3, .72, lambda x, z: 2.7, 0, .3, dao=(.5, 1.2), phu=False)
hang(m, [(XR0 - .1, -11.2), (XR0 - .1, 11.4)], 1.35, .70, lambda x, z: float(DOC_Y(z)) + .6, 0, .10, dao=(.92, 1.12), phu=False)     # mép tây dốc đông
MH['vach_them'] = m
m = M(at)                                                                                  # vách bắc sau nhà phái, chừa đường lên Biển Lửa
hang(m, [(-52, -34.2), (29.6, -34.2)], 2.5, 1.65, lambda x, z: 12.5 if abs(x) > 15 else 11.0, 2.); hang(m, [(-54, -37.2), (28.4, -37.2)], 2.9, 1.9, lambda x, z: 15.0, 2.)
hang(m, [(30.2, -36), (29.8, -50)], 2.4, 1.5, lambda x, z: 13.5, 2.); hang(m, [(39.4, -36), (39.8, -50)], 2.4, 1.6, lambda x, z: 14., 2.); hang(m, [(30, -52), (40, -52)], 2.6, 1.7, lambda x, z: 15.5, 6.); hang(m, [(42.6, -35.6), (43.4, -52)], 2.6, 1.9, lambda x, z: 16., 0.); hang(m, [(46.6, -36.4), (47.4, -52)], 3.0, 2.1, lambda x, z: 18., 0.)
MH['vach_bac'] = m
loi = lambda x, z: 13.4 < z < 23.4                                                          # cửa tây
def cao_tay(x, z): d = max(0., -38. - x); c = 7.4 + d * .62 - max(0, z + 6) * .10; return min(c, 1.0 + max(0., z - 23.0) * .56) if z > 18 else c + (3.4 if z < -12 else 0)
def cao_dong(x, z): d = max(0., x - 38.); c = 6.8 + d * .62 - max(0, z + 6) * .11; return min(c, 1.4 + max(0., z - 24) * .5) if z > 24 else c + (3.6 if z < -12 else 0)
m = M(at)
for i, x in enumerate((-39.3, -41.9, -44.9, -48.2, -51.8)): hang(m, [(x, -34), (x, 14.4)], 2.2 + .25 * i, 1.45 + .15 * i, cao_tay, 0, .45, loi, (.52, 1.22)); hang(m, [(x, 23.6), (x, 35)], 2.2 + .25 * i, 1.35 + .12 * i, cao_tay, 0, .4, loi)
hang(m, [(-37.4, -31), (-37.2, -13)], 2.2, 1.35, cao_tay, 0, .25); MH['vach_tay'] = m
m = M(at)
for i, x in enumerate((39.4, 42.0, 45.0, 48.3, 51.8)): hang(m, [(x, -35), (x, 36)], 2.2 + .25 * i, 1.45 + .15 * i, cao_dong, 0, .4, dao=(.52, 1.22))
MH['vach_dong'] = m
m = M(at)                                                                                  # đá thấp phía nam: thấp ở gần sân, cao dần ra xa
cao_nam = lambda x, z: 1.0 + max(0., z - 32.4) * .46 + max(0., abs(x) - 24) * .05
hang(m, [(-37.6, 26.0), (-32.0, 31.6), (-12, 32.9), (12, 32.9), (32, 31.8), (37.8, 26.4)], 2.5, 1.15, cao_nam, 0, .4)
for z, b, r in ((35.2, 3.0, 1.5), (38.4, 3.3, 1.75), (42.0, 3.6, 1.95), (45.6, 4.0, 2.1)): hang(m, [(-50, z), (50, z)], b, r, cao_nam, 0, .6)
MH['vach_nam'] = m
for k, r, h, sd in (('da_nho', .62, .62, 3), ('da_nho_b', .44, .42, 4), ('da_vua', .95, 1.15, 5)):
    m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h, 0, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55, 0, False); MH[k] = m

# ======================== bậc thang ========================
def xien(m, x0, x1, za, ya, zb, yb, h, mat, tren, duoi=0.):                                # khối dốc: mặt trên chạy từ (za, ya + h) lên (zb, yb + h), đáy ở y = duoi
    n = max(1, round((za - zb) / 2.2)); Z = np.linspace(za, zb, n + 1); Y = np.linspace(ya, yb, n + 1); no = np.array((0, za - zb, yb - ya)); no = tuple(no / np.linalg.norm(no))
    for p, q, a, b in zip(Z, Z[1:], Y, Y[1:]):
        w = (p - q) / U; _qa(m, lat2(tren, (x1 - x0) / U, w), (x0, a + h, p), (x1, a + h, p), (x1, b + h, q), (x0, b + h, q), no)
        for s, x in ((1, x1), (-1, x0)):
            t = lat2(mat, w, (b + h - duoi) * .839 / U); Q = [(x, duoi, p), (x, duoi, q), (x, b + h, q), (x, a + h, p)]; tx, ty = m.at.patch(t); H = t.height - .02; k = lambda y: ty + H - (y - duoi) / (b + h - duoi) * H; uv = [(tx + .02, k(duoi)), (tx + t.width - .02, k(duoi)), (tx + t.width - .02, k(b + h)), (tx + .02, k(a + h))]
            if s < 0: Q = [Q[1], Q[0], Q[3], Q[2]]; uv = [uv[1], uv[0], uv[3], uv[2]]
            _quad_dinh(m, Q, uv, [(s, 0, 0)] * 4)
    _qa(m, lat2(mat, (x1 - x0) / U, (ya + h - duoi) * .839 / U), (x0, duoi, za), (x1, duoi, za), (x1, ya + h, za), (x0, ya + h, za), (0, 0, 1))


m = M(at); thang(m, 2 * BW, T1, ZB - ZT1, 0, ZB); thang(m, 2 * 4.6, TN - T1, 1.5, T1, -18.9)
for e in (-1, 1):
    a, b = sorted((e * BW, e * (BW + .8))); xien(m, a, b, ZB, 0, ZT1, T1, .42, GKEM, DKB); xien(m, a - .08, b + .08, ZB + .06, 0, ZT1, T1, .56, DKN, DKN, 0) if False else None
    xien(m, a - .07, b + .07, ZB - .1, .30, ZT1, T1 + .26, .26, DKB, DKN, .0) if False else None
    c = (a + b) / 2
    for z, y in ((ZB + .3, 0), (ZT1 - .35, T1)): hop6(m, c - .5, c + .5, y, y + 1.5, z + .5, z - .5, GKEM, DKB); hop6(m, c - .6, c + .6, y, y + .22, z + .6, z - .6, DKT, DKB); hop6(m, c - .58, c + .58, y + 1.5, y + 1.7, z + .58, z - .58, DKN); tien(m, [(.3, y + 1.7), (.36, y + 1.92), (.2, y + 2.14), (.28, y + 2.3), (0, y + 2.66)], VANG, 9, 44, c, z)
    for z in np.linspace(ZB - 1.9, ZT1 + 1.7, 3): y = T1 * (ZB - z) / (ZB - ZT1); hop6(m, c - .34, c + .34, y, y + 1.0, z + .3, z - .3, DKB, DKN); hop6(m, c - .4, c + .4, y + 1.0, y + 1.14, z + .36, z - .36, DKN)
MH['bac_da'] = m

# ======================== nhà phái ========================
XB, ZT, ZS, HC = 14.0, -21.8, -30.6, 7.0; YC = TN + HC; CGI = [-13.6, -9.7, -5.8, 5.8, 9.7, 13.6]
m = M(at2); mat_ngang(m, -15.2, 15.2, -20.4, -31.2, TN, lambda X, Z: np.where(((np.abs(X) < XB) & (Z < ZT + .5))[..., None], lat_vuong(X, Z, (178., 108, 78), 1.2, 31, .05, .74), lat_vuong(X, Z, (244., 216, 172), 1.3, 21))); MH['san_nha'] = m
m = M(at)
for a, b in ((-15.2, -4.6), (4.6, 15.2)): hop6(m, a, b, T1, TN - .02, -20.4, -20.7, GKEM, DKB); hop6(m, a, b, TN - .14, TN + .04, -20.32, -20.72, DKN)
for e in (-1, 1): i0 = len(m.v); hop6(m, -5.4, 5.4, T1, TN - .02, 0, -.3, GKEM, DKB); hop6(m, -5.4, 5.4, TN - .14, TN + .04, .08, -.32, DKN); xoay_m(m, 90 * e, e * 15.2, -25.8, i0)
w = 2 * XB / 6
for i in range(6): a = -XB + w * i; _qa(m, VACH, (a, TN, ZS), (a + w, TN, ZS), (a + w, YC, ZS), (a, YC, ZS), (0, 0, 1)); hop6(m, a - .16, a + .16, TN, YC, ZS + .2, ZS, SON)
hop6(m, -XB - .2, XB + .2, TN, YC, ZS - .02, ZS - .5, GACH, DKB)
for e in (-1, 1):                                                                          # hai vách bên
    i0 = len(m.v); L = ZT - ZS
    for j in range(2): a = -L / 2 + L / 2 * j; _qa(m, VACH, (a, TN, .16), (a + L / 2, TN, .16), (a + L / 2, YC, .16), (a, YC, .16), (0, 0, 1))
    hop6(m, -L / 2, L / 2, TN, YC, .14, -.24, GACH, DKB); xoay_m(m, -90 * e, e * XB, (ZT + ZS) / 2, i0)
for x in CGI: cot_dien(m, x, ZT, TN, YC)
hop6(m, -XB - .5, XB + .5, YC - .62, YC - .1, ZT + .24, ZT - .24, SON_N); hop6(m, -XB - .5, XB + .5, YC - .7, YC - .6, ZT + .28, ZT - .28, VANG); hop6(m, -XB - .7, XB + .7, YC - .1, YC + .42, ZT + .34, ZT - .34, SON_T); hop6(m, -XB - .72, XB + .72, YC + .1, YC + .2, ZT + .38, ZT + .3, VANG)
for x in np.arange(-13.6, 13.7, 1.6): hop6(m, x - .15, x + .15, YC + .02, YC + .36, ZT + 1.2, ZT + .3, SON); hop6(m, x - .17, x + .17, YC, YC + .38, ZT + 1.26, ZT + 1.18, VANG)
for e in (-1, 1): hop6(m, *sorted((e * XB - .24, e * XB + .24)), YC - .1, YC + .42, ZT - .3, ZS - .4, SON_T)
i0 = len(m.v); zr = ZT - .30; hh = .95; W_R = 10.8 / 6                                     # rèm kem viền đỏ ở gian giữa
for j in range(6): a = -5.4 + W_R * j; _qa(m, RN, (a, YC - .62 - hh, zr), (a + W_R, YC - .62 - hh, zr), (a + W_R, YC - .62, zr), (a, YC - .62, zr), (0, 0, 1)); _qa(m, ImageOps.mirror(RN), (a + W_R, YC - .62 - hh, zr - .04), (a, YC - .62 - hh, zr - .04), (a, YC - .62, zr - .04), (a + W_R, YC - .62, zr - .04), (0, 0, -1))
vai_rung(m, i0, lambda p: .10 * max(0, YC - .62 - p[1]) / hh)
for e in (-1, 1):
    i0 = len(m.v); h = 78 * U * DOC * .9; dun_khoi(m, RD, .1, e * 5.05, YC - .66 - h, ZT - .2, .9, sau=True); vai_rung(m, i0, lambda p: .10 * max(0, YC - .66 - p[1]) / h)
    co_vai(m, e * 7.75, YC - .74, ZT + .12, .56, .14, True, 7, CPH); hop6(m, e * 7.75 - 1., e * 7.75 + 1., YC - .82, YC - .7, ZT + .2, ZT + .02, VANG); den_treo(m, e * 12.75, YC - .7, ZT + .1, .36, .06, .05, DENG)
lan_can_da(m, -15.0, -5.2, TN, -20.7); lan_can_da(m, 5.2, 15.0, TN, -20.7)
hop6(m, -4.9, 4.9, TN + .02, TN + .06, -22.7, -26.2, phang((112, 22, 34))); _qa(m, tham_dai(9.8, 3.5), (-4.9, TN + .08, -22.7), (4.9, TN + .08, -22.7), (4.9, TN + .08, -26.2), (-4.9, TN + .08, -26.2), (0, 1, 0))
hop6(m, -2.9, 2.9, TN, TN + .3, -26.4, -30.4, GKEM, phang((160, 40, 44))); hop6(m, -2.96, 2.96, TN + .2, TN + .32, -26.34, -26.5, VANG)                                       # bục ghế đoàn trưởng
# giá treo vòng vàng: ai qua Biển Lửa thì được treo một vòng; hai chốt cuối còn trống
KV = ap('ke_vong'); GV = KV.crop((70, 26, 87, 50)); GV = toi(GV.crop(GV.getbbox()), (1.65, 1.5, 1.2)); kx, kz = -11.3, -28.9; print('vong', GV.size); ky = TN
for e in (-1, 1): hop6(m, kx + e * 2.15 - .13, kx + e * 2.15 + .13, ky, ky + 2.75, kz + .13, kz - .13, SON); hop6(m, kx + e * 2.15 - .18, kx + e * 2.15 + .18, ky, ky + .16, kz + .5, kz - .5, SON_T); hop6(m, kx + e * 2.15 - .18, kx + e * 2.15 + .18, ky + 2.75, ky + 2.92, kz + .18, kz - .18, VANG)
hop6(m, kx - 2.05, kx + 2.05, ky + .24, ky + 2.6, kz + .02, kz - .10, phang((120, 52, 46))); hop6(m, kx - 2.2, kx + 2.2, ky + 2.48, ky + 2.66, kz + .12, kz - .12, SON_N, SON_N)
for r in range(2):
    y = ky + 1.36 + 1.12 * r; hop6(m, kx - 2.1, kx + 2.1, y - .02, y + .08, kz + .16, kz, SON_T)
    for i in range(5):
        x = kx - 1.6 + .8 * i; hop6(m, x - .05, x + .05, y - .16, y - .04, kz + .30, kz, VANG)
        if (r, i) not in ((0, 3), (0, 4)): dun_khoi(m, GV, .08, x, y - .02 - GV.height * U * DOC * .92, kz + .24, .92)
# bên phải: vò rượu, bàn nhỏ
def dat_nung(im):                                                                          # chỉnh tông thân vò sang nâu đất nung, giữ nguyên vải và giấy đỏ
    a = np.array(im).astype(float); L = lum(a)[..., None]; do = (a[..., 0] > 1.9 * a[..., 1]) & (a[..., 0] > 96); k = np.clip(L / 62., .22, 1.9); b = np.array((158., 104, 64)) * k; a[..., :3] = np.where(do[..., None], a[..., :3] * np.array((.92, .8, .8)), b); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
RUOU = tach(ap('ruou')); print('ruou', [t.size for t in RUOU]); RUOU = [dat_nung(q) for q in RUOU]; VOR = RUOU[0]
for x, z, tl in ((8.6, -29.3, .78), (10.6, -29.5, .84), (12.4, -29.2, .74), (9.6, -28.2, .66)): dun_khoi(m, VOR, .9 * tl, x, TN + .02, z + .4, tl * .62, sau=True)
MH['nha_phai'] = m
m = M(at); ZM = (ZT + ZS) / 2 + .1; ye = YC + .72; Y2 = mai_lon(m, -17.4, 17.4, ZM, 6.2, ye, 4.9, (4.4, 4.4), 1.45, kt=1.4); PN = toi(ap_('phuong_noc'), (1.62, 1.46, 1.02)); print('phuong noc', PN.size); dun_khoi(m, PN, .42, 0, Y2 + .30, ZM + .21, .80, sau=True)
for e in (-1, 1): dau_noc(m, Y2 + .4, ZM, e * 7.6)
MH['mai_nha'] = m
GH = ap_('ghe'); a_ = np.array(GH); g_ = (np.ptp(a_[..., :3].astype(int), axis=2) < 22) & (np.arange(a_.shape[0])[:, None] > a_.shape[0] * .8); a_[g_] = 0; GH = Image.fromarray(a_); GH = GH.crop(GH.getbbox()); print('ghe', GH.size)      # bỏ vệt bóng xám dưới chân
m = M(at); tl = .60; gw, gh = GH.size; r_ = lambda y: (gh - y) * U * DOC * tl; X_ = lambda c: (c - gw / 2) * U * tl
dun_khoi(m, GH.crop((0, 0, gw, 74)), .4, 0, r_(74), -.5, tl, sau=True); dun_khoi(m, GH.crop((0, 66, gw, gh)), 1.35, 0, 0, .55, tl)
for c0, c1 in ((0, 18), (gw - 18, gw)): dun_khoi(m, GH.crop((c0, 52, c1, 72)), 1.2, X_((c0 + c1) / 2), r_(72), .62, tl)
MH['ghe_truong'] = m
def ban_go(k, w, d, h, mau=GO_X):
    m = M(at); hop6(m, -w / 2, w / 2, h - .16, h, d / 2, -d / 2, mau, VAN_S); hop6(m, -w / 2 + .15, w / 2 - .15, h - .34, h - .16, d / 2 - .1, -d / 2 + .1, GO_T)
    for x in (-w / 2 + .3, w / 2 - .3):
        for z in (d / 2 - .22, -d / 2 + .22): hop6(m, x - .11, x + .11, 0, h - .2, z + .11, z - .11, GO_S)
    MH[k] = m; return m
m = ban_go('ban_dai', 7.0, 1.5, 1.0); CHB, CHD = RUOU[1], RUOU[2]
for x, z, t, tl in ((-2.6, .0, VOR, .30), (-1.7, .3, CHB, .20), (1.8, .25, CHB, .20), (2.7, -.05, VOR, .28)): dun_khoi(m, t, .3, x, 1.0, z + .15, tl, sau=True)
_b = ab('ban_tra'); GIAY = _b.crop((175, 0, 222, 80)); GIAY = GIAY.crop(GIAY.getbbox()); dun_khoi(m, GIAY, .1, .1, 1.0, .2, .42, sau=True)
m = M(at); hop6(m, -1.5, 1.5, .5, .64, .42, -.42, GO_X, VAN_S)
for s in (-1, 1): hop6(m, s * 1.15 - .12, s * 1.15 + .12, 0, .5, .34, -.34, GO_S)
MH['ghe_dai'] = m

# ======================== đài đấu ========================
DX0, DX1, DZ0, DZ1, HD_ = 9.4, 25.4, -1.6, 11.0, 1.3; CXD, CZD = (DX0 + DX1) / 2, (DZ0 + DZ1) / 2
PS = ap_('phuong_san'); PS = PS.resize((round(PS.width * 1.62), round(PS.height * 1.62)), Image.LANCZOS); a_ = np.array(PS); a_[..., 3] = np.where(a_[..., 3] > 120, 255, 0); PS = Image.fromarray(a_)
def ve_dai(X, Z):
    q = np.minimum(np.minimum(X - DX0, DX1 - X), np.minimum(Z - DZ0, DZ1 - Z)); a = lat_vuong(X, Z, (204., 88, 66), 1.4, 41, .05, .78); k = lat_vuong(X, Z, (242., 214, 170), 1.0, 43, .04, .82); a[q < 1.1] = k[q < 1.1]
    for r0, r1 in ((1.1, 1.24), (1.66, 1.76)): s = (q > r0) & (q < r1); a[s] = (236, 186, 92)
    s = (q > 1.76) & (q < 2.0); a[s] *= .84; h, w = X.shape; u = np.abs(X - CXD) - (DX1 - DX0) / 2 + 2.9; v = np.abs(Z - CZD) - (DZ1 - DZ0) / 2 + 2.9       # góc hoa văn vuông
    s = ((np.abs(u) < .09) & (v > -.1) & (v < .75)) | ((np.abs(v) < .09) & (u > -.1) & (u < .75)); a[s] = (228, 172, 86)
    im = YS(a); g = np.array(PS).astype(float); L = lum(g)[..., None] / 150.; g[..., :3] = np.array((244., 196, 104)) * np.clip(.52 + .5 * L, .5, 1.12); g = Image.fromarray(g.clip(0, 255).astype(np.uint8)); im.paste(g, ((w - g.width) // 2, (h - g.height) // 2), g); return np.array(im)[..., :3].astype(float)
m = M(at2); mat_ngang(m, DX0, DX1, DZ1, DZ0, HD_, ve_dai); MH['san_dai'] = m
m = M(at)
for a, b in ((DX0, 14.8), (20., DX1)): hop6(m, a, b, 0, HD_ - .02, DZ1, DZ1 - .3, GKEM, DKB); hop6(m, a, b, 0, .24, DZ1 + .14, DZ1 - .1, DKT, DKB); hop6(m, a, b, HD_ - .2, HD_ + .04, DZ1 + .12, DZ1 - .3, DKN)
for a, b, z in ((DX0, 14.8, DZ1), (20., DX1, DZ1)): k_ = max(1, round((b - a) / 1.9)); d = (b - a) / k_; [hop6(m, a + d * (j + .14), a + d * (j + .86), .36, HD_ - .3, z + .06, z - .02, DDO, DKN) for j in range(k_)]
hop6(m, DX0, DX1, 0, HD_ - .02, DZ0 + .3, DZ0, GKEM, DKB); hop6(m, DX0, DX1, HD_ - .2, HD_ + .04, DZ0 + .3, DZ0 - .12, DKN)
for e, x, zs in ((-1, DX0, ((DZ0, DZ1),)), (1, DX1, ((DZ0, DZ1),))):
    for z0, z1 in zs:
        i0 = len(m.v); L = z1 - z0; hop6(m, -L / 2, L / 2, 0, HD_ - .02, 0, -.3, GKEM, DKB); hop6(m, -L / 2, L / 2, 0, .24, .14, -.1, DKT, DKB); hop6(m, -L / 2, L / 2, HD_ - .2, HD_ + .04, .12, -.3, DKN); k_ = max(1, round(L / 1.9)); d = L / k_
        for j in range(k_): hop6(m, -L / 2 + d * (j + .14), -L / 2 + d * (j + .86), .36, HD_ - .3, .06, -.02, DDO, DKN)
        xoay_m(m, 90 * e, x, (z0 + z1) / 2, i0)
thang(m, 5.2, HD_, 2.6, 0, 13.6, 17.4)                                                      # sàn đấu chỉ một lối lên phía trước (lời anh 22/12/2026)
for a, b in ((14.2, 14.8), (20., 20.6)): xien(m, a, b, 13.5, 0, 11., HD_, .2, GKEM, DKN)
def tru_dai(x, z, lua=False): hop6(m, x - .42, x + .42, HD_ - .02, HD_ + 1.15, z + .42, z - .42, DKB, DKN); hop6(m, x - .52, x + .52, HD_ + 1.15, HD_ + 1.34, z + .52, z - .52, DKN); hop6(m, x - .44, x + .44, HD_ + .5, HD_ + .68, z + .44, z - .44, DDO); tien(m, [(.26, HD_ + 1.34), (.34, HD_ + 1.56), (.18, HD_ + 1.8), (.26, HD_ + 1.96), (0, HD_ + 2.34)], VANG, 9, 44, x, z)
for x in (DX0 + .5, DX1 - .5):
    for z in (DZ0 + .5, DZ1 - .5): tru_dai(x, z)
for x, z in ((14.4, DZ1 - .5), (20.4, DZ1 - .5)): tru_dai(x, z)
_dv = DAY.convert('RGBA').resize((128, 12), Image.BOX); _tb = Image.new('RGBA', _dv.size, tuple(int(v) for v in np.array(_dv).reshape(-1, 4).mean(0)[:3]) + (255,)); DAY_D = Image.blend(_dv, _tb, .55)      # vân dây dịu, đúng cỡ điểm ảnh: khỏi lấp lánh khi đi
def xich_(A, B):
    A, B = np.array(A, float), np.array(B, float); ong(m, [A + (B - A) * t - np.array((0, .28 * 4 * t * (1 - t), 0)) for t in np.linspace(0, 1, 7)], [.085] * 7, DAY_D, 6)
y_ = HD_ + .95
for A, B in (((DX0 + .9, DZ1 - .5), (14., DZ1 - .5)), ((20.8, DZ1 - .5), (DX1 - .9, DZ1 - .5)), ((DX0 + .9, DZ0 + .5), (DX1 - .9, DZ0 + .5)), ((DX1 - .5, DZ0 + .9), (DX1 - .5, DZ1 - .9)), ((DX0 + .5, DZ0 + .9), (DX0 + .5, DZ1 - .9))):
    L = math.hypot(B[0] - A[0], B[1] - A[1]); n = max(1, round(L / 4.2)); ps = [np.array((A[0] + (B[0] - A[0]) * i / n, 0, A[1] + (B[1] - A[1]) * i / n)) for i in range(n + 1)]
    for p in ps[1:-1]: hop6(m, p[0] - .13, p[0] + .13, HD_, HD_ + 1.1, p[2] + .13, p[2] - .13, SON); hop6(m, p[0] - .17, p[0] + .17, HD_ + 1.1, HD_ + 1.24, p[2] + .17, p[2] - .17, VANG)
    for p, q in zip(ps, ps[1:]): xich_((p[0], y_, p[2]), (q[0], y_, q[2]))
MH['dai_dau'] = m

# ======================== đồ sân tập ========================
GC = ap('go_coc').resize((64, 80), Image.LANCZOS); GC2 = Image.fromarray(np.roll(np.array(GC), 26, 1)); TRG = phang((214, 170, 118))
for k, im, h, r in (('coc_a', GC, 3.3, .44), ('coc_b', GC2, 3.0, .46)):                    # cọc gỗ tập chém, quấn dây thừng
    m = M(at); tien(m, [(.86, 0), (.80, .16), (.56, .22)], VT[0].crop((60, 60, 220, 100)), 10, 150); tien(m, [(r, .12), (r, h - .06), (r - .07, h)], im, 12, 63); dia(m, r - .06, h - .01, TRG, 12); dia(m, r * .55, h, phang((186, 138, 92)), 10); MH[k] = m
DAO_ = tach(a8_('dai_dao'), 40); m = M(at)                                                  # giá đại đao
for e in (-1, 1): hop6(m, e * 1.75 - .11, e * 1.75 + .11, 0, 2.3, .11, -.11, SON); hop6(m, e * 1.75 - .14, e * 1.75 + .14, 0, .14, .66, -.66, SON_T); hop6(m, e * 1.75 - .15, e * 1.75 + .15, 2.3, 2.44, .15, -.15, VANG)
for y in (.62, 1.86): hop6(m, -1.85, 1.85, y, y + .15, .07, -.07, SON_N)
hop6(m, -1.7, 1.7, .10, .22, .5, .1, GO_X, VAN_S)
for i, t in enumerate(DAO_): i0 = len(m.v); dun_khoi(m, t, .07, 0, 0, 0, .56); x = -1.2 + .8 * i; m.v[i0:] = [np.array((p[0] + x, .24 + p[1], .42 - .10 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_dao'] = m
# đá mài: bánh đá quay trong khung gỗ, nửa dưới chìm trong máng nước; lưỡi đao nằm ngang trên vành
RM, YM = .56, .43; m = M(at); DAM = Image.fromarray((lambda a: np.dstack([a, np.full(a.shape[:2], 255)]))((np.array((158., 156, 156)) * (1 + .10 * np.kron(np.random.default_rng(2).standard_normal((24, 80)), np.ones((2, 2)))[..., None])).clip(0, 255)).astype(np.uint8))
i0 = len(m.v); tien(m, [(RM, -.17), (RM, .17)], DAM, 18, 120); dia(m, RM, .17, DAM, 18); dia(m, .13, .19, GO_S, 8)
for a in range(3): t = math.radians(120 * a + 20); hop6(m, math.sin(t) * .36 - .06, math.sin(t) * .36 + .06, .17, .185, math.cos(t) * .36 + .06, math.cos(t) * .36 - .06, phang((112, 110, 114)))      # vết sứt trên mặt đá để thấy bánh quay
m.v[i0:] = [np.array((p[0], -p[2], p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], -n[2], n[1]) for n in m.n[i0:]]; MH['banh_mai'] = m
m = M(at)
for z in (.34, -.34):
    hop6(m, -.95, .95, .0, .34, z + .07, z - .07, GO_S, GO_X); hop6(m, -.10, .10, .34, YM + .14, z + .08, z - .08, GO_X, GO_S)
for x in (-.9, .9): hop6(m, x - .07, x + .07, 0, .34, .30, -.30, GO_S, GO_X)
hop6(m, -.82, .82, .02, .20, .27, -.27, phang((96, 140, 168)), phang((120, 168, 194))); thanh(m, (0, YM, -.44), (0, YM, .46), .09, .09, CHI); MH['khung_mai'] = m
# bàn đá, ghế đá, vò rượu
m = M(at); tien(m, [(.62, 0), (.56, .12), (.34, .22), (.32, .62), (.52, .74)], GKEM, 14, 120); tien(m, [(1.45, .74), (1.5, .78), (1.5, .92), (1.44, .96)], DKB, 22, 200); dia(m, 1.45, .96, DKN, 22)
for x, z, t, tl in ((-.35, -.1, VOR, .46), (.55, .35, CHB, .26), (-.95, .5, CHB, .22)): dun_khoi(m, t, .36, x, .96, z + .15, tl, sau=True)
MH['ban_da'] = m; m = M(at); tien(m, [(.46, 0), (.56, .10), (.58, .40), (.54, .60), (.48, .66)], gach(160, 40, (206, 172, 132), 9, 28, 6), 14, 110); dia(m, .49, .66, DKB, 14); MH['ghe_da'] = m
m = M(at)
for x, z, tl in ((-.75, 0, .72), (.6, .1, .66), (0, .85, .56)): dun_khoi(m, VOR, .9 * tl, x, 0, z + .35, tl * .68, sau=True)
MH['vo_ruou'] = m
# trống lớn: mặt da vẽ phượng hoàng nhìn ra sân
MTR = ap_('mat_trong'); m = M(at); RT = 1.75; _d = np.array(phang((176, 48, 42))).astype(float)
for r0, r1 in ((6, 12), (50, 56)): _d[r0:r1, ::8] = (232, 190, 96, 255); _d[r0:r1, 1::8] = (232, 190, 96, 255)
DOT = Image.fromarray(_d.astype(np.uint8)); i0 = len(m.v); tien(m, [(RT * .90, -.95), (RT * 1.02, -.5), (RT * 1.06, 0), (RT * 1.02, .5), (RT * .90, .95)], DOT, 26, 127); tien(m, [(RT * .93, .78), (RT * .97, .96), (RT * .88, 1.0)], VANG, 26, 60); tien(m, [(RT * .88, -1.0), (RT * .97, -.96), (RT * .93, -.78)], VANG, 26, 60); dia(m, RT * .92, .97, phang((238, 216, 176)), 24)
m.v[i0:] = [np.array((p[0], 2.75 - p[2], p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], -n[2], n[1]) for n in m.n[i0:]]
s = 2 * RT * .92 / (MTR.width * U); w2 = MTR.width * U * s / 2; _qa(m, MTR, (-w2, 2.75 - w2, 1.02), (w2, 2.75 - w2, 1.02), (w2, 2.75 + w2, 1.02), (-w2, 2.75 + w2, 1.02), (0, 0, 1))
for x in (-1.62, 1.62):
    for z in (-.85, .85): hop6(m, x - .15, x + .15, 0, 3.3, z + .15, z - .15, SON); hop6(m, x - .19, x + .19, 3.3, 3.5, z + .19, z - .19, VANG)
    hop6(m, x - .13, x + .13, .5, .74, 1.08, -1.08, SON_N); hop6(m, x - .13, x + .13, 1.3, 1.5, .9, -.9, SON_N)
for z in (-.85, .85): hop6(m, -1.9, 1.9, .86, 1.1, z + .12, z - .12, SON_N); hop6(m, -1.9, 1.9, 0, .2, z + .22, z - .22, SON_T)
xoay_m(m, -30); MH['trong_lon'] = m
# bàn thuốc bỏng
THUOC = tach(ap('thuoc')); print('thuoc', [t.size for t in THUOC]); m = ban_go('ban_thuoc', 4.4, 1.5, 1.02); hop6(m, -2.24, 2.24, 1.02, 1.05, .78, -.78, phang((232, 224, 206)))
for i0, (x, z, t, tl) in enumerate(zip((-1.75, -.95, -.1, .75, 1.6), (.1, -.2, .2, -.15, .1), THUOC, (.44, .50, .50, .44, .50))): dun_khoi(m, t, .34, x, 1.05, z + .17, tl, sau=True)
# cổng gỗ chặn đường lên Biển Lửa
m = M(at)
for e in (-1, 1): hop6(m, e * 3.0 - .3, e * 3.0 + .3, 0, 4.4, .3, -.3, SON); hop6(m, e * 3.0 - .44, e * 3.0 + .44, 0, .5, .44, -.44, DKT, DKB); hop6(m, e * 3.0 - .36, e * 3.0 + .36, 4.4, 4.6, .36, -.36, VANG)
hop6(m, -3.7, 3.7, 3.7, 4.1, .2, -.2, SON_N); bien_lua(m, 0, 3.3, .3, 1.7, 1.15)
for y in (.75, 1.55): hop6(m, -2.7, 2.7, y, y + .2, .16, -.02, GO_S, GO_X)
thanh(m, (-2.6, .5, .1), (2.6, 2.0, .1), .14, .14, GO_X); MH['chan_lua'] = m
chau_lua('chau_nho', .7); cot_co('cot_phuong', CPH)
m = M(at); tru_kem(m, 0, 0, 2.6, .62); MH['tru_cong'] = m
khoi('da_do', CAYN[5], 10, 4, 1.35); khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_phuong_hoang_son_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
