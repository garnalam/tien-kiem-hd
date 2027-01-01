# Phần giữa của tools/kim_kiem_trung_dinh.py: đảo đá, mép đá thò xuống mây, bậc đá, cầu đá, trụ trấn, lầu đá, tường đổ, cờ, xích, kiếm khổng lồ, tùng.
from PIL import ImageOps
khuc("aD = lambda k:", "# ---- vách bắc:"); khuc("def ranh_doan(", "# ---- đá mép map"); khuc("def phien_(", "BM, BD_ ="); khuc("def dong_tuyet_(", "m = M(at); dong_tuyet_"); GOT, GOS = mau_lai(GO_T, (122, 98, 92), 74.), mau_lai(GO_S, (156, 126, 108), 100.)
khuc("def tuyet_bac(", "tuyet_bac(m, 20", CU2); khuc("def tru(m,", "for e in (-1, 1):", CU2); khuc("def dao_da(", "m = M(at); dao_da(m, DAO", CU2); RANH.clear(); g_ = np.random.default_rng(14); hs = lambda: int(g_.integers(1 << 30))
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
VANG_, VANG_T, SAT = phang((226, 170, 72)), phang((150, 100, 44)), phang((96, 92, 116)); BLOOD = Image.fromarray(np.dstack([MAU_[np.random.default_rng(2).integers(0, 3, (40, 60))].repeat(2, 0).repeat(2, 1), np.full((80, 120), 255.)]).astype(np.uint8))

# ======================== mép đảo: từng mảnh đá dựng đứng, trên to dưới nhọn, treo so le quanh rìa ========================
def treo_da(m, x, z, rx, rz, y1, sau, seed, tuyet=True):                                       # đỉnh ở y1, thò xuống `sau`, nhọn dần; đỉnh đội tuyết
    g = np.random.default_rng(seed); n = int(g.integers(6, 9)); th = np.sort((np.arange(n) + g.uniform(-.3, .3, n)) / n * 2 * math.pi); f = (np.abs(np.sin(th)) ** 3 + np.abs(np.cos(th)) ** 3) ** (-1 / 3) * g.uniform(.88, 1.1, n); E = np.stack([rx * f * np.sin(th), rz * f * np.cos(th)], 1); J = np.arange(n + 1) % n
    top = y1 + g.uniform(-.12, .12, n) * min(1, rx); lx, lz = g.uniform(-.10, .10) * sau, g.uniform(-.14, -.02) * sau; lv = [(0., 1.), (.12, 1.04), (.32, .92), (.55, .70), (.78, .42), (1., .08)]
    W_ = [np.stack([x + E[J, 0] * e * w[J] + lx * q, top[J] - (sau + (top[J] - y1)) * q, z + E[J, 1] * e * w[J] + lz * q], 1) for q, e in lv for w in (g.uniform(.94, 1.07, n),)]; ax, ay = m.at.patch(DAI); vk = min(CS / U, (VH - 4) / (sau * 1.1))
    for j in range(n):
        u0 = g.uniform(2, 1300)
        for i in range(len(lv) - 1):
            a, b, c, d = W_[i + 1][j], W_[i + 1][j + 1], W_[i][j + 1], W_[i][j]; e = np.cross(b - a, d - a); l_ = np.linalg.norm(e)
            if l_ < 1e-6 or e[2] / l_ < -.6: continue
            w = min(190, np.linalg.norm(c - d) / U); m.quad(a, b, c, d, (ax + u0, ay + 2 + (y1 + .2 - d[1]) * vk, ax + u0 + w, ay + min(VH - 2, 2 + (y1 + .2 - a[1]) * vk)), tuple(e / l_))
    if not tuyet: return
    T0_ = W_[0]; T_ = np.concatenate([T0_[j] + (T0_[j + 1] - T0_[j]) * np.linspace(0, 1, 3, endpoint=False)[:, None] for j in range(n)] + [T0_[:1]]); K = len(T_) - 1; c = T_[:-1].mean(0); on = nd.gaussian_filter1d(g.standard_normal(K), .9, mode='wrap'); on = np.append(on, on[0]) / np.abs(on).max(); dy = min(.42, .16 + .1 * min(rx, rz)); Q = []
    for e, y in ((1.03, -.5), (1.07, .1), (.98, .62), (.70, .9), (.004, 1.)): q = c + (T_ - c) * e; q[:, 1] = c[1] + (T_[:, 1] - c[1]) * min(1, e) + y * dy + dy * .3 * on * (e > .8); q[-1] = q[0]; Q.append(q)
    Q = np.array(Q); luoi(m, Q, TT, np.stack([8 + (Q[..., 0] - Q[..., 0].min()) / U % 600, 150 - np.clip((Q[..., 2].max() - Q[..., 2]) / U * .6 + (Q[..., 1].max() - Q[..., 1]) / U * .6, 0, 145)], -1))
def vien_da(m, P_, buoc, sau0, sau1, seed, bo=lambda x, z: False, y=0., to=1.):                 # rải mảnh đá quanh mép đa giác; phía nam dài hơn, thêm một hàng thấp phía ngoài
    g = np.random.default_rng(seed); P = np.array(P_ + P_[:1], float); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); c = P[:-1].mean(0); s = 0.
    while s < L[-1] - buoc * .4:
        x, z = np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1]); n = np.array((x, z)) - c; n /= np.hypot(*n); nam = max(0, n[1]); r = g.uniform(.85, 1.45) * to
        if not bo(x, z):
            treo_da(m, x + n[0] * r * .15, z + n[1] * r * .15, r, r * .8, y + g.uniform(-.34, .02), g.uniform(sau0, sau1) * (.55 + .6 * nam), int(g.integers(1 << 30)))
            if g.random() < .62: q = r * g.uniform(.6, .9); e = g.uniform(-.8, .8); treo_da(m, x + n[0] * r * 1.0 - n[1] * e, z + n[1] * r * 1.0 + n[0] * e, q, q * .8, y - g.uniform(.8, 2.6), g.uniform(sau0, sau1) * (.4 + .5 * nam), int(g.integers(1 << 30)))
        s += buoc * to * g.uniform(.85, 1.15)
to_ = lambda P_, k, n=1: [tuple(np.mean(P_, 0) + (np.array(p) - np.mean(P_, 0)) * k) for p in P_[::n]]
def loi_dao(m, P_, y, sau, seed, k=.96, tang=((.97, .0), (.90, .28), (.72, .55), (.44, .80), (.10, 1.))):          # lõi đảo: khối đá thắt dần xuống dưới, chỉ phần quay ra ngoài
    g = np.random.default_rng(seed); P = np.array(P_, float); c = P.mean(0); n = len(P); J = np.arange(n + 1) % n; W_ = [np.stack([c[0] + (P[J, 0] - c[0]) * e * w[J], np.full(n + 1, y - .3 - sau * q) - h[J] * sau * .06 * (0 < q < 1), c[1] + (P[J, 1] - c[1]) * e * w[J] - q * sau * .12], 1) for e, q in tang for w, h in ((g.uniform(.94, 1.06, n) if q else np.ones(n), g.uniform(-1, 1, n)),)]; ax, ay = m.at.patch(DAI); vk = min(CS / U, (VH - 4) / (sau * 1.2))
    for j in range(n):
        u0 = g.uniform(2, 1300)
        for i in range(len(W_) - 1):
            a, b, c_, d = W_[i + 1][j + 1], W_[i + 1][j], W_[i][j], W_[i][j + 1]; e = np.cross(b - a, d - a); l_ = np.linalg.norm(e)
            if l_ < 1e-6 or e[2] / l_ < -.5: continue
            w = min(190, np.linalg.norm(d - c_) / U); m.quad(a, b, c_, d, (ax + u0, ay + 2 + max(0, y - d[1]) * vk, ax + u0 + w, ay + min(VH - 2, 2 + (y - a[1]) * vk)), tuple(e / l_))
gan_cau = lambda x, z, r=2.0: min(np.hypot(*(np.array((x, z)) - (np.array(a) + (np.array(b) - a) * t))) for a, b in CAU.values() for t in np.linspace(-.12, 1.12, 12)) < r
m = M(at); loi_dao(m, to_(LON, .97, 2), 0, 17, 3); MH['loi_lon'] = m
bo_bac = lambda x, z: abs(x) < 6.6 and z > 14
for i, (a, b) in enumerate(((0, 17), (16, 33), (32, 48))): pass
m = M(at); vien_da(m, LON, 1.75, 6., 10.5, 4, lambda x, z: bo_bac(x, z) or gan_cau(x, z, 1.7), to=1.12); MH['mep_lon'] = m
m = M(at); vien_da(m, to_(LON, .90), 2.5, 10., 14., 5, lambda x, z: z < 3 or bo_bac(x, z), y=-3.2, to=1.7); MH['mep_lon_2'] = m
for i, (k, P_) in enumerate(DAO.items()):
    m = M(at); loi_dao(m, to_(P_, .95, 3), 0, 9.5, 20 + i); vien_da(m, P_, 1.6, 4.2, 7.6, 30 + i, lambda x, z: gan_cau(x, z, 1.7)); vien_da(m, to_(P_, .84), 2.2, 6., 8.6, 40 + i, lambda x, z, cz=DAOT[k][1]: z < cz + 1, y=-2.4, to=1.35); MH[f'dao_{k}'] = m
m = M(at); loi_dao(m, to_(CHIEU, .97), HL, 11, 50); C2 = [tuple(np.array(a) + (np.array(b) - a) * t) for a, b in zip(CHIEU, CHIEU[1:] + CHIEU[:1]) for t in (0, .34, .67)]; vien_da(m, C2, 1.7, 4.6, 8., 51, lambda x, z: (abs(x) < 6.8 and z < 28) or (abs(x) < 4.4 and z > 38), y=HL); vien_da(m, to_(C2, .84), 2.4, 6.6, 9., 52, lambda x, z: z < 33 or (abs(x) < 4.4 and z > 38), y=HL - 2.4, to=1.4); MH['dao_chieu'] = m; moc('dao')
# ---- đá ôm hai bên bậc, nối sân trên với chiếu nghỉ ----
m = M(at); BXA = lambda z: HL + 6 * min(1, max(0, (ZB - z) / SB))
for e in (-1, 1):
    for z, a, h in ((18.6, 2.0, .1), (20.9, 1.9, -.4), (23.2, 1.9, -1.6), (25.4, 1.8, -3.1)): khoi_da_(m, e * (6.9 + g_.uniform(-.1, .25)), z, a, 1.7, h - (HL - 5) + g_.uniform(-.2, .3), HL - 5, seed=hs(), chan=False)
    for z, h in ((19.6, -2.2), (22.6, -3.4), (25.0, -4.6)): khoi_da_(m, e * (9.4 + g_.uniform(-.3, .3)), z, 1.9, 1.6, h - (HL - 6), HL - 6, seed=hs(), chan=False)
MH['da_bac'] = m
# ---- đá nổi xa và ngọn đá nhô khỏi mây ----
DAON = [(-45.5, -4, 2.2, .6, 5), (-41.5, 1.6, 2.6, -2.0, 5.4), (45.5, -1.6, 2.8, -.6, 6), (41, 30, 2.2, -3.4, 5), (-41, 31, 2.6, -3.0, 5.6), (-21, -28.4, 2.4, .8, 5.2), (22.6, -29.4, 2.1, 1.6, 4.8), (1, -30, 1.8, 2.6, 4.4), (46.6, -33, 2.0, 1.4, 4.4), (-27.6, 30, 1.9, -5.4, 4.6), (28, 29, 2.3, -5.0, 5)]
for i, (x, z, a, y, sau) in enumerate(DAON):
    g = np.random.default_rng(170 + i); m = M(at); P_ = [(x + a * math.sin(t) * g.uniform(.86, 1.12), z + a * .74 * math.cos(t) * g.uniform(.86, 1.12)) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]; treo_da(m, x, z, a, a * .78, y, sau, 180 + i); treo_da(m, x + a * .6, z + a * .5, a * .5, a * .4, y - .9, sau * .6, 190 + i); treo_da(m, x - a * .66, z + a * .34, a * .46, a * .4, y - .5, sau * .66, 200 + i); khoi_da_(m, x - a * .2, z - a * .2, a * .42, a * .32, a * .6, y, seed=210 + i, chan=False); MH[f'dao_nho_{i}'] = m
m = M(at)
for i, (x, z, a, h) in enumerate(((-48, -30, 3.0, 17), (-52, -22, 3.4, 13), (-13, -37, 3.2, 17), (13, -39, 3.6, 19), (30, -40, 3.0, 16), (-33, -40, 3.6, 19), (53, -14, 3.2, 14), (55, -26, 3.6, 18), (-55, 6, 3.4, 11), (-54, 24, 3.4, 8), (54, 8, 3.2, 10), (54, 24, 3.6, 8), (3, -47, 4, 21), (-22, -48, 4, 20), (42, -46, 4, 21), (-46, -44, 4, 22), (60, -40, 4.4, 22), (-64, -34, 4.6, 21), (-64, -8, 4, 14), (66, -8, 4, 15), (24, -52, 4.4, 22))): khoi_da_(m, x, z, a, a * .8, h, -18, seed=1500 + i, chan=False)
MH['ngon_da'] = m; moc('da xa')

# ======================== bậc đá lớn, bậc nam xuống Chân Núi ========================
BM, BD_ = phien_(300, 60, (186, 185, 210), 34, 12, 1), phien_(300, 24, (104, 103, 134), 34, 8, 2); LAT = phien_(320, 130, (158, 154, 176), 36, 30, 4, .08)
m = M(at); cau_thang(m, 8.8, -HL, SB, BM, BD_, TGS, DAS, .72, .55, .30); tuyet_bac(m, 20, 4.4, .55); doi_m(m, 0, 0, HL, ZB)
hop6(m, -5.2, 5.2, -.5, .015, 17.45, 16.7, TGS, LAT)
for e in (-1, 1):
    for z in (17.2, 20.6, 24.0, 27.6): tru(m, e * 4.78, BXA(z) + .4, z, 1.5 if z != 17.2 else 1.7, .40)
MH['bac_lon'] = m
m = M(at); cau_thang(m, 6.4, 6, 11, BM, BD_, TGS, DAS, .56, .50, .30); tuyet_bac(m, 20, 3.2, .55); doi_m(m, 0, 0, HL - 6, 51.2)
for e in (-1, 1):
    for z in (40.4, 43.6, 46.8): tru(m, e * 3.5, HL - max(0, (z - 40.2) / 11 * 6) + .3, z, 1.5)
    for z, h in ((41.6, -1.0), (44.2, -2.4), (47.2, -4.)): khoi_da_(m, e * 5.6, z, 1.8, 1.7, 7 + h, HL - 7, seed=hs(), chan=False)
MH['bac_nam'] = m; moc('bac')

# ======================== cầu đá: dựng dọc trục x rồi xoay ========================
CAU_ = {}
def cau_da(k, L):
    m = M(at); g = np.random.default_rng(int(L * 10)); h_ = L / 2 + .55; n = max(8, round(L / 1.05)); xs = np.linspace(-h_, h_, n + 1); vong = lambda x: .0
    for a, b in zip(xs, xs[1:]): dy = g.uniform(-.015, .02); hop6(m, a + .02, b - .02, -.42, .04 + dy, 1.52, -1.52, DAN, lat2(LAT.crop((4, 4, 34, 28)), 30, 80)); hop6(m, a + .02, b - .02, -.45, .30 + g.uniform(-.03, .03), 1.72, 1.40, DAN, DAS); hop6(m, a + .02, b - .02, -.45, .30 + g.uniform(-.03, .03), -1.40, -1.72, DAN, DAS)
    for a, b in zip(xs, xs[1:]):
        for z0, z1 in ((1.76, 1.38), (-1.36, -1.76)): g.random() < .72 and tuyet_phu(m, a, b, z0, z1, .30, .13)
        if g.random() < .4: c = g.uniform(-1.1, .6); tuyet_phu(m, a + .1, b - .1, c + .4, c, .05, .04)
    for x in xs[1:-1:2]: hop6(m, x - .24, x + .24, -.95, -.4, 1.62, -1.62, TGT, DAN)              # đà đá dưới bụng cầu
    for s in (1, -1):                                                                        # vòm đá đỡ hai bên
        T = np.linspace(-1, 1, 13); P = np.zeros((2, 13, 3)); P[:, :, 0] = T * h_; P[0, :, 1] = -.5 - 1.7 * np.abs(T) ** 2.2; P[1, :, 1] = -.40; P[:, :, 2] = s * 1.5; q = P if s > 0 else P[:, ::-1]; luoi(m, q, lat2(TG, 300, 60), np.stack(np.meshgrid(np.linspace(2, 290, 13), (56, 4)), -1))
    for e in (-1, 1):
        for s in (-1, 1): hop6(m, e * (h_ - .3) - .34, e * (h_ - .3) + .34, -.5, 1.35, s * 1.56 + .34, s * 1.56 - .34, TGS, DAS); tuyet_phu(m, e * (h_ - .3) - .4, e * (h_ - .3) + .4, s * 1.56 + .4, s * 1.56 - .4, 1.35, .26)
    MH[k] = m
for k, (a, b) in CAU.items():
    a, b = np.array(a), np.array(b); d = b - a; L = float(np.hypot(*d)); t = 'cau_a' if k[0] == 'T' and k[1] == 'B' or k == 'DB' else 'cau_b'; CAU_[k] = (t, *(float(v) for v in (a + b) / 2), round(-math.degrees(math.atan2(d[1], d[0]))) if d[0] > 0 else round(-math.degrees(math.atan2(-d[1], -d[0]))), L)
    if t not in MH: cau_da(t, L)
moc('cau')

# ======================== trụ trấn: ba bậc tròn, vành đá, kiếm vàng ========================
TI = .84
def bac_tron(m, r, y0, y1, seed, mau_):                                                      # bậc hình bầu dục; mặt trên vẽ riêng, vệt máu chảy theo sáu rãnh
    n = round(2 * r / U); yy, xx = np.mgrid[0:round(n * TI), 0:n]; X, Z = ((xx + .5) * U - r).astype(np.float32), ((yy + .5) * U - r * TI).astype(np.float32); N = Nhieu(X.shape, seed); a = to_da(*lat_tron(X, Z, 0, 0, TI, .74, 1.25, N, seed), N, DAT * mau_); ro = np.hypot(X, Z / TI); a[ro > r - .10] = np.array((204, 202, 224)); a[(ro > r - .16) & (ro <= r - .10)] *= .7; th = np.degrees(np.arctan2(Z / TI, X)) % 360
    tu = (ro > r - .62) & (N.n1 + .5 * N.n3 > .55); a[tu] = (222, 222, 238); d = np.full(X.shape, -9., np.float32)
    for i, t in enumerate(RANH_MAU): c, s = math.cos(math.radians(t)), math.sin(math.radians(t)) * TI; l = math.hypot(c, s); v = np.abs(-X * s + Z * c) / l; d = np.where(X * c + Z * s > .2, np.maximum(d, .34 + .16 * np.sin(ro * 3 + i) - v), d)
    d = np.maximum(d, 1.9 - ro + .3 * N.n1); a = mau_quy(a, d, N, N.hat); al = np.where(ro < r, 255, 0); im = Image.fromarray(np.dstack([a.clip(0, 255), al]).astype(np.uint8)); _qa(m, im, (-r, y1, r * TI), (r, y1, r * TI), (r, y1, -r * TI), (-r, y1, -r * TI), (0, 1, 0))
    w = 900; h = round((y1 - y0) * CS / U) + 2; s_ = np.array(gach(w, h, (150, 148, 172), h, 30, seed)).astype(float)[..., :3]; u = np.linspace(0, 360, w, endpoint=False)
    for t in RANH_MAU: q = np.abs((u - (90 - t) + 180) % 360 - 180); k = q < 5.0; s_[:, k] = MAU_[2]; s_[:, (q >= 5) & (q < 5.8)] = MAU_[0]
    s_[-2:] *= .6; ph = np.linspace(0, 2 * math.pi, 49); P = np.stack([np.stack([r * np.sin(ph), np.full(49, y), r * TI * np.cos(ph)], -1) for y in (y0 - .05, y1)]); luoi(m, P, Image.fromarray(np.dstack([s_.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8)), np.stack(np.meshgrid(np.linspace(1, w - 1, 49), (h - 1, .5)), -1))
m = M(at); [bac_tron(m, r, y0, y1, s, k) for r, y0, y1, s, k in ((5.4, 0, .34, 3, 1.08), (4.5, .34, .68, 4, 1.16), (3.6, .68, 1.02, 5, 1.24))]
i0 = len(m.v); tien(m, [(1.55, 1.0), (1.42, 1.3), (1.05, 1.62), (.82, 1.72), (.8, 1.62), (.3, 1.58), (0, 1.58)], BLOOD, 11, 118); m.v[i0:] = [np.asarray(p) * np.array((1, 1, .82)) + np.array((0, 0, .5)) for p in m.v[i0:]]      # khối đá đẫm máu ôm mũi kiếm
MH['tru_bac'] = m
def nap(t, tl, sang=1., lat=False, o=None):                                                   # thu nhỏ giữ nét, viền đen của máy vẽ nhạt lại
    im = aC(t); im = im.crop(o) if o else im; a = np.array(im).astype(float); a[a[..., 3] < 128] = 0; im = Image.fromarray(a.astype(np.uint8)); im = im.crop(im.getbbox()); im = ImageOps.mirror(im) if lat else im; a = np.array(im).astype(float); w, h = round(im.width * tl), round(im.height * tl); A = a[..., 3:] / 255; big = np.dstack([a[..., :3] * A, A * 255]); r = lambda c: np.array(Image.fromarray(big[..., c].astype(np.float32)).resize((w, h), Image.BOX if tl < .97 else Image.NEAREST)); al = r(3) / 255; c = np.stack([r(i) for i in range(3)], -1) / np.maximum(al, .05)[..., None]
    if tl < .97: c += (c - nd.gaussian_filter(c, (.8, .8, 0))) * .55
    m_ = al > .5; k = m_ & (lum(c) < 34); c[k] = c[k] * .5 + np.array((38, 36, 62)) * .6; return Image.fromarray(np.dstack([(c * sang).clip(0, 255), m_ * 255.]).astype(np.uint8))
TREN_, HONG_ = lat2(TT, 620, 200), TGT; khuc('def dung(k, im, chan, day):', 'da_a = cat(', open(os.path.join(here, 'hoa_con_cat_hat_do.py'), encoding='utf8').read())
TREN_, _t = HONG_, TREN_; dung('vanh_da', nap('vanh', .92, 1.18), 0, 1.25); TREN_ = _t; m = MH['vanh_da']; _v = np.array([np.asarray(p, float) for p in m.v]); cy_ = (_v[:, 1].max() + 1.7) / 2      # cạnh vành đá: pháp tuyến theo vòng tròn cho khỏi sọc bậc thang
for i, (p, q) in enumerate(zip(m.v, m.n)):
    if abs(q[2]) < .5 and p[1] > 1.75: r_ = np.array((p[0], p[1] - cy_, 0.)); r_ /= np.linalg.norm(r_) + 1e-6; s_ = 1 if np.dot(r_, q) >= -.02 else -1; m.n[i] = tuple(r_ * s_)
dung('kiem_vang', nap('kiem_vang', .74, 1.1), 0, .34); [MH['kiem_vang'].v.__setitem__(i, np.asarray(p) + np.array((0, 0, 0))) for i, p in enumerate(MH['kiem_vang'].v)]
# ======================== lầu đá, tường đổ ========================
dung('lau_to', nap('lau', 1.0, 1.12), 0, 3.4); dung('lau_nho', nap('lau', .56, 1.12), 0, 2.4)
m = M(at); g_ = np.random.default_rng(8)
def khuc_tuong(m, x, z, w, h, d=1.5): hop6(m, x - w / 2, x + w / 2, -.4, h, z + d / 2, z - d / 2, TGS, TT64); hop6(m, x - w / 2 - .06, x + w / 2 + .06, -.4, .55, z + d / 2 + .2, z - d / 2, TGT, DAN); tuyet_phu(m, x - w / 2 - .04, x + w / 2 + .04, z + d / 2 + .08, z - d / 2 - .06, h, .28); tuyet_phu(m, x - w / 2, x + w / 2, z + d / 2 + .24, z + d / 2 - .02, .55, .1)
for e in (-1, 1):
    ds = [(5.2, -17.3), (8.2, -18.4), (16.6, -18.5), (18.9, -15.6)]; L = np.concatenate(([0], np.cumsum([math.dist(a, b) for a, b in zip(ds, ds[1:])]))); s = .4; i = 0
    while s < L[-1]:
        w = g_.uniform(1.15, 1.9); x, z = np.interp(s + w / 2, L, [p[0] for p in ds]), np.interp(s + w / 2, L, [p[1] for p in ds]); h = (1.3 + 2.6 * min(1, s / 4.)) * g_.uniform(.82, 1.12) if s < 9 else 3.6 * (1 - (s - 9) / 9) * g_.uniform(.85, 1.1); khuc_tuong(m, e * x, z, w, max(.9, h)); s += w * .98; i += 1
    for x, z, a, h in ((4.5, -16.7, .5, .8), (19.6, -14.6, .7, .8), (6.8, -16.6, .55, .6), (20.6, -13.4, .45, .5)): khoi_da_(m, e * x, z, a, a * .8, h, seed=hs(), bang=False)
MH['tuong_do'] = m
# ---- cờ đen hoa văn vàng treo trên giá ----
CV = nap('co_0', 1.38)
m = M(at); co_vai(m, 0, 5.5, .16, 1., .22, True, 8, CV); w = CV.width * U / 2; thanh(m, (-w - .28, 5.55, .12), (w + .28, 5.55, .12), .16, .18, VANG_T); [hop6(m, e * (w + .28) - .12, e * (w + .28) + .12, 5.40, 5.70, .26, -.02, VANG_) for e in (-1, 1)]; hop6(m, -.11, .11, 0, 6.0, -.02, -.24, SAT); hop6(m, -.17, .17, 6.0, 6.3, .04, -.30, VANG_); hop6(m, -.5, .5, -.1, .42, .36, -.56, TGS, DAS); tuyet_phu(m, -.52, .52, .38, -.58, .42, .14); MH['co_den'] = m; HV['co_den'] = [(1.1, 1.0, 0, -.1)]
# ======================== xích chắn mép vực ========================
def day_xich(m, A, B, vong_=.42):
    A, B = np.array(A, float), np.array(B, float); L = np.linalg.norm(B - A); n = max(6, round(L / .26)); T = np.linspace(0, 1, n + 1); P = [A + (B - A) * t - np.array((0, vong_ * 4 * t * (1 - t), 0)) for t in T]
    for i, (a, b) in enumerate(zip(P, P[1:])): d = (b - a) * .14; thanh(m, a - d, b + d, *((.17, .06) if i % 2 else (.06, .17)), SAT)
def cot_xich(m, x, z, h=1.25): hop6(m, x - .30, x + .30, -.3, h, z + .30, z - .30, TGS, DAS); hop6(m, x - .37, x + .37, h, h + .18, z + .37, z - .37, DAN, DAS); tuyet_phu(m, x - .39, x + .39, z + .39, z - .39, h + .18, .24)
m = M(at); XICH = [[(-5.0, -16.9), (-2.5, -16.9), (0, -17.0), (2.5, -16.9), (5.0, -16.9)]]
def tren_mep(P_, t0, t1, n, k=.955): c = np.mean(P_, 0); q = np.array(P_ + P_[:1]); th = np.linspace(t0, t1, n); return [tuple(c + (np.array([np.interp(t % 1 * len(P_), np.arange(len(P_) + 1), q[:, i]) for i in (0, 1)]) - c) * k) for t in th]
XICH += [tren_mep(LON, .285, .425, 6), tren_mep(LON, .075, .215, 6), tren_mep(LON, .505, .572, 4), tren_mep(LON, .928, .995, 4), tren_mep(DAO['TN'], .16, .47, 6, .93), tren_mep(DAO['DB'], .02, .30, 6, .93), tren_mep(DAO['TB'], .22, .50, 6, .93), tren_mep(DAO['DN'], .03, .34, 6, .93)]
def toi_loi_cau(x, z):                                                                       # cách lối đi qua cầu bao xa; lối tính cả 4 đơn vị trước miệng cầu phía sân, 3 phía đảo
    r = 99.
    for a, b in CAU.values(): a, b = np.array(a), np.array(b); d = (b - a) / np.hypot(*(b - a)); p, q = a - d * 3, b + d * 4; t = np.clip(np.dot((x, z) - p, d) / np.dot(q - p, d), 0, 1); r = min(r, float(np.hypot(*((x, z) - p - (q - p) * t))))
    return r
thong_ = lambda a, b: min(toi_loi_cau(*(np.array(a) + (np.array(b) - a) * t)) for t in np.linspace(0, 1, 13)) > 1.75      # xích không được giăng ngang miệng cầu
XICH = [[p for p in ds if toi_loi_cau(*p) > 2.1] for ds in XICH]
for ds in XICH: [cot_xich(m, *p) for p in ds]; [day_xich(m, (a[0], .98, a[1]), (b[0], .98, b[1])) for a, b in zip(ds, ds[1:]) if thong_(a, b)]
MH['xich'] = m
m = M(at); XC = [[(-12.6, 30.6), (-13.0, 33.2), (-13.0, 35.8), (-11.4, 38.4), (-9.4, 40.0), (-5.0, 40.0)]]; XC.append([(-x, z) for x, z in XC[0]])
for ds in XC: [cot_xich(m, *p) for p in ds]; [day_xich(m, (a[0], .98, a[1]), (b[0], .98, b[1])) for a, b in zip(ds, ds[1:])]
MH['xich_chieu'] = m; moc('xich')
# ======================== kiếm khổng lồ, tùng, bụi đỏ, miếu ========================
KT = nap('kiem_to', .62, 1.02); KTH = KT.height * U / CS; m0 = None
for i, (nx, nz, cam_) in enumerate(((5, 0, 1.1), (-9, 3, 1.3), (12, -4, 1.0), (-4, -6, 1.2))): dung(f'kiem_kl_{i}', KT, 0, .26); m = MH[f'kiem_kl_{i}']; doi_m(m, 0, 0, -cam_, 0); quay(m, 0, 'z', nx); quay(m, 0, 'x', nz); dong_tuyet_(m, 0, .05, 1.15, .75, .42, seed=31 + i); khoi_da_(m, -.7 if i % 2 else .7, .1, .42, .34, .42, seed=500 + i, bang=False); HV[f'kiem_kl_{i}'] = [(1.7, 1.2, 0, 0)]
for i, t in enumerate(('tung_1', 'tung_0')): tl = (1.12, .92)[i]; m = M(at); phong_m(m, cat_(aC(t)), 18, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .22, 0, 1.6 * tl, 5 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .2, 1.6 * tl, 1.0 * tl, .42 * tl, seed=61 + i); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'tung_{i}'] = m; HV[f'tung_{i}'] = [(1.5, 1.0, 0, 0)]
for i, t in enumerate(('bui_1', 'bui_3')): m = M(at); phong_m(m, nap(t, .78, 1.25), 14, 4); rung(m, .20, 0, .9, 3); n0 = len(m.v); dong_tuyet_(m, 0, .1, 1.2, .7, .26, seed=71 + i); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'bui_do_{i}'] = m; HV[f'bui_do_{i}'] = [(1.3, .8, 0, 0)]
dung('mieu', nap('mieu_2', .92, 1.12), 0, 1.7); dong_tuyet_(MH['mieu'], -1.6, .9, .9, .5, .3, seed=81); HV['mieu'] = [(3.6, 1.9, 0, 0)]; moc('do')
