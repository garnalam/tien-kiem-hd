"""Bản đồ Mộc 11 - Rừng Trúc Xanh, MAP CÓ QUÁI (user chọn Bản 3: gen_ai/ban_do/moc/rung_truc_xanh/ban_3.png,
   bố cục duyệt 29/12/2026: gen_ai/ban_do/moc/rung_truc_xanh/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/moc_rung_truc.py   ->  canh/moc/rung_truc_xanh/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đồi trúc hai tầng: tầng trên cao 3 (bãi bia, cổ thụ), vách đá, bậc đá và lối dốc; suối tầng trên đổ thác xuống hồ rồi chảy về nam, lội qua được.
   Đông: Chợ Thảo Dược. Bắc: Trúc Hương trấn, tây: Thiên Niên Lâm (chưa có, khóa). 19 quái: rắn trúc, Hầu Yêu, Hầu Yêu đầu đàn."""
from moc_chung import *
import moc_chung, time
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
MOC = G + '/gen_ai/ban_do/moc/'; AIT = MOC + 'rung_truc_xanh/ai/'; at_ = lambda k: anh(k, AIT); a4 = lambda k: anh(k, MOC + 'cho_thao_duoc/ai/'); a2 = lambda k: anh(k, MOC + 'dai_tuyen_nguoi/ai/')
OUT = G + '/canh/moc/rung_truc_xanh/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/rung_truc_xanh/'
rng = np.random.default_rng(1111); moc_chung.rng = rng
W0, D0, ZO = 136., 104., -2.; HC = 3.0                                                      # nền x -68..68, z -54..50; phần đi được x -44..44, z -38..29
X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
# ======================== bố cục ========================
MEP_T = [(-70, -16.5), (-56, -14.4), (-44, -13), (-38, -12.4), (-32, -11), (-24, -10), (-16, -9.4), (-4.2, -9)]                       # mép đồi phía tây bậc đá
MEP_G = [(4.2, -9), (9, -8.6), (14, -7.6), (19, -7.9), (24, -7.4), (28, -8.4), (31, -9.4)]                                         # giữa bậc đá và lối dốc
MEP_D = [(37.2, -11.4), (40, -10.8), (46, -11.2), (58, -12.6), (70, -14)]
BZ0, BSB, BR = -3.6, 7.4, 3.6                                                               # bậc đá: chân, bề sâu, nửa rộng
DOC_ = (31.0, 37.2, -17.0, -4.0)                                                             # lối dốc: x0, x1, đỉnh, chân
def zs(x):                                                                                  # mép phía nam của mặt đất tầng trên
    if abs(x) < 4.2: return BZ0 - BSB
    if DOC_[0] < x < DOC_[1]: return DOC_[2]
    ds = MEP_T if x < 0 else MEP_G if x <= DOC_[0] else MEP_D; return float(np.interp(x, [p[0] for p in ds], [p[1] for p in ds]))
SUOI_T = [tuple(p) for p in cong_muot([(-20, -56), (-18, -46), (-17, -38), (-14.6, -30), (-16, -22), (-13.6, -15), (-13, -9.2)], .8)]; HWT = 1.15
SUOI_D = [tuple(p) for p in cong_muot([(-13, -7.0), (-13.2, -3), (-14, 2), (-15, 7), (-19, 13), (-16, 19), (-19, 25), (-17, 30), (-18, 40), (-21, 52)], .8)]; HWD = 1.35
HO = [tuple(p) for p in cong_muot([(-20.6, -4.6), (-17, -7.4), (-9.6, -7.2), (-6.4, -4), (-6.6, 0), (-10, 2.8), (-14, 3.2), (-17, 2.8), (-20.4, 0), (-20.6, -4.6)], .7)][:-1]
DUONG = [([(-72, 5), (-44, 5), (-30, 6), (-16, 7), (0, 5.4), (16, 6), (30, 4), (44, 3), (72, 3)], 4.4), ([(0, 5), (0, -3)], 5.2), ([(0, -11), (-1, -20), (-4, -28), (-4, -38), (-4, -56)], 4.2), ([(34, 4), (34.1, -18), (30, -21.4), (26, -22)], 3.8), ([(-2, 6), (-6, 13), (-4, 20), (8, 23), (22, 20), (28, 12), (28, 5)], 2.8)]
BAI = [(4, -25), (9, -29), (18, -30.6), (26, -28), (29, -22), (27, -14.6), (18, -12), (8, -12.4), (4, -17)]
DAS = [(-8.4, -1.4), (-9.6, .4), (-11.8, 1.3), (-14.4, 1.6), (-16.9, 1.2)]; DAB = [(-15.2, 5.4), (-15.4, 7.2), (-16.4, 8.8)]       # đá bước qua hồ, qua suối
CUM = [(-36, -30, 1), (-29, -33.4, 0), (-23.4, -29, 2), (-36, -19, 1), (-21.6, -19.6, 2), (-9.4, -26, 2), (-8, -15, 3), (33.4, -30.6, 0), (37.6, -25, 1), (11.6, -33.8, 2), (21.6, -34, 3), (-34.4, -3, 1), (-27.4, .6, 3), (12, .2, 3), (21, -2.4, 1), (8, 10, 3), (-36, 14.4, 1), (-29, 19, 1), (-33.4, 25, 2), (-25, 11, 3), (-10, 24.6, 2), (-11, 16, 3), (2, 14, 1), (9.4, 17, 3), (16, 14, 2), (21, 11, 3), (14, 26, 3), (30, 24.4, 1), (35, 17.4, 2), (36.4, 10.6, 3), (25, 25.6, 2), (39.4, -21, 1), (1.6, -34, 2), (-9.6, -33.4, 2), (39, -30, 0), (-39, -25, 0)]
CO_THU = [(-29, -23, .80), (29.8, -33.4, .56)]
DAR = [(-24.6, -5.8, 1.1), (-4.4, 1.6, .8), (17, 1.2, 1.0), (27.4, -.4, 1.05), (-22.8, 17.2, .9), (4.8, 19.2, .8), (32.4, 20.8, 1.0), (-38.4, 9.6, .95), (-20.4, 9.4, .7), (-12.4, 12.4, .75), (-21.6, 3.6, .8), (-5.0, -3.4, .75), (-14.0, 22.6, .7), (-20.8, 21.4, .8), (-11.4, -18.6, .6), (-18.4, -26.4, .7), (-12.2, -32, .6)]
BIA = [(10, -28), (15.4, -29.5), (21, -28.9), (26, -25.6)]; GIA = (24.2, -17); TEN = (27.0, -16.8); KHAN = (30.6, -24.4); ONG = (-21.4, -1.7); GIAN = (39.2, -2.4)
MA = {'ran_truc': [(-33, 3), (-22, 9.4), (10, 3.2), (20, 8.4), (24.6, 2), (-31, 13), (-8, 20.6), (12, 20.4)], 'khi': [(-23.6, 1.6), (-22, 5), (-4.6, -2.4 + 1.2), (-9.6, 5.6), (18, 17.6), (30, 15.6)], 'hau_dau_dan': [(9, -23), (13, -16.6), (17.6, -23), (22.6, -20), (24, -13.8)]}
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 99., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])
def dg_f(X, Z, P):                                                                          # khoảng cách tới mép đa giác, dương ở trong
    d = np.full(np.shape(X), 99., np.float32); tr = np.zeros(np.shape(X), bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz)); q = (b > Z) != (e > Z)
        if abs(vz) > 1e-6: tr ^= q & (X < a + (Z - b) * vx / vz)
    return np.where(tr, d, -d).astype(np.float32)
dgd = lambda x, z, P: float(dg_f(np.array([float(x)]), np.array([float(z)]), P)[0])
def nuoc_f(X, Z):                                                                           # > 0: dưới nước, tính bằng khoảng cách vào trong
    a = HWT - gan_d(X, Z, SUOI_T); b = np.maximum(HWD - gan_d(X, Z, SUOI_D[2:]), dg_f(X, Z, HO)); return np.where(Z < -9.1, a, b)

# ======================== ghép vân đá không lặp (từ một tấm 256) ========================
def ghep_van(im, n, seed, k=64, o=20, thu=160):
    """Lấy từng mảnh k+o px ở chỗ ngẫu nhiên trong ảnh gốc, chọn mảnh khớp mép nhất rồi cắt theo đường ít lệch: tấm n x n px, bốn phía nối liền được."""
    g = np.random.default_rng(seed); A = np.array(im.convert('RGB')).astype(np.float32); A = np.tile(A, (2, 2, 1)); H = im.height; m = n // k; T = np.zeros((n + o, n + o, 3), np.float32); co_ = np.zeros((n + o, n + o), bool); s = k + o
    def cat_(E):                                                                             # E (dài, o): đường cắt ít lệch nhất
        C = E.copy()
        for i in range(1, len(C)): p = np.pad(C[i - 1], 1, constant_values=1e9); C[i] += np.minimum(np.minimum(p[:-2], p[1:-1]), p[2:])
        j = int(C[-1].argmin()); r = [j]
        for i in range(len(C) - 2, -1, -1): a = max(0, j - 1); j = a + int(C[i, a:j + 2].argmin()); r.append(j)
        return np.array(r[::-1])
    for i in range(m):
        for j in range(m):
            y, x = i * k, j * k; O = T[y:y + s, x:x + s]; c = co_[y:y + s, x:x + s]
            if i == m - 1 and m > 1: T[n:n + o, x:x + s] = T[0:o, x:x + s]; co_[n:n + o, x:x + s] = True
            if j == m - 1 and m > 1: T[y:y + s, n:n + o] = T[y:y + s, 0:o]; co_[y:y + s, n:n + o] = True
            best, bv = None, 1e18
            for _ in range(thu): a, b = int(g.integers(0, H)), int(g.integers(0, H)); B = A[a:a + s, b:b + s]; v = float((((B - O) ** 2).sum(2) * c).sum()); best, bv = (B, v) if v < bv else (best, bv)
            E = ((best - O) ** 2).sum(2); M_ = np.ones((s, s), bool)
            if j: r = cat_(E[:, :o]); M_ &= np.arange(s)[None] >= r[:, None]
            if i: r = cat_(E[:o].T); M_ &= np.arange(s)[:, None] >= r[None]
            if j == m - 1: r = cat_(E[:, k:]); M_ &= np.arange(s)[None] < k + r[:, None]
            if i == m - 1: r = cat_(E[k:].T); M_ &= np.arange(s)[:, None] < k + r[None]
            M_ |= ~c; O[M_] = best[M_]; c[:] = True
    return Image.fromarray(T[:n, :n].clip(0, 255).astype(np.uint8))

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + X0, (yy + .5) * U + Z0; r = np.random.default_rng(11)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((8, 12)), nh((2.6, 4)), nh((.9, 1.6)), nh((.7, 1.1), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32)
    thua = lambda f, k=4: nd.zoom(f(X[::k, ::k], Z[::k, ::k]).astype(np.float32), k, order=1)[:H_, :W_]
    g = lat_so(1 + (c0 - 1) * .8, H_, W_).astype(np.float32); TONG = np.array([(74, 104, 40), (92, 124, 46), (110, 142, 54), (128, 158, 62), (148, 174, 74), (170, 190, 88)], np.float32)
    k = n0 * .55 + n1 * .5 + n2 * .28 + n3 * .22 + (hat - .5) * .4; a = TONG[np.digitize(k, (-1.5, -.8, -.05, .75, 1.5))] * g[..., None]; ZS = np.array([zs(x) for x in X[0]], np.float32)[None]; tren = Z < ZS; a[tren] *= np.array((1.05, 1.04, .98), np.float32)
    moc('nen: co')
    # ---- đất dưới gốc trúc: nâu ấm, lá khô ----
    kc = np.zeros((H_ // 4, W_ // 4), np.float32); xs, zs_ = X[::4, ::4][:H_ // 4, :W_ // 4], Z[::4, ::4][:H_ // 4, :W_ // 4]
    for x, z, t in CUM: kc = np.maximum(kc, np.exp(-(np.hypot(xs - x, (zs_ - z) * 1.15) / 2.3) ** 2))
    kc = np.maximum(kc, np.clip((np.maximum(np.abs(xs) - 40.6, np.maximum(-35.4 - zs_, zs_ - 27.6))) / 2.4, 0, 1) * .9); kc = nd.zoom(kc, 4, order=1); kc = np.pad(kc, ((0, max(0, H_ - kc.shape[0])), (0, max(0, W_ - kc.shape[1]))), mode='edge')[:H_, :W_]
    v = kc + .16 * n1 + .12 * n2 + .1 * (hat - .5); TD = np.array([(96, 84, 44), (114, 98, 52), (134, 114, 60)], np.float32); s = v > .62; a[s] = TD[np.digitize(n2 * .6 + n3 * .5, (-.6, .6))][s] * g[s][:, None]; s = (v > .5) & (v <= .62) & (hat > .45); a[s] = a[s] * .5 + np.array((108, 98, 50), np.float32) * .5
    # ---- bãi bia: đất vàng, mép lẫn cỏ ----
    f = thua(lambda x, z: dg_f(x, z, BAI)); q = f + .7 * n1 + .35 * n2 + .3 * (hat - .5); TB = np.array([(166, 134, 78), (184, 150, 88), (200, 166, 100), (214, 182, 116)], np.float32); s = q > .15; kb = n0 * .5 + n1 * .5 + n2 * .3 + (hat - .5) * .5 + .4 * np.clip(f / 6, 0, 1); a[s] = TB[np.digitize(kb, (-.9, 0., 1.0))][s]; s = (q > -.25) & (q <= .15); a[s] *= .84; s = (q > .15) & (n3 * .7 + n1 * .5 > 1.75); a[s] = TONG[3] * g[s][:, None]
    # ---- đường đá phiến ----
    TP = np.array(ghep_van(Image.open(AIT + 'duong_da.png'), 1024, 5)).astype(np.float32); TP = lat_so(TP, H_, W_); bien = np.minimum.reduce([thua(lambda x, z: gan_d(x, z, cong_ds) - w / 2) for cong_ds, w in ((([tuple(p) for p in cong_muot(ds, .8)] if len(ds) > 2 else ds), w) for ds, w in DUONG)])
    q = bien + .34 * n1 + .22 * n2; L = lum(TP); da_ = (TP[..., 1] < TP[..., 0] + 6); s = (q < -.35) | ((q < .22) & da_); a[s] = TP[s] * np.array((1.04, 1.03, .96), np.float32); s2 = (q > -.6) & (q < .5) & ~s; a[s2] *= .86; q_ = (n0 * .6 + n1 * .5 > 1.0) & (q < .2) & ~da_; a[q_] = TONG[3] * g[q_][:, None]
    moc('nen: duong')
    # ---- bờ nước: đất ẩm, sỏi; dưới nước khoét hẳn ----
    nu = thua(nuoc_f, 2) + .16 * n1 + .08 * n2; b = -nu; s = (b > 0) & (b < .75 + .25 * n1); a[s] = np.array([(104, 98, 62), (126, 118, 78), (90, 92, 54)], np.float32)[np.digitize(n3 + n2 * .4, (-.4, .7))][s]; s = (b > 0) & (b < .16); a[s] = (70, 74, 46); s = (b > .16) & (b < .30) & (n3 > -.3); a[s] = (176, 178, 142)
    # ---- bóng: chân vách, dưới mép, ngoài rìa ----
    d_ = Z - ZS; ngoai = (X > DOC_[1] + .5) | (X < DOC_[0] - .5); s = np.where((np.abs(X) > 4.8) & ngoai & (d_ > 0), np.clip((3.6 - d_ + .5 * n1) / 3.2, 0, 1), 0); a *= (1 - .42 * nac(s, 6))[..., None]; ria = np.clip((np.maximum(np.abs(X) - 45, np.maximum(-39 - Z, Z - 31)) + .8 * n1) / 9, 0, 1); a *= (1 - .55 * nac(ria, 7))[..., None]
    # ---- nắng xuyên tán: vệt sáng xiên ----
    s = np.zeros((H_ // 4 + 1, W_ // 4 + 1), np.float32); g_ = np.random.default_rng(4); xs, zs_ = X[::4, ::4], Z[::4, ::4]; s = np.zeros(xs.shape, np.float32)
    for _ in range(150): x, z, p, w = g_.uniform(-46, 46), g_.uniform(-38, 30), g_.uniform(1.0, 3.4), g_.uniform(.3, .7); dx, dz = xs - x, zs_ - z; s = np.maximum(s, g_.uniform(.5, 1) * np.exp(-((dx * .86 + dz * .5) / p) ** 2 - ((-dx * .5 + dz * .86) / w) ** 2))
    s = nac(nd.zoom(s, 4, order=1)[:H_, :W_] * .95 + .08 * n2 - .1, 4); a = a * (1 + s[..., None] * np.array((.22, .19, .06), np.float32)) + s[..., None] * np.array((14, 12, 0), np.float32)
    al = np.where(nu > 0, 0, 255); nen = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(nen); moc('nen: mau')
    # ---- lá trúc rụng, cỏ, hoa ----
    BIENT, NUT = bien[::4, ::4], nu[::4, ::4]; tra = lambda A, x, z: A[int((z - Z0) / U / 4), int((x - X0) / U / 4)]
    for i in range(15000):
        x, z = g_.uniform(-60, 60), g_.uniform(-46, 40); o = math.sin(x * .41 + 1.3) * math.cos(z * .37 + .7) + .5 * math.sin(x * 1.1 + z * .8)
        if o + g_.uniform(-1, 1) < -.1 or tra(NUT, x, z) > -.2: continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U; go = g_.uniform(0, 6.28); l = g_.uniform(3, 7.5); c_ = ((186, 196, 84), (206, 206, 104), (150, 170, 62), (188, 164, 84), (164, 134, 70), (120, 146, 50))[int(g_.integers(6))]; q = (X_ + l * math.cos(go), Y_ + l * .7 * math.sin(go)); D.line([X_, Y_ + 1, q[0], q[1] + 1], fill=(74, 82, 38), width=1); D.line([X_, Y_, *q], fill=c_, width=1); l > 5.4 and D.point([(X_ + q[0]) / 2, (Y_ + q[1]) / 2 - 1], fill=c_)
    for i in range(5200):                                                                    # túm cỏ
        x, z = g_.uniform(-50, 50), g_.uniform(-40, 34)
        if tra(BIENT, x, z) < .5 or tra(NUT, x, z) > -.4 or dgd(x, z, BAI) > .2 or math.sin(x * .5 + 2) * math.sin(z * .6 + x * .1) < -.15: continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U
        for j in range(int(g_.integers(3, 6))): u = X_ + j * 2 - 4; D.line([u, Y_, u + g_.uniform(-2, 2), Y_ - g_.uniform(3, 7)], fill=((84, 116, 42), (160, 190, 78), (132, 164, 60))[j % 3], width=1)
    for i in range(210):                                                                     # hoa trắng nhỏ
        x, z = g_.uniform(-42, 42), g_.uniform(-36, 28)
        if tra(BIENT, x, z) < .5 or tra(NUT, x, z) > -.4 or dgd(x, z, BAI) > -.2 or math.sin(x * .3) * math.cos(z * .35) < .25: continue
        X_, Y_ = int((x - X0) / U), int((z - Z0) / U); [D.rectangle([X_ + p, Y_ + q, X_ + p + 1, Y_ + q + 1], fill=(244, 244, 228)) for p, q in ((0, -2), (-2, 0), (2, 0), (0, 2))]; D.rectangle([X_, Y_, X_ + 1, Y_ + 1], fill=(240, 200, 80))
    nen.putalpha(Image.fromarray(al.astype(np.uint8))); nen.save(OUT + 'nen.png')
    # ---- đáy nước và ảnh độ sâu ----
    day = np.array(ghep_van(Image.open(AIT + 'duong_da.png').resize((160, 160), Image.LANCZOS).resize((256, 256), 0), 512, 8)).astype(np.float32); day = lat_so(day, H_ // 2, W_ // 2) * np.array((.80, .86, .70), np.float32); Image.fromarray(day.clip(0, 255).astype(np.uint8)).save(OUT + 'day_nuoc.png')
    x, z = X[::4, ::4], Z[::4, ::4]; nu = nuoc_f(x, z); sau = np.where(z < -9.1, np.clip(nu / 1.6, 0, 1) * .55, np.clip(nu / 1.8, 0, 1) * .55); s_ = dg_f(x, z, [(-18.6, -5.2), (-13, -6.6), (-9.4, -5), (-10.4, -1.2), (-13, -.4), (-17, -1.2)]); sau = np.maximum(sau, np.clip((s_ + 1.2) / 2.2, 0, 1) * 1.); bot = np.clip(1.5 - np.hypot((x + 13) / 1.7, (z + 6.9) / 1.1), 0, 1)
    for a_, b_ in DAS + DAB: d = np.hypot(x - a_, z - b_); bot = np.maximum(bot, np.clip(1.2 - np.abs(d - .72) / .22, 0, 1) * .75)
    bot = np.maximum(bot, np.clip(1.4 - np.hypot(x - ONG[0] - 1.55, z - ONG[1]) / .5, 0, 1)); bot = np.maximum(bot, np.clip((z + 10.6) / 1.2, 0, 1) * (z < -9.1) * .8); Image.fromarray(np.dstack([sau * 255, bot * 255, sau * 0]).clip(0, 255).astype(np.uint8)).save(OUT + 'do_sau.png')
    Image.fromarray((co(384, 384) * np.array((.5, .62, .4))).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); moc('nen')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()
la_rung(OUT + 'la_rung.png'); toi(Image.open(OUT + 'la_rung.png'), (1.5, 1.45, .7), .1).save(OUT + 'la_truc.png')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('moc_rung_truc_do.py'); chay('moc_rung_truc_dat.py')
