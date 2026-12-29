# Phần giữa của tools/kim_kiem_trung_chan.py: vách, bậc đá, cầu treo, đảo đá nổi, nhà đá, đèn, cờ, rào, tảng đá cắm kiếm, bia, cây.
khuc("aD = lambda k:", "# ---- vách bắc:"); khuc("def hang(m,", "m = M(at); hang(m, MEP, .1"); khuc("def ranh_doan(", "# ---- đá mép map"); khuc("def phien_(", "BM, BD_ ="); khuc("def dong_tuyet_(", "m = M(at); dong_tuyet_"); GOT, GOS = mau_lai(GO_T, (122, 98, 92), 74.), mau_lai(GO_S, (156, 126, 108), 100.)      # gỗ sáng hơn Chiến Trường Cổ, vì map này là đêm
aC_ = aC
def aC(k):                                                                                  # kiếm sáng thép, chuôi vàng để nổi trong đêm
    a = np.array(aC_(k)).astype(float); v = a[..., 0] > a[..., 2] + 12; a[..., :3] = np.where(v[..., None], a[..., :3] * np.array((1.75, 1.45, .95)) + 10, a[..., :3] * np.array((1.65, 1.62, 1.72)) + 14); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
khuc("def kiem(k, im", "moc('kiem', )")
RANH.clear()
def R2(x0, x1, z0, z1, q=0.): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, q))
khuc("def nhat_do(", "TU = [tung_("); khuc("TU = [tung_(", "for i, (j, tl) in enumerate("); khuc("def nho(k, im, tl", "nho('bui_0'"); moc('do cu')

# ======================== vách bắc và hai bên bậc đá ========================
MEP = [(-47, -9.0), (-42, -11.4), (-39, -18.6), (-30, -20.8), (-20, -20.6), (-13, -19), (-9.6, -17.6), (-6.4, -17.4)]
m = M(at); hang(m, MEP, .1, 1.5, 2.1, 2.6, 4.6, 1.5, 1, det=.62); hang(m, MEP, 1.9, 1.9, 2.7, 6.2, 8.4, 1.4, 2, False); MH['vach_b0'] = m
m = M(at); hang(m, MEP[:-1], 4.0, 2.4, 3.2, 10.4, 13.0, 1.35, 3, False, tru=((-9, 0),)); hang(m, MEP[1:-1], 7.4, 2.8, 3.8, 15.0, 18.4, 1.35, 4, False, tru=((-11, 0),)); hang(m, [(-46, -31), (-10, -32)], 0, 3.4, 4.6, 20, 24, 1.3, 9, False); MH['vach_b1'] = m
BXA = lambda z: HL * min(1, max(0, (ZB - z) / SB)); BX2 = lambda z: HL + 9 * min(1, max(0, (-32 - z) / 17.4)); g_ = np.random.default_rng(15); hs = lambda: int(g_.integers(1 << 30))
m = M(at)
for z in (-18.4, -21.4, -24.4): khoi_da_(m, 6.5 + g_.uniform(-.15, .15), z, 1.7, 1.75, BXA(z) + g_.uniform(.7, 1.3), seed=hs(), chan=z > -19); khoi_da_(m, -6.5 - g_.uniform(0, .2), z, 1.7, 1.75, BXA(z) + g_.uniform(1.0, 1.9), seed=hs(), chan=False)
for z in (-19.4, -23.6): khoi_da_(m, 6.8, z, 2.1, 2.2, 7.2, -8., seed=hs(), chan=False)                    # chân đá thò xuống vực
khoi_da_(m, 6.6, -29.4, 1.9, 2.3, 4.6, 0, seed=hs(), chan=False); khoi_da_(m, 6.4, -29.2, 2.3, 2.8, 8, -8.4, seed=hs(), chan=False); khoi_da_(m, 5.8, -30, 2.6, 3.0, 8, -17, seed=hs(), chan=False)
for z in (-34.6, -38.4, -42.4, -46.6): khoi_da_(m, 5.7, z, 1.9, 2.1, BX2(z) + g_.uniform(.5, 1.4) - 5.6, 5.6, seed=hs(), chan=False); khoi_da_(m, 6.2, z, 2.4, 2.4, 13.4, -7.4, seed=hs(), chan=False); khoi_da_(m, -6.4, z, 2.4, 2.4, BX2(z) + g_.uniform(1.6, 3.4), seed=hs(), chan=False)
for x, z, h in ((-11, -36, 16), (-10.4, -42, 20), (-6, -51, 21), (0, -53, 17), (6.6, -51.6, 18.5)): khoi_da_(m, x, z, 3.4, 2.6, h, seed=hs(), chan=False)
MH['vach_bac_da'] = m
ranh_doan([(-46, -9.0), (-41.6, -11.3), (-38.8, -18.4), (-30, -20.6), (-20, -20.4), (-13, -18.8), (-9.6, -17.4), (-5, -17.0)])
ranh_doan([(5, -17.0), (9, -16.6), (13, -17.6), (20, -16.6), (28, -16.6), (36, -15.0), (46, -14.6)], 1.2)
for x in (6.5, -6.5): R2(x - 1.7, x + 1.7, -20, -16.6)
# ---- đá mép map (x, z, nửa rộng, nửa sâu, cao) ----
VIEN = [(-42.6, 3, 2.3, 2, 2.8), (-42, 11, 2.8, 2.3, 3.0), (-41, 20, 3.4, 2.4, 2.9), (-37.4, 28.0, 5.6, 2.2, 1.9), (-23, 29.2, 5.4, 1.5, 1.6), (-11, 29.8, 5.2, 1.3, 1.4), (3, 30.4, 7.4, 1.0, 1.2), (16, 29.6, 5, 1.4, 1.5), (27, 28.6, 5.4, 2.0, 1.8), (38, 26.8, 5.4, 3.0, 2.4), (42, 17, 2.8, 2.6, 2.8), (42.6, 9, 2.3, 2.3, 2.6), (-43, -4, 2.0, 2.2, 2.8)]; g_ = np.random.default_rng(24)
for i, (x, z, a, b, h) in enumerate(VIEN):
    m = M(at); so = 1 if a < 2.5 else 2 if a < 4.4 else 3
    for j in range(so): w = a / so * (1.18 if so > 1 else 1); q = x + (j - (so - 1) / 2) * 2 * a / so * .94; khoi_da_(m, q, z + g_.uniform(-.3, .2), w, b * g_.uniform(.86, 1.05), h * g_.uniform(.74, 1.12), seed=600 + i * 7 + j)
    e = g_.choice((-1, 1)); khoi_da_(m, x + e * a * .72, z + b * .78, a * .24 + .3, .55, h * .36, seed=950 + i, bang=False); MH[f'da_vien_{i}'] = m; chan_da(x, z, a, b)
m = M(at)
for i, (x, z, a, b, h) in enumerate(((-51, -3, 4, 3, 5), (-52, -11, 4.4, 3, 8), (-51.6, 6.6, 4, 3, 4.4), (-52, 17, 4.4, 3, 4), (-52, 27, 4.6, 3, 3.6), (-50, 37, 5, 2.6, 2.6), (-38, 38.4, 5, 2.4, 2.2), (52, 5, 4.4, 3, 3.4), (53, 14, 4.4, 3, 4), (52.4, 24, 4.8, 3, 4), (50, 36, 5, 2.6, 2.6), (38, 37, 5, 2.4, 2.2), (-60, -8, 5, 4, 8), (-60, 4, 5, 4, 5), (-60, 18, 5, 4, 5), (61, 6, 5, 4, 5), (61, 20, 5, 4, 5), (-24, 39.6, 5, 2, 1.7), (24, 39.4, 5, 2, 1.8))): khoi_da_(m, x, z, a, b, h, seed=1400 + i)
MH['da_xa'] = m; moc('da')

# ======================== bậc đá, chiếu nghỉ ========================
BM, BD_ = phien_(300, 60, (186, 185, 210), 34, 12, 1), phien_(300, 24, (104, 103, 134), 34, 8, 2); LAT = phien_(320, 130, (158, 154, 176), 36, 30, 4, .08); m = M(at); cau_thang(m, 7.6, HL, SB, BM, BD_, TGS, DAS, .56, .50, .30); g_ = np.random.default_rng(3)
def tuyet_bac(m, n, w, d):
    for i in range(n):
        y, z = (i + 1) * .3, -i * d
        for e in (-1, 1): r_ = g_.uniform(.4, 1.5); a, b = sorted((e * w, e * (w - r_))); tuyet_phu(m, a, b, z - .02, z - d * .96, y, .12)
        if g_.random() < .55: a = g_.uniform(-w + 1.2, w - 2.2); tuyet_phu(m, a, a + g_.uniform(.5, 1.4), z - .02, z - d * .94, y, .07)
tuyet_bac(m, 20, 3.8, .58); doi_m(m, 0, 0, 0, ZB); i0 = len(m.v); cau_thang(m, 6.4, 9, 17.4, BM, BD_, TGS, DAS, .56, .50, .30); tuyet_bac_ = None; doi_m(m, i0, 0, HL, -32); i1 = len(m.v); tuyet_bac(m, 30, 3.2, .58); doi_m(m, i1, 0, HL, -32)
def tru(m, x, y, z, h=1.5, a=.34): hop6(m, x - a, x + a, y - .1, y + h, z + a, z - a, TGS, DAS); hop6(m, x - a - .12, x + a + .12, y + h, y + h + .22, z + a + .12, z - a - .12, DAN, DAS); tuyet_phu(m, x - a - .14, x + a + .14, z + a + .14, z - a - .14, y + h + .22, .26)
for e in (-1, 1):
    for z in (-15.0, -19.2, -23.4, -27.2): tru(m, e * 4.1, max(0, BXA(z)), z, 1.75 if z == -15.0 else 1.55)
    for q in (.02, .28, .54, .8): tru(m, e * 3.5, HL + 9 * q, -32 - 17.4 * q, 1.5)
hop6(m, -4.4, 8.6, HL - .9, HL, -27.0, -32.3, TG, LAT); hop6(m, -4.5, 8.7, HL - .22, HL + .01, -26.95, -32.0, DAN, LAT); hop6(m, -4.4, 8.4, 0, HL - .9, -27.6, -32.2, TGT)
def lan_da(m, x0, x1, z0, z1, y, h=.95): hop6(m, x0, x1, y, y + h, z1, z0, TGS, DAS); tuyet_phu(m, x0 - .04, x1 + .04, z1 + .04, z0 - .04, y + h, .2)      # lan can đá thấp
lan_da(m, 4.5, 8.4, -27.3, -26.95, HL, .7); lan_da(m, 4.0, 8.4, -32.1, -31.75, HL); lan_da(m, -4.5, -4.15, -31.9, -27.3, HL, .8)
for x, z in ((8.4, -27.15), (8.4, -31.9)): tru(m, x, HL, z, 1.2, .3)
for i, (x, z, a, b) in enumerate(((-3.5, -30.8, 1.3, 1.0), (-3.8, -28.2, .8, .9), (5.6, -27.7, 1.5, .5), (4.6, -31.4, 1.2, .6), (7.7, -28.2, .7, .5))): dong_tuyet_(m, x, z, a, b, .16, HL - .02, 14, seed=40 + i)
MH['bac_da'] = m; R2(-5.6, -3.75, -27.2, ZB + .5); R2(3.75, 5.6, -27.2, ZB + .5); R2(3.75, 9.4, -27.4, -26.4); R2(-5.6, -4.1, -32.6, -26.6); R2(-5.6, -3.15, -39, -31.7); R2(3.15, 9.4, -39, -31.7); R2(-4, 4, -39, -37.8); moc('bac')

# ======================== cầu treo ========================
CAU1 = ((8.5, HL - .02, -29.6), (20.5, HL - .02, -30.0)); VG_ = .62; GO_CAU = [mau_lai(GO_S, c, 100.) for c in ((226, 176, 140), (196, 152, 126), (244, 196, 156))]; DAY = phang((196, 162, 120))
def cau_treo(k, A, B, w, vong_, la=.14):
    m = M(at); A, B = np.array(A, float), np.array(B, float); d = B - A; L = math.hypot(d[0], d[2]); s = np.array((-d[2], 0, d[0])) / L * w / 2; i0 = len(m.v); f = lambda t, h=0.: A + d * t + np.array((0, h - vong_ * 4 * t * (1 - t), 0)); n = round(L / .40); g = np.random.default_rng(5)
    for i in range(n):
        t = (i + .5) / n; du = .07 * math.sin(i * 2.3); p = f(t); thanh(m, p - s * 1.04 + d / L * du - (0, .05, 0), p + s * 1.04 + d / L * du * .4 - (0, .05, 0), .33, .09, GO_CAU[i * 5 % 3])
        if g.random() < .62: a, b = sorted(g.uniform(-.95, .95, 2)); b - a > .3 and thanh(m, p + s * a + (0, .015, 0), p + s * b + (0, .015, 0), .26, .06, TT64)
    T = np.linspace(0, 1, max(7, round(L / .9)))
    for sd in (-1, 1):
        ong(m, [f(t, -.1) + s * sd for t in T], [.08] * len(T), DAY, 6); ong(m, [f(t, 1.12 - .16 * 4 * t * (1 - t)) + s * sd * 1.06 for t in T], [.085] * len(T), DAY, 6)
        for t in T[1:-1]: ong(m, [f(t, -.1) + s * sd, f(t, .5) + s * sd * 1.06, f(t, 1.1 - .16 * 4 * t * (1 - t)) + s * sd * 1.06], [.04] * 3, DAY, 5)
    vai_rung(m, i0, lambda p: la * (lambda t: 4 * t * (1 - t) if 0 < t < 1 else 0)(float(((np.asarray(p) - A) @ d) / (d @ d))), 0)
    for P_ in (A, B):
        for q in (P_ + s * 1.1, P_ - s * 1.1): hop6(m, q[0] - .18, q[0] + .18, q[1] - .5, q[1] + 1.55, q[2] + .18, q[2] - .18, GOT); hop6(m, q[0] - .24, q[0] + .24, q[1] + 1.0, q[1] + 1.2, q[2] + .24, q[2] - .24, DAY); tuyet_phu(m, q[0] - .24, q[0] + .24, q[2] + .24, q[2] - .24, q[1] + 1.55, .22)
    MH[k] = m
cau_treo('cau_treo', *CAU1, 2.4, VG_)
q_ = np.array((CAU1[1][0] - CAU1[0][0], CAU1[1][2] - CAU1[0][2])); goc_c = -math.degrees(math.atan2(q_[1], q_[0])); q_ /= np.hypot(*q_)
for e in (-1, 1): RANH.append((11.8, .5, (CAU1[0][0] + CAU1[1][0]) / 2 + .1 - q_[1] * e * 1.42, (CAU1[0][2] + CAU1[1][2]) / 2 + q_[0] * e * 1.42, goc_c))
R2(8.45, 9.2, -28.3, -26.4); R2(8.45, 9.2, -32.4, -30.95)

# ======================== đảo đá nổi ========================
def dao_da(m, ds, y, sau, seed):                                                             # ds: viền mặt đảo; mặt tuyết phẳng, mép tuyết phồng, dưới là khối đá nhọn dần, gãy cạnh
    g = np.random.default_rng(seed); P = np.array(ds, float); s = 2 if len(P) < 12 else 1; P = np.concatenate([P[i] + (P[(i + 1) % len(P)] - P[i]) * np.linspace(0, 1, s, endpoint=False)[:, None] for i in range(len(P))]); c = P.mean(0)
    if (np.roll(P[:, 0], -1) * P[:, 1] - P[:, 0] * np.roll(P[:, 1], -1)).sum() < 0: P = P[::-1]                                                   # đi ngược chiều kim đồng hồ nhìn từ trên (nam -> đông -> bắc)
    n = len(P); r = P - c; r = r * g.uniform(.99, 1.05, (n, 1)); J = np.arange(n + 1) % n; e_ = [1.0, 1.0, .93, .80, .60, .38, .14]; d_ = [.0, .10, .24, .42, .62, .82, 1.]; le = g.uniform(-.12, .12, 2) * sau
    W_ = [np.stack([c[0] + (r[J, 0] * w_[J]) * e + le[0] * q, y - .25 - sau * q * h_[J], c[1] + (r[J, 1] * w_[J]) * e + le[1] * q], 1) for e, q in zip(e_, d_) for w_, h_ in ((g.uniform(.90, 1.10, n) if 0 < q < 1 else np.ones(n), g.uniform(.86, 1.14, n) if q > .1 else np.ones(n)),)]; ax, ay = m.at.patch(DAI); vk = min(CS / U, (VH - 4) / (sau * 1.3))
    for j in range(n):
        u0 = g.uniform(2, 1300)
        for i in range(len(W_) - 1):
            a, b, c_, d = W_[i + 1][j], W_[i + 1][j + 1], W_[i][j + 1], W_[i][j]; e = np.cross(b - a, d - a); l_ = np.linalg.norm(e)
            if l_ < 1e-6 or e[2] / l_ < -.75: continue
            w = min(190, np.linalg.norm(d - c_) / U); va, vb = 2 + (y - a[1]) * vk, 2 + (y - d[1]) * vk; m.quad(a, b, c_, d, (ax + u0, ay + min(VH - 3, vb), ax + u0 + w, ay + min(VH - 2, va)), tuple(e / l_))
            if 0 < i < 4 and g.random() < .22 and e[2] > 0: p_ = (np.asarray(d) + c_) / 2; dong_tuyet_(m, p_[0], p_[2] - .1, .5, .3, .26, p_[1] - .1, 8, seed=int(g.integers(9999)))
    k = 3; T_ = np.concatenate([W_[0][j] + (W_[0][j + 1] - W_[0][j]) * np.linspace(0, 1, k, endpoint=False)[:, None] for j in range(n)] + [W_[0][:1]]); K = len(T_) - 1; ct = np.array((c[0], y, c[1])); on = nd.gaussian_filter1d(g.standard_normal(K), .9, mode='wrap'); on = np.append(on, on[0]) / np.abs(on).max(); Q = []
    for e, yy in ((1.01, -.46), (1.035, -.16), (1.0, .07), (.92, .05), (.7, .02), (.4, .015), (.004, .01)): q = ct + (T_ - ct) * np.array((e, 0, e)); q[:, 1] = y + yy + (.10 * on if e > .99 else 0); Q.append(q)
    Q = np.array(Q); luoi(m, Q, TT, np.stack([8 + (Q[..., 0] - Q[..., 0].min()) / U % 604, 194 - np.clip((Q[..., 2].max() - Q[..., 2]) / U * .5, 0, 190)], -1))
m = M(at); dao_da(m, DAO, HL, 8.4, 61)
for x, z, a, b, h in ((23.4, -34.4, .9, .7, 1.3), (33.6, -31.6, .8, .9, 1.5), (30.6, -35.0, 1.2, .7, 1.7), (24.2, -25.7, .8, .6, .9)): khoi_da_(m, x, z, a, b, h, HL, seed=int(x * 10)); R2(x - a, x + a, z - b, z + b)
MH['dao_lon'] = m; DAON = [(40, -31, 2.8, 5.2, 5.4), (16, -20.6, 1.9, 1.0, 4.4), (40.6, -20.8, 1.9, -.4, 4.2), (13.6, -37, 1.5, 8.2, 3.6), (50, -36, 3.2, 8, 6), (30, -43, 2.2, 9.4, 5), (54, -25, 2.2, 2.4, 4.6)]
for i, (x, z, a, y, sau) in enumerate(DAON):
    g = np.random.default_rng(70 + i); m = M(at); dao_da(m, [(x + a * math.sin(t) * g.uniform(.86, 1.12), z + a * .74 * math.cos(t) * g.uniform(.86, 1.12)) for t in np.linspace(0, 2 * math.pi, 11)[:-1]], y, sau, 80 + i)
    khoi_da_(m, x - a * .34, z - a * .22, a * .42, a * .32, a * .42, y, seed=90 + i, chan=False); MH[f'dao_nho_{i}'] = m
E_ = [np.array(p, float) for p in DAO]; E_ = E_[-1:] + E_[:-1]
for a, b in zip(DAO, DAO[1:] + DAO[:1]):
    for p, q in ([((20.6, -27), (20.42, -28.7)), ((20.2, -31.2), (20, -33.4))] if b == DAO[0] else [(a, b)]):
        p, q = np.array(p, float), np.array(q, float); d = q - p; L = np.hypot(*d); n_ = np.array((-d[1], d[0])) / L; n_ = n_ if n_ @ (p - np.array((27.5, -30.5))) > 0 else -n_; o = (p + q) / 2 + n_ * .15; RANH.append((L + .3, .6, o[0], o[1], -math.degrees(math.atan2(d[1], d[0]))))
moc('dao, cau')

# ======================== nhà đá người trông mộ ========================
def dem(im, k, giu=True):                                                                    # xuống màu đêm, giữ nguyên chỗ có đèn
    a = np.array(im.convert('RGBA')).astype(float); s_ = (a[..., 0] > 190) & (a[..., 1] > 130) & (a[..., 2] < 150) & giu; L_ = lum(a)[..., None]; b = (a[..., :3] * .55 + L_ * np.array((.45, .45, .50))) * np.array(k); a[..., :3] = np.where(s_[..., None], a[..., :3], b); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
DGH = da_xay((104, 103, 128)); MN = dem(aN('mat_nha'), (.80, .80, .96)); MA_ = aN('mai_nha'); _m = np.array(MA_).astype(float); _al = _m[..., 3] > 127; _L = lum(_m); _g2 = np.random.default_rng(2)
_n = nd.gaussian_filter(_g2.standard_normal((84, 196)), (2.4, 3.4)); _n = np.kron(_n / _n.std(), np.ones((2, 2))); _yy = np.arange(168)[:, None]; _vien = nd.binary_erosion(_al, np.ones((3, 5))); _go = (_m[..., 0] > _m[..., 2] + 14)
_tu = _vien & ~_go & (_yy > 50) & (_yy < 144) & (_n + .5 * np.sin(np.arange(392) * 2 * math.pi / 19.4)[None] + .006 * (_yy - 60) > .15); _mt = np.where((_n > .9)[..., None], (226, 226, 242), np.where((np.roll(_tu, -2, 0) & np.roll(_tu, 2, 0))[..., None], (206, 208, 232), (160, 166, 206))); _m[..., :3] = np.where(_go[..., None], _m[..., :3] * np.array((.74, .70, .72)), _m[..., :3] * np.array((.80, .80, 1.0))); _m[_tu, :3] = _mt[_tu]; MAI = Image.fromarray(_m.clip(0, 255).astype(np.uint8))      # tuyết phủ gần kín mái như ảnh gốc
XN, ZN = -29.8, -7.6; WN, HN = MN.width * U, MN.height * U / .839; ZSN = ZN - 8.6; m = M(at); dun_khoi(m, MN, .3, XN, 0, ZN)
for s in (-1, 1): x = XN + s * (WN / 2 - .02); _qa(m, lat2(DGH, 8.6 / U, HN * .839 / U), *(((x, 0, ZN), (x, 0, ZSN), (x, HN, ZSN), (x, HN, ZN)) if s > 0 else ((x, 0, ZSN), (x, 0, ZN), (x, HN, ZN), (x, HN, ZSN))), (s, 0, 0)); hop6(m, *sorted((x - s * .5, x + s * .06)), 0, HN, ZN + .06, ZN - .5, GOT)
hop6(m, XN - WN / 2 - .25, XN + WN / 2 + .25, -.1, .34, ZN + .32, ZN - .1, TGT, DAN); tuyet_phu(m, XN - WN / 2 - .25, XN - .2, ZN + .34, ZN + .02, .34, .16); tuyet_phu(m, XN + 4.2, XN + WN / 2 + .25, ZN + .34, ZN + .02, .34, .16)
XC = XN + 50 * U; hop6(m, XC - 1.9, XC + 1.9, -.1, .22, ZN + 1.5, ZN, DAN, LAT); hop6(m, XC - 1.6, XC + 1.6, .2, .40, ZN + .9, ZN, DAN, LAT); tuyet_phu(m, XC - 1.9, XC - .9, ZN + 1.5, ZN + .9, .22, .1)
mai_khoi(m, MAI, 47, 144, [(47, 78), (64, 74), (80, 67), (96, 56), (104, 47), (112, 35), (122, 14), (144, 8)], HN - .12, ZN - 4.3, 4.95, MAI.crop((177, 64, 216, 134)), GOT, x=XN); MH['nha_da'] = m; R2(XN - WN / 2 - .1, XN + WN / 2 + .1, ZSN, ZN + .25)
def thung(k, x, z, a, h): m = M(at); hop6(m, -a, a, 0, h, a * .9, -a * .9, GOS); [hop6(m, *q, GOT) for q in ((-a - .05, -a + .2, -.02, h + .04, a * .9 + .05, a * .9 - .2), (a - .2, a + .05, -.02, h + .04, a * .9 + .05, a * .9 - .2), (-a, a, h - .22, h + .03, a * .9 + .04, a * .9 - .1), (-a, a, 0, .2, a * .9 + .04, a * .9 - .1))]; thanh(m, (-a + .2, .2, a * .9 + .03), (a - .2, h - .2, a * .9 + .03), .06, .18, GOT); tuyet_phu(m, -a - .05, a + .05, a * .9 + .08, -a * .9 - .05, h, .34); MH[k] = m; HV[k] = [(2 * a + .1, 1.8 * a + .1, 0, 0)]
thung('thung_0', 0, 0, 1.1, 1.7); thung('thung_1', 0, 0, .78, 1.15)
# ======================== đèn đá, cờ, rào ========================
DL = cat_(aN('den_lon'))
for k, tl in (('den_to', 1.12), ('den_vua', .84)): m = M(at); phong_m(m, DL, 11, 3); m.v = [np.asarray(p) * np.array((tl, tl, tl * 1.5)) for p in m.v]; dong_tuyet_(m, 0, .25, 1.5 * tl, .9 * tl, .34, seed=12); MH[k] = m; HV[k] = [(round(2.1 * tl, 1), round(1.3 * tl, 1), 0, 0)]
_c = np.array(aN('co_trang').crop((46, 9, 83, 125))); _yy, _xx = np.mgrid[:_c.shape[0], :_c.shape[1]]; _v = (_xx >= 9) & (_yy >= 18) & (_yy < 86); CV, CC_ = _c.copy(), _c.copy(); CV[~_v] = 0; CC_[_v] = 0; CV, CC_ = Image.fromarray(CV).crop((9, 18, 37, 86)), Image.fromarray(CC_)
for k, lat, tl in (('co_0', 1, 1.42), ('co_1', -1, 1.42), ('co_2', 1, 1.12)):
    m = M(at); w = CC_.width; c1, c2 = (CC_, CV) if lat > 0 else (ImageOps.mirror(CC_), ImageOps.mirror(CV)); dun_khoi(m, c1, .26, lat * (w / 2 - 7) * U * tl, -.05, .13, tl, sau=True); co_vai(m, lat * (9 + 14 - 7) * U * tl, (116 - 18) * U * DOC * tl - .05, .02, tl, .34, True, 8, c2); tien(m, [(.6, -.05), (.42, .12), (.18, .24), (0, .28)], TT64, 9, 40); MH['co_trang_' + k[-1]] = m; HV['co_trang_' + k[-1]] = [(.6, .6, 0, 0)]
m = M(at); g_ = np.random.default_rng(6); RAO = [[(13, -15.8), (21, -15.6)], [(27, -14.8), (35, -13.4), (43.6, -13.4)], [(30, 5), (38, 3.4), (43.6, 3)]]
for ds in RAO:
    ds = [np.array(p, float) for p in ds]; L = sum(np.hypot(*(b - a)) for a, b in zip(ds, ds[1:])); n = round(L / 1.9); s = np.concatenate(([0], np.cumsum([np.hypot(*(b - a)) for a, b in zip(ds, ds[1:])]))); q = [(np.interp(t, s, [p[0] for p in ds]), np.interp(t, s, [p[1] for p in ds])) for t in np.linspace(0, L, n + 1)]; ng = [g_.uniform(-.06, .06) for _ in q]
    for (x, z), e in zip(q, ng): thanh(m, (x, -.2, z), (x + e, 1.55, z), .30, .30, GOT); tuyet_phu(m, x + e - .2, x + e + .2, z + .2, z - .2, 1.55, .22)
    for (a, e), (b, f_) in zip(zip(q, ng), zip(q[1:], ng[1:])):
        for y, r_ in ((.55, .15), (1.15, .18)): thanh(m, (a[0], y + e * .5, a[1] + .04), (b[0], y + f_ * .5, b[1] + .04), .14, r_, GOS)
        thanh(m, (a[0] + .16, 1.27 + e * .5, a[1] + .04), (b[0] - .16, 1.27 + f_ * .5, b[1] + .04), .18, .08, TT64)
    for a, b in zip(ds, ds[1:]): d = b - a; o = (a + b) / 2; RANH.append((np.hypot(*d) + .3, .5, o[0], o[1], -math.degrees(math.atan2(d[1], d[0]))))
MH['rao_go'] = m; moc('nha, den, co')

# ======================== tảng đá cắm kiếm, bia đá, cây ========================
def cao_luoi(m, x, z, r=.45): v = np.array(m.v); q = v[np.hypot(v[:, 0] - x, v[:, 2] - z) < r]; return float(np.percentile(q[:, 1], 80)) if len(q) else 0.
CAM = []                                                                                    # kiếm cắm trên đá: (x, y, z, loại)
for i, (x, z, a) in enumerate(TANG):
    m = M(at); khoi_da_(m, x, z, a * .95, a * .60, a * 1.06, seed=310 + i); khoi_da_(m, x + (-1) ** i * a * .8, z + a * .42, a * .34, a * .26, a * .4, seed=340 + i, bang=False); MH[f'tang_{i}'] = m; chan_da(x, z, a * .95, a * .60)
    for dx, dz, t in ((-.42, -.10, 1), (.34, -.18, 0), (.02, .06, 2))[:3 if a > 2.3 else 2]: px, pz = x + dx * a, z + dz * a; CAM.append((px, cao_luoi(m, px, pz) - .1, pz, t))
for k, ds in (('vach_b0', ((-14, -20.8), (-24, -22.6), (-33, -23.6), (-17.6, -21.6), (-27.6, -22.4), (-10.4, -19.6), (-36.4, -21.6))), ('vach_b1', ((-20, -26), (-30, -26.4), (-14.4, -24.8)))): CAM += [(x, cao_luoi(MH[k], x, z, .8) - .15, z, i % 3) for i, (x, z) in enumerate(ds)]
for i, (x, z, a, y, _) in enumerate(DAON): CAM += [(x + a * u, (cao_luoi(MH[f'dao_nho_{i}'], x + a * u, z + a * w, .5)) - .12, z + a * w, t) for u, w, t in ((-.3, -.18, 1), (.36, .12, 0), (.0, .3, 2))[:3 if a > 2.4 else 2]]
CAM += [(x, HL, z, t) for x, z, t in ((24, -32, 1), (27.4, -34, 0), (32, -29.4, 2), (28.4, -26.6, 1), (24.8, -27.0, 0))]
m = M(at); phong_m(m, dem(cat_(aN('bia_da')), (1., 1., 1.08), False), 20, 3); m.v = [np.asarray(p) * np.array((1.22, 1.2, 1.5)) for p in m.v]; dong_tuyet_(m, 0, .5, 2.6, 1.1, .6, seed=14); MH['bia_da'] = m; HV['bia_da'] = [(3.6, 2.0, 0, -.1)]
BT = cat_(aN('bui_tuyet'))
for i, (tl, lat) in enumerate(((1.0, 0), (.8, 1), (.58, 0))): m = M(at); phong_m(m, ImageOps.mirror(BT) if lat else BT, 16, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .22, 0, 1.4 * tl, 4 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .15, 1.5 * tl, .9 * tl, .34 * tl, seed=21 + i); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'bui_tuyet_{i}'] = m; HV[f'bui_tuyet_{i}'] = [(round(1.7 * tl, 1), round(1.0 * tl, 1), 0, 0)]
for i, (j, tl) in enumerate(((0, .74), (1, .58))): m = M(at); phong_m(m, TU[j], 20, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .30, 0, 3.2 * tl, 9 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .2, 2.6 * tl, 1.6 * tl, .5 * tl, seed=11); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'tung_{i}'] = m; HV[f'tung_{i}'] = [(round(2.4 * tl, 1), round(1.5 * tl, 1), 0, 0)]
_k = np.array(cat_(aD('co'))).astype(float); _L = lum(_k); _s = (_k[..., 2] >= _k[..., 0] - 4) & (_L > 96); _k[..., :3] = np.where(_s[..., None], np.where((_L > 170)[..., None], (218, 217, 236), (178, 180, 212)), (.45 + .55 * _L / 116)[..., None] * np.array((128., 116, 126))); CKD = Image.fromarray(_k.clip(0, 255).astype(np.uint8)); nho('co_kho_0', CKD, .92, .5, .06); nho('co_kho_1', ImageOps.mirror(CKD), .70, .5, .06)
moc('do')
