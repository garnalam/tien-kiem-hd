# Phần giữa của tools/kim_bang_ho.py: vách đá phủ tuyết, hang băng, cột băng, thông tuyết, sàn tập, đèn, cờ, rào, lau khô, mảnh băng trôi.
def khuc(a, b): muon('kim_chien_truong_co_do.py', a, b)                                       # mượn từng khúc của Chiến Trường Cổ
khuc('aD = lambda k:', '# ---- vách bắc:'); khuc('def hang(m,', 'm = M(at); hang(m, MEP, .1'); khuc('def ranh_doan(', '# ---- đá mép map'); khuc('def phien_(', 'BM, BD_ ='); khuc('def dong_tuyet_(', 'm = M(at); dong_tuyet_')
def tuyet_anh(w, h, seed=3):                                                                # tuyết sáng hơn Chiến Trường Cổ, cùng tông mặt đất map này
    g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((h // 2, w // 2)), (2.2, 6), mode='wrap'); n = np.kron(n / n.std(), np.ones((2, 2))) + (np.kron(g.random((h // 2, w // 2)), np.ones((2, 2))) - .5) * .5; T_ = np.array([(194, 198, 230), (214, 214, 236), (229, 226, 241), (241, 237, 245)], float); return YS(T_[np.digitize(n, (-1.1, -.3, .7))])
TT = tuyet_anh(620, 200); TT64 = TT.crop((0, 0, 64, 64)); GOT, GOS = mau_lai(GO_T, (112, 78, 66), 74.), mau_lai(GO_S, (158, 112, 82), 100.); GOV = mau_lai(GO_S, (196, 144, 98), 100.); VG, VGS = phang((198, 146, 74)), phang((238, 196, 112))
khuc('# ======================== cờ rách', 'for i, (g1, l1) in enumerate('); khuc('def nhat_do(', 'def tung_('); khuc('def nho(k, im, tl', '# ---- rừng thông xa'); khuc('def kiem(k, im', 'moc(\'kiem\', )'); khuc('# ---- rừng thông xa', "moc('do')"); RANH.clear(); moc('do muon')
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))

# ======================== vách bắc hai bên hang ========================
MT_ = [(-31, -24.6), (-25, -25.8), (-16, -26.6), (-9.4, -26.4), (-6.4, -25.8)]; MD_ = [(6.4, -25.8), (9.4, -26.4), (16, -26.6), (24, -25.6), (31, -23.6), (38, -21.6), (46, -21)]
for k, ds, s in (('vach_t', MT_, 1), ('vach_d', MD_, 11)):
    m = M(at); hang(m, ds, .1, 1.5, 2.1, 2.2, 4.2, 1.5, s, det=.62); hang(m, ds, 1.9, 1.9, 2.7, 5.4, 7.6, 1.42, s + 1, False); MH[k + '0'] = m
    m = M(at); hang(m, ds, 4.2, 2.4, 3.2, 8.8, 11.4, 1.36, s + 2, False); hang(m, ds, 7.4, 2.9, 3.9, 13.0, 16.4, 1.35, s + 3, False); MH[k + '1'] = m
ranh_doan([(-46, -21.4), (-38, -22.6), (-31, -24.4), (-25, -25.6), (-16, -26.4), (-9.4, -26.2), (-3.2, -25.4)]); ranh_doan([(3.2, -25.4), (9.4, -26.2), (16, -26.4), (24, -25.4), (31, -23.4), (38, -21.4), (48, -20.8)]); moc('vach')

# ======================== hang băng ========================
def bang_anh(w, h, a0, a1, seed, dam=.10):                                                   # vân băng: chuyển màu dọc, sọc dọc, đốm sáng
    g = np.random.default_rng(seed); t = np.linspace(0, 1, h)[:, None, None]; a = np.array(a0, float) * (1 - t) + np.array(a1, float) * t; a = np.repeat(a, w, 1); n = nd.gaussian_filter(g.standard_normal((h, w // 2 + 1)), (h / 9, .8)); n = np.kron(n / n.std(), np.ones((1, 2)))[:, :w]; a *= (1 + dam * np.round(n * 1.5) / 1.5)[..., None]; a[n > 1.9] = a[n > 1.9] * .5 + 122; return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
RV, YV, ZH, ZS = 2.9, 2.5, -26.0, -33.6; VONG = [(-RV, -.1), (-RV - .1, YV * .5), (-RV, YV)] + [(-RV * math.cos(t), YV + (RV + .5) * math.sin(t)) for t in np.linspace(0, math.pi, 15)[1:-1]] + [(RV, YV), (RV + .1, YV * .5), (RV, -.1)]
def long_hang():                                                                            # ảnh trong lòng hang: ngang = quanh vòm, dọc = từ cửa vào trong; càng sâu càng xanh sáng
    g = np.random.default_rng(6); w, h = 300, 260; t = (np.arange(h) / h)[:, None]; a = np.zeros((h, w, 3)); M_ = [(0, (70, 78, 112)), (.15, (40, 52, 90)), (.5, (28, 50, 96)), (.82, (34, 88, 150)), (1, (74, 164, 222))]
    for i in range(3): a[..., i] = np.interp(np.round(t * 26) / 26, [p for p, _ in M_], [c[i] for _, c in M_])
    n = nd.gaussian_filter(g.standard_normal((h // 2, w // 2)), (4, 1.6)); n = np.kron(n / n.std(), np.ones((2, 2))); a *= (1 + .16 * np.round(n * 1.4) / 1.4)[..., None]; v = n > 1.55; a[v] = a[v] * .55 + np.array((150, 200, 236)) * .45; return YS(a.clip(0, 255))
g_ = np.random.default_rng(9); m = M(at); C = len(VONG); R_ = 9; P = np.zeros((R_, C, 3))
for r in range(R_):
    q = r / (R_ - 1); k = 1 - .30 * q; lech = g_.uniform(-.16, .16, (C, 2)) * (0 if r == 0 else 1); P[r, :, 0] = [a * k + e for (a, _), (e, _) in zip(VONG, lech)]; P[r, :, 1] = [max(-.1, b * (1 - .22 * q) + e) for (_, b), (_, e) in zip(VONG, lech)]; P[r, :, 2] = ZH - .6 + (ZS - ZH) * q
luoi(m, P, long_hang(), np.stack(np.meshgrid(np.linspace(2, 298, C), np.linspace(2, 258, R_)), -1), dao=True)
def cuoi_hang(): v, u = np.mgrid[0:120, 0:120]; q = np.hypot((u - 60) / 26, (v - 104) / 34); t = nac(1.45 - q, 8)[..., None]; a = np.array((30., 74, 134)) * (1 - t) + np.array((206., 246, 255)) * t; return YS(a.clip(0, 255))
_qa(m, cuoi_hang(), (-RV, -.1, ZS), (RV, -.1, ZS), (RV, 6, ZS), (-RV, 6, ZS), (0, 0, 1)); _s = bang_anh(140, 180, (40, 84, 140), (40, 84, 140), 4, .10); _a = np.array(_s).astype(float); _v, _u = np.mgrid[0:180, 0:140]
for _k, _c in ((nac((_v - 112) / 60, 9), (216, 218, 238)), (nac(1.25 - np.hypot((_u - 70) / 44, _v / 46), 8), (178, 236, 252)), (.45 * nac(1 - np.abs(_u - 70) / 26, 5) * (_v < 120), (116, 192, 234))): _a[..., :3] = _a[..., :3] * (1 - _k[..., None]) + np.array(_c, float) * _k[..., None]
_s = YS(_a[..., :3]); _qa(m, _s, (-RV - .2, .02, ZH - .5), (RV + .2, .02, ZH - .5), (RV * .7, .02, ZS), (-RV * .7, .02, ZS), (0, 1, 0)); MH['long_hang'] = m
m = M(at); g_ = np.random.default_rng(21); hs_ = lambda: int(g_.integers(1 << 30))            # khung cửa: đá hai bên, đá đè trên vòm, tuyết dày
for e in (-1, 1):
    khoi_da_(m, e * 4.3, -26.6, 1.35, 1.3, 4.6, seed=hs_()); khoi_da_(m, e * 5.0, -28.0, 1.9, 1.7, 7.4, seed=hs_(), chan=False); khoi_da_(m, e * 3.75, -27.2, .85, 1.0, 5.6, seed=hs_(), chan=False)
for x, y, rx, h in ((-2.5, 5.0, 1.2, 1.9), (-.9, 5.75, 1.15, 1.75), (.9, 5.8, 1.2, 1.9), (2.6, 4.9, 1.25, 2.1)): _mot_khoi(m, x, -27.4, rx, 1.2, h, y, g_, False, True)
for x, y, rx, h in ((-3, 6.6, 2.1, 3.6), (0, 7.2, 2.4, 4.4), (3, 6.4, 2.1, 3.9)): _mot_khoi(m, x, -29.6, rx, 1.6, h, y, g_, False, True)
for x, h, z in ((-4.6, 13, -33.5), (0, 15, -34.5), (4.8, 13.6, -33.5)): khoi_da_(m, x, z, 3.0, 2.2, h - 7, 7, seed=hs_(), chan=False)
for x, h in ((-4, 15.6), (1.4, 17.4), (5.4, 15.4)): khoi_da_(m, x, -38.6, 3.4, 2.4, h - 7, 7, seed=hs_(), chan=False)
for lui, r_, dy in ((-.05, .52, .42), (-1.0, .78, 1.0)):                                      # vành tuyết dày ôm vòm cửa hang
    ts = np.linspace(-.06, math.pi + .06, 26); w_ = [1 + .20 * math.sin(i * 1.7) + .12 * math.sin(i * 3.1) for i in range(26)]; ong(m, [(-(RV + dy) * math.cos(t), YV - .2 + (RV + dy + .45) * math.sin(t), ZH + lui) for t in ts], [r_ * a_ * (.62 + .45 * math.sin(max(0, min(math.pi, t)))) for a_, t in zip(w_, ts)], TT, 9, 30, .95)
MH['cua_hang'] = m
NHU = [bang_anh(24, 60, c0, c1, 30 + i, .07) for i, (c0, c1) in enumerate((((120, 176, 226), (226, 244, 254)), ((92, 152, 212), (206, 234, 252)), ((150, 200, 238), (240, 250, 255))))]
def nhu_bang(m, x, y, z, L, r, i=0):                                                         # nhũ băng treo: nón thon, mũi nhọn chúc xuống
    q = [(.012, y - L), (r * .34, y - L * .66), (r * .72, y - L * .30), (r, y + .06)]; tien(m, q, NHU[i % 3], 7, 24, x, z)
m = M(at); g_ = np.random.default_rng(5)
for t in np.linspace(.12, math.pi - .12, 25):
    x, y = -(RV + .1) * math.cos(t), YV + (RV + .55) * math.sin(t); L = g_.uniform(.8, 2.5) * (.55 + .55 * math.sin(t)); nhu_bang(m, x, y + .1, ZH + .12 + g_.uniform(-.12, .22), L, g_.uniform(.14, .27), int(g_.integers(3)))
for _ in range(16): e = g_.choice((-1, 1)); x = e * g_.uniform(3.1, 6.2); nhu_bang(m, x, g_.uniform(4.2, 5.6), -25.1 - .12 * abs(abs(x) - 4.4) + g_.uniform(-.2, .1), g_.uniform(.8, 1.9), g_.uniform(.10, .18), int(g_.integers(3)))
MH['nhu_bang'] = m
# ---- cột băng mọc thành cụm: lăng trụ sáu mặt, mũi vát ----
MB_ = [bang_anh(20, 90, c1, c0, 40 + i, .06) for i, (c0, c1) in enumerate((((74, 126, 196), (170, 214, 246)), ((96, 154, 216), (204, 234, 252)), ((128, 186, 234), (236, 250, 255)), ((58, 104, 176), (140, 192, 236))))]
def tinh_the(m, x, z, r, h, ng, tr, g):                                                      # ng, tr: nghiêng sang phải / ra trước
    th = np.arange(6) * math.pi / 3 + g.uniform(0, 1); d = np.array((math.sin(math.radians(ng)), 1, math.sin(math.radians(tr)))); d /= np.linalg.norm(d); A = np.array([(math.sin(t), 0, math.cos(t)) for t in th]); goc = np.array((x, -.15, z)); mu = goc + d * h + np.array((g.uniform(-.3, .3) * r, 0, .2 * r)); vai = goc + d * h * g.uniform(.66, .78)
    for i in range(6):
        a, b = A[i], A[(i + 1) % 6]; n = (a + b) / np.linalg.norm(a + b); j = 2 if n[0] < -.3 and n[2] > -.2 else 1 if n[2] > .5 else 0 if n[2] > -.3 else 3
        if n[2] < -.75: continue
        k1, k2 = 1 + .10 * math.sin(i * 2.4), 1 + .10 * math.sin((i + 1) * 2.4); p = [goc + a * r * .86, goc + b * r * .86, vai + b * r + d * .12 * r * k2, vai + a * r + d * .12 * r * k1]; _qa(m, MB_[j], *p, tuple(n)); _qa(m, MB_[min(2, j + 1)], p[3], p[2], mu + (b - a) * .02, mu, tuple((n + np.array((0, .8, 0))) / np.linalg.norm(n + np.array((0, .8, 0)))))
def cum_bang(k, ds, seed):
    m = M(at); g = np.random.default_rng(seed)
    for x, z, r, h, ng in ds: tinh_the(m, x, z, r, h, ng, g.uniform(4, 14), g)
    R = max(abs(q[0]) for q in ds) + .5; dong_tuyet_(m, 0, .1, R, .9, .34, seed=seed); MH[k] = m; HV[k] = [(round(R * 1.7, 1), 1.5, 0, 0)]
cum_bang('cum_bang_0', [(0, -.2, .52, 3.6, 4), (-.9, .0, .40, 2.3, -16), (.95, .05, .42, 2.6, 18), (-1.5, .3, .26, 1.3, -26), (1.7, .35, .28, 1.5, 28), (.35, .5, .28, 1.4, 8)], 51); cum_bang('cum_bang_1', [(-.3, -.1, .44, 2.7, -8), (.6, .0, .38, 2.1, 14), (-1.1, .25, .28, 1.3, -24), (1.3, .35, .24, 1.1, 26), (.1, .5, .22, .9, 0)], 52); cum_bang('cum_bang_2', [(0, 0, .30, 1.6, -6), (.55, .2, .22, 1.0, 20), (-.5, .25, .2, .8, -22)], 53); moc('hang')

# ======================== đá mép map, thông ========================
VIEN = [(-43.4, -7.4, 2.2, 1.8, 2.4), (-44, 0, 2.6, 2.0, 2.9), (-43, 8.4, 2.4, 1.9, 2.2), (-43.8, 16.6, 2.8, 2.2, 2.8), (-42, 24.8, 3.0, 2.2, 2.2), (-35.4, 30.6, 4.6, 1.8, 2.0), (-24, 32.0, 5.0, 1.5, 1.7), (-12, 31.6, 4.8, 1.5, 1.8), (1, 32.4, 6.2, 1.2, 1.4), (14, 31.8, 5.2, 1.4, 1.6), (26, 32.2, 5.0, 1.4, 1.5), (37.4, 31.4, 4.4, 1.8, 2.2), (43.8, 25.4, 2.6, 2.4, 2.8), (44.2, 16.8, 2.2, 2.0, 2.3), (44.0, 7.6, 2.4, 1.9, 2.6), (43.6, -.4, 2.2, 1.8, 2.4), (42.6, -7.8, 1.9, 1.2, 1.7), (-38.4, -23.4, 3.2, 1.5, 1.9), (-45, -21.8, 3.4, 1.5, 1.7)]
g_ = np.random.default_rng(24)
for i, (x, z, a, b, h) in enumerate(VIEN):
    m = M(at); so = 1 if a < 2.5 else 2 if a < 4.4 else 3
    for j in range(so): khoi_da_(m, x + (j - (so - 1) / 2) * 2 * a / so * .94, z + g_.uniform(-.3, .2), a / so * (1.18 if so > 1 else 1), b * g_.uniform(.86, 1.05), h * g_.uniform(.74, 1.12), seed=600 + i * 7 + j)
    e = g_.choice((-1, 1)); khoi_da_(m, x + e * a * .72, z + b * .78, a * .24 + .3, .55, h * .36, seed=950 + i, bang=False); MH[f'da_vien_{i}'] = m; chan_da(x, z, a, b)
TANG = [(-34.4, 19.6, 1.7, 1.2, 1.9), (-19.6, 24.0, 1.9, 1.3, 1.7), (-5.6, 24.6, 1.4, 1.0, 1.2), (12.6, 26.2, 1.8, 1.2, 1.6), (-35.6, -2.6, 1.5, 1.1, 1.6), (-26.4, 12.8, 1.3, 1.0, 1.1), (17.4, 14.2, 1.5, 1.1, 1.4), (-25.6, -20.8, 1.7, 1.1, 1.8), (22.4, -20.0, 1.7, 1.1, 1.9), (39.0, -4.0, 1.2, .9, 1.2)]
for i, (x, z, a, b, h) in enumerate(TANG): m = M(at); khoi_da_(m, x, z, a, b, h, seed=1300 + i); MH[f'tang_{i}'] = m; chan_da(x, z, a, b)
m = M(at)
for i, (x, z, a, b, h) in enumerate(((-52, 4, 4.4, 3, 4.6), (-52, 14, 4.4, 3, 4), (-52, 25, 4.6, 3, 3.6), (-50, 36, 5, 2.6, 2.6), (-38, 38.4, 5, 2.4, 2.2), (52.6, -4, 4.4, 3, 4), (53, 6, 4.4, 3, 4), (53, 17, 4.4, 3, 4), (52.4, 27, 4.8, 3, 3.6), (50, 37, 5, 2.6, 2.6), (38, 38.4, 5, 2.4, 2.2), (-61, 0, 5, 4, 5), (-61, 14, 5, 4, 5), (-61, 28, 5, 4, 5), (62, 0, 5, 4, 5), (62, 14, 5, 4, 5), (-24, 39.6, 5, 2, 1.7), (24, 39.4, 5, 2, 1.8), (57, -23.4, 5, 3, 5), (66, -23.4, 5, 3, 6), (-58, -26, 5, 2.4, 2.4))): khoi_da_(m, x, z, a, b, h, seed=1400 + i)
MH['da_xa'] = m
def thong_(im):                                                                             # thông: tuyết trắng ngả tím, lá xanh thẫm như ảnh chốt
    a = np.array(im).astype(float); L_ = lum(a); tu = (L_ > 150) | ((a[..., 2] > a[..., 1] + 6) & (L_ > 96)); a[tu & (L_ > 214), :3] = (240, 237, 246); v = tu & (L_ <= 214) & (L_ > 165); a[v, :3] = (198, 204, 234); v = tu & (L_ <= 165); a[v, :3] = (134, 146, 190); la = ~tu & (a[..., 1] > a[..., 0]); a[la, :3] = a[la, :3] * np.array((.80, .84, 1.08)) + np.array((6, 4, 14)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
_tt = cat_(aK('kim_dien/ai/thong_to')); _tt = thong_(_tt.crop((0, 0, _tt.width, _tt.height - 8))); TH_ = [_tt, ImageOps.mirror(_tt)]
for i, (j, tl) in enumerate(((0, .86), (1, .74), (0, .62), (1, .48))): m = M(at); phong_m(m, TH_[j], 22, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .34, 0, 3.0 * tl, 11 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .2, 2.2 * tl, 1.5 * tl, .5 * tl, seed=11 + i); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'thong_{i}'] = m; HV[f'thong_{i}'] = [(round(1.7 * tl, 1), round(1.3 * tl, 1), 0, 0)]
moc('da, thong')

# ======================== sàn tập kiếm ========================
x0, x1, z0, z1 = SAN_; b0, b1, bz0, bz1 = BAC; GACH_ = phien_(330, 150, (222, 184, 150), 26, 17, 4, .08); BVD = phien_(120, 40, (176, 122, 84), 200, 8, 5, .10); m = M(at)
hop6(m, x0, x1, YD - .30, YD, z1, z0, GOV, GACH_); hop6(m, x0 - .12, x1 + .12, YD - .34, YD - .06, z1 + .14, z0 - .1, GOS, GACH_); _qa(m, lat2(GOT, (x1 - x0) / U, 14), (x0 + .2, 0, z1 - .7), (x1 - .2, 0, z1 - .7), (x1 - .2, YD, z1 - .7), (x0 + .2, YD, z1 - .7), (0, 0, 1))
for x in np.linspace(x0 + .2, x1 - .2, 8): hop6(m, x - .17, x + .17, -.1, YD - .3, z1 - .02, z1 - .36, GOT)
for x in np.linspace(x0 + .2, x1 - .2, 8)[:-1]: b0 - 1.6 < x < b1 or thanh(m, (x, .1, z1 - .12), (x + 1.8, YD - .36, z1 - .12), .12, .14, GOT)
n_ = 5; d_ = (bz1 - bz0) / n_
for i in range(n_): y = YD * (n_ - i) / (n_ + 1) if False else YD - YD / n_ * i - .02; hop6(m, b0 + .16, b1 - .16, 0, y, bz0 + d_ * (i + 1), bz0 + d_ * i, GOS, BVD); g = np.random.default_rng(60 + i); tuyet_phu(m, b0 + .18, b0 + .18 + g.uniform(.4, 1.1), bz0 + d_ * (i + 1) - .02, bz0 + d_ * i + .04, y, .07); tuyet_phu(m, b1 - .2 - g.uniform(.4, 1.1), b1 - .2, bz0 + d_ * (i + 1) - .02, bz0 + d_ * i + .04, y, .07)
for x in (b0, b1): thanh(m, (x, YD + .12, bz0 - .05), (x, .22, bz1 + .05), .24, .42, GOT); thanh(m, (x, YD + 1.02, bz0), (x, .98, bz1 - .05), .16, .18, GOS); thanh(m, (x, YD + 1.14, bz0), (x, 1.10, bz1 - .05), .20, .08, TT64); hop6(m, x - .19, x + .19, -.1, 1.22, bz1 + .14, bz1 - .24, GOT); tuyet_phu(m, x - .24, x + .24, bz1 + .2, bz1 - .3, 1.22, .22)
def rao(m, ds, y0=0., g=np.random.default_rng(6), h=1.2):                                    # rào gỗ: cọc đội tuyết, hai thanh ngang phủ tuyết
    ds = [np.array(p, float) for p in ds]; L = sum(np.hypot(*(b - a)) for a, b in zip(ds, ds[1:])); n = max(1, round(L / 1.9)); s = np.concatenate(([0], np.cumsum([np.hypot(*(b - a)) for a, b in zip(ds, ds[1:])]))); q = [(np.interp(t, s, [p[0] for p in ds]), np.interp(t, s, [p[1] for p in ds])) for t in np.linspace(0, L, n + 1)]
    for x, z in q: hop6(m, x - .16, x + .16, y0 - .2, y0 + h, z + .16, z - .16, GOT); tuyet_phu(m, x - .21, x + .21, z + .21, z - .21, y0 + h, .22)
    for a, b in zip(q, q[1:]):
        for y, r_ in ((.42, .13), (.86, .16)): thanh(m, (a[0], y0 + y, a[1]), (b[0], y0 + y, b[1]), .13, r_, GOS)
        thanh(m, (a[0], y0 + .98, a[1]), (b[0], y0 + .98, b[1]), .17, .07, TT64)
for ds in ([(x0 + .2, z1 - .2), (b0, z1 - .2)], [(b1, z1 - .2), (x1 - .2, z1 - .2)], [(x0 + .2, z0 + .2), (x0 + .2, z1 - .2)], [(x1 - .2, z0 + .2), (x1 - .2, z1 - .2)], [(x0 + .2, z0 + .2), (x1 - .2, z0 + .2)]): rao(m, ds, YD)
g = np.random.default_rng(8)
for x, z, a, b in ((x0 + 1.3, z0 + .9, 1.1, .7), (x1 - 1.4, z0 + .8, 1.2, .6), (x1 - 1.0, z1 - 1.0, .8, .8), (30.4, z1 - .8, 1.5, .5), (x0 + .9, z1 - 2.6, .6, 1.0)): dong_tuyet_(m, x, z, a, b, .13, YD - .02, 14, seed=int(g.integers(99)))
MH['san_tap'] = m
R2(x0 - .2, x0 + .4, z0 - .2, z1 + .2); R2(x1 - .4, x1 + .2, z0 - .2, z1 + .2); R2(x0 - .2, x1 + .2, z0 - .2, z0 + .4); R2(x0 - .2, b0 + .1, z1 - .4, z1 + .2); R2(b1 - .1, x1 + .2, z1 - .4, z1 + .2); R2(b0 - .25, b0 + .1, z1 - .4, bz1 + .2); R2(b1 - .1, b1 + .25, z1 - .4, bz1 + .2)
# ---- giá giáo, bia tập, cờ, thùng ----
_g = cat_(aK('pho_ren_kiem/ai/gia_giao2')); _g = _g.crop((13, 0, 101, _g.height - 9)); m = M(at); dun_khoi(m, _g, .26, 0, 0, .1, .82); MH['gia_giao'] = m; HV['gia_giao'] = [(3.2, .8, 0, 0)]
def bia_anh():
    n = 46; v, u = np.mgrid[0:n, 0:n]; d = np.hypot(u - 22.5, v - 22.5); g = np.random.default_rng(3); a = np.zeros((n, n, 4)); a[d < 23] = (150, 104, 66, 255)
    for r, c in ((21.4, (222, 180, 118)), (17, (196, 146, 92)), (15.6, (232, 200, 146)), (11, (190, 138, 88)), (9.6, (236, 208, 158)), (5.4, (196, 62, 54)), (2.2, (244, 214, 150))): a[d < r, :3] = c
    s = (np.floor(np.arctan2(v - 22.5, u - 22.5) * 9) % 2 > 0) & (d < 21.4); a[s, :3] *= .93; t = (d > 20) & (d < 23) & (v < 14); a[t, :3] = (238, 235, 245); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
BIA = bia_anh(); m = M(at)
for e in (-1, 1): thanh(m, (e * .75, 0, .35), (e * .12, 2.3, -.1), .14, .14, GOT)
thanh(m, (0, 0, -.8), (0, 2.2, -.1), .14, .14, GOT); i0 = len(m.v); w = 23 * U; hop6(m, 0, .01, 0, .01, .01, 0, GOT); _qa(m, BIA, (-w, .55, .34), (w, .55, .34), (w, .55 + 2 * w * 1.1, .10), (-w, .55 + 2 * w * 1.1, .10), (0, .1, 1)); tien(m, [(.05, 0), (.06, .01)], GOT, 6, 20); tuyet_phu(m, -.42, .42, .22, -.1, .55 + 2 * w * 1.1 - .04, .16); MH['bia_tap'] = m; HV['bia_tap'] = [(1.8, 1.2, 0, 0)]
CX = toi(cat_(aK('cho_tuyet/ai/co_xanh')).crop((1, 3, 49, 98)), (1.25, 1.16, 1.22))
def co_khung(k, h, tl, w):                                                                  # cờ phái Thiên Cương treo giữa hai cột gỗ
    m = M(at)
    for e in (-1, 1): thanh(m, (e * w, -.1, 0), (e * w, h, 0), .22, .22, GOS); tuyet_phu(m, e * w - .16, e * w + .16, .16, -.16, h + .12, .16); dong_tuyet_(m, e * w, .05, .55, .4, .22, seed=30 + (e > 0))
    thanh(m, (-w - .4, h - .1, 0), (w + .4, h - .1, 0), .20, .24, GOS); tuyet_phu(m, -w - .38, w + .38, .13, -.13, h + .03, .14)
    for e in (-1, 1): hop6(m, e * (w + .4) - .06, e * (w + .4) + .06, h - .28, h + .08, .16, -.16, VG, VGS)
    co_vai(m, 0, h - .24, .10, tl, .16, True, 8, CX); MH[k] = m; HV[k] = [(.5, .5, -w, 0), (.5, .5, w, 0)]
co_khung('co_phai', 5.6, 1.02, 1.2); co_khung('co_phai_n', 4.4, .86, 1.02)
m = M(at)
for x, z, a, h in ((0, 0, .62, 1.0), (1.05, .15, .46, .74)): hop6(m, x - a, x + a, 0, h, z + a * .8, z - a * .8, GOS); [hop6(m, *q, z + a * .8 + .04, z + a * .8 - .06, GOT) for q in ((x - a - .03, x - a + .14, -.02, h + .02), (x + a - .14, x + a + .03, -.02, h + .02), (x - a, x + a, h - .16, h + .02), (x - a, x + a, 0, .14))]; tuyet_phu(m, x - a - .04, x + a + .04, z + a * .8 + .05, z - a * .8 - .05, h, .26)
MH['thung'] = m; HV['thung'] = [(2.4, 1.1, .4, 0)]
# ---- cột đèn, bếp lửa, rào bờ đông ----
DENC = cat_(aD('den_cong')); DENC = toi(DENC, (1.1, 1.06, .9))
for k, e in (('den_p', 1), ('den_t', -1)):
    m = M(at); thanh(m, (0, -.1, 0), (0, 4.5, 0), .34, .34, GOS); hop6(m, -.42, .42, -.1, .5, .40, -.40, TGS, DAS); thanh(m, (-e * .5, 4.0, 0), (e * 1.55, 4.0, 0), .24, .28, GOS); thanh(m, (0, 3.1, 0), (e * .85, 3.9, 0), .16, .18, GOT); tuyet_phu(m, *sorted((-e * .5, e * 1.6)), .15, -.15, 4.14, .20); tuyet_phu(m, -.22, .22, .22, -.22, 4.5, .24); dong_tuyet_(m, 0, .1, .95, .7, .34, seed=16); den_treo(m, e * 1.15, 3.86, .0, .60, .16, .10, DENC); MH[k] = m; HV[k] = [(.9, .8, 0, 0)]
m = M(at); hop6(m, -.62, .62, -.1, .30, .58, -.58, TGT, DAS); hop6(m, -.50, .50, .3, 1.15, .46, -.46, TGS, DAS); hop6(m, -.60, .60, 1.15, 1.34, .56, -.56, TG, DAS); tien(m, [(.24, 1.34), (.50, 1.52), (.60, 1.82), (.50, 1.84), (.10, 1.66)], phang((86, 66, 70)), 10, 24)
for t in np.linspace(0, 6.283, 9)[:-1]: thanh(m, (.40 * math.sin(t), 1.36, .40 * math.cos(t)), (.64 * math.sin(t), 2.04, .64 * math.cos(t)), .07, .07, phang((112, 86, 74)))
dong_tuyet_(m, 0, .15, 1.25, .95, .26, seed=17); MH['bep_lua'] = m; HV['bep_lua'] = [(1.5, 1.3, 0, 0)]
RAO = [[(31.4, -13.4), (32.4, -8.6)], [(33.2, 1.6), (33.8, 5.0), (36.6, 10.6)]]; m = M(at)
for ds in RAO:
    rao(m, ds)
    for a, b in zip(ds, ds[1:]): RANH.append((math.dist(a, b) + .3, .5, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
MH['rao_go'] = m; moc('san, den')

# ======================== lau khô ven hồ, bụi, mảnh băng ========================
LK = cat_(Image.open(G + '/gen_ai/ban_do/hoa/hoang_sa/ai/lau.png').convert('RGBA')); LK = toi(LK, (1.02, .88, .74), .16)
for k, tl, lat in (('lau_0', .60, 0), ('lau_1', .50, 1), ('lau_2', .40, 0)): m = M(at); phong_m(m, ImageOps.mirror(LK) if lat else LK, 12, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .45, 0, .4, 3.4 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .1, 1.7 * tl, .9 * tl, .5 * tl, seed=40 + lat); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[k] = m
def manh_bang(k, ds, seed):                                                                  # mảnh băng trôi: mặt tuyết trắng, cạnh xanh; gốc toạ độ ở tâm để nhấp nhô
    g = np.random.default_rng(seed); m = M(at); n = 9; th = np.linspace(0, 2 * math.pi, n + 1); r = g.uniform(.82, 1.12, n); r = np.append(r, r[0]); a, b = ds; E = np.stack([np.sin(th) * r * a, np.cos(th) * r * b], 1)
    luoi(m, np.array([np.stack([E[:, 0] * k_, np.full(n + 1, y), E[:, 1] * k_], 1) for k_, y in ((.90, -.34), (1.03, -.10), (1.0, .12))]), bang_anh(120, 24, (176, 214, 242), (92, 148, 206), seed, .05), np.stack(np.meshgrid(np.linspace(1, 118, n + 1), (22, 12, 1.)), -1))
    luoi(m, np.array([np.stack([E[:, 0] * k_, np.full(n + 1, y), E[:, 1] * k_], 1) for k_, y in ((1.02, .10), (.96, .19), (.5, .22), (.01, .22))]), TT, np.stack(np.meshgrid(np.linspace(3, 220, n + 1), (190, 180, 150, 120.)), -1)); MH[k] = m
manh_bang('manh_0', (1.25, .72), 61); manh_bang('manh_1', (.85, .52), 62); manh_bang('manh_2', (.55, .36), 63)
m = M(at)                                                                                   # vách tuyết quanh hồ và vách băng quanh chỗ vỡ: từng lớp lùi dần như khe nứt
def lop(hinh, X0_, X1_, Z0_, Z1_, ds, g=np.random.default_rng(3)):
    h_, w_ = round((Z1_ - Z0_) / U / 2), round((X1_ - X0_) / U / 2); v, u = np.mgrid[0:h_, 0:w_]; f = hinh((X0_ + (u + .5) * 2 * U).astype(np.float32), (Z0_ + (v + .5) * 2 * U).astype(np.float32))
    for y, e, c in ds: n = g.random((h_, w_)); a = np.dstack([np.array(c, float) * (1 + .08 * (n > .75))[..., None], ((f < e + .05 * n) & (f > -.5)) * 255.]); _qa(m, Image.fromarray(a.clip(0, 255).astype(np.uint8)), (X0_, y, Z1_), (X1_, y, Z1_), (X1_, y, Z0_), (X0_, y, Z0_), (0, 1, 0))
for (cx, cz), ds in LO: rx, rz = max(abs(a) for a, _ in ds) + 1, max(abs(b) for _, b in ds) + 1; lop(lo_f, cx - rx, cx + rx, cz - rz, cz + rz, ((YB - .10, .02, (178, 214, 242)), (YB - .20, .07, (122, 172, 218)), (YB - .30, .12, (84, 134, 188))))
MH['vach_lo'] = m; m = M(at); lop(ho_f, hx0, hx1, hz0, hz1, ((-.12, .0, (176, 190, 226)), (-.23, .05, (146, 164, 212)))); MH['vach_ho'] = m; moc('do het')
