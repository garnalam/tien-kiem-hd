"""Bản đồ Mộc 09 - Thiên Niên Lâm, MAP CÓ QUÁI (user chọn Bản 1: gen_ai/ban_do/moc/thien_nien_lam/ban_1.png,
   bố cục duyệt 29/12/2026: gen_ai/ban_do/moc/thien_nien_lam/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/moc_thien_nien.py   ->  canh/moc/thien_nien_lam/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Cây ngàn năm ở giữa, đường đất vòng quanh; hồ hươu trắng tây bắc, bãi sói đông bắc, trại săn cũ đông nam, vách dây leo phía tây, đất cháy phía đông.
   Bắc: Rừng Trúc Xanh, đông: Rừng Tro. Tây: Vách Dây Leo, nam: Nấm Lâm (chưa có, khóa). 34 quái: sói, Hầu Yêu đánh gần, yêu mộc phóng gai, hươu trắng hiền.
   Trúc, cổ thụ, bụi lấy lại của Rừng Trúc Xanh; gốc cháy lấy lại của Rừng Tro."""
from moc_chung import *
import moc_chung, time
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
MOC = G + '/gen_ai/ban_do/moc/'; AIN = MOC + 'thien_nien_lam/ai/'; an = lambda k: anh(k, AIN)
OUT = G + '/canh/moc/thien_nien_lam/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/thien_nien_lam/'
rng = np.random.default_rng(909); moc_chung.rng = rng
W0, D0, ZO = 136., 104., -4.; HC = 3.6                                                      # nền x -68..68, z -56..48; phần đi được x -44..44, z -38..30
X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
# ======================== bố cục ========================
CX_, CZ_ = 0, -4; CAY = (0, -6.4, 5.)                                                       # cây ngàn năm: x, z, bán kính gốc
def bau(cx, cz, a, b, n=40, lech=0): return [(cx + math.cos(t) * a * (1 + lech * math.sin(3 * t)), cz + math.sin(t) * b * (1 + lech * math.cos(2 * t))) for t in [i * 2 * math.pi / n for i in range(n)]]
VONG = bau(CX_, CZ_, 17, 12.6, 72); VONG.append(VONG[0])
DUONG = [(VONG, 4.6), ([(9, -14.6), (11, -22), (9.4, -30), (10, -38), (10, -58)], 4.4), ([(17, -4), (28, -3.4), (44, -3), (72, -3)], 4.4), ([(-17, -4), (-29, -3), (-44, -3), (-72, -3)], 4.4), ([(0, 8.6), (1, 18), (0, 30), (0, 50)], 4.6),
         ([(-12, -13), (-20, -19)], 2.8), ([(13, -12.4), (20, -19)], 2.8), ([(-12, 5), (-19, 11)], 2.8), ([(12, 5), (19, 11)], 2.8)]
BAI = [bau(*v, lech=.05) for v in ((-27, -23, 11, 9), (27, -23, 11, 9), (-26, 15, 12, 9), (26, 15, 12, 9))]
RE = [[(-4, -7), (-9, -9.6), (-12.4, -8.8)], [(-4.4, -5), (-9.6, -4.4), (-13, -1.8)], [(-3.6, -2.4), (-6.4, .6), (-8, 2.2)], [(4, -7), (9, -9.8), (12.2, -8.6)], [(4.4, -5), (9.8, -4.2), (13, -1.6)], [(3.6, -2.4), (6.4, .6), (8, 2.2)], [(-2, -10), (-4, -13)], [(2, -10), (4.6, -12.8)]]
VA_, VB_ = [(-70, -5.6), (-44, -6.2), (-40.4, -7.2), (-39.2, -9), (-39, -13), (-39.4, -18.4), (-41, -19.8), (-44, -20.4)], [(-70, 13.8), (-44, 13.2), (-40.4, 12.6), (-39, 11), (-39, 6), (-39.4, 2.2), (-41, .9), (-44, .4)]      # vách dây leo: chân phía nam -> phía đông -> phía bắc
HO = bau(-30, -25.4, 6, 3.8, 40, .06); SAU = bau(-31, -26, 3, 1.7)
CHAY_ = [(44, -13), (37, -11), (34, -5), (35, 2), (39, 6), (44, 7), (72, 8), (72, -14)]; GOCC = [(38.6, -8, 1), (41.4, -6.6, 7), (38, 1.6, 9), (41.2, 3.4, 6), (36, 1.6, 11)]
CO_THU = [(-38, -31, 0), (-12, -31, 1), (38, -30.6, 0), (22, -34, 2), (-38, 24, 1), (37.6, 23.6, 0), (-12.6, 23.4, 3), (13, 23.6, 3), (33, -10.6, 2), (-34.4, 8.0, 2)]; TLC = (.84, .76, .58, .68)
TRUC_ = [(5, -33.6, 0), (4.4, -29.4, 2), (15.4, -33, 1), (15.6, -28.6, 2), (5.4, -25.6, 3)]
NAM = [(-4.8, 25.6, 1.4), (-7.4, 27.6, 1), (5.4, 25.4, 1.4), (7.8, 27.4, 1), (-4.6, 22.6, .8), (5.2, 22, .8)]
GO_ = [(-15.6, 14.6, 1), (34.4, 7.6, 0), (31, -31.6, 1), (15.6, 16.6, 0), (-20, -31, 1)]
DAR = [(-36, -17, 1.4), (-17.6, -26.6, 1.1), (17, -25, 1.1), (37, -18, 1.3), (-37, 14, 1.3), (-28, 25, 1.3), (27, 25.4, 1.3), (37.4, 13, 1.2), (22, -7.8, 1), (-23, 2.4, 1)]
CO_ = [(20, 21), (33, 20.4)]; BEP = (27, 20.6)
MA = {'soi_co': [(23, -26), (30, -27), (29, -19), (-31, 12), (-24, 10.6), (-23, 19), (20.2, -23.2), (34.4, -17.6), (-29.6, 16.8), (-18.6, 14.8 - 2.6)], 'khi': [(-16, 18.6), (19.4, 15), (25, 10.4), (31.6, 12), (30, 17.6), (20.4, -14.6), (23.4, 18), (28.4, 8.4), (-7.6, -29.4), (-10.8, -25.4), (-30.4, 1.6)],
      'yeu_moc_rung': [(-24, -8.6), (9.4, 15.6), (35, -23.6), (-33, 20), (22.4, 2.4), (16.6, -19.6), (-10.6, 15.4), (30.2, -7.4), (-33.6, -10.4)], 'huou_trang': [(-23.0, -27.4), (-22.4, -23.4), (-27.4, -19.4), (-32.8, -19.8)]}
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
nuoc_f = lambda X, Z: dg_f(X, Z, HO)                                                        # > 0: dưới nước
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + X0, (yy + .5) * U + Z0; r = np.random.default_rng(9)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((8, 12)), nh((2.6, 4)), nh((.9, 1.6)), nh((.7, 1.1), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32)
    thua = lambda f, k=4: nd.zoom(f(X[::k, ::k], Z[::k, ::k]).astype(np.float32), k, order=1)[:H_, :W_]
    g = lat_so(1 + (c0 - 1) * .8, H_, W_).astype(np.float32); TONG = np.array([(52, 80, 36), (68, 100, 42), (86, 120, 48), (106, 142, 54), (130, 164, 64), (156, 186, 80)], np.float32)
    bai = np.maximum.reduce([thua(lambda x, z, b=b: dg_f(x, z, b)) for b in BAI]); k = n0 * .55 + n1 * .5 + n2 * .28 + n3 * .22 + (hat - .5) * .4 + 1.15 * nac(np.clip((bai + 1.2 + .8 * n1) / 4, 0, 1), 5) - .25
    a = TONG[np.digitize(k, (-1.4, -.7, 0., .8, 1.6))] * g[..., None]; moc('nen: co')
    # ---- đất mùn, lá mục dưới gốc cây lớn ----
    kc = np.zeros((H_ // 4, W_ // 4), np.float32); xs, zs_ = X[::4, ::4][:H_ // 4, :W_ // 4], Z[::4, ::4][:H_ // 4, :W_ // 4]
    for x, z, t in CO_THU: kc = np.maximum(kc, np.exp(-(np.hypot(xs - x, (zs_ - z) * 1.15) / (5.2 * TLC[t])) ** 2))
    kc = np.maximum(kc, np.exp(-(np.hypot((xs - CAY[0]) * .8, zs_ - CAY[1]) / 7.6) ** 4) * .72)
    for q in RE: kc = np.maximum(kc, np.exp(-(gan_d(xs, zs_, q) / 1.3) ** 2) * .85)
    kc = np.maximum(kc, np.clip((np.maximum(np.abs(xs) - 40.6, np.maximum(-35.4 - zs_, zs_ - 27.6))) / 2.4, 0, 1) * .8); kc = nd.zoom(kc, 4, order=1); kc = np.pad(kc, ((0, max(0, H_ - kc.shape[0])), (0, max(0, W_ - kc.shape[1]))), mode='edge')[:H_, :W_]
    v = kc + .16 * n1 + .12 * n2 + .1 * (hat - .5); TD = np.array([(70, 60, 36), (88, 74, 44), (108, 90, 52)], np.float32); s = v > .66; a[s] = TD[np.digitize(n2 * .6 + n3 * .5, (-.6, .6))][s] * g[s][:, None]; s = (v > .52) & (v <= .66) & (hat > .45); a[s] = a[s] * .5 + np.array((84, 80, 42), np.float32) * .5
    # ---- đất cháy lan từ Rừng Tro ----
    f = thua(lambda x, z: dg_f(x, z, CHAY_)); q = f + .9 * n1 + .4 * n2 + .3 * (hat - .5); TC_ = np.array([(74, 64, 60), (96, 84, 78), (118, 104, 96), (144, 128, 116)], np.float32); s = q > .3; a[s] = TC_[np.digitize(n0 * .3 + n1 * .5 + n2 * .5 + (hat - .5) * .5, (-.9, 0., 1.0))][s]; s = (q > -.7) & (q <= .3); a[s] = a[s] * .62 + np.array((96, 78, 46), np.float32) * .3; s = (q > .8) & (n3 * .6 + n2 > 2.15); a[s] = (206, 96, 44)
    # ---- đường đất ----
    bien = np.minimum.reduce([thua(lambda x, z: gan_d(x, z, ([tuple(p) for p in cong_muot(ds, .8)] if 2 < len(ds) < 20 else ds)) - w / 2) for ds, w in DUONG]); q = bien + .34 * n1 + .22 * n2 + .16 * (hat - .5)
    TP = np.array([(150, 116, 70), (176, 138, 84), (198, 160, 100), (214, 180, 120)], np.float32); kd = n0 * .3 + n1 * .5 + n2 * .4 + (hat - .5) * .5 - np.clip(q + 1.3, 0, 1.3) * .7 + .3; s = q < -.05; a[s] = TP[np.digitize(kd, (-1.1, -.2, .9))][s]; s = (q >= -.05) & (q < .14); a[s] = np.array((104, 84, 46), np.float32); s = (q >= .14) & (q < .6); a[s] *= .86
    s = (q < -.2) & (n0 * .5 + n1 * .6 > 1.35); a[s] = TONG[3] * g[s][:, None]; moc('nen: duong')
    # ---- bờ hồ ----
    nu = thua(nuoc_f, 2) + .16 * n1 + .08 * n2; b = -nu; s = (b > 0) & (b < .8 + .25 * n1); a[s] = np.array([(98, 92, 58), (120, 112, 74), (82, 86, 50)], np.float32)[np.digitize(n3 + n2 * .4, (-.4, .7))][s]; s = (b > 0) & (b < .16); a[s] = (60, 66, 42); s = (b > .16) & (b < .32) & (n3 > -.3); a[s] = (170, 174, 140)
    # ---- bóng ----
    xs, zs_ = X[::4, ::4], Z[::4, ::4]; s = np.zeros(xs.shape, np.float32)
    for V in (VA_, VB_): d_ = -dg_f(xs, zs_, V + [(-70, V[-1][1])]); s = np.maximum(s, np.where(d_ > 0, np.clip((2.6 - d_) / 2.6, 0, 1), 0))
    for x, z, t in CO_THU: s = np.maximum(s, np.exp(-(np.hypot(xs - x - .6, (zs_ - z) * 1.1) / (6.4 * TLC[t])) ** 4) * .5)
    s = np.maximum(s, np.exp(-(np.hypot(xs * .86, zs_ - CAY[1]) / 7.4) ** 4) * .62); s = nd.zoom(s, 4, order=1)[:H_, :W_] + .06 * n1; a *= (1 - .46 * nac(s, 6))[..., None]; ria = np.clip((np.maximum(np.abs(X) - 45, np.maximum(-39 - Z, Z - 31)) + .8 * n1) / 9, 0, 1); a *= (1 - .6 * nac(ria, 7))[..., None]
    # ---- nắng xuyên tán: vệt sáng xiên, dày ở bãi đông bắc ----
    g_ = np.random.default_rng(4); s = np.zeros(xs.shape, np.float32)
    for i in range(130): x, z, p, w = g_.uniform(-44, 44), g_.uniform(-37, 29), g_.uniform(1.0, 3.6), g_.uniform(.35, .8); x, z = (g_.uniform(17, 37), g_.uniform(-31, -15)) if i % 5 == 0 else (x, z); dx, dz = xs - x, zs_ - z; s = np.maximum(s, g_.uniform(.5, 1) * np.exp(-((dx * .86 + dz * .5) / p) ** 2 - ((-dx * .5 + dz * .86) / w) ** 2))
    s = nac(nd.zoom(s, 4, order=1)[:H_, :W_] * .95 + .08 * n2 - .1, 4); a = a * (1 + s[..., None] * np.array((.26, .22, .06), np.float32)) + s[..., None] * np.array((16, 14, 0), np.float32)
    al = np.where(nu > 0, 0, 255); nen = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(nen); moc('nen: mau')
    # ---- lá mục, cỏ, hoa ----
    BIENT, NUT, CHT = bien[::4, ::4], nu[::4, ::4], f[::4, ::4]; tra = lambda A, x, z: A[int((z - Z0) / U / 4), int((x - X0) / U / 4)]
    for i in range(12000):
        x, z = g_.uniform(-58, 58), g_.uniform(-48, 40); o = math.sin(x * .41 + 1.3) * math.cos(z * .37 + .7) + .5 * math.sin(x * 1.1 + z * .8)
        if o + g_.uniform(-1, 1) < .1 or tra(NUT, x, z) > -.2 or (tra(BIENT, x, z) < 0 and g_.random() < .6): continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U; go = g_.uniform(0, 6.28); l = g_.uniform(2, 5); c_ = ((150, 104, 48), (176, 128, 56), (118, 82, 44), (112, 138, 46), (186, 156, 70), (84, 112, 44))[int(g_.integers(6))]; q = (X_ + l * math.cos(go), Y_ + l * .7 * math.sin(go)); D.line([X_, Y_ + 1, q[0], q[1] + 1], fill=(56, 60, 30), width=1); D.line([X_, Y_, *q], fill=c_, width=2 if l > 3.4 else 1)
    for i in range(6400):                                                                    # túm cỏ
        x, z = g_.uniform(-50, 50), g_.uniform(-41, 34)
        if tra(BIENT, x, z) < .45 or tra(NUT, x, z) > -.4 or tra(CHT, x, z) > -.3 or math.sin(x * .5 + 2) * math.sin(z * .6 + x * .1) < -.25: continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U
        for j in range(int(g_.integers(3, 6))): u = X_ + j * 2 - 4; D.line([u, Y_, u + g_.uniform(-2, 2), Y_ - g_.uniform(3, 7)], fill=((62, 92, 38), (146, 180, 72), (112, 148, 56))[j % 3], width=1)
    for i in range(520):                                                                     # hoa nhỏ trắng, tím
        x, z = g_.uniform(-42, 42), g_.uniform(-36, 28)
        if tra(BIENT, x, z) < .5 or tra(NUT, x, z) > -.4 or tra(CHT, x, z) > -.3 or math.sin(x * .3) * math.cos(z * .35) < .2: continue
        X_, Y_ = int((x - X0) / U), int((z - Z0) / U); c_ = (190, 168, 232) if math.sin(x * .7 + z) > .3 else (244, 244, 228); [D.rectangle([X_ + p, Y_ + q, X_ + p + 1, Y_ + q + 1], fill=c_) for p, q in ((0, -2), (-2, 0), (2, 0), (0, 2))]; D.rectangle([X_, Y_, X_ + 1, Y_ + 1], fill=(240, 200, 80))
    nen.putalpha(Image.fromarray(al.astype(np.uint8))); nen.save(OUT + 'nen.png')
    # ---- đáy hồ và ảnh độ sâu ----
    n = nd.gaussian_filter(r.standard_normal((H_ // 2, W_ // 2)), 2.2); n /= n.std(); day = np.array([(74, 82, 56), (96, 100, 68), (120, 118, 82), (148, 142, 104)], np.float32)[np.digitize(n, (-.9, .1, 1.1))]; Image.fromarray(day.astype(np.uint8)).save(OUT + 'day_nuoc.png')
    x, z = X[::4, ::4], Z[::4, ::4]; sau = np.clip(nuoc_f(x, z) / 1.8, 0, 1) * .5; sau = np.maximum(sau, np.clip((dg_f(x, z, SAU) + 1.) / 2, 0, 1)); Image.fromarray(np.dstack([sau * 255, sau * 0, sau * 0]).clip(0, 255).astype(np.uint8)).save(OUT + 'do_sau.png')
    Image.fromarray((co(384, 384) * np.array((.42, .54, .38))).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); moc('nen')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()
la_rung(OUT + 'la_rung.png')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('moc_thien_nien_do.py'); chay('moc_thien_nien_dat.py')
