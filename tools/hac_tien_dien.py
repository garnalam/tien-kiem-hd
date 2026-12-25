"""Bản đồ Hắc Vực 04 - Ma Cung: Tiền Điện (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/tien_dien_chot.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/hac_vuc/tien_dien/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_tien_dien.py <thu-muc-project>   ->  canh/hac_vuc/tien_dien/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Ba độ cao: sân dưới 0, sân chính 2,6, thềm điện 7,4. Nam: Tế Đàn. Bắc: Ngai Ma Vương (khóa). Góc tây nam: bậc kín Hầm Ngục (khóa)."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, moc_mai, hac_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/tien_dien/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/tien_dien/'; AIM = G + '/gen_ai/ban_do/hac_vuc/tien_dien/ai/'; aM = lambda k: Image.open(AIM + k + '.png').convert('RGBA')
rng = np.random.default_rng(1704); moc_chung.rng = rng; at2 = Atlas(4096); at3 = Atlas(4096)
W0, D0 = 136., 104.; H1, H2 = 2.6, 7.4                                                       # cao sân chính, cao thềm điện
ZK = 15.2                                                                                  # mép nam sân chính (mặt tường kè ở ZK + .75)
BN, ZN0, ZN1 = 8.5, 21.4, 15.2                                                             # bậc nam: nửa rộng, chân, đỉnh
BB_, ZB0, ZB1, XTH = 9., -17.4, -26.8, 29.                                                 # bậc bắc; nửa rộng thềm điện
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
LUA = [(-18., -12.6), (-19.4, -2.6), (-20.8, 7.4), (18., -12.6), (19.4, -2.6), (20.8, 7.4)]; GIA = [(-24.6, -11.4), (-26., -1.4), (-27.4, 8.6), (24.6, -11.4), (26., -1.4), (27.4, 8.6)]
CO_ = [(-23.4, -24.4), (-16.6, -24.4), (16.6, -24.4), (23.4, -24.4)]
def dem(ten, f):
    p = os.path.join(os.environ.get('DEM', ''), ten + '.npy')
    def g_(X, Z):
        if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(p): return np.load(p).astype(np.float32) * TRN.astype(np.float32)
        a = f(X, Z); os.environ.get('DEM') and np.save(p, a.clip(0, 255).astype(np.uint8)); return a * TRN
    return g_
XA_S = np.array((132., 116, 148)); TRN = np.array((.82, .86, .84))

# ======================== mặt đất: sân trên (z < ZK) và sân dưới chung một ảnh ========================
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 26); tren = Z < ZK; s1, m0, m1 = lat_da(X, Z, 64, (.92, 1.22), (1.2, 2.0), (131., 116, 139), .08); s2, *_ = lat_da(X, Z, 65, (.92, 1.22), (1.2, 2.0), (115., 101, 124), .14)
    diu = lambda s, k: s * (1 - k) + np.median(s.reshape(-1, 3)[::97], 0) * k; s1, s2 = diu(s1, .42), diu(s2, .28)      # khe đá dịu lại cho sân phẳng, sáng như ảnh chốt
    s1 *= (1 + .10 * nac(np.exp(-(X / 17.) ** 2 - ((Z + 1) / 17.) ** 2), 8) - .10 * nac((np.abs(X) - 20) / 14))[..., None]; k = m0 * .6 + m1 * .5
    s1 = tro_phu(s1, X, Z, .14 * (k > 1.15) + .20 * (k > 1.7)); s2 = tro_phu(s2, X, Z, .18 * (k > .95) + .22 * (k > 1.4))
    ra = np.where(tren, np.maximum(np.abs(X) - 33.2, -99), np.abs(X) - 25.4) + .75 * np.round(n1 * 2) / 2 + .5 * n0; q = nac(1 - ra / 1.7, 4)      # mép sân: tro lấn dần lên đá, không lộ viên lẻ
    s = np.where(tren[..., None], s1, s2); a = a * (1 - q[..., None]) + s * q[..., None]
    for b in [(-BN - 1.5, BN + 1.5, ZN1, ZN0, .28, .6), (-BB_ - 1.5, BB_ + 1.5, ZB1, ZB0, .34, .8), (-XTH, XTH, -48, ZB1 + .4, .42, 1.1), (-60, 60, ZK - .2, ZK + .8, .40, 1.0), (-37.4, -31.4, 14, 17.6, .4, .8), (-29.4, -28.4, 18.4, 25., .3, .5), (-46, -34.6, -20, 2, .36, 1.0), (34.6, 46, -20, 2, .36, 1.0), (-46, -5.4, 36, 40, .3, .7), (5.4, 46, 36, 40, .3, .7)] + [(x - .9, x + .9, z - .8, z + .8, .30, .5) for x, z in LUA] + [(x - 1.6, x + 1.6, z - .8, z + .8, .30, .5) for x, z in GIA]: a = bong_(a, X, Z, *b)
    for x, z in LUA: r = np.hypot(X - x, (Z - z - .3)); a = tron_(a, np.array((150., 118, 176)), nac(1 - r / 3.6) * .20)      # chân chậu lửa ám tím
    a *= (1 - .38 * nac((np.abs(X) - 42 + 1.4 * n1) / 9, 6))[..., None]; a *= (1 - .62 * nac((Z - 38.6) / 5, 6))[..., None]; return tro_phu(a, X, Z, nac((-Z - 36) / 12, 8) * .5, XA_S * .55)
r1 = round(D0 / U); TRN0, _raw = np.array((.885, .915, .905), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_mc_nen.npy')
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    yy, xx = np.mgrid[0:r1, 0:round(W0 / U)]; san = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255).astype(np.uint8); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san; moc('nen')
class _A1: n = 1.
m = M(_A1)
for za, zb, y in ((ZK, -52., H1), (52., ZK, 0.)):
    P_ = [(-68, za), (68, za), (68, zb), (-68, zb)]; _quad_dinh(m, [(x, y, z) for x, z in P_], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in P_], [(0, 1, 0)] * 4)
    for x0, x1, u in ((-110, -68, .002), (68, 110, .998)): _quad_dinh(m, [(x0, y, za), (x1, y, za), (x1, y, zb), (x0, y, zb)], [(u, (z + D0 / 2) / D0) for z in (za, za, zb, zb)], [(0, 1, 0)] * 4)
MH['mat_san'] = m
def f_them(X, Z): a, n0, n1 = lat_da(X, Z, 66, (.92, 1.22), (1.2, 2.0), (124., 109, 133), .08); a = a * .66 + np.median(a.reshape(-1, 3)[::97], 0) * .34; k = n0 * .6 + n1 * .5; a = tro_phu(a, X, Z, .16 * (k > 1.2) + .20 * (k > 1.7)); return bong_(a, X, Z, -26., 26., -46, -32., .36, 1.0)
mt = M(at2); mat_ngang(mt, -XTH, XTH, ZB1, -46., H2, dem('hac_mc_them', f_them), 40.); MH['mat_them'] = mt; moc('mat them')

# ======================== tường kè, lan can, bậc ========================
def mat_tuong(m, x0, x1, y0, y1, z0, z1, seed, vo=0, sang=1.):                             # mặt gạch quay ra nam, chân ở z0, đỉnh ở z1
    n = math.ceil((x1 - x0) / 16.); e = np.linspace(x0, x1, n + 1); h = max(4, round((y1 - y0) * .839 / U))
    for i, (a, b) in enumerate(zip(e, e[1:])): _qa(m, tuong(round((b - a) / U), h, seed + i, max(0, round(vo * (b - a) / 16)), sang), (a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), (0, (z0 - z1) / (y1 - y0), 1))
def da_mu(m, x0, x1, y, z0, z1, h, seed, buoc=1.7, khuyet=.0):                             # hàng đá mũ sáng từng phiến một
    g = np.random.default_rng(seed); x = x0
    while x < x1 - .05:
        w = min(x1 - x, buoc * g.uniform(.78, 1.2)); w = x1 - x if x1 - x - w < .5 else w; q = g.random(); hh = h * g.uniform(.92, 1.08); mat = (DTN, DTB, DTN)[int(g.integers(3))]
        hop6(m, x + .02, x + w - .02, y, y + (hh * .35 if q < khuyet else hh), z0 + g.uniform(-.04, .05), z1, DTB, BVUN[1] if q < khuyet else mat); x += w
LC = YS(np.array(tuong(420, 40, 92, 0, 1.34).convert('RGB')).astype(float) * .55 + np.array((132., 117, 142)) * .45)
def tru_lc(m, x, y, z, k=1.): hop6(m, x - .46 * k, x + .46 * k, y - .1, y + .16, z + .46 * k, z - .46 * k, DTB, DTN); hop6(m, x - .37 * k, x + .37 * k, y + .16, y + 1.28 * k, z + .37 * k, z - .37 * k, LC, DTB); hop6(m, x - .48 * k, x + .48 * k, y + 1.28 * k, y + 1.48 * k, z + .48 * k, z - .48 * k, DTN); hop6(m, x - .27 * k, x + .27 * k, y + 1.48 * k, y + 1.70 * k, z + .27 * k, z - .27 * k, DTB, DTN)
def lan_can(m, x0, x1, y, z, buoc=4.1, gay=()):                                            # lan can thẳng: trụ, tấm chạm, tay vịn; gay = đoạn sứt tay vịn
    n = max(1, round((x1 - x0) / buoc)); e = np.linspace(x0, x1, n + 1); hop6(m, x0, x1, y - .06, y + .12, z + .42, z - .40, DTB, DTN); [tru_lc(m, x, y, z) for x in e]
    for i, (a, b) in enumerate(zip(e, e[1:])):
        a, b = a + .36, b - .36; c = (a + b) / 2; hop6(m, a, b, y + .12, y + .80, z + .15, z - .15, LC.crop((i * 37 % 300, 0, i * 37 % 300 + 100, 40)), DTB); hop6(m, a + .4, b - .4, y + .30, y + .64, z + .19, z + .15, DTB, DTN); hop6(m, a, c - .5 if i in gay else b, y + .80, y + 1.02, z + .28, z - .28, DTB, DTN)
def tham(im, mau, ep=.17): a = np.array(im.convert('RGBA')).astype(float); L = lum(a); L = (L - L.mean()) / (L.std() + 1e-6); a[..., :3] = np.array(mau, float) * (1 + ep * L.clip(-2.2, 2.0))[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
PD = tham(aM('phu_dieu').crop((4, 2, 186, 46)), (104., 91, 114), .20); PDN = PD.resize((132, 32), Image.BOX)
def phu(m, xc, y, z, im, nghieng=0.): w, h = im.width * U / 2, im.height * U * DOC; hop6(m, xc - w - .14, xc + w + .14, y - .12, y + h + .12, z + .06, z - .1, DTT, DTB); _qa(m, im, (xc - w, y, z + .075), (xc + w, y, z + .075), (xc + w, y + h, z + .075 - nghieng), (xc - w, y + h, z + .075 - nghieng), (0, 0, 1))
m = M(at)
XV = (-37.2, -31.8)                                                                        # ô vòm bậc kín
for i, (a, b) in enumerate(((-47., XV[0]), (XV[1], -BN - 1.4), (BN + 1.4, 47.))): mat_tuong(m, a, b, 0, H1 - .1, ZK + .75, ZK + .62, 140 + 8 * i, .8); hop6(m, a, b, 0, .34, ZK + 1.05, ZK + .7, DTT, DTB); da_mu(m, a, b, H1 - .20, ZK + .84, ZK - .30, .22, 150 + i)
for x in (-13.9, -20.4, -26.9, 13.9, 20.4, 26.9, 33.4, 39.9): phu(m, x, .58, ZK + .70, PDN)
for x in (-17.15, -23.65, -30.4, 17.15, 23.65, 30.15, 36.65, 43.): hop6(m, x - .36, x + .36, 0, H1 - .16, ZK + 1.0, ZK + .5, DTT, DTB)
for e, sd in ((-1, 160), (1, 170)):
    a, b = sorted((e * (BB_ + 1.4), e * XTH)); mat_tuong(m, a, b, H1, H2 - .1, ZB1 + .7, ZB1 + .3, sd, .8); hop6(m, a, b, H1, H1 + .5, ZB1 + 1.15, ZB1 + .6, DTT, DTB); da_mu(m, a, b, H2 - .22, ZB1 + .58, ZB1 - .4, .24, sd + 9)
    for x in (14.6, 23.9): phu(m, e * x, H1 + 1.25, ZB1 + .55, PD)
    for x in (10.6, 19.2, 28.4): hop6(m, e * x - .5, e * x + .5, H1, H2 - .16, ZB1 + 1.0, ZB1 + .3, DTT, DTB)
    x = e * XTH; h_ = tuong(round((ZB1 + 46.7) / U), round((H2 - H1) * .839 / U), sd + 5, 1); _qa(m, h_, *(((x, H1, -46.), (x, H1, ZB1 + .7), (x, H2, ZB1 + .7), (x, H2, -46.)) if e < 0 else ((x, H1, ZB1 + .7), (x, H1, -46.), (x, H2, -46.), (x, H2, ZB1 + .7))), (e, 0, 0))
MH['tuong_ke'] = m; m = M(at)
lan_can(m, -46.6, XV[0] - .4, H1, ZK + .2); lan_can(m, XV[1] + .5, -BN - 2.3, H1, ZK + .2, gay=(3,)); lan_can(m, BN + 2.3, 46.4, H1, ZK + .2, gay=(4,)); lan_can(m, -XTH + .5, -BB_ - 2.3, H2, ZB1 + .05); lan_can(m, BB_ + 2.3, XTH - .5, H2, ZB1 + .05, gay=(2,)); MH['lan_can'] = m
m = M(at); thang(m, BN * 2, H1, ZN0 - ZN1, 0, ZN0); i0 = len(m.v); thang(m, BB_ * 2, H2 - H1, ZB0 - ZB1, 0, ZB0); m.v[i0:] = [np.asarray(p, float) + (0, H1, 0) for p in m.v[i0:]]
for e in (-1, 1):
    for bx, za, ya, zb, yb, w in ((BN, ZN0, 0, ZN1, H1, 1.4), (BB_, ZB0, H1, ZB1, H2, 1.4)):
        a, b = sorted((e * bx, e * (bx + w))); c_ = e * (bx + w / 2); xien(m, a, b, za + .1, ya, zb, yb, .62, GT1, DTN); hop6(m, a, b, ya, yb + .5, zb + .02, zb - .6, GT1, DTN)
        for z, y, h in ((za + .2, ya, 1.55), (zb + .1, yb, 1.45)): hop6(m, c_ - .95, c_ + .95, y - (.0 if y < .1 else .2), y + .34, z + .95, z - .95, DTT, DTB); hop6(m, c_ - .78, c_ + .78, y + .34, y + h, z + .78, z - .78, GT1, DTB); hop6(m, c_ - .5, c_ + .5, y + .6, y + h - .24, z + .82, z + .78, DTB, DTN); hop6(m, c_ - .95, c_ + .95, y + h, y + h + .26, z + .95, z - .95, DTN); hop6(m, c_ - .55, c_ + .55, y + h + .26, y + h + .52, z + .55, z - .55, DTB, DTN)
MH['bac_thang'] = m; moc('tuong ke, bac')

# ======================== vách núi: trụ đá đứng san sát (mỗi trụ một khối lăng, cạnh sáng cạnh tối lấy từ một cột của ảnh PixelLab) ========================
VN = van_da(aM('vach_nui'), (30, 24, 40), (60, 51, 74), (104, 90, 119), .92); COTV = [VN.crop(b) for b in ((0, 0, 27, 120), (29, 0, 56, 100), (59, 0, 90, 100), (92, 0, 130, 176), (132, 0, 160, 120), (162, 0, 198, 140), (200, 0, 224, 176))]; 
def _dinh(seed):                                                                           # mặt đỉnh trụ: đá mẻ lấm chấm, mép ngoài sáng hơn lòng
    g = np.random.default_rng(seed); n = nd.gaussian_filter(np.kron(g.standard_normal((24, 24)), np.ones((2, 2))), 1.0); n /= n.std(); k = np.kron(g.random((24, 24)), np.ones((2, 2))); a = np.array((74., 64, 88)) * (1 + .075 * np.round(n * 1.5) / 1.5 - .16 * (k > .93) + .14 * (k < .07))[..., None]; return YS(a)
DINHV = [_dinh(s) for s in (1, 2, 3, 4)]; VIEN_D = phang((118, 103, 132))
CAOV = [lat2(c, c.width, 700) for c in COTV]
def lang(m, x, z, r, y0, y1, k, lech=0, mo=0.):                                            # trụ đá: hai mặt trước gặp nhau ở sống giữa, hai mặt hông, mặt đỉnh nghiêng
    h = max(6, round((y1 - y0) * .839 / U)); im = CAOV[k].crop((0, lech * 41, COTV[k].width, lech * 41 + h)); im = nhat(im, mo) if mo else im; w = im.width // 2; A, B, C_, D, E = (x - r, z), (x + r * .08, z + r * .62), (x + r, z), (x + r * .8, z - r * .9), (x - r * .8, z - r * .9); d = r * (.35, .7, .2, .95, .5)[lech % 5]; ng = (.9, -.6, .3, -.9, .1)[(k + lech) % 5] * d * .5; yA, yB, yC, yD = y1 - d * .4 + ng, y1 - d, y1 - d * .4 - ng, y1 + d * .5
    T_, P_ = im.crop((0, 0, w, h)), im.crop((w, 0, im.width, h)); q = lambda t, a, ya, b, yb, n: _qa(m, t, (a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], yb, b[1]), (a[0], ya, a[1]), n)
    q(T_, A, yA, B, yB, (-.42, 0, .9)); q(P_, B, yB, C_, yC, (.42, 0, .9)); q(P_, C_, yC, D, yD, (1, 0, .1)); q(T_, E, yD, A, yA, (-1, 0, .1))
    t = DINHV[(k + lech) % 4]; t = nhat(t, mo) if mo else t; ax, ay = m.at.patch(t); f = lambda a, y: (a[0], y, a[1]); uv = lambda a: (ax + 24 + (a[0] - x) / r * 17, ay + 22 + (a[1] - z) / r * 17)
    _quad_dinh(m, [f(A, yA), f(B, yB), f(C_, yC), f(D, yD)], [uv(p) for p in (A, B, C_, D)], [(0, 1, .1)] * 4); _quad_dinh(m, [f(A, yA), f(D, yD), f(E, yD), f(E, yD)], [uv(p) for p in (A, D, E, E)], [(0, 1, .1)] * 4)
def nhat(im, k): a = np.array(im.convert('RGBA')).astype(float); a[..., :3] = a[..., :3] * (1 - k) + XA_S * .80 * k; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
g = np.random.default_rng(88); m = M(at3)
def hang_da(x0, x1, z, h0, h1, r=1.05, y=H1, mo=0., tranh=0., phong=1.0):                  # một hàng trụ chạy theo x
    x = x0
    while x < x1:
        q = r * g.uniform(.8, 1.3); x += q
        if abs(x) - q > tranh: nn = .5 + .5 * math.sin(x * .37 + z); lang(m, x, z + g.uniform(-.5, .5) * phong, q * 1.06, y, y + round((h0 + (h1 - h0) * (.55 * nn + .45 * g.random())) / .5) * .5, int(g.integers(7)), int(g.integers(5)), mo)
        x += q * .86
hang_da(-96, 96, -51.5, 25, 34, 2.0, mo=.46); hang_da(-88, 88, -47.6, 17, 26, 1.5, mo=.22); hang_da(-70, 70, -44.2, 12, 17, 1.2, tranh=28.6, mo=.08); hang_da(-66, 66, -41.2, 8, 13, 1.15, tranh=30.); hang_da(-62, 62, -38.4, 4.5, 8.5, 1.0, tranh=30.6); hang_da(-58, 58, -36.2, 1.6, 4.4, .9, tranh=31.2)
for e in (-1, 1):                                                                          # hai sườn: thấp dần về nam
    for z, h in zip(np.arange(-34, 14.6, 1.7), np.linspace(8.5, 3.4, 29)):
        for j, x in enumerate((44.6, 46.6, 48.9, 51.6, 55.0, 59.4, 64.6)): (j or not -20.5 < z < 2.8) and lang(m, e * (x + g.uniform(-.7, .7)), z + g.uniform(-.5, .5), (1.0, 1.1, 1.3, 1.5, 1.8, 2.3, 2.8)[j] * g.uniform(.8, 1.3), H1, H1 + max(1.0, round((h * (.40 + .42 * j) + g.uniform(-1.6, 1.6)) / .5) * .5), int(g.integers(7)), int(g.integers(5)))
DA_ = []                                                                                   # đá có thể chạm tới: ghi lại để chặn
def da_goc(x, z, r, h, y=0.): lang(m, x, z, r, y - .1, y + h, int(g.integers(7)), int(g.integers(5))); DA_.append((x - r, x + r, z - r * .9, z + r * .55))
for e in (-1, 1):
    for z in np.arange(17.4, 40, 1.7): [lang(m, e * (x + g.uniform(-.4, .4)), z, 1.3 * g.uniform(.9, 1.2), -.1, round(max(1., (4.6 - .10 * (z - 17)) * (.6 + .25 * j) + g.uniform(-.7, .7)) / .4) * .4, int(g.integers(7)), int(g.integers(5))) for j, x in enumerate((44., 46.2, 48.8, 52., 56.))]
    for x, z, r, h in ((41.6, 29.0, 1.2, 1.8), (41.4, 31.4, 1.4, 2.4), (39.4, 31.6, 1.2, 1.5), (39.2, 33.8, 1.4, 1.9), (37.0, 34.0, 1.1, 1.2), (41.6, 34.0, 1.4, 2.2), (36.6, 35.6, 1.2, 1.4), (34.6, 35.8, 1.0, .9)): da_goc(e * (x + g.uniform(-.3, .3)), z + g.uniform(-.2, .2), r, h)
for x, z, r, h in ((-41.4, 6.2, 1.2, 1.7), (-40.6, 11.6, 1.1, 1.3), (-42., 9.0, 1.4, 2.6), (41.4, 5.6, 1.2, 1.6), (39.6, 7.4, .9, 1.0), (41.4, 8.6, 1.4, 2.6), (40.2, 11.4, 1.1, 1.6), (-32.4, -34.6, 1.0, 1.3), (33., -34.4, 1.1, 1.5), (39.6, -33.6, 1.3, 1.9), (-39., -33.8, 1.2, 1.7)): da_goc(x, z, r, h, H1)
MH['vach_nui'] = m; moc('vach nui')
chay('hac_tien_dien_do.py')
chay('hac_tien_dien_dat.py')
