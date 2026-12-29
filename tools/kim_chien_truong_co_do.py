# Phần giữa của tools/kim_chien_truong_co.py: đá khối phủ tuyết, bậc đá, thành cổ, lò lửa, tháp canh, sọ quỷ, xương, kiếm, cờ rách, trống, tùng, cỏ.
aD = lambda k: aK('dong_tuyet/ai/' + k)
def tuyet_anh(w, h, seed=3):                                                                # mặt tuyết trên đá, cùng tông mặt đất
    g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((h // 2, w // 2)), (2.2, 6), mode='wrap'); n = np.kron(n / n.std(), np.ones((2, 2))) + (np.kron(g.random((h // 2, w // 2)), np.ones((2, 2))) - .5) * .5; T_ = np.array([(182, 184, 214), (202, 202, 226), (218, 216, 234), (232, 229, 241)], float); return YS(T_[np.digitize(n, (-1.1, -.3, .7))])
TT = tuyet_anh(620, 200); TT64 = TT.crop((0, 0, 64, 64))
def tuyet_phu(m, x0, x1, z0, z1, y, day=.16):
    n = max(3, round((x1 - x0) / .35) + 1); xs = np.linspace(x0, x1, n); o_ = nd.gaussian_filter(rng.standard_normal(n), .8); o_ = o_ / (np.abs(o_).max() + 1e-6) * .3; P = np.zeros((4, n, 3)); ce = np.where((np.arange(n) == 0) | (np.arange(n) == n - 1), .35, 1.)
    for r, (zz, k) in enumerate(((z0 + .05, -.25), (z0 - .04, .8), (z1 + .04, .8), (z1 - .05, -.25))): P[r, :, 0] = xs; P[r, :, 1] = y + day * k * (1 + o_) * (ce if k > 0 else 1); P[r, :, 2] = zz
    luoi(m, P, TT64, np.stack(np.meshgrid(np.clip((xs - x0) / U % 62, 1, 62), (1, 8, 20, 28)), -1))
    for x_, s in ((x0, -1), (x1, 1)): f, b = (z0, z1) if s > 0 else (z1, z0); _qa(m, TT64.crop((0, 0, 8, 4)), (x_, y - .03, f), (x_, y - .03, b), (x_, y + day * .35, b), (x_, y + day * .35, f), (s, 0, 0))
_t = aD('tuong').crop((0, 13, 176, 109)); _a = np.array(_t).astype(float); _L = lum(_a); _L = (_L - _L.mean()) / _L.std()
def da_xay(mau, ep=.17): a = _a.copy(); a[..., :3] = np.array(mau, float) * (1 + ep * _L.clip(-2.2, 1.8))[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
TG, TGS, TGT = da_xay((92, 93, 122)), da_xay((106, 107, 137)), da_xay((72, 72, 100)); DAN, DAS = phang((122, 122, 152)), phang((148, 148, 178)); GOT, GOS = mau_lai(GO_T, (74, 60, 66), 74.), mau_lai(GO_S, (96, 78, 78), 100.); SANG = phang((255, 198, 104))
HV, RANH = {}, []; _g = np.random.default_rng(31)
def quay(m, i0, truc, do):                                                                 # xoay các đỉnh từ i0 quanh trục x hoặc z
    c_, s_ = math.cos(math.radians(do)), math.sin(math.radians(do)); i, j = (0, 1) if truc == 'z' else (1, 2)
    for ds in (m.v, m.n):
        for k in range(i0, len(ds)): q = list(ds[k]); a, b = q[i], q[j]; q[i], q[j] = a * c_ - b * s_, a * s_ + b * c_; ds[k] = np.array(q) if ds is m.v else tuple(q)
def doi_m(m, i0, dx, dy, dz): m.v[i0:] = [np.asarray(p) + np.array((dx, dy, dz)) for p in m.v[i0:]]

# ======================== đá khối phủ tuyết ========================
_v = aK('lang_tho_mo/ai/vach_da'); _va = np.array(_v).astype(float); _vl = lum(_va); _vk = ((_vl - np.median(_vl)) / _vl.std()).clip(-1.8, 1.5)[..., None]; _tu = nd.binary_opening(_vl > 178, np.ones((2, 2)))
_vm = np.array((68., 68, 90)) * (1 + .42 * _vk); _vm[_tu] = (198, 198, 222); VDA = Image.fromarray(np.dstack([_vm.clip(0, 255), np.full(_vl.shape, 255.)]).astype(np.uint8))
DAI = Image.new('RGBA', (_v.width * 4, _v.height)); [DAI.paste(ImageOps.mirror(VDA) if i % 2 else VDA, (i * _v.width, 0)) for i in range(4)]; VH = _v.height
def _bang():                                                                               # rìa tuyết có băng rủ
    g = np.random.default_rng(9); W_, H_ = 620, 17; a = np.zeros((H_, W_, 4)); d = 3 + 2 * np.clip(nd.gaussian_filter1d(g.standard_normal(W_), 4, mode='wrap') * 3, -1, 1.5); x = 0
    while x < W_: r = int(g.integers(2, 4)); L = g.integers(5, 15) if g.random() < .62 else 2; d[x:x + r] = np.maximum(d[x:x + r], L); d[x:x + 1] = np.maximum(d[x:x + 1] - 3, 2); x += r + int(g.integers(2, 9))
    v = np.arange(H_)[:, None]; tr = v < d[None]; a[tr] = (214, 216, 236, 255); a[tr & (v > 4)] = (168, 178, 214, 255); a[tr & (v + 1 >= d[None])] = (140, 150, 192, 255); return Image.fromarray(a.astype(np.uint8))
BANG = _bang()
def _mot_khoi(m, x, z, rx, rz, h, y0, g, chan, bang, doc=0.):
    n = int(g.integers(6, 9)); th = np.sort((np.arange(n) + g.uniform(-.30, .30, n)) / n * 2 * math.pi) + g.uniform(-.3, .3); p = 3.0; f = (np.abs(np.sin(th)) ** p + np.abs(np.cos(th)) ** p) ** (-1 / p) * g.uniform(.90, 1.10, n); E = np.stack([rx * f * np.sin(th), rz * f * np.cos(th)], 1)
    top = h * (1 + g.uniform(-.09, .09, n)) + (E @ (g.uniform(-.16, .16), g.uniform(-.20, -.02))) * min(1, h / 2.4) + doc; k = max(1, round(h / 2.1)); lv = [(0., 1.10)]
    for i in range(1, k): q = i / k + g.uniform(-.12, .12) / k; e = 1.10 - .15 * q; lv += [(q, e + .02), (q + .05 / k, e - .05)] if g.random() < .6 else [(q, e)]
    lv.append((1., .93)); lx, lz = g.uniform(-.045, .045, 2) * h; J = np.arange(n + 1) % n; W_ = [np.stack([x + E[J, 0] * e * w_[J] + lx * q, y0 - .12 + (top[J] + .12) * q, z + E[J, 1] * e * w_[J] + lz * q], 1) for q, e in lv for w_ in (g.uniform(.965, 1.035, n),)]; vk = min(CS / U, (VH - 4) / (h * 1.2)); ax, ay = m.at.patch(DAI)
    for j in range(n):
        u0 = g.uniform(2, 1400)
        for i in range(len(lv) - 1):
            a, b, c, d = W_[i][j], W_[i][j + 1], W_[i + 1][j + 1], W_[i + 1][j]; e = np.cross(b - a, d - a); l_ = np.linalg.norm(e)
            if l_ < 1e-6: continue
            e /= l_
            if e[2] < -.70: continue
            w = min(190, np.linalg.norm(b - a) / U); va, vb = VH - 2 - (a[1] - y0 + .12) * vk, VH - 2 - (d[1] - y0 + .12) * vk; m.quad(a, b, c, d, (ax + u0, ay + max(1, vb), ax + u0 + w, ay + max(2, va)), tuple(e))
    T0_ = W_[-1]; s_ = 3; T_ = np.concatenate([T0_[j] + (T0_[j + 1] - T0_[j]) * np.linspace(0, 1, s_, endpoint=False)[:, None] for j in range(n)] + [T0_[:1]]); K = len(T_) - 1; c = T_[:-1].mean(0); on = nd.gaussian_filter1d(g.standard_normal(K), .9, mode='wrap'); on = np.append(on, on[0]); on /= np.abs(on).max(); dy = min(.62, .20 + .12 * min(rx, rz)); Q = []
    for e, y in ((1.03, -.22), (1.075, .20), (.98, .70), (.74, .94), (.38, 1.02), (.004, 1.03)):
        q = c + (T_ - c) * e; q[:, 1] = c[1] + (T_[:, 1] - c[1]) * min(1, e) + y * dy + dy * .30 * on * (e > .7) + dy * .12 * g.uniform(-1, 1, K + 1) * (.3 < e < .9); q[-1] = q[0]; Q.append(q)
    Q = np.array(Q); luoi(m, Q, TT, np.stack([8 + (Q[..., 0] - Q[..., 0].min()) / U % 600, 150 - np.clip((Q[..., 2].max() - Q[..., 2]) / U * .6 + (Q[..., 1].max() - Q[..., 1]) / U * .6, 0, 145)], -1))
    if bang:
        B = np.array([c + (T_ - c) * np.array((1.045, 1, 1.045)), c + (T_ - c) * np.array((1.07, 1, 1.07))]); B[0, :, 1] -= 17 * U * DOC * .95 + .06; B[1, :, 1] -= .02; L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(T_[:, (0, 2)], axis=0).T)))) / U; u_ = g.uniform(2, max(3, 616 - L[-1])); luoi(m, B, BANG, np.stack(np.meshgrid(u_ + L * min(1, 612 / L[-1]), (16.9, .2)), -1))
    if chan:
        B0 = W_[0]; B0 = np.concatenate([B0[j] + (B0[j + 1] - B0[j]) * np.linspace(0, 1, s_, endpoint=False)[:, None] for j in range(n)] + [B0[:1]]); c0_ = np.array((x, 0, z)); r_ = B0 - c0_; r_[:, 1] = 0; l_ = np.linalg.norm(r_, axis=1, keepdims=True); S_ = [np.concatenate([(c0_ + r_ * (1 + o / l_))[:, :1], np.full((K + 1, 1), y0 + y) + (.12 * on[:, None] if 0 < y < .5 else 0), (c0_ + r_ * (1 + o / l_))[:, 2:]], 1) for o, y in ((-.12, .44), (.42, .24), (1.05, -.06))]
        luoi(m, np.array(S_[::-1]), TT, np.stack(np.meshgrid(np.linspace(3, 610, K + 1), np.linspace(196, 160, 3)), -1))
def khoi_da_(m, x, z, rx, rz, h, y0=0., seed=None, chan=True, K=26, bang=True):
    """cụm đá dựng đứng như ảnh gốc: khối chính góc cạnh, vài khối thấp hơn áp vào mặt nam và hai bên, mỗi khối một mũ tuyết, băng rủ quanh mép, chân tuyết dồn"""
    g = np.random.default_rng(seed) if seed is not None else _g; bang = bang and h > 1.2
    if h < 1.1 or min(rx, rz) < .8: _mot_khoi(m, x, z, rx, rz, h, y0, g, chan, bang); return
    e = g.choice((-1, 1)); _mot_khoi(m, x + e * rx * .22, z - rz * .16, rx * .74, rz * .82, h, y0, g, chan, bang); _mot_khoi(m, x - e * rx * .52, z + rz * .10, rx * .48, rz * .70, h * g.uniform(.60, .84), y0, g, chan, bang)
    for _ in range(1 + (g.random() < .6)): a = g.uniform(-.75, .75); _mot_khoi(m, x + a * rx, z + rz * g.uniform(.52, .70), rx * g.uniform(.26, .40), rz * g.uniform(.30, .42), h * g.uniform(.24, .56), y0, g, chan, bang and h > 2.4)
def chan_da(x, z, rx, rz, k=1.86): RANH.append((rx * k, rz * k, x, z, 0.))

# ---- vách bắc: ba bốn hàng đá khối, hàng sau cao hơn ----
MEP = [(-28.2, -25.0), (-20, -26.7), (-10, -26.7), (-4.4, -26.4)]; MEP2 = [(12.4, -24.8), (17, -26.2), (23.4, -26.4)]
def hang(m, ds, lui, r0, r1, h0, h1, buoc, seed, chan=True, tru=(), det=.46):
    g = np.random.default_rng(seed); a = np.array(ds, float); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(a, axis=0).T)))); s = g.uniform(0, .5)
    while s <= L[-1]:
        r = g.uniform(r0, r1); x, z = np.interp(s, L, a[:, 0]), np.interp(s, L, a[:, 1]); zz = r * det * g.uniform(.88, 1.12)
        if not any(p <= x <= q for p, q in tru): khoi_da_(m, x + g.uniform(-.2, .2), z - lui - zz + g.uniform(-.25, .25), r, zz, g.uniform(h0, h1), seed=int(g.integers(1 << 30)), chan=chan)
        s += r * buoc * g.uniform(.92, 1.12)
m = M(at); hang(m, MEP, .1, 1.5, 2.1, 2.6, 4.8, 1.55, 1, det=.62); hang(m, MEP, 1.9, 1.9, 2.7, 6.6, 9.0, 1.45, 2, False); MH['vach_b0'] = m
m = M(at); hang(m, MEP, 3.9, 2.3, 3.2, 10.6, 13.4, 1.35, 3, False); hang(m, MEP, 6.2, 2.8, 3.8, 15.0, 18.0, 1.35, 4, False); MH['vach_b1'] = m
m = M(at); hang(m, MEP2, .1, 1.4, 2.0, 2.0, 3.2, 1.55, 5); hang(m, MEP2, 1.6, 1.8, 2.4, 4.0, 5.4, 1.45, 6, False); hang(m, [(-4, -31), (5, -31.4), (13, -31), (22, -31.6)], 0, 2.2, 3.0, 6.4, 8.6, 1.4, 7, False); hang(m, [(-5, -35), (6, -36), (14, -36.6)], 0, 3.0, 3.8, 9.6, 12.4, 1.35, 8, False); MH['vach_b2'] = m
BXA = lambda z: 10.2 * min(1, max(0, (-14.2 - z) / 20.4))                                     # độ cao bậc đá tại z
m = M(at); g_ = np.random.default_rng(14)                                                    # hai bên bậc đá: đá cao dần theo bậc
for z in np.arange(-15.4, -36, -3.1):
    khoi_da_(m, -30.0 + g_.uniform(-.15, .15), z, 1.75, 1.7, BXA(z) + g_.uniform(1.0, 1.9) + (1.0 if z < -17 else .6), seed=int(g_.integers(1 << 30)), chan=z > -26); khoi_da_(m, -39.6 + g_.uniform(-.2, .1), z, 1.9, 1.75, BXA(z) + g_.uniform(1.0, 2.0) + (1.0 if z < -17 else .6), seed=int(g_.integers(1 << 30)), chan=z > -17)
for z in np.arange(-15.6, -38, -4.2): khoi_da_(m, -43.8 + g_.uniform(-.4, .4), z, 3.0, 2.6, max(3.6, BXA(z) + 2.2) + g_.uniform(0, 1.6), seed=int(g_.integers(1 << 30))); khoi_da_(m, -50 + g_.uniform(-.6, .6), z, 4.2, 3.0, max(5.4, BXA(z) + 3.6) + g_.uniform(0, 2), seed=int(g_.integers(1 << 30)))
for x in (-38, -33.6, -29): khoi_da_(m, x, -38.4, 3.0, 2.6, 13.4 + g_.uniform(-.8, 1.), seed=int(g_.integers(1 << 30)), chan=False)
MH['vach_tay'] = m
def ranh_doan(ds, day=1.6):                                                                 # viền chặn chạy theo mép, lùi về phía sau
    for (x0, z0), (x1, z1) in zip(ds, ds[1:]): L = math.hypot(x1 - x0, z1 - z0); nx, nz = -(z1 - z0) / L, (x1 - x0) / L; RANH.append((L + .3, day, (x0 + x1) / 2 - nx * day / 2, (z0 + z1) / 2 - nz * day / 2, -math.degrees(math.atan2(z1 - z0, x1 - x0))))
ranh_doan([(-46, -12.4), (-41.4, -13.2), (-37.5, -13.4), (-37.5, -22)]); ranh_doan([(-31.9, -22), (-31.9, -13.6), (-28.1, -13.7), (-28.1, -25.0), (-20, -26.7), (-10, -26.7), (-4.4, -26.4), (-2.6, -24.6), (4.4, -24.6), (12.6, -24.2), (17, -26.0), (23, -26.0), (23.1, -25.4), (47, -25.4)])
# ---- đá mép map ----
VIEN = [(-42, 10.8, 3.2, 2.2, 3.2), (-42.8, 20, 2.6, 2.0, 2.8), (-43.4, 27.6, 3.0, 2.4, 2.2), (-37.4, 29.6, 3.0, 1.7, 1.8), (-31, 30.0, 3.6, 1.6, 2.0), (-21, 29.6, 4.0, 1.6, 1.8), (-10, 30.4, 4.8, 1.3, 1.5), (2, 30.8, 6.0, 1.2, 1.3), (15, 30.2, 5.6, 1.4, 1.6), (26.4, 29.4, 5.4, 1.9, 2.1), (34.6, 27.0, 3.2, 2.4, 2.4), (40.6, 24.6, 4.0, 2.8, 2.9), (42.6, 17.6, 3.0, 1.9, 2.6), (43.6, 10.6, 2.2, 1.8, 2.3), (43.2, 4.4, 2.6, 2.3, 3.1), (-43.6, -8, 2.2, 1.9, 2.6), (-44, -1.6, 2.1, 1.8, 2.3), (-43.6, 4.4, 2.2, 1.7, 2.6), (41, -23.6, 3.6, 1.4, 2.4), (30.6, -23.8, 2.2, 1.2, 2.0), (35.9, -23.9, 1.5, 1.0, 1.4), (24.4, -24.6, 1.3, .8, 1.5)]
g_ = np.random.default_rng(23)
for i, (x, z, a, b, h) in enumerate(VIEN):
    m = M(at); so = 1 if a < 2.5 else 2 if a < 4.4 else 3
    for j in range(so): w = a / so * (1.18 if so > 1 else 1); q = x + (j - (so - 1) / 2) * 2 * a / so * .94; khoi_da_(m, q, z + g_.uniform(-.3, .2), w, b * g_.uniform(.86, 1.05), h * g_.uniform(.74, 1.12), seed=500 + i * 7 + j)
    e = g_.choice((-1, 1)); khoi_da_(m, x + e * a * .72, z + b * .78, a * .24 + .3, .55, h * .36, seed=900 + i, bang=False); MH[f'da_vien_{i}'] = m; chan_da(x, z, a, b)
m = M(at)                                                                                   # đá ngoài mép map, chỉ để lấp chân trời
for i, (x, z, a, b, h) in enumerate(((-51, -4, 4, 3, 4), (-51.6, 6.6, 4, 3, 4.4), (-52, 17, 4.4, 3, 4), (-52, 27, 4.6, 3, 3.6), (-50, 37, 5, 2.6, 2.6), (-38, 38.4, 5, 2.4, 2.2), (52, 7, 4.4, 3, 4), (53, 16, 4.4, 3, 4), (52.4, 25, 4.8, 3, 4), (50, 36, 5, 2.6, 2.6), (38, 37, 5, 2.4, 2.2), (-60, 0, 5, 4, 5.4), (-60, 14, 5, 4, 5), (-60, 28, 5, 4, 4.4), (61, 4, 5, 4, 5), (61, 20, 5, 4, 5), (-60, -12, 5, 4, 6.4), (-24, 39.6, 5, 2, 1.7), (24, 39.4, 5, 2, 1.8))): khoi_da_(m, x, z, a, b, h, seed=1300 + i)
MH['da_xa'] = m
m = M(at); khoi_da_(m, 38.9, -13.1, 1.5, 1.05, 2.1, -.46, 77); khoi_da_(m, 40.7, -12.4, .8, .6, 1.0, -.46, 78, bang=False); khoi_da_(m, 37.4, -12.2, .55, .45, .7, -.46, 79, bang=False); khoi_da_(m, 52, -14, 2.4, 1.6, 2.6, -.46, 80); MH['da_ho'] = m; moc('da')

# ======================== bậc đá lên Kiếm Trủng, đèn đá ========================
def phien_(w, h, mau, bw, bh, seed, ep=.07):
    g = np.random.default_rng(seed); a = np.zeros((h, w, 3)); a[:] = mau; a *= (1 + .05 * (np.kron(g.random((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w] - .5))[..., None]
    for j in range(0, h, bh):
        o = (j // bh % 2) * bw // 2
        for i in range(-bw, w + bw, bw): x = i + o + int(g.integers(-3, 4)); s = np.s_[j:j + bh, max(0, x):max(0, x + bw)]; a[s] *= 1 + g.uniform(-ep, ep); a[j:j + bh, max(0, x):max(0, x) + 1] *= .72
        a[j:j + 1] *= .78
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
BM, BD_ = phien_(300, 60, (190, 188, 212), 34, 12, 1), phien_(300, 24, (112, 111, 140), 34, 8, 2); m = M(at); cau_thang(m, 5.2, 10.2, 20.4, BM, BD_, TGS, DAS, .46, .34, .30); g_ = np.random.default_rng(3)
for i in range(34):                                                                          # tuyết đọng hai mép và lác đác trên mặt bậc
    y, z = (i + 1) * .3, -i * .6
    for e in (-1, 1): w = g_.uniform(.35, 1.1); a, b = sorted((e * 2.6, e * (2.6 - w))); tuyet_phu(m, a, b, z - .02, z - .58, y, .12)
    if g_.random() < .5: a = g_.uniform(-1.6, .9); tuyet_phu(m, a, a + g_.uniform(.5, 1.1), z - .02, z - .56, y, .07)
m.v = [np.asarray(p) + np.array((-34.7, 0, -14.2)) for p in m.v]; MH['bac_da'] = m
DEN_ = cat_(aK('dai_tuyen_nguoi/ai/den_da')); DEND = [(-37.75, -13.0), (-31.65, -13.0), (-37.75, -19.4), (-31.65, -19.4), (-37.75, -28), (-31.65, -28)]; DENY = []
for i, (x, z) in enumerate(DEND):
    m = M(at); y = BXA(z) + (.55 if z > -14 else .9); hop6(m, -.52, .52, -.1, y, .5, -.5, TGS, DAS); hop6(m, -.62, .62, y - .16, y, .6, -.6, DAN, DAS); i0 = len(m.v); phong_m(m, DEN_, 9, 3); doi_m(m, i0, 0, y - .06, .1); MH[f'den_{i}'] = m; DENY.append(y)
moc('bac')

# ======================== thành cổ, tháp đá ========================
H, ZT, ZS = 5.2, -25.9, -31.; m = M(at); MV = cat_(aK('vo_duong/ai/mai_vang')); _m = Image.new('RGBA', (224, 78)); _m.paste(MV.crop((0, 0, 112, 78)), (0, 0)); _m.paste(MV.crop((208, 0, 320, 78)), (112, 0)); _m = np.array(toi(_m, (.62, .62, .78), .85)).astype(float); _s = lum(_m) > 128; _m[_s, :3] = (214, 214, 234); MV = Image.fromarray(_m.astype(np.uint8)); NGV = phang((78, 78, 104)); VIEN_T = [(14, 72), (24, 71), (36, 60), (46, 47), (52, 33), (57, 20), (62, 8), (74, 14)]
def rang(m, x0, x1, y, z, buoc=1.7):
    n = max(1, round((x1 - x0) / buoc)); b = (x1 - x0) / n
    for i in range(n):
        x = x0 + b * (i + .5); h_ = .82 if _g.random() > .16 else .3; hop6(m, x - .52, x + .52, y, y + h_, z, z - .6, TGS, DAS); tuyet_phu(m, x - .56, x + .56, z + .05, z - .65, y + h_, .26)
xs = np.linspace(23.2, 66, 10)
for a, b in zip(xs, xs[1:]): hop6(m, a, b, 0, H, ZT, ZS, TG, TT64); hop6(m, a, b, 0, .8, ZT + .24, ZT - .1, TGT, DAN); tuyet_phu(m, a, b, ZT + .28, ZT + .02, .8, .14); hop6(m, a, b, H - .4, H - .12, ZT + .18, ZT - .1, DAN, DAS); tuyet_phu(m, a, b, ZT - .8, ZS + .1, H, .18)
rang(m, 23.3, 25.4, H, ZT + .06); rang(m, 31.6, 35.2, H, ZT + .06); rang(m, 38.8, 47.2, H, ZT + .06); rang(m, 50.8, 66, H, ZT + .06)
for x in (37, 49): hop6(m, x - 1.7, x + 1.7, 0, H + .9, ZT + .7, ZS, TGS, TT64); hop6(m, x - 1.9, x + 1.9, 0, .95, ZT + .95, ZT, TGT, DAN); tuyet_phu(m, x - 1.9, x + 1.9, ZT + .98, ZT + .7, .95, .14); hop6(m, x - 1.9, x + 1.9, H + .6, H + .92, ZT + .9, ZS - .1, DAN, DAS); tuyet_phu(m, x - 1.4, x + 1.4, ZT + .2, ZS + .3, H + .92, .3); rang(m, x - 1.9, x + 1.9, H + .92, ZT + .86, 1.27)
x, w, zf, zs, YT = 28.5, 2.6, ZT + .55, ZS - 1.6, 8.0                                         # tháp đá, vọng lâu gỗ sáng đèn
hop6(m, x - w - .3, x + w + .3, 0, 1.2, zf + .3, zs - .2, TGT, DAN); tuyet_phu(m, x - w - .3, x + w + .3, zf + .32, zf - .02, 1.2, .16); hop6(m, x - w, x + w, 1.2, YT, zf, zs, TGS, TT64)
for s in (-1, 1): hop6(m, x + s * (w - .22) - .3, x + s * (w - .22) + .3, 1.2, YT, zf + .12, zf - .5, DAN)
hop6(m, x - w - .3, x + w + .3, YT - .32, YT, zf + .32, zs - .2, DAN, DAS); rang(m, x - w - .3, x + w + .3, YT, zf + .3, 1.3); zp, zq = zf - 1.1, zf - 4.3; zc = (zp + zq) / 2
hop6(m, x - 1.8, x + 1.8, YT, YT + 2.0, zp, zq, GOS)
for dx in (-1.05, 0, 1.05): hop6(m, x + dx - .34, x + dx + .34, YT + .95, YT + 1.7, zp + .05, zp - .02, SANG, GOT); thanh(m, (x + dx, YT + .95, zp + .07), (x + dx, YT + 1.7, zp + .07), .06, .06, GOT)
for dx in (-1.8, -.53, .53, 1.8): hop6(m, x + dx - .13, x + dx + .13, YT, YT + 2.0, zp + .12, zp - .14, GOT)
mai_khoi(m, MV, 14, 74, VIEN_T, YT + 1.95, zc, 1.95, NGV, GOS, x=x, tl=.74); MH['thanh_co'] = m; moc('thanh')
# ======================== lò lửa, tháp canh gỗ, cần cẩu ========================
_l = cat_(aC('lo_0')); _la = np.array(_l).astype(float); _r, _gg, _b = _la[..., 0], _la[..., 1], _la[..., 2]; _la[..., :3] = np.where(((_b >= _r - 6) & (lum(_la) < 188))[..., None], lum(_la)[..., None] / 84 * np.array((82., 81, 108)), _la[..., :3]); LO = Image.fromarray(_la.clip(0, 255).astype(np.uint8)); XL, ZL, TL = 8.5, -24.5, .86
m = M(at); dun_khoi(m, LO, 1.7, XL, -.05, ZL, TL); hop6(m, XL - 3.9, XL + 3.9, 0, .22, ZL + 1.1, ZL - .2, TGT, DAN); tuyet_phu(m, XL - 3.9, XL - 1.7, ZL + 1.1, ZL + .1, .22, .13); tuyet_phu(m, XL + 1.7, XL + 3.9, ZL + 1.1, ZL + .1, .22, .13); tuyet_phu(m, XL - 2.1, XL + 2.1, ZL - .06, ZL - 1.7, 4.86, .16); [tuyet_phu(m, *sorted((XL + e * 1.96, XL + e * 3.48)), ZL - .06, ZL - 1.7, 5.60, .18) for e in (-1, 1)]; tuyet_phu(m, XL - .74, XL + .74, ZL - .06, ZL - 1.1, 6.28, .16); MH['lo_lua'] = m
def chop(m, x, z, rx, rz, y0, y1, tex):
    P = [(x - rx, y0, z + rz), (x + rx, y0, z + rz), (x + rx, y0, z - rz), (x - rx, y0, z - rz)]; D_ = (x, y1, z)
    for i in range(4): a, b = np.array(P[i], float), np.array(P[(i + 1) % 4], float); d = np.array(D_, float); e = np.cross(b - a, d - a); e /= np.linalg.norm(e); _qa(m, lat2(tex, np.linalg.norm(b - a) / U, np.linalg.norm(d - (a + b) / 2) / U * .7), a, b, d + (b - a) * .03, d - (b - a) * .03, tuple(e))
def thap(k, r, h, nha, tuong=1.5):
    m = M(at); t = .8; G_ = [(-r, r), (r, r), (r, -r), (-r, -r)]; tg = max(1, round(h / 2.7)); d_ = lambda i, q: (G_[i % 4][0] * (1 - (1 - t) * q), h * q, G_[i % 4][1] * (1 - (1 - t) * q))
    for i in range(4): thanh(m, (G_[i][0], -.1, G_[i][1]), d_(i, 1), .30, .30, GOT)
    for j in range(tg):
        a, b = j / tg, (j + 1) / tg
        for i in range(4): thanh(m, d_(i, b), d_(i + 1, b), .20, .20, GOS); i != 2 and (thanh(m, d_(i, a + .03), d_(i + 1, b - .03), .13, .13, GOS), thanh(m, d_(i + 1, a + .03), d_(i, b - .03), .13, .13, GOT))
    q = r * t + .42; hop6(m, -q, q, h, h + .24, q, -q, GOS); tuyet_phu(m, -q, q, q + .02, q - .5, h + .24, .13); w = r * t - .12
    for x_, z_ in ((-q + .1, q - .1), (q - .1, q - .1), (0, q - .1), (-q + .1, 0), (q - .1, 0)): thanh(m, (x_, h + .2, z_), (x_, h + .95, z_), .12, .12, GOT)
    for A, B in (((-q, q - .1), (q, q - .1)), ((-q + .1, q), (-q + .1, -q)), ((q - .1, q), (q - .1, -q))): thanh(m, (A[0], h + .92, A[1]), (B[0], h + .92, B[1]), .12, .12, GOS)
    if nha:
        hop6(m, -w, w, h + .24, h + .24 + tuong, w - .3, -w, GOS)
        for dx in (-.42 * w, .42 * w): hop6(m, dx - .3, dx + .3, h + 1.0, h + 1.62, w - .25, w - .32, SANG, GOT); thanh(m, (dx, h + 1.0, w - .24), (dx, h + 1.62, w - .24), .06, .06, GOT)
    for x_, z_ in ((-w, w - .2), (w, w - .2), (w, -w), (-w, -w)): thanh(m, (x_, h + .2, z_), (x_, h + .3 + tuong, z_), .2, .2, GOT)
    y = h + .26 + tuong; hop6(m, -q - .2, q + .2, y, y + .14, q + .2, -q - .2, GOT); chop(m, 0, 0, q + .3, q + .3, y + .1, y + 1.35, GOS); chop(m, 0, 0, q + .12, q + .12, y + .26, y + 1.6, TT64); tuyet_phu(m, -q - .3, q + .3, q + .34, q - .15, y + .14, .2); MH[k] = m
thap('thap_to', 1.9, 8.2, True); thap('thap_nho', 1.45, 3.9, False, 1.25)
m = M(at); thanh(m, (0, 0, 0), (0, 6.6, 0), .46, .46, GOT); thanh(m, (-1.3, 5.7, .0), (4.4, 8.4, .0), .36, .40, GOS); thanh(m, (0, 4.2, 0), (1.9, 6.9, 0), .24, .24, GOT); thanh(m, (-1.2, 0, .5), (0, 3.6, 0), .24, .24, GOT); thanh(m, (1.2, 0, .5), (0, 3.6, 0), .24, .24, GOT); thanh(m, (4.2, 8.2, 0), (4.2, 5.8, 0), .07, .07, phang((60, 54, 62))); hop6(m, 3.7, 4.7, 4.9, 5.8, .45, -.45, GOS, GOT); [thanh(m, (4.2, 6.5, 0), (4.2 + e * .45, 5.8, 0), .06, .06, phang((60, 54, 62))) for e in (-1, 1)]; tuyet_phu(m, 3.66, 4.74, .48, -.48, 5.8, .2); tuyet_phu(m, -.3, .3, .3, -.3, 6.6, .2); MH['can_cau'] = m; moc('lo, thap')

# ======================== cờ rách ========================
CO_ = [cat_(aC(f'co_{i}')) for i in range(4)]
def co_rach(k, i, h=4.7, k_=.86, ngh=5., lat=1):                                              # cọc nghiêng cắm tuyết, xà ngang, vải rách bay
    m = M(at); im = CO_[i] if lat > 0 else ImageOps.mirror(CO_[i]); w = im.width * U * k_; thanh(m, (0, -.3, 0), (0, h, 0), .20, .20, GOT); a, b = sorted((-lat * .25, lat * (w + .45))); thanh(m, (a, h - .42, .10), (b, h - .42, .10), .13, .13, GOT); tien(m, [(.05, h - .02), (.15, h + .08), (.13, h + .22), (0, h + .36)], phang((150, 116, 66)), 7, 20); tuyet_phu(m, a, b, .19, .0, h - .36, .10); co_vai(m, lat * (w / 2 + .2), h - .46, .16, k_, .40, True, 7, im); i0 = 0; quay(m, i0, 'z', -lat * ngh); tien(m, [(.62, -.05), (.44, .12), (.18, .26), (0, .30)], TT64, 9, 40); MH[k] = m
for i, (g1, l1) in enumerate(((5, 1), (-4, 1), (8, 1), (6, -1), (-6, 1), (3, -1))): co_rach(f'co_rach_{i}', i % 4, (4.6, 4.8, 5.6, 4.5, 4.4, 4.9)[i], (.86, .9, 1.12, .84, .82, .9)[i], g1, l1)
def co_tuong(k, i, k_): m = M(at); im = CO_[i]; w = im.width * U * k_ / 2; thanh(m, (-w - .22, .08, 0), (w + .22, .08, 0), .14, .14, GOT); tuyet_phu(m, -w - .2, w + .2, .08, -.08, .14, .10); co_vai(m, 0, 0, .10, k_, .16, True, 7, im); MH[k] = m
co_tuong('co_tuong_0', 2, .92); co_tuong('co_tuong_1', 0, 1.0); moc('co')

# ======================== sọ quỷ, xương ========================
SOQ = cat_(aC('so_b_0')); _q = np.array(SOQ).astype(float); _x = (_q[..., 2] > _q[..., 0] + 18) & (lum(_q) > 120); _q[_x, :3] = np.where((lum(_q[_x]) > 205)[..., None], (230, 228, 241), (190, 192, 220)); SOQ = Image.fromarray(_q.astype(np.uint8)); m = M(at); phong_m(m, SOQ, 24, 3); m.v = [np.asarray(p) * np.array((1.08, 1.02, 1.25)) + np.array((0, -1.15, 0)) for p in m.v]; MH['so_quy'] = m; print('so', SOQ.size)
def dong_tuyet_(m, x, z, rx, rz, h, y0=-.05, K=20, tex=None, seed=1):                          # đống tuyết thoải
    g = np.random.default_rng(seed); th = np.linspace(0, 2 * math.pi, K + 1); n = nd.gaussian_filter1d(g.standard_normal(K), 1.6, mode='wrap'); n = np.append(n, n[0]); n = 1 + .16 * n / np.abs(n).max(); P = np.array([np.stack([x + rx * e * n * np.sin(th), np.full(K + 1, y0 + h * y), z + rz * e * n * np.cos(th)], -1) for e, y in ((1.0, 0), (.82, .30), (.60, .66), (.34, .92), (.02, 1.0))]); luoi(m, P, tex or TT, np.stack(np.meshgrid(np.linspace(3, min(616, 3 + 6 * (rx + rz) / 2 / U), K + 1), np.linspace(190, 110, 5)), -1))
m = M(at); dong_tuyet_(m, -4.2, -.4, 3.2, 1.9, 2.3, seed=2); dong_tuyet_(m, .4, .5, 5.6, 1.35, .62, seed=3); dong_tuyet_(m, 4.4, .5, 2.2, 1.2, .5, seed=4); MH['tuyet_so'] = m
def xuong_anh():
    g = np.random.default_rng(6); w, h = 640, 480; n = np.kron(nd.gaussian_filter(g.standard_normal((h // 2, w // 2)), (.7, 2.4), mode='wrap'), np.ones((2, 2))); n /= n.std(); a = np.array([(126, 117, 108), (160, 151, 136), (179, 171, 153), (198, 190, 172)], float)[np.digitize(n, (-1.35, -.45, .75))]
    for _ in range(170): x, y = g.integers(0, w - 14), g.integers(0, h - 14); q = [(x, y)]; [q.append((q[-1][0] + int(g.integers(-2, 4)), q[-1][1] + int(g.integers(1, 5)))) for _ in range(3)]; t = Image.fromarray(np.zeros((h, w), np.uint8)); ImageDraw.Draw(t).line(q, fill=1, width=1); a[np.array(t) > 0] = (96, 86, 84)
    return YS(a)
XG = xuong_anh()
def ong_x(m, ds, rs, n=9, u0=0):                                                             # ống xương, lưng đọng tuyết
    ong(m, ds, rs, XG, n, u0); d = np.array(ds, float); t = np.gradient(d, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); L = np.nonzero(np.abs(t[:, 1]) < .62)[0]
    if len(L) > 2: i, j = L[0], L[-1] + 1; r_ = np.array(rs)[i:j] * .80; r_ = r_ * np.sin(np.linspace(.12, math.pi - .12, j - i)) ** .4; ong(m, d[i:j] + np.array((0, 1, 0)) * (np.array(rs)[i:j] * .42)[:, None], r_, TT, 7, u0 % 100)
def suon(k, n, dai, goc, buoc, seed, nga=.95, gay=()):
    m = M(at); g = np.random.default_rng(seed); ong_x(m, [(-.8, .12, -dai * .30), (buoc * (n - 1) * .5, .24, -dai * .34), (buoc * (n - 1) + .7, .06, -dai * .28)], [.26, .34, .2], 8, 40)
    for i in range(n):
        kk = dai * (1 - abs(i - (n - 1) / 2) / n * .7) * g.uniform(.94, 1.06); den_ = gay[i] if i < len(gay) else 1.; q = np.linspace(-.05, 1.05 * den_, max(6, round(14 * den_))) * math.pi; xi = buoc * i + g.uniform(-.12, .12); nx = nga * g.uniform(.9, 1.1)
        ds = [(xi - math.cos(a) * kk * .5 * nx, math.sin(a) * kk * .60 - .06, -math.cos(a) * kk * .42) for a in q]; ong_x(m, ds, np.linspace(.40, .19 if den_ > .9 else .27, len(ds)) * (dai / 5), 9, int(g.integers(0, 180)))
        for e in (-1, 1):
            if e < 0 or den_ > .9: dong_tuyet_(m, xi + e * kk * .5 * nx, e * kk * .42 + .05, .62, .46, .26, seed=seed * 9 + i)
    MH[k] = m; a_ = math.radians(goc); return lambda x, z: RANH.append((buoc * (n - 1) + 1.4, dai * .74, x + math.cos(a_) * buoc * (n - 1) / 2, z + math.sin(a_) * buoc * (n - 1) / 2, -goc))
def cau_(m, x, y, z, r, k=1.): tien(m, [(r * math.sin(t), y - r * k * math.cos(t)) for t in np.linspace(.02, math.pi - .02, 8)], XG.crop((60, 60, 160, 160)), 11, 90, x, z)
def xuong_dai(k, L, r=.42, nga=0.):                                                          # xương dài nằm dọc trục x, hai đầu khớp
    m = M(at); s = np.linspace(-L / 2, L / 2, 11); rs = r * (1 + .42 * np.abs(s / (L / 2)) ** 3.2); ong_x(m, [(a, r * .72 + .10 * math.sin(a * .7), .10 * math.sin(a * 1.1)) for a in s], rs, 11, 20)
    for e in (-1, 1):
        for d in (-1, 1): cau_(m, e * (L / 2 + r * .25), r * .92 + d * r * .30, d * r * .74, r * 1.02, .94)
        dong_tuyet_(m, e * (L / 2 + r * .2), 0, r * 1.05, r * 1.1, .26, r * 1.75, 12, seed=5); dong_tuyet_(m, e * (L / 2 - .5), .5, 1.5, .7, .30, seed=6 + e)
    quay(m, 0, 'z', nga); MH[k] = m; HV[k] = [(round(L + 1.2, 1), round(r * 2.4, 1), 0, 0)]
SUON = [('suon_0', 5, 4.8, 6, 2.0, 21, .95, (1, 1, .62, 1, 1)), ('suon_1', 5, 5.0, 28, 2.1, 22, .95, (1, 1, 1, .7, 1)), ('suon_2', 3, 4.6, 6, 2.6, 23, .95, ())]; CSUON = [suon(*a) for a in SUON]; XDAI = [((22, -3), (29, -.4)), ((-36.6, 13.6), (-39, 16.8)), ((-19, 20.6), (-10.4, 15))]
for i, (a, b) in enumerate(XDAI): xuong_dai(f'xuong_{i}', math.hypot(b[0] - a[0], b[1] - a[1]) - .4, (.42, .38, .52)[i], (0, 4, 3)[i])
moc('xuong')

# ======================== kiếm ========================
def kiem(k, im, tl, nga, ngua, sau, day=.12): m = M(at); dun_khoi(m, im, day, 0, 0, day / 2, tl, sau=True); doi_m(m, 0, 0, -im.height * U * DOC * tl * sau, 0); quay(m, 0, 'z', nga); quay(m, 0, 'x', ngua); r = .30 + .34 * tl; tien(m, [(r, -.05), (r * .72, .08), (r * .34, .19), (0, .23)], TT64, 9, 40); MH[k] = m
KT = [cat_(aC(f'kiem_to_{i}')) for i in range(4)]; g_ = np.random.default_rng(4)
for i in range(12): kiem(f'kiem_to_{i}', KT[i % 4], (.80, .86, .76)[i // 4], (5, -9, 12, -3, 14, -6, 2, -13, 8, -16, -8, 4)[i], g_.uniform(-7, 7), .17, .16); HV[f'kiem_to_{i}'] = [(.7, .6, 0, 0)]
KN = []
for i in range(16): t = aC(f'kiem_{i}'); KN += [cat_(t.crop((0, 0, 32, 64))), cat_(t.crop((32, 0, 64, 64)))]
for i, im in enumerate(KN): kiem(f'kiem_nho_{i}', im, g_.uniform(.62, .80), float(g_.choice((-1, 1)) * (g_.uniform(2, 16) if i % 6 else g_.uniform(20, 32))), g_.uniform(-9, 9), g_.uniform(.16, .30), .10)
moc('kiem', ) ; print('kiem nho', len(KN))
# ======================== trống trận đổ ========================
m = M(at); THG = Image.fromarray(np.dstack([(np.array((62., 58, 78)) * (1 + .20 * (np.arange(160)[None, :, None] % 14 < 2) * -1.6 + .16 * np.random.default_rng(2).random((80, 160, 1)))).clip(0, 255), np.full((80, 160), 255.)]).astype(np.uint8)); VG = phang((164, 128, 76)); tien(m, [(.84, 0), (.98, .35), (1.10, 1.1), (.98, 1.85), (.84, 2.2)], THG, 18, 158)
for y, r in ((.05, .90), (.62, 1.09), (1.58, 1.09), (2.15, .90)): tien(m, [(r - .05, y - .11), (r + .03, y - .09), (r + .03, y + .09), (r - .05, y + .11)], VG, 18, 60)
tien(m, [(.86, 2.16), (.50, 2.13), (.02, 2.12)], YS(np.full((40, 60, 3), (176., 158, 138))), 18, 58); tien(m, [(.02, .02), (.86, 0)], YS(np.full((40, 60, 3), (60., 52, 62))), 18, 58)
for i in range(9): a = i * 2 * math.pi / 9; thanh(m, (math.sin(a) * 1.0, .1, math.cos(a) * 1.0), (math.sin(a + .35) * 1.13, 1.1, math.cos(a + .35) * 1.13), .05, .05, VG); thanh(m, (math.sin(a + .35) * 1.13, 1.1, math.cos(a + .35) * 1.13), (math.sin(a) * 1.0, 2.1, math.cos(a) * 1.0), .05, .05, VG)
doi_m(m, 0, 0, -1.1, 0); quay(m, 0, 'z', -81); doi_m(m, 0, 0, .74, 0); xoay_m(m, 24); dong_tuyet_(m, .1, -.15, .95, .62, .26, 1.66, 14, seed=8); dong_tuyet_(m, -.2, .7, 1.7, .9, .42, seed=9); MH['trong_tran'] = m; HV['trong_tran'] = [(2.6, 2.0, 0, 0)]

# ======================== tùng, cỏ khô, bụi, đá con ========================
def nhat_do(im, k=(1., 1., 1.), xam=.4):                                                    # cành đỏ -> nâu vàng khô
    a = np.array(im).astype(float); r, g_, b = a[..., 0], a[..., 1], a[..., 2]; do = np.clip((r - np.maximum(g_, b)) / 60, 0, 1) * (g_ < r * .82); L_ = .5 * r + .35 * g_ + .15 * b
    for i, c in enumerate((1.42, 1.08, .74)): a[..., i] = a[..., i] * (1 - do) + np.clip(L_ * c + 14, 0, 255) * do
    xanh = (b > r + 26)[..., None]; a[..., :3] = np.where(xanh, np.clip(L_[..., None] * .55 + np.array((94., 94, 114)), 0, 240), a[..., :3]); return toi(Image.fromarray(a.clip(0, 255).astype(np.uint8)), k, xam * .3)
def tung_(im):                                                                               # tùng tuyết xanh lơ -> tuyết xám tím, mặt dưới tán là lá thẫm như ảnh gốc
    a = np.array(im).astype(float); L_ = lum(a); b = (a[..., 2] > a[..., 0] + 24) | (L_ > 214); a[b & (L_ > 214), :3] = (228, 227, 240); v = b & (L_ <= 214) & (L_ > 165); a[v, :3] = (184, 187, 214); v = b & (L_ <= 165); a[v, :3] = (62, 72, 80); s = np.random.default_rng(1).random(L_.shape); a[v & (s > .72), :3] = (84, 96, 100); w = ~b; a[w, :3] = a[w, :3] * np.array((.92, .92, 1.02)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
TU = [tung_(cat_(aK('pho_ren_kiem/ai/tung_tuyet'))), tung_(ImageOps.mirror(cat_(aK('pho_ren_kiem/ai/tung_tuyet'))))]
for i, (j, tl) in enumerate(((0, .80), (1, .66), (0, .52), (1, .46))): m = M(at); phong_m(m, TU[j], 20, 4); m.v = [np.asarray(p) * tl for p in m.v]; rung(m, .30, 0, 3.2 * tl, 9 * tl); n0 = len(m.v); dong_tuyet_(m, 0, .2, 2.6 * tl, 1.6 * tl, .5 * tl, seed=11); m.c = list(m.c) + [(0, 0)] * (len(m.v) - n0); MH[f'tung_{i}'] = m; HV[f'tung_{i}'] = [(round(2.4 * tl, 1), round(1.5 * tl, 1), 0, 0)]
def nho(k, im, tl, la=.3, day=.12): m = M(at); dun_khoi(m, im, day, 0, -.04, 0, tl); s = toi(ImageOps.mirror(im), (.86, .87, .95)); dun_khoi(m, s, .05, .1, 0, -.4 * tl, tl * .85); rung(m, la, 0, .25, 1.6); MH[k] = m
BU, CK = cat_(aD('bui')), cat_(aD('co')); ROM = lambda im, k: _rom(im, k)
def _rom(im, k):                                                                             # cỏ vàng rơm, chân dính tuyết trắng
    a = np.array(im).astype(float); L_ = lum(a); s_ = (a[..., 2] >= a[..., 0] - 4) & (L_ > 96); q = (.42 + .58 * L_ / 116)[..., None] * np.array((190., 161, 114)) * k; a[..., :3] = np.where(s_[..., None], np.where((L_ > 170)[..., None], (216, 213, 228), (180, 178, 204)), q); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
nho('bui_0', ROM(BU, .92), .62); nho('co_0', ROM(CK, 1.), .92, .5, .06); nho('co_1', ROM(ImageOps.mirror(CK), .94), .72, .5, .06); nho('co_2', ROM(CK, 1.06), 1.12, .5, .06)
_d = cat_(aK('pho_ren_kiem/ai/da_tuyet')); _da = np.array(_d).astype(float); _dl = lum(_da); _t2 = _dl > 168; _da[..., :3] = np.dstack([_dl * c_ for c_ in (.92, .91, 1.06)]) + 8; _da[_t2, :3] = (212, 210, 228); DT_ = Image.fromarray(_da.clip(0, 255).astype(np.uint8))
for i, (tl, lat) in enumerate(((.46, 0), (.40, 1), (.60, 0), (.30, 1))): m = M(at); phong_m(m, ImageOps.mirror(DT_) if lat else DT_, 10, 3); m.v = [np.asarray(p) * tl for p in m.v]; dong_tuyet_(m, 0, .1, 3.9 * tl, 1.7 * tl, .5 * tl, seed=70 + i); MH[f'da_{i}'] = m; HV[f'da_{i}'] = [(round(6.4 * tl, 1), round(2.2 * tl, 1), 0, -.1)]
# ---- rừng thông xa mờ trong sương, sau thành và trên vách ----
_th = cat_(aK('kim_dien/ai/cum_thong')); _th = _th.crop((0, 0, _th.width, round(_th.height * .80))); m = M(at); g_ = np.random.default_rng(8)
for z, mau, tl, y, x0, x1 in ((-41, (88, 88, 112), 1.0, -.4, 20, 66), (-46.5, (104, 104, 128), 1.3, -.6, 14, 74), (-53, (120, 120, 143), 1.7, -.8, 4, 88)):
    a = np.array(_th).astype(float); a[..., :3] = np.array(mau) * (.86 + .30 * lum(a) / 255)[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); x = x0
    while x < x1: t_ = tl * g_.uniform(.82, 1.16); q = ImageOps.mirror(im) if g_.random() < .5 else im; w, h = q.width * U * t_ / 2, q.height * U * DOC * t_; zz = z + g_.uniform(-.6, .6); _qa(m, q, (x - w, y, zz), (x + w, y, zz), (x + w, y + h, zz), (x - w, y + h, zz), (0, .3, 1)); x += w * g_.uniform(1.2, 1.7)
MH['thong_xa'] = m
moc('do')
