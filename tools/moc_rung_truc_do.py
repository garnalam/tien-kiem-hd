# Phần đồ 3D của tools/moc_rung_truc.py: hai tầng đất, vách rêu, bậc đá, lối dốc, nước, trúc, cổ thụ, đồ bãi bắn, giàn thuốc.
moc('bat dau do')
class _A1: n = 1
HNEN = 128 * 24, 96 * 24; uv0 = lambda x, z: ((x - X0) / W0, (z - Z0) / D0); LEN = (0, 1, 0)
_NENA = np.array(Image.open(OUT + 'nen.png').convert('RGB'))
def cat_nen(x0, x1, z0, z1): return Image.fromarray(_NENA[round((z0 - Z0) / U):round((z1 - Z0) / U), round((x0 - X0) / U):round((x1 - X0) / U)]).convert('RGBA')
def cao(x, z):
    if DOC_[0] <= x <= DOC_[1] and DOC_[2] <= z: return max(0., HC * (DOC_[3] - z) / (DOC_[3] - DOC_[2]))
    if abs(x) < 3.6 and BZ0 - BSB <= z: return max(0., HC * min(1., (BZ0 - z) / BSB))
    return HC if z < zs(x) else 0.
# ======================== hai tầng đất: cùng một ảnh nền ========================
m = M(_A1()); xs = sorted(set([X0, -4.2, 4.2, 37.2, 31., X1] + [p[0] for p in MEP_T + MEP_G + MEP_D if X0 < p[0] < X1]))
def tam_(q, y=None): _quad_dinh(m, [(a, (y if y is not None else h), b) for a, h, b in q], [uv0(a, b) for a, _, b in q], [LEN] * 4)
for a, b in zip(xs, xs[1:]):
    za, zb = zs(a + 1e-3), zs(b - 1e-3); tam_([(a, HC, za), (b, HC, zb), (b, HC, Z0), (a, HC, Z0)]); doc_ = a >= 31 - 1e-6 and b <= 37.2 + 1e-6
    t = DOC_[3] if doc_ else None; tam_([(a, 0, Z1), (b, 0, Z1), (b, 0, t if doc_ else zb - 1.5), (a, 0, t if doc_ else za - 1.5)])
tam_([(31., 0, DOC_[3]), (37.2, 0, DOC_[3]), (37.2, HC, DOC_[2]), (31., HC, DOC_[2])]); MH['mat_san'] = m

# ======================== vân đá vách: đá tròn chồng nhau, rêu phủ lưng đá ========================
def ve_vach(w=2048, h=96, seed=21):
    g = np.random.default_rng(seed); from scipy.spatial import cKDTree
    pts = []; bw, bh = 40, 27
    for j in range(-1, h // bh + 2):
        for i in range(w // bw): pts.append(((i + .5 + .5 * (j % 2) + g.uniform(-.34, .34)) * bw, (j + .5 + g.uniform(-.3, .3)) * bh))
    P0 = np.array(pts); n = len(P0); P_ = np.vstack([P0, P0 + (w, 0), P0 - (w, 0)]) * (1, 1.32); yy, xx = np.mgrid[0:h, 0:w].astype(float); nz = lambda s, k: (lambda a: a / a.std())(nd.gaussian_filter(np.random.default_rng(seed + k).standard_normal((h, w)), s, mode='wrap'))
    qx, qy = xx + 3.0 * nz(5, 1) + 1.2 * nz(1.6, 2), yy + 2.4 * nz(5, 3) + 1.0 * nz(1.6, 4); d, ix = cKDTree(P_).query(np.stack([qx, qy * 1.32], -1), k=2); vien = d[..., 1] - d[..., 0]; c_ = P_[ix[..., 0]]; ix = ix[..., 0] % n; rx, ry = (qx - c_[..., 0]) / 22, (qy * 1.32 - c_[..., 1]) / 20
    sang = -.36 * rx - .74 * ry + .16 * nz(1.4, 5) + g.uniform(-.22, .22, n)[ix]; B = np.array([(38, 40, 46), (60, 62, 64), (86, 86, 82), (114, 112, 102), (142, 138, 122), (170, 164, 142)], float); a = B[np.digitize(sang, (-.72, -.34, .04, .42, .82))] * (g.uniform(.92, 1.08, (n, 1)) * np.array((1.0, 1.0, .98)))[ix]
    a[vien < 2.6] = (30, 34, 34); s = (vien >= 2.6) & (vien < 4.2) & (ry > 0); a[s] *= .72; nut = (np.abs(nz(3.2, 6)) < .045) & (vien > 5) & (g.random(n) < .5)[ix]; a[nut] *= .66
    RE = np.array([(44, 62, 26), (66, 90, 32), (94, 122, 42), (126, 152, 56), (158, 178, 72)], float); ph = g.uniform(-.35, .75, n)[ix] + .30 * nz(2.2, 7) + .55 * (1 - yy / h); reu = (ry < -.28 + .55 * (ph - .2)) & (ph > .32) & (vien > 1.6); a[reu] = RE[np.digitize(sang + .24 * nz(.8, 8), (-.1, .22, .52, .84))][reu]
    bong = np.zeros_like(reu); bong[2:] = reu[:-2] & ~reu[2:]; a[bong & (vien > 2.6)] *= .62; s = (yy > h - 16 - 7 * nz(4, 9)) & (nz(1.5, 10) > -.2) & (ry < .3); a[s] = RE[np.digitize(sang + .3 * nz(.8, 11) - .3, (-.1, .22, .52, .84))][s]; a *= (.80 + .24 * (1 - yy / h))[..., None]
    lom = np.clip(1 - (rx ** 2 + ry ** 2) * .55, 0, 1) * np.clip(vien / 9, 0, 1) + g.uniform(-.15, .35, n)[ix]; return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA'), nd.gaussian_filter(lom, 1.6, mode='wrap')
VACH, LOMV = ve_vach(); HV_ = VACH.height
# ---- viền cỏ rủ ở mép đồi ----
def ve_co_ru(w=1024, h=26):
    g = np.random.default_rng(5); a = np.zeros((h, w, 4), np.uint8); C_ = [(66, 92, 34), (92, 124, 44), (122, 154, 58), (156, 182, 76)]
    n = nd.gaussian_filter1d(g.standard_normal(w), 14, mode='wrap'); n /= n.std(); e = (7 + 2.2 * n).clip(3, 12).astype(int); a[:3] = (*C_[2], 255)
    for x in range(w): a[:e[x], x] = (*C_[1], 255); a[:2, x] = (*C_[2 + (g.random() < .3)], 255)
    for i in range(w): x = int(g.integers(w)); l = int(g.uniform(4, 15)); c_ = C_[int(g.integers(4))]; dx = g.uniform(-.25, .25); y0 = int(g.integers(0, 5)); [a.__setitem__((min(h - 1, y0 + k), int(x + dx * k) % w), (*c_, 255)) for k in range(l)]
    return Image.fromarray(a)
CORU = ve_co_ru()
def chia(q, buoc, kin=False): s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); n = max(2, round(s[-1] / buoc)); t = np.linspace(0, s[-1], n + 1); return np.stack([np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], -1)
def hang(m, ds, seed, chan=1.05, buoc=.17):
    q = chia(np.array(ds, float), buoc, False); t = np.gradient(q, axis=0); t = np.stack([nd.gaussian_filter1d(t[:, i], 5, mode='nearest') for i in (0, 1)], -1); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], -1); n = np.where(n[:, 1:] < 0, -n, n); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); R = 19; C = len(q); r0 = seed * 377 % 1024
    v = np.linspace(0, 1, R); P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); im = lat2(VACH, max(VACH.width * 2, 100), HV_); u = (r0 + s / U) % VACH.width; khuc_ = []                          # v = 0 ở mép trên
    for i, w in enumerate(v): L = LOMV[min(HV_ - 1, int(w * (HV_ - 1))), u.astype(int)]; o = -.06 + chan * w ** 1.25 + .42 * L * min(1, w * 5); P[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, HC - .02 - (HC + .14) * w), q[:, 1] + n[:, 1] * o], -1); uv[i] = np.stack([r0 + s / U, np.full(C, w * (HV_ - 1))], -1)
    a = 0                                                                                    # cắt khúc để tọa độ ảnh không vượt tấm 2 lần
    while a < C - 1:
        k0 = uv[0, a, 0] // VACH.width * VACH.width; b = min(C - 1, int(np.searchsorted(uv[0, :, 0], k0 + VACH.width * 1.9))); T = uv[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, P[:, a:b + 1][::-1], im, T[::-1]); a = b
    W = np.zeros((3, C, 3)); w2 = np.zeros((3, C, 2)); L0 = LOMV[6, u.astype(int)]                 # cỏ rủ
    for i, (o, y, r_) in enumerate(((-.5, HC + .03, 0), (.10, HC + .05, 4), (.26, HC - .72, 25.5))): o = o + (.30 * L0 if i else 0); W[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, y), q[:, 1] + n[:, 1] * o], -1); w2[i] = np.stack([s / U, np.full(C, r_)], -1)
    a = 0
    while a < C - 1: k0 = s[a] / U // 1024 * 1024; b = min(C - 1, int(np.searchsorted(s / U, k0 + 1024 * 1.9))); T = w2[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, W[:, a:b + 1][::-1], lat2(CORU, 2048, 26), T[::-1]); a = b

for k, ds, sd in (('vach_tay', MEP_T, 1), ('vach_giua', MEP_G, 2), ('vach_dong', MEP_D, 3)): m = M(at); hang(m, ds, sd); MH[k] = m
moc('vach')
# ======================== bậc đá, tường hai bên lối dốc ========================
_t = np.array(ghep_van(Image.open(AIT + 'duong_da.png'), 256, 31)).astype(float); LATD = Image.fromarray((_t * (1.08, 1.07, 1.0)).clip(0, 255).astype(np.uint8)).convert('RGBA'); VA = VACH.crop((200, 14, 712, 82)); LATT = Image.fromarray((_t * (.74, .80, .56)).clip(0, 255).astype(np.uint8)).convert('RGBA')
def phien_bac(w, h, seed, k=1.):                                                             # mặt bậc: phiến đá dài, khe rêu, mép sáng
    g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((h, w)), (.8, 2.4)); n /= n.std(); a = np.array([(116, 112, 96), (140, 135, 114), (164, 158, 132)], float)[np.digitize(n, (-.7, .8))] * k; x = 0
    while x < w: l = int(g.integers(26, 58)); f = g.uniform(.92, 1.08); a[:, x:x + l] *= f; a[:, x:x + 1] = (52, 60, 36); a[:, x + 1:x + 2] *= 1.12; x += l
    r_ = nd.gaussian_filter(g.standard_normal((h, w)), (1.6, 4)); r_ /= r_.std(); s = r_ > 1.05; a[s] = np.array([(82, 108, 40), (112, 138, 52)], float)[(n > 0).astype(int)][s]; return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
m = M(at); BM, BD_ = phien_bac(256, 40, 1), phien_bac(256, 20, 2, .62); cau_thang(m, 7.2, HC, BSB, BM, BD_, VA, LATT, .55, .55, .30); m.v = [np.asarray(p) + np.array((0, 0, BZ0)) for p in m.v]
def tru(m, x, y, z, h, a=.4): hop6(m, x - a, x + a, y - .1, y + h, z + a, z - a, VA, LATT); hop6(m, x - a - .1, x + a + .1, y + h, y + h + .2, z + a + .1, z - a - .1, BM, LATT)
for e in (-1, 1): tru(m, e * 3.9, 0, BZ0 + .1, 1.25); tru(m, e * 3.9, HC, BZ0 - BSB - .1, 1.0)
def tuong_doc(m, x0, x1, zc, xa):                                                              # tường đá xếp: từng tảng to nhỏ, đỉnh chạy theo dốc rồi ngang mặt đồi
    g = np.random.default_rng(int(x0 * 7)); z = DOC_[3] + .1; LAT2_ = toi(LATT, (1.12, 1.10, 1.06))
    while z > DOC_[2] - .1:
        d = g.uniform(.62, 1.15); a, b = z, max(DOC_[2] - .3, z - d + .05); zz = (a + b) / 2; h = max(cao(34, a), cao(34, b), cao(xa, zz) if zz < zc else 0) + g.uniform(.30, .62); u = int(g.integers(0, 1800)); w = g.uniform(.0, .16); k = int(g.integers(0, 180)); v_ = .13
        T = LAT2_.crop((k, k // 2, k + 24, k // 2 + 30)); F = VACH.crop((u, 4, u + 70, 92)); hop6(m, x0 - w, x1 + w, -.1, h - v_, a, b, F, T)
        A = [(x0 - w, h - v_, a), (x1 + w, h - v_, a), (x1 + w, h - v_, b), (x0 - w, h - v_, b)]; B = [(x0 - w + v_, h, a - v_), (x1 + w - v_, h, a - v_), (x1 + w - v_, h, b + v_), (x0 - w + v_, h, b + v_)]; _qa(m, T, *B, LEN)      # vát cạnh trên
        for q in range(4): nn = ((0, .7, .7), (.7, .7, 0), (0, .7, -.7), (-.7, .7, 0))[q]; _qa(m, F.crop((4 * q, 30, 4 * q + 24, 35)), A[q], A[(q + 1) % 4], B[(q + 1) % 4], B[q], nn)
        z -= d
tuong_doc(m, 30.5, 31.1, -9.4, 30.0); tuong_doc(m, 37.1, 37.7, -11.4, 38.4); MH['vach_bac'] = m; moc('bac')
# ======================== nước ========================
def dai_nuoc(m, ds, y, nua, v0=0.):
    P = np.array(ds, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.stack([-t[:, 1], t[:, 0]], 1); L = v0 + np.concatenate(([0], np.cumsum(np.hypot(*np.diff(P, axis=0).T)))); m.c = getattr(m, 'c', None) or []; nu = nua if isinstance(nua, list) else [nua] * len(P); K = 6
    for i in range(len(P) - 1):
        for k in range(-K, K):
            q = [(i, k / K), (i, (k + 1) / K), (i + 1, (k + 1) / K), (i + 1, k / K)]; X = [(P[a][0] + s[a][0] * nu[a] * u, y, P[a][1] + s[a][1] * nu[a] * u) for a, u in q]
            if np.cross(np.subtract(X[1], X[0]), np.subtract(X[2], X[0]))[1] < 0: q, X = q[::-1], X[::-1]
            for a in (0, 1, 2, 0, 2, 3): k_, u = q[a]; m.v.append(np.array(X[a])); m.t.append((u * nu[k_], L[k_])); m.n.append(LEN); m.c.append((abs(u), 0))
YNT, YND = HC - .10, -.10; m = M(_A1()); dai_nuoc(m, SUOI_T[:-1] + [(-13, -9.1)], YNT, HWT + .55); MH['suoi_tren'] = m
rongd = [7.9 * min(1, max(0., (3.9 - z) / 3.2)) ** .5 + HWD + .55 if z < 3.9 else HWD + .55 for _, z in SUOI_D]; m = M(_A1()); dai_nuoc(m, [(-13, -9.0)] + SUOI_D, YND, [6.] + rongd); MH['suoi_duoi'] = m
def thac(k, x0, z0, ds, n=12):                                                               # màn nước: ds = [(y, ra trước, nửa rộng)]
    m = MH.setdefault(k, M(_A1())); m.c = getattr(m, 'c', None) or []; L = np.concatenate(([0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ds, ds[1:])])))
    for i in range(len(ds) - 1):
        for j in range(n):
            q = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; f = lambda b: 2 * b / n - 1; X = [(x0 + f(b) * ds[a][2], ds[a][0], z0 + ds[a][1] + .3 * (1 - f(b) ** 2) * ds[a][2] / 1.6) for a, b in q]
            for a in (0, 1, 2, 0, 2, 3): r, b = q[a]; m.v.append(np.array(X[a])); m.t.append((f(b) * ds[0][2], L[r])); m.n.append((0, .5, .86)); m.c.append((abs(f(b)), 0))
thac('thac', -13, -9.25, [(YNT + .01, -.4, 1.25), (YNT, .35, 1.35), (YNT - .16, .85, 1.45), (YNT - .6, 1.3, 1.55), (YNT - 1.5, 1.75, 1.7), (YND, 2.15, 1.85)]); thac('thac_ong', ONG[0] + .98, ONG[1] + .1, [(1.86, -.05, .10), (1.80, .06, .11), (1.5, .14, .12), (.8, .22, .13), (YND, .3, .15)], 4)
m = M(at); g = np.random.default_rng(6)                                                       # phiến đá bước qua hồ, qua suối
for i, (x, z) in enumerate(DAS + DAB):
    n = 9; r_ = .74 * g.uniform(.9, 1.1, n); a = np.linspace(0, 2 * math.pi, n, endpoint=False) + g.uniform(0, 1); Q = np.stack([x + r_ * np.cos(a), z + r_ * .8 * np.sin(a)], -1); im = LATD.crop((i * 30, 20 * (i % 5), i * 30 + 44, 20 * (i % 5) + 36)); ax, ay = at.patch(im); T = lambda p: (ax + 22 + (p[0] - x) / U * .9, ay + 18 + (p[1] - z) / U * .8)
    for p, q in zip(Q, np.roll(Q, -1, 0)):
        for w in ((x, z), q, p): m.v.append(np.array((w[0], .06, w[1]))); m.t.append(T(w)); m.n.append(LEN)
        nn = np.array((p[0] + q[0] - 2 * x, 0, p[1] + q[1] - 2 * z)); nn /= np.linalg.norm(nn); _qa(m, VA.crop((i * 20, 20, i * 20 + 14, 30)), (q[0], -.3, q[1]), (p[0], -.3, p[1]), (p[0], .06, p[1]), (q[0], .06, q[1]), tuple(nn))
MH['da_buoc'] = m; moc('nuoc')
# ======================== trúc ========================
CTR = tho('cum_tre', MOC + 'cho_thao_duoc/ai/'); _c = CTR.crop((75, 96, 82, 156)); DOTS = [toi(_c, k) for k in ((1.75, 1.36, .82), (1.35, 1.22, .74), (1.02, 1.02, .70))]
LAA, LAB, LAC = at_('la_ru'), at_('canh_la'), at_('tan_la'); LAS = [LAA, ImageOps.mirror(LAA), toi(LAA, (.80, .88, .86)), toi(ImageOps.mirror(LAA), (.86, .92, .9)), LAB, ImageOps.mirror(LAB)]; TANL = [toi(LAC, (.92, .96, .92)), toi(ImageOps.mirror(LAC), (.74, .84, .82))]
def than_tre(m, x, z, h, r, nx, nz, tex):
    n, v = 8, 5; P = np.zeros((n, v + 1, 3)); uv = np.zeros((n, v + 1, 2)); T = lat2(tex, tex.width, 400); ph = np.linspace(0, 2 * math.pi, v + 1)
    for i, t in enumerate(np.linspace(0, 1, n)):
        for j, a in enumerate(ph): R_ = r * (1 - .5 * t); P[i, j] = (x + nx * t ** 1.9 + R_ * math.sin(a), h * t - .1, z + nz * t ** 1.9 + R_ * math.cos(a)); uv[i, j] = (abs(1 - 2 * ((j / v + .5) % 1)) * (tex.width - .1), 399 - h * t / U * .9 % 400)
    luoi(m, P, T, uv)
def cum_truc(k, seed, n, R, cao_, la, thap=.36, tan_n=2):
    m = M(at); g = np.random.default_rng(seed); ngon = []
    for i in range(n):
        a = i / n * 2 * math.pi + g.uniform(-.5, .5); d = R * g.uniform(.3, 1); x, z = d * math.cos(a), d * math.sin(a) * .8; h = cao_ * g.uniform(.74, 1.1); i0 = len(m.v); nx, nz = (x / max(R, .1)) * g.uniform(.5, 1.7), z * .5; than_tre(m, x, z, h, g.uniform(.11, .175), nx, nz, DOTS[int(g.integers(3))]); vai_rung(m, i0, lambda p: .35 * max(0, p[1] / cao_) ** 2, 0); ngon.append((x, z, h, nx, nz))
    for i in range(la):                                                                     # lá rủ từng chùm dọc thân
        x, z, h, nx, nz = ngon[i % n]; t = g.uniform(thap, 1.0); e = 1 if x + nx * .5 > 0 else -1; e = e if g.random() < .75 else -e; im = LAS[int(g.integers(6))]; huong_phai = im in (LAS[1], LAS[3], LAS[5]); im = im if huong_phai == (e > 0) else ImageOps.mirror(im); tl = g.uniform(.42, .72); la_cum(m, im, x + nx * t ** 1.9 + e * im.width * U * tl * .42, h * t - im.height * U * DOC * tl * .72, z + nz * t + g.uniform(-.2, .5), 9, 16, tl, .9)
    for i in range(tan_n): x, z, h, nx, nz = ngon[(i * 3) % n]; la_cum(m, TANL[i % 2], x + nx + g.uniform(-.4, .4), h - 1.9, z + nz - .3 - .2 * i, 12, 16, g.uniform(.6, .85), .8)
    MH[k] = m
cum_truc('tre_0', 1, 8, 1.35, 10.5, 15); cum_truc('tre_1', 2, 7, 1.25, 11.8, 14); cum_truc('tre_2', 3, 6, 1.0, 9.6, 12); cum_truc('tre_3', 4, 4, .7, 7.4, 8, .34, 1); cum_truc('tre_4', 5, 9, 1.6, 12.4, 17)
cum_truc('rung_0', 11, 9, 1.7, 13., 11, .5, 3); cum_truc('rung_1', 12, 10, 1.8, 12., 11, .46, 3); cum_truc('rung_2', 13, 8, 1.6, 14., 10, .5, 3)
BT_ = at_('bui_truc'); khoi('bui_truc', BT_, 14, 7, .62, .4); khoi('bui_truc_b', toi(ImageOps.mirror(BT_), (.84, .92, .88)), 14, 7, .78, .4); khoi('bui_truc_nho', BT_, 12, 7, .40, .4); khoi('truc_mang', toi(LAC, (.86, .92, .9)), 16, 8, .72, .3)
moc('truc')
# ======================== cổ thụ ========================
for i, (x, z, tl) in enumerate(CO_THU): than(f'ct_{i}', 20 + i * 3, i == 1, tl); tan(f'tan_{i}', 1 if i == 0 else -1, tl)
khoi('da_0', REU, 16, 5, .92); khoi('da_1', ImageOps.mirror(REU), 14, 5, .66); khoi('da_2', toi(REU, (.94, .98, .92)), 12, 5, .46)
# ======================== đồ bãi bắn, lối luyện nghe gió, giàn phơi thuốc ========================
khoi('bia', at_('bia_rom'), 9, 3, .84); khoi('bia_b', ImageOps.mirror(at_('bia_rom')), 9, 3, .84); m = M(at); phong_m(m, at_('gia_cung'), 6, 3); MH['gia_cung'] = m; khoi('thung_ten', a2('thung_ten'), 12, 3, .92); khoi('ong_truc', at_('ong_truc'), 6, 3, .62)
KT = at_('khan_truc'); m = M(at); dun_khoi(m, KT, .22, 0, 1.0, 0, .62, True); i0 = len(m.v); than_tre(m, -.36, 0, 5.0, .17, 0, 0, DOTS[0]); than_tre(m, .4, -.3, 6.6, .15, .3, 0, DOTS[1]); MH['khan'] = m
_n = tho('nia', MOC + 'cho_thao_duoc/ai/'); NIA = [_n.crop((6, 5, 85, 83)), _n.crop((91, 5, 170, 83))]; NIA = [toi(b.crop(b.getbbox()), (1.0, 1.0, .9)) for b in NIA]; _b = a4('bo_thuoc'); _c = (np.array(_b)[..., 3] > 0).any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); BOT = [_b.crop((int(a), 0, int(b), _b.height)) for a, b in zip(_e[::2], _e[1::2]) if b - a > 8]; BOT = [b.crop(b.getbbox()) for b in BOT]
m = M(at)
for x in (-1.6, 1.6): hop6(m, x - .1, x + .1, 0, 2.5, .1, -.1, GO_S); hop6(m, x - .1, x + .1, 0, 1.2, .95, .75, GO_S)
hop6(m, -1.9, 1.9, 2.34, 2.5, .09, -.09, GO_X); hop6(m, -1.9, 1.9, 1.0, 1.12, 1.0, .82, GO_X); hop6(m, -1.9, 1.9, 1.34, 1.46, .1, -.1, GO_X)
for i, x in enumerate((-.86, .86)): r_ = .84; _qa(m, NIA[i], (x - r_, 1.04, 1.1), (x + r_, 1.04, 1.1), (x + r_, 1.52, -.12), (x - r_, 1.52, -.12), (0, .9, .4)); hop6(m, x - .6, x + .6, 1.0, 1.08, .95, .1, GO_T)
i0 = len(m.v)
for i, x in enumerate(np.linspace(-1.3, 1.3, 6)): dun_khoi(m, BOT[i % len(BOT)], .12, float(x), 2.36 - BOT[i % len(BOT)].height * U * DOC * .62, .12, .62, True)
vai_rung(m, i0, lambda p: .10 * max(0, 2.36 - p[1])); MH['gian_thuoc'] = m; _g = a4('gio_nam'); _c = (np.array(_g)[..., 3] > 0).any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); GIO = _g.crop((int(_e[0]), 0, int(_e[1]), _g.height)); khoi('gio_thuoc', GIO.crop(GIO.getbbox()), 10, 3, .7); moc('do')
