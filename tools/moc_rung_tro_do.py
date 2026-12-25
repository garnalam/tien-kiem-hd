# Phần đồ 3D của tools/moc_rung_tro.py: gốc cháy, cổ thụ cháy, thân đổ, rễ vòm, cây khô, vườn cây non, cầu dây.
moc('bat dau do')
_a = np.array(at.im); _x = (_a[..., 1] > _a[..., 0] * 1.0) & (_a[..., 1] > _a[..., 2] * 1.25); _a[_x, :3] = (_a[_x, :3] * np.array((.74, .80, .84))).astype(np.uint8); at.im.paste(Image.fromarray(_a), (0, 0)); moc_chung.TL, moc_chung.CL = toi(moc_chung.TL, (.76, .82, .86)), toi(moc_chung.CL, (.76, .82, .86)); REU = toi(REU, (.86, .84, .86))      # rừng quanh vùng tro xanh trầm hơn
def tach(im):
    a = np.array(im.convert('RGBA')); c_ = (a[..., 3] > 100).any(0).astype(int); e = np.flatnonzero(np.diff(np.concatenate(([0], c_, [0])))); o = []
    for x0, x1 in zip(e[::2], e[1::2]):
        if x1 - x0 > 8: b = im.crop((int(x0), 0, int(x1), im.height)); o.append(b.crop(b.getbbox()))
    return o
def lon_nhat(im):                                                                            # giữ mảng lớn nhất, bỏ tàn lửa rời bay quanh
    a = np.array(im.convert('RGBA')); a[a[..., 3] < 128] = 0; lb, n = nd.label(a[..., 3] > 0, np.ones((3, 3))); a[lb != np.bincount(lb.ravel())[1:].argmax() + 1] = 0; b = Image.fromarray(a); return b.crop(b.getbbox())
def am(im, k=(1.12, 1.0, .96), nang=10, gam=1.):                                               # than đen của hình -> xám nâu ấm cùng tông tro; giữ vết than đỏ
    a = np.array(im.convert('RGBA')).astype(float); do = np.clip((a[..., 0] - a[..., 2] - 90) / 60, 0, 1)[..., None]; L = lum(a)[..., None]; b = a[..., :3] * .55 + L * .45; b = (b / 255) ** gam * 255 * np.array(k) + nang; a[..., :3] = b * (1 - do) + a[..., :3] * do; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
# ---- vỏ cháy: lật gương cho liền ----
_v = np.array(Image.open(AIR + 'vo_chay.png').convert('RGBA')); _n = 0; _v = np.stack([np.roll(_v[y], round(y / 175 * _n), 0) for y in range(176)])[:, 2:174]
_v = am(Image.fromarray(_v), (.92, .82, .82), 2, 1.12); _q = np.array(_v).astype(float); _d = np.clip((_q[..., 0] - _q[..., 2] - 70) / 60, 0, 1)[..., None]; _q[..., :3] = _q[..., :3] * (1 - _d) + (_q[..., :3] * np.array((.62, .46, .5))) * _d; _v = Image.fromarray(_q.clip(0, 255).astype(np.uint8)); _w = Image.new('RGBA', (_v.width * 2, 352)); _w.paste(_v, (0, 0)); _w.paste(ImageOps.mirror(_v), (_v.width, 0)); _w.paste(ImageOps.flip(_w.crop((0, 0, _w.width, 176))), (0, 176)); _q = np.array(_w).astype(float); _d = np.clip((_q[..., 0] - _q[..., 2] - 34) / 30, 0, 1)[..., None]; _L = lum(_q)[..., None]; _q[..., :3] = _q[..., :3] * (1 - _d) + (_L * np.array((.62, .54, .56)) + 6) * _d; VSACH = lat2(Image.fromarray(_q.clip(0, 255).astype(np.uint8)), 512, 512); VCH = lat2(_w, 512, 512); VCH_N = VSACH.rotate(90, expand=True); VCH_T = toi(VSACH, (.50, .46, .52)); DEN_ = Image.new('RGBA', (16, 16), (26, 21, 26, 255))
RN = toi(VCH_N, (1.22, 1.12, 1.10)); tg = lambda t, n: n * abs(1 - 2 * ((t + .25) % 1))
HG = Image.fromarray(np.stack([np.array([(120, 26, 14), (214, 74, 24), (255, 168, 66), (255, 214, 120), (255, 168, 66), (214, 74, 24), (120, 26, 14)], np.uint8)] * 64, 0)); HG = HG.convert('RGBA'); HONG = {}
def vet_than(mk, bk, hT, seed, n, y0=.1, y1=.8, dai=(.6, 1.8), goc_=(-1.3, 1.3)):
    """vết nứt than đỏ bám mặt gỗ: dải mảnh ngoằn ngoèo, vật liệu riêng (than_hong.gdshader) sáng lên tối xuống"""
    g = np.random.default_rng(seed); m = MH.setdefault(mk, M(at))
    for _ in range(n):
        th = g.uniform(*goc_); H = hT(th); ya = g.uniform(y0, y1) * H; L = min(g.uniform(*dai), H * .96 - ya)
        if L < .3: continue
        k = max(4, int(L / .16)); t = np.linspace(0, 1, k + 1); w = (g.uniform(.05, .10) * np.sin(np.clip(t, .05, .95) * math.pi) ** .6) * g.uniform(.5, 1.4, k + 1); th_ = th + np.cumsum(g.uniform(-.055, .055, k + 1)); P = np.zeros((k + 1, 2, 3)); uv = np.zeros((k + 1, 2, 2))
        for i in range(k + 1):
            y = ya + L * t[i]; R_ = bk(y, th_[i]) + .07
            for j, s in enumerate((-1, 1)): a = th_[i] + s * w[i] / R_; P[i, j] = (R_ * math.sin(a), y, R_ * math.cos(a)); uv[i, j] = (.4 + 6.2 * j, 4 + 56 * t[i])
        luoi(m, P, HG, uv)
_e = np.array(toi(VSACH, (1.2, 1.1, 1.08))).astype(float); _e[..., :3] = _e[..., :3].mean((0, 1)) * .8 + _e[..., :3] * .2; MEP_ = Image.fromarray(_e.clip(0, 255).astype(np.uint8))      # miệng gỗ gãy: gần một màu để viền mảnh không lấp lánh
def goc_chay(k, R, H, seed, vut=1., re=8, tl_re=(1.5, 2.1), than_=3, bup=.62, nho=1.):
    """gốc / thân cây cháy gãy: vỏ than loe chân, miệng gãy lởm chởm như răng, trong ruột rỗng tối, rễ nổi. vut: mảnh vỡ cao nhất gấp mấy lần H; nho: ngọn còn mấy phần bán kính"""
    r_ = np.random.default_rng(seed); m = M(at); A = 52 if R > 2.5 else 40; th = np.linspace(0, 2 * math.pi, A + 1); p1, p2, p3 = r_.uniform(0, 6, 3); gr = np.linspace(0, 2 * math.pi, re, endpoint=False) + r_.uniform(0, 1)
    f_kh = lambda t: 1 + .06 * math.sin(2 * t + p1) + .05 * math.sin(5 * t + p2) + .03 * math.sin(11 * t + p3); mui = lambda t: sum(math.exp(-(math.remainder(t - g, 2 * math.pi) / .24) ** 2) for g in gr); Hc = min(H, 4.)
    dinh = [(r_.uniform(0, 6.28), r_.uniform(.16, .34), r_.uniform(.15, .55)) for _ in range(9)] + [(r_.uniform(2.2, 4.0), .42, vut - .5), (r_.uniform(-1, 1) + math.pi, .30, .8 * (vut - .5))]
    hT = lambda t: H * (.5 + max(0., max(h * (1 - abs(math.remainder(t - a, 2 * math.pi)) / w) for a, w, h in dinh))) if H < 6 else H + 2.2 * max(0., max(h * (1 - abs(math.remainder(t - a, 2 * math.pi)) / w) for a, w, h in dinh))
    def bk(y, t): return R * f_kh(t) * (1 - (1 - nho) * min(1, y / (H * vut))) * (1 + bup * math.exp(-y / (.36 * Hc)) * (.25 + .75 * mui(t)))
    fr = np.concatenate([np.linspace(0, .45, 5), np.linspace(.6, 1, 4)]) if H < 6 else np.concatenate([np.linspace(0, .2, 6), np.linspace(.28, 1, 10)]); P = np.zeros((len(fr), A + 1, 3)); uv = np.zeros((len(fr), A + 1, 2)); vong_ = min(510., max(150., math.pi * R / U))
    for j, t in enumerate(th):
        ht = hT(t)
        for i, q in enumerate(fr): y = ht * q; uu = tg(j / A, vong_); vv = (500 - y / DOC / U) % 511; R_ = bk(y, t); P[i, j] = (R_ * math.sin(t), y - .06, R_ * math.cos(t)); uv[i, j] = (uu, 500 - min(498., y / DOC / U))
    luoi(m, P, VCH, uv); I = np.zeros((4, A + 1, 3)); ui = np.zeros((4, A + 1, 2))
    for j, t in enumerate(th):
        ht = hT(t); R0 = bk(ht, t)
        for i, (y, q) in enumerate(((ht, 1.), (ht - .10, .74), (max(H * .3, ht - 2.), .72), (max(H * .3, ht - 2.) - .02, .01))): I[i, j] = (R0 * q * math.sin(t), y - .06, R0 * q * math.cos(t)); ui[i, j] = (tg(j / A, vong_), 40 + 60 * i)
    luoi(m, I[:2], MEP_, ui[:2]); luoi(m, I[1:3], VCH_T, ui[1:3]); luoi(m, I[2:], DEN_, np.clip(ui[2:] / 40, 1, 14))
    for i in range(re):                                                                      # rễ nổi thuôn dần vào tro
        a = gr[i] + r_.uniform(-.1, .1); L = R * r_.uniform(*tl_re) + .5; cg = r_.uniform(-.4, .4); R0 = max(.13, R * r_.uniform(.14, .2)); D = cong_muot([(R * .7 * math.sin(a), R * .7 * math.cos(a)), (R * 1.2 * math.sin(a + cg * .25), R * 1.2 * math.cos(a + cg * .25)), (L * .85 * math.sin(a + cg * .7), L * .85 * math.cos(a + cg * .7)), (L * math.sin(a + cg), L * math.cos(a + cg))], .36); t = np.linspace(0, 1, len(D))
        ong(m, np.stack([D[:, 0], R0 * 1.1 * (1 - t) ** 1.3 + .05 + .08 * np.sin(t * 8 + i) * (1 - t), D[:, 1]], -1), R0 * (1 - .86 * t ** 1.2), RN, 7, int(r_.integers(0, 60)), .85)
    MH[k] = m
    if than_: vet_than('than_' + k, bk, hT, seed + 50, than_, .06, .62 if H < 6 else .5, (.5, 1.3) if H < 6 else (1.2, 3.2), (-1.35, 1.35)); HONG[k] = 'than_' + k
    return bk, hT
# ---- gốc quanh bãi yêu mộc và rải rác: mỗi gốc một dáng ----
for i, (x, z, R) in enumerate(GOC): goc_chay(f'goc_{i}', R, (1.5, 1.9, 1.3, 2.1, 1.7, 2.6, 1.6, 2.2, 2.0, 1.5, 1.7, 1.4)[i], 300 + i * 7, (1.9, 1.5, 1.3, 1.7, 2.2, 1.8, 2.1, 1.6, 1.5, 2.0, 1.4, 1.3)[i], 7 + i % 3, than_=(3, 2, 2, 3, 3, 2, 1, 4, 4, 2, 2, 2)[i])
def canh_chay(m, ds, r0, seed):                                                              # cành cháy trơ, đầu gãy
    D = np.array(ds, float); t = np.linspace(0, 1, 9); q = np.linspace(0, 1, len(D)); P = np.stack([np.interp(t, q, D[:, i]) for i in range(3)], -1); P[1:-1] += np.random.default_rng(seed).uniform(-.14, .14, (7, 3)); ong(m, P, r0 * (1 - .78 * t), VCH_N, 8, seed % 60)
for i, (x, z, R) in enumerate(CO_THU):                                                       # cổ thụ cháy: thân cao vút khỏi khung hình, cành gãy
    goc_chay(f'ct_{i}', R, (15., 12.5, 6.6)[i], 400 + i, 1.25, (11, 9, 9)[i], (1.5, 1.95), (17, 11, 11)[i], .5, .62); m = MH[f'ct_{i}']; s = (1, -1, 1)[i]
    for j, (y, e, dx, dy, dz, r0) in enumerate(((8.2, s, 4.6, 2.4, 1.2, .55), (10.4, -s, 3.8, 2.6, .6, .5), (6.6, -s, 2.4, .8, 1.6, .34))): y *= (1, .84, .5)[i]; canh_chay(m, [(e * R * .55, y - .5, .2), (e * (R * .9 + dx * .4), y + dy * .3, dz * .6), (e * (R * .9 + dx), y + dy, dz)], r0 * R / 3.6, 20 + i * 5 + j); j < 2 and canh_chay(m, [(e * (R * .9 + dx * .5), y + dy * .4, dz * .6), (e * (R * .9 + dx * .8), y + dy * .3 - .5, dz * 1.6)], r0 * R / 7, 40 + i * 5 + j)
moc('goc chay')
# ---- thân đổ ----
_g = np.array(VCH_N.resize((512, 192), Image.LANCZOS)).astype(float); _s = np.sin(np.arange(192) / 192 * 2 * math.pi - math.pi / 2)[:, None, None]; _g[..., :3] *= (.86 + .34 * _s); _r = np.kron(nd.gaussian_filter(np.random.default_rng(9).standard_normal((96, 256)), 2.4, mode='wrap'), np.ones((2, 2))); _r /= _r.std(); _m = (_s[..., 0] * 1.3 + _r * .6) > 1.35; _g[_m, :3] = _g[_m, :3] * .6 + np.array((168, 152, 148)) * .4; VO_DO = Image.fromarray(_g.clip(0, 255).astype(np.uint8))       # lưng phủ tro
MGC = toi(a5('mat_goc'), (.52, .46, .48), .35)
def than_do(k, A, B, R, seed, y=.72):
    m = M(at); A, B = np.array((A[0], R * y, A[1]), float), np.array((B[0], R * y * .92, B[1]), float); d = B - A; L = np.linalg.norm(d); d /= L; r_ = np.random.default_rng(seed); n = round(L / .7); T = np.linspace(0, 1, n + 1); V = 22; s = np.array((-d[2], 0, d[0])); s = s if s[2] > 0 else -s; w = np.cross(s, d); w = w if w[1] > 0 else -w; u = np.array((0, 1., 0))
    on_ = nd.gaussian_filter(r_.standard_normal((V, n + 1)), (1.3, 1.4), mode=('wrap', 'nearest')); on_ /= on_.std(); P = np.zeros((V + 1, n + 1, 3)); uv = np.zeros((V + 1, n + 1, 2)); tex = lat2(VO_DO, L / U + 2, 192); rang = r_.uniform(-.5, .5, V + 1); rang[-1] = rang[0]
    for i in range(V + 1):
        a = i / V * 2 * math.pi - math.pi / 2
        for j, t in enumerate(T): R_ = R * (1 - .16 * t) * (1 + .05 * on_[i % V, j] + .04 * math.sin(a * 5 + t * 6)); P[i, j] = A + d * (L * t + (rang[i] if j in (0, n) else 0)) + s * math.cos(a) * R_ + w * math.sin(a) * R_; uv[i, j] = (L * t / U, i / V * 191)
    luoi(m, P, tex, uv, dao=np.dot(np.cross(d, s), w) > 0)
    for P_, sd, j in ((A, -1, 0), (B, 1, -1)):                                                # hai đầu gãy, ruột rỗng
        E = P[:, j][::-1 if sd * np.dot(np.cross(s, w), d) < 0 else 1]; Q = np.zeros((4, V + 1, 3)); ur = np.zeros((4, V + 1, 2)); rr = MGC.width / 2 - 1.5
        for i, (f, lui) in enumerate(((1, 0), (.74, .05), (.6, .5), (.004, .55))):
            for q in range(V + 1): v = E[q] - P_; Q[i, q] = P_ + v * f - d * sd * lui; ur[i, q] = (MGC.width / 2 + rr * f * (v @ s) / R * .9, MGC.height / 2 - rr * f * (v @ w) / R * .9)
        luoi(m, Q[:2], MGC, np.clip(ur[:2], 1, MGC.width - 2)); luoi(m, Q[1:], VCH_T, np.clip(ur[1:], 1, 500))
    for t, a, l, r0 in ((.3, .8, 1.3, .3), (.58, 1.4, 1.8, .26), (.8, .5, 1.2, .22)): p = A + d * L * t; e = s * math.cos(a) + w * math.sin(a); ong(m, [p + e * R * .8, p + e * (R + l * .6) + d * .1, p + e * (R + l) + d * .5], [r0 * R, r0 * R * .7, r0 * R * .25], VCH_N, 7, 60)
    MH[k] = m; mt = MH.setdefault('than_' + k, M(at)); g = np.random.default_rng(seed + 3)
    for _ in range(round(L / 2.2)):                                                          # than đỏ dọc thân
        t0 = g.uniform(.06, .9); a0 = g.uniform(.1, 1.3); l = g.uniform(.5, 1.3); kk = 6; Pq = np.zeros((kk + 1, 2, 3)); uq = np.zeros((kk + 1, 2, 2))
        for i in range(kk + 1):
            t = i / kk; w_ = .07 * math.sin(min(.95, max(.05, t)) * math.pi) ** .6 * g.uniform(.6, 1.3); a = a0 + g.uniform(-.06, .06)
            for j, sg in enumerate((-1, 1)): e = s * math.cos(a + sg * w_ / R) + w * math.sin(a + sg * w_ / R); Pq[i, j] = A + d * (L * t0 + l * t) + e * (R * (1 - .16 * t0) * 1.07 + .05); uq[i, j] = (.4 + 6.2 * j, 4 + 56 * t)
        luoi(mt, Pq, HG, uq)
for i, (A, B, R) in enumerate(DO): than_do(f'do_{i}', A, B, R, 5 + i)
# ---- rễ vòm cháy ----
VOM = [((-33.0, 8.9), (-26.8, 9.6), 2.6, .52), ((-17.2, 13.2), (-12.4, 15.4), 1.9, .4), ((17.4, 37.6), (25.6, 38.2), 3.0, .66), ((27.4, 38.4), (34.0, 37.4), 2.4, .5), ((-15.6, 38.2), (-9.6, 38.6), 2.3, .5), ((-50.4, 24.0), (-46.8, 31.6), 2.6, .6)]
for i, ((x0, z0), (x1, z1), h, r0) in enumerate(VOM):
    m = M(at); t = np.linspace(-.08, 1.08, 17); g = np.random.default_rng(70 + i); cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; lx, lz = x1 - x0, z1 - z0; y = h * np.sin(np.clip(t, 0, 1) * math.pi) ** .62 - .35 * (np.abs(t - .5) > .5); P_ = np.stack([x0 + lx * t, y, z0 + lz * t + .35 * np.sin(t * 5 + i)], -1); ong(m, P_, r0 * (1.15 - .45 * np.sin(np.clip(t, 0, 1) * math.pi)), RN, 10, 11 * i)
    for t0, dx, dz in ((0, -1.6, .9), (0, -.6, 1.7), (1, 1.7, .7), (1, .5, 1.6)): p = np.array((x0 + lx * t0, 0, z0 + lz * t0)); ong(m, [p + (0, .5, 0), p + (dx * .5, .22, dz * .5), p + (dx, .02, dz)], [r0 * .7, r0 * .42, r0 * .12], RN, 7, 30)
    j = 8; ong(m, [P_[j], P_[j] + (.5, .7, .2), P_[j] + (.7, 1.4, .1)], [r0 * .4, r0 * .25, r0 * .08], VCH_N, 6, 9); MH[f'vom_{i}'] = m
moc('than do, re')
# ---- cây khô, gốc nhỏ, cỏ khô ----
KH = [am(lon_nhat(ar('kho_1')), (1.10, .98, .96), 16), am(lon_nhat(ar('kho_2')), (1.12, 1.0, .98), 14), am(lon_nhat(ar('kho_3')), (1.10, .98, .95), 14)]
def cay_kho(k, im, tl, lat=False):
    im = ImageOps.mirror(im) if lat else im; m = M(at); phong_m(m, im, 12, 3); m.v = [np.asarray(p) * tl for p in m.v]; s = ImageOps.mirror(im); s = toi(s.crop((0, 0, s.width, round(s.height * .74))), (.80, .78, .82)); dun_khoi(m, s, .07 * tl, .15, im.height * .26 * U * DOC * tl, -.8 * tl, tl * .86); rung(m, .22, 0, 2 * tl, im.height * U * DOC * tl); MH[k] = m
cay_kho('kho_0', KH[0], .78); cay_kho('kho_1', KH[1], .80); cay_kho('kho_2', KH[2], .92); cay_kho('kho_3', KH[1], .62, True); cay_kho('kho_4', KH[0], .60, True); cay_kho('kho_to', KH[0], 1.08); cay_kho('kho_to2', KH[1], 1.16, True); cay_kho('kho_5', KH[2], .7, True)
khoi('gn_0', am(lon_nhat(ar('goc_1')), (.96, .86, .84), 10, 1.1), 14, 4, .62); khoi('gn_1', am(lon_nhat(ar('goc_2')), (.98, .90, .88), 6, 1.1), 14, 4, .8); khoi('gn_2', ImageOps.mirror(am(lon_nhat(ar('goc_1')), (.96, .86, .84), 10, 1.1)), 14, 4, .5)
XK = toi(lon_nhat(ar('xi_kho')), (.74, .66, .70), .38); khoi('xi_0', XK, 10, 4, .62, .4); khoi('xi_1', ImageOps.mirror(XK), 10, 4, .46, .4); _b = lon_nhat(KH[1].crop((0, 0, round(KH[1].width * .52), round(KH[1].height * .56)))); _c = lon_nhat(KH[0].crop((round(KH[0].width * .46), 0, KH[0].width, round(KH[0].height * .52)))); khoi('canh_0', _b, 9, 3, .56, .15); khoi('canh_1', _c, 9, 3, .5, .15)
XAM = lambda im, k=1.: toi(im, (1.06 * k, 1.0 * k, 1.02 * k), .55); khoi('da_0', XAM(ImageOps.mirror(REU), .9), 15, 4, .8); khoi('da_1', XAM(REU, .84), 13, 4, .56); khoi('da_2', XAM(REU, .95), 16, 4, .95); khoi('da_to', REU, 18, 4, 1.4)
# ---- vườn cây non ----
CN = toi(lon_nhat(ar('cay_non')), (1.0, .98, .9))
for i, tl in enumerate((.62, .54, .58)): m = M(at); im = ImageOps.mirror(CN) if i == 1 else CN; phong_m(m, im, 10, 3); m.v = [np.asarray(p) * tl for p in m.v]; h = im.height * U * DOC * tl; vai_rung(m, 0, lambda p: .30 * max(0, min(1, (p[1] - h * .3) / (h * .6))), 0); MH[f'non_{i}'] = m
NEN_ = Image.open(OUT + 'nen.png').convert('RGBA'); DATV = NEN_.crop((round((VD[0] + .8 + W0 / 2) / U), round((VD[1] + .8 + D0 / 2) / U), round((VD[2] - .8 + W0 / 2) / U), round((VD[1] + 4.2 + D0 / 2) / U))); m = M(at)
for z in (18.6, 22.0, 25.4):                                                                 # luống đất vun cao
    C = 44; t = np.linspace(-1, 1, 7); g = np.random.default_rng(int(z)); lo = nd.gaussian_filter1d(g.standard_normal((7, C)), 1.2, axis=1) * .05; P = np.zeros((7, C, 3)); xs = np.linspace(VD[0] + .5, VD[2] - .5, C); dau = np.clip(np.minimum(xs - xs[0], xs[-1] - xs) / .9, 0, 1) ** .5
    for r, v in enumerate(t[::-1]): P[r, :, 0] = xs; P[r, :, 2] = z + v * 1.12; P[r, :, 1] = -.05 + (.42 + lo[r]) * (1 - v * v) ** .8 * dau
    luoi(m, P, toi(DATV, (1.12, 1.08, 1.06)), np.stack(np.meshgrid(np.linspace(1, DATV.width - 2, C), np.linspace(DATV.height - 2, 2, 7)), -1))
MH['luong'] = m
TN = toi(a5('thung_nuoc'), (.92, .9, .86)); khoi('thung', TN, 14, 4, .8); khoi('thung_b', ImageOps.mirror(TN), 14, 4, .7); XO, XENG, BINH = tach(a5('dung_cu')); khoi('xeng', XENG, 8, 3, .8); khoi('binh', BINH, 10, 3, .85)
DG2 = a2('den_go'); m = M(at); hop6(m, -.13, .13, -.05, 2.5, .13, -.13, GO_S); hop6(m, -.17, .17, 2.5, 2.6, .17, -.17, GO_X); hop6(m, -.12, .95, 2.18, 2.32, .08, -.08, GO_X); thanh(m, (0, 1.7, 0), (.55, 2.2, 0), .1, .1, GO_X); den_treo(m, .72, 2.2, 0, .56, .1, .1, DG2); MH['den_vuon'] = m
# ---- cây còn sống ở mép, cầu dây trên cao ----
for i, (x, z, s, tl) in enumerate(SONG): than(f'song_{i}', 20 + i, s < 0, tl); tan(f'tan_{i}', s, tl)
_t = a4('day_thung'); THUNG_D = lat2(toi(_t.crop((4, 0, _t.width - 4, _t.height)), (1.06, 1.0, .84)), 512, 64); VSAN = toi(VAN_S, (1.14, 1.16, 1.0), .08)
def cau_treo(k, A, B, w, vong_):
    m = M(at); A, B = np.array(A, float), np.array(B, float); d = B - A; L = math.hypot(d[0], d[2]); s = np.array((-d[2], 0, d[0])) / L * w / 2; f = lambda t, h=0.: A + d * t + np.array((0, h - vong_ * 4 * t * (1 - t), 0)); n = round(L / .46)
    for i in range(n): p = f((i + .5) / n); thanh(m, p - s * 1.04, p + s * 1.04, .36, .08, VSAN.crop((0, 0, 60, 8)))
    T = np.linspace(0, 1, 14)
    for sd in (-1, 1): ong(m, [f(t, -.08) + s * sd for t in T], [.08] * 14, THUNG_D, 5); ong(m, [f(t, 1.05) + s * sd * 1.06 for t in T], [.08] * 14, THUNG_D, 5); [ong(m, [f(t, -.08) + s * sd, f(t, .5) + s * sd * 1.06, f(t, 1.05) + s * sd * 1.06], [.04] * 3, THUNG_D, 4) for t in T[1:-1]]
    vai_rung(m, 0, lambda p: .14 * (lambda t: 4 * t * (1 - t) if 0 < t < 1 else 0)(float(((np.asarray(p) - A) @ d) / (d @ d))), 0); MH[k] = m
CAU = ((50.6, 8.4, -10.2), (46.6, 8.8, -36.0)); cau_treo('cau_day', *CAU, 1.7, 1.0); than('song_4', 31, False, .72); tan('tan_4', 1, .74); moc('do')

