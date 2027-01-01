# Phần đồ 3D của tools/moc_thien_nien.py: cây ngàn năm, rễ, vách dây leo, hồ, nấm, khúc gỗ, trại săn cũ.
moc('bat dau do')
class _A1: n = 1
uv0 = lambda x, z: ((x - X0) / W0, (z - Z0) / D0); LEN = (0, 1, 0)
# ======================== mặt đất, mặt trên hai khối vách ========================
m = M(_A1())
def tam_(q): _quad_dinh(m, [(a, h, b) for a, h, b in q], [uv0(a, b) for a, _, b in q], [LEN] * 4)
tam_([(X0, 0, Z1), (X1, 0, Z1), (X1, 0, Z0), (X0, 0, Z0)])
for V in (VA_, VB_):                                                                        # quạt tam giác quanh một điểm phía trong
    Q = chia_ = [tuple(p) for p in cong_muot(V, .6)] + [(X0, V[-1][1]), (X0, V[0][1])]; ox, oz = -50., (V[0][1] + V[-1][1]) / 2
    for p, q in zip(Q, Q[1:] + Q[:1]):
        T = [(ox, HC, oz), (p[0], HC, p[1]), (q[0], HC, q[1])]; k = np.cross(np.subtract(T[1], T[0]), np.subtract(T[2], T[0]))[1]; T = T if k > 0 else [T[0], T[2], T[1]]
        for t in T: m.v.append(np.array(t)); m.t.append(uv0(t[0], t[2])); m.n.append(LEN)
MH['mat_san'] = m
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
    q = chia(np.array(ds, float), buoc, False); t = np.gradient(q, axis=0); t = np.stack([nd.gaussian_filter1d(t[:, i], 5, mode='nearest') for i in (0, 1)], -1); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], -1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); R = 19; C = len(q); r0 = seed * 377 % 1024
    v = np.linspace(0, 1, R); P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); im = lat2(VACH, max(VACH.width * 2, 100), HV_); u = (r0 + s / U) % VACH.width; khuc_ = []                          # v = 0 ở mép trên
    for i, w in enumerate(v): L = LOMV[min(HV_ - 1, int(w * (HV_ - 1))), u.astype(int)]; o = -.06 + chan * w ** 1.25 + .42 * L * min(1, w * 5); P[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, HC - .02 - (HC + .14) * w), q[:, 1] + n[:, 1] * o], -1); uv[i] = np.stack([r0 + s / U, np.full(C, w * (HV_ - 1))], -1)
    a = 0                                                                                    # cắt khúc để tọa độ ảnh không vượt tấm 2 lần
    while a < C - 1:
        k0 = uv[0, a, 0] // VACH.width * VACH.width; b = min(C - 1, int(np.searchsorted(uv[0, :, 0], k0 + VACH.width * 1.9))); T = uv[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, P[:, a:b + 1][::-1], im, T[::-1]); a = b
    W = np.zeros((3, C, 3)); w2 = np.zeros((3, C, 2)); L0 = LOMV[6, u.astype(int)]                 # cỏ rủ
    for i, (o, y, r_) in enumerate(((-.5, HC + .03, 0), (.10, HC + .05, 4), (.26, HC - .72, 25.5))): o = o + (.30 * L0 if i else 0); W[i] = np.stack([q[:, 0] + n[:, 0] * o, np.full(C, y), q[:, 1] + n[:, 1] * o], -1); w2[i] = np.stack([s / U, np.full(C, r_)], -1)
    a = 0
    while a < C - 1: k0 = s[a] / U // 1024 * 1024; b = min(C - 1, int(np.searchsorted(s / U, k0 + 1024 * 1.9))); T = w2[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, W[:, a:b + 1][::-1], lat2(CORU, 2048, 26), T[::-1]); a = b


VC = [[tuple(p) for p in cong_muot(V, .5)] for V in (VA_, VB_)]
for k, V, sd in (('vach_a', VC[0], 1), ('vach_b', VC[1], 2)): m = M(at); hang(m, [p for p in V if p[0] > -62], sd, .8); MH[k] = m
# ---- dây leo rủ kín vách ----
LEOH = []; LEOS = [toi(LEO, (1.0, 1.12, .82)), toi(ImageOps.mirror(LEO), (.84, 1.0, .76)), toi(LEO, (1.2, 1.24, .84))]; g = np.random.default_rng(44); m = M(at)
def leo(x, z, y, tl, im): i0 = len(m.v); w, h = im.width * U * tl, im.height * U * DOC * tl; _qa(m, im, (x - w / 2, y - h, z + .22), (x + w / 2, y - h, z + .22), (x + w / 2, y, z), (x - w / 2, y, z), (0, 0, 1)); vai_rung(m, i0, lambda p: .22 * max(0, (y - p[1]) / h))
for V in VC:
    q = chia(np.array([p for p in V if p[0] > -60]), 1.5); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)
    for (x, z), (tx, tz) in zip(q, t):
        if -tz * 0 + tx < -.3: continue                                                      # mặt quay về bắc: không nhìn thấy
        o = .62 + g.uniform(-.1, .3); im = LEOS[int(g.integers(3))]; w_ = int(g.integers(26, 58)); x0_ = int(g.integers(0, im.width - w_)); leo(x - tz * o + g.uniform(-.5, .5), z + tx * o + .2, HC + g.uniform(-.1, .3), g.uniform(.6, 1.2), im.crop((x0_, 0, x0_ + w_, im.height)))
MH['vach_leo'] = m; moc('vach')
# ======================== vỏ cây ngàn năm: san đều sáng tối rồi ghép liền ========================
_v = np.array(Image.open(AIN + 'vo_cay_co.png').convert('RGB')).astype(float); L = lum(_v); nen_ = nd.gaussian_filter(L, 26); _v *= (np.clip(L.mean() / nen_, .55, 1.9) ** .85)[..., None]; _v = Image.fromarray(_v.clip(0, 255).astype(np.uint8)).crop((24, 6, 232, 214)).resize((256, 256), 0)
def ghep_doc(im, seed):                                                                     # chỉ xê dịch ngang nhiều, dọc ít: thớ gỗ chạy liền theo thân
    return ghep_van(im, 512, seed, 128, 40, 260)
VNN = ghep_doc(_v, 3); _a = np.array(VNN).astype(float); _l = lum(_a); _a = _a * .92 + np.array((10, 6, 2)); VNN = Image.fromarray(_a.clip(0, 255).astype(np.uint8)).convert('RGBA'); VNN2 = lat2(VNN, 1024, 512); VNL = nd.gaussian_filter(lum(np.array(VNN).astype(float)), 3, mode='wrap'); VNL = (VNL - VNL.mean()) / VNL.std()
# rễ: vỏ nằm ngang, dải rêu trên lưng
def vo_re(seed, w=512, h=96):
    a = np.array(VNN.rotate(90)).astype(float)[:h, :w, :3]; g = np.random.default_rng(seed); n = nd.gaussian_filter(g.standard_normal((h, w)), (1.4, 3.2), mode='wrap'); n /= n.std(); n2 = nd.gaussian_filter(g.standard_normal((h, w)), .8); n2 /= n2.std(); v = np.abs(np.arange(h) / h - .25)[:, None]; a *= (1.12 - 1.1 * np.clip(v, 0, .5))[..., None]
    R_ = np.array([(48, 70, 24), (76, 104, 34), (110, 140, 46), (146, 172, 62), (178, 198, 84)], float); s = v + .06 * n < .085; a[s] = R_[np.digitize((.085 - v) * 11 + n * .3 + n2 * .35, (.0, .5, 1.0, 1.5))][s]; return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
VRE = [vo_re(i) for i in (1, 2, 3)]
def re_to(m, ds, rs, tex, n=14, u0=0, det=1.25):                                             # rễ to: lưng nhô cao như tường thấp, sần theo vân
    P0 = np.array(ds, float); t = np.gradient(P0, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s = np.cross(t, (0, 1, 0)); s /= np.linalg.norm(s, axis=1, keepdims=True); w = np.cross(s, t); L = np.concatenate(([0], np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1)))) / U; P = np.zeros((n + 1, len(P0), 3)); uv = np.zeros((n + 1, len(P0), 2)); T = lat2(tex, 1024, 96); g = np.random.default_rng(u0 + 5); lx = nd.gaussian_filter(g.standard_normal((n, len(P0))), 1.1, mode=('wrap', 'nearest')); lx /= lx.std()
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        for j in range(len(P0)): k = 1 + .07 * lx[i % n, j]; P[i, j] = P0[j] + (math.cos(a) * s[j] + math.sin(a) * w[j] * det) * rs[j] * k; uv[i, j] = (u0 + L[j], i / n * 95)
    luoi(m, P, T, uv)
x_, z_, R0 = CAY; m = M(at); A, HT = 108, 11.6; ys = np.concatenate([np.linspace(0, 4, 13), np.linspace(4.8, HT, 11)]); th = np.linspace(0, 2 * math.pi, A + 1); GR = [math.atan2(q[1][0] - x_, q[1][1] - z_) for q in RE] + [.42, -.42, 2.75, -2.75]
mui = sum(np.exp(-(np.angle(np.exp(1j * (th - a))) / .17) ** 2) for a in GR); f_ = 1 + .05 * np.sin(3 * th + 1) + .035 * np.sin(7 * th + 2) + .02 * np.sin(13 * th); P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2)); HOCH, HOCW = 3.5, .36
def ban_(y, j):
    r = (R0 - 1.35) * f_[j] * (1 + .52 * math.exp(-y / 1.9) * (.25 + .75 * min(1.2, mui[j])) - .12 * math.sin(math.pi * min(1, y / 12)) + .30 * max(0, (y - 6.5) / 5) ** 1.6); return r
def hoc(y, t): w = HOCW * math.sqrt(max(0, 1 - (max(0, y - 1.2) / (HOCH - 1.2)) ** 2)) if y < HOCH else 0; return math.remainder(t, 2 * math.pi), w     # hốc hình vòm ở mặt nam
for i, y in enumerate(ys):
    for j in range(A + 1):
        uu = j / A * 1023; vv = 500 - y / DOC / U * .82 % 500; r = ban_(y, j) + .20 * VNL[int(vv) % 512, int(uu) % 512] * (1 if j < A else 1); t = th[j]; P[i, j] = (x_ + r * math.sin(t), y - .05, z_ + r * .9 * math.cos(t)); uv[i, j] = (uu, vv)
P[:, A] = P[:, 0]; luoi(m, P, VNN2, uv)
# hốc dưới gốc: vòm tối trước mặt nam, viền gỗ cuộn
TOI = Image.fromarray(np.dstack([np.linspace(k0, k1, 64)[:, None] * np.ones((1, 48)) for k0, k1 in ((3, 20), (2, 14), (4, 12))] + [np.full((64, 48), 255.)]).astype(np.uint8)); fr = z_ + (R0 - 1.35) * .9 * 1.36
K_ = 9; Q = np.zeros((7, K_, 3)); uq = np.zeros((7, K_, 2)); BR_ = 1.45
for i, y in enumerate(np.linspace(0, HOCH, 7)):
    w = BR_ * math.sqrt(max(.0004, 1 - (max(0, y - 1.2) / (HOCH - 1.2)) ** 2))
    for j in range(K_): u = -1 + 2 * j / (K_ - 1); Q[i, j] = (x_ + u * w, y, fr - .34 * y / HOCH * 2.4 + .12 + .1 * (1 - u * u)); uq[i, j] = (1 + 46 * j / (K_ - 1), 62 - 60 * i / 6)
luoi(m, Q, TOI, uq)
a_ = np.linspace(0, math.pi, 15); V_ = [(x_ - BR_ * 1.12, -.1, fr + .5)] + [(x_ - math.cos(a) * BR_ * 1.06, 1.2 + math.sin(a) * (HOCH - 1.2) * 1.04, fr + .34 - .34 * (1.2 + math.sin(a) * 2.3) / HOCH * 2.4) for a in a_] + [(x_ + BR_ * 1.12, -.1, fr + .5)]; re_to(m, V_, [.66] + [.30 + .24 * abs(math.cos(a)) + .07 * math.sin(a * 9) for a in a_] + [.66], VNN.rotate(90).crop((0, 200, 512, 296)), 10, 20, 1.)
for i, q in enumerate(RE):                                                                   # rễ nổi: thấp dần, đầu cắm xuống đất
    q = np.array(q, float); d = q[-1] - q[-2]; d /= np.linalg.norm(d); D = cong_muot([tuple(q[0] * .55 + np.array((x_, z_)) * .45)] + [tuple(p) for p in q] + [tuple(q[-1] + d * 1.5)], .45); t = np.linspace(0, 1, len(D)); gn = np.random.default_rng(60 + i); re_to(m, np.stack([D[:, 0] + .12 * np.sin(t * 11 + i), 2.7 * (1 - t) ** 1.9 + .24 + .14 * np.sin(t * 13 + i * 2) * t * (1 - t) * 4 - .5 * np.clip((t - .9) / .1, 0, 1), D[:, 1]], -1), (1.30 - .74 * t) * (1 - .82 * np.clip((t - .86) / .14, 0, 1)), VRE[i % 3], 14, int(gn.integers(0, 300)))
    for t0, sd in ((.42, 1), (.62, -1)):                                                    # rễ con tách ra
        j = int(t0 * (len(D) - 1)); p = D[j]; dd = D[min(j + 1, len(D) - 1)] - D[j - 1]; dd /= np.linalg.norm(dd); nn = np.array((-dd[1], dd[0])) * sd; E = cong_muot([tuple(p), tuple(p + dd * .8 + nn * .7), tuple(p + dd * 1.9 + nn * 1.3), tuple(p + dd * 2.7 + nn * 1.4)], .3); tt = np.linspace(0, 1, len(E)); re_to(m, np.stack([E[:, 0], .55 * (1 - tt) ** 1.5 + .05 - .12 * tt, E[:, 1]], -1), .40 * (1 - .8 * tt), VRE[(i + 1) % 3], 9, int(gn.integers(0, 300)))
MH['cay_nn'] = m; g = np.random.default_rng(8); m = M(at)                                     # dây leo, cụm lá bám thân
LEOH = [im.crop((x, 0, x + 40, im.height)) for im in LEOS for x in (4, 42, 78)]
for a, y, tl in ((.62, 8.6, 1.1), (-.72, 7.6, 1.), (.2, 9.6, 1.1), (-.34, 9., 1.0), (1.05, 6.4, .9), (-1.15, 8.4, 1.), (.42, 6.6, .8), (-.95, 5.8, .8)):
    im = LEOH[int(g.integers(9))]; r = ban_(y, int((a % (2 * math.pi)) / (2 * math.pi) * A)) + .3; leo(x_ + r * math.sin(a), z_ + r * .9 * math.cos(a) + .3, y, tl, im)
MH['cay_nn_leo'] = m
# tán gọn quanh ngọn: máy quay nhìn chếch nên tán rộng, cao sẽ che mất đường và cổng bắc
TLX, CLX = toi(moc_chung.TL, (1.02, 1.06, .84)), toi(moc_chung.CL, (.98, 1.04, .86)); TLD, CLD = toi(TLX, (.72, .80, .78)), toi(CLX, (.70, .78, .78))
def tan_gon(k, y0, rong, tl, seed, ds):
    m = M(at); g = np.random.default_rng(seed)
    for im, x, y, z, t in ds: im = im if g.random() < .5 else ImageOps.mirror(im); t *= tl; la_cum(m, im, x * rong, y0 + y * tl - im.height * U * DOC * t * .3, z * rong, 20, 8, t, .5)
    MH[k] = m
DST = ((TLD, 0, 2.6, -1.4, 1.), (CLD, -2.2, 1.7, -1.0, 1.), (CLD, 2.2, 1.6, -1.0, 1.), (TLX, -2.6, .4, .8, .72), (CLX, 2.5, .5, .9, .9), (TLX, .2, 1.3, 1.5, .8), (CLX, -1.0, -.2, 2.0, .8), (CLX, 1.4, -.3, 1.9, .72))
tan_gon('tan_nn', 10.6, 1.35, 1.25, 1, DST); MH['tan_nn'].v = [np.asarray(p) + np.array((x_, 0, z_)) for p in MH['tan_nn'].v]; moc('cay ngan nam')
# ======================== cổ thụ quanh mép: bốn cỡ ========================
VCO2 = lat2(VO_, 1024, 512)
def than_gia(k, R, HT, seed, vo):                                                             # cổ thụ thấp: thân bành, gốc loe, rễ trườn
    g = np.random.default_rng(seed); m = M(at); A = 64; ys = np.concatenate([np.linspace(0, 2.2, 8), np.linspace(2.8, HT, 7)]); th = np.linspace(0, 2 * math.pi, A + 1); gr = np.linspace(0, 2 * math.pi, 7, endpoint=False) + g.uniform(-.25, .25, 7); mu = sum(np.exp(-(np.angle(np.exp(1j * (th - a))) / .2) ** 2) for a in gr); kh = 1 + .06 * np.sin(3 * th + seed) + .035 * np.sin(7 * th + 2 * seed); P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2)); lx = g.uniform(-.5, .5)
    for i, y in enumerate(ys):
        for j in range(A + 1): r = R * .82 * kh[j] * (1 + .75 * math.exp(-y / 1.1) * (.3 + .7 * mu[j]) - .16 * min(1, y / 4) + .25 * max(0, (y - HT * .65) / (HT * .35)) ** 1.6); P[i, j] = (r * math.sin(th[j]) + lx * (y / HT) ** 2, y - .05, r * .88 * math.cos(th[j])); uv[i, j] = (j / A * 1023, 500 - y / DOC / U)
    luoi(m, P, vo, uv)
    for i, a in enumerate(gr):
        l = R * g.uniform(1.8, 2.5); c_ = g.uniform(-.45, .45); D = cong_muot([(R * .7 * math.sin(a), R * .65 * math.cos(a)), (R * 1.3 * math.sin(a + c_ * .3), R * 1.2 * math.cos(a + c_ * .3)), (l * math.sin(a + c_), l * .92 * math.cos(a + c_))], .4); t = np.linspace(0, 1, len(D)); re_to(m, np.stack([D[:, 0], .75 * (1 - t) ** 1.6 + .08 - .25 * t ** 3, D[:, 1]], -1), R * .24 * (1 - .78 * t), VRE[i % 3], 9, int(g.integers(0, 300)))
    g2 = np.random.default_rng(seed + 9)
    for a in (-.7, .1, .8): r = R * .9 + .25; leo(r * math.sin(a), r * .9 * math.cos(a) + .3, HT * g2.uniform(.72, .95), g2.uniform(.6, .85), LEOH[int(g2.integers(9))])
    MH[k] = m
_leo0 = leo
def leo(x, z, y, tl, im): i0 = len(m_.v); w, h = im.width * U * tl, im.height * U * DOC * tl; _qa(m_, im, (x - w / 2, y - h, z + .22), (x + w / 2, y - h, z + .22), (x + w / 2, y, z), (x - w / 2, y, z), (0, 0, 1)); vai_rung(m_, i0, lambda p: .16 * max(0, (y - p[1]) / h))
for i, (tl, HT_, R_) in enumerate(zip(TLC, (7.4, 7.0, 5.4, 5.6), (2.6, 2.4, 1.8, 2.2))):
    m_ = M(at); _qa(m_, LEOH[0], (0, -3, 0), (.01, -3, 0), (.01, -2.99, 0), (0, -2.99, 0), (0, 0, 1)); than_gia(f'ct_{i}', R_, HT_, 20 + i * 3, VCO2 if i % 2 else VNN2); n0 = MH[f'ct_{i}']; c0_ = list(getattr(n0, 'c', None) or []); n0.c = c0_ + [(0, 0)] * (len(n0.v) - len(c0_)) + list(m_.c) + [(0, 0)] * (len(m_.v) - len(m_.c)); n0.v += m_.v; n0.t += m_.t; n0.n += m_.n
    tan_gon(f'tan_{i}', HT_, (1., .95, .72, .78)[i], (.95, .9, .7, .74)[i], 40 + i, DST)
moc('co thu')
# ======================== hồ hươu ========================
m = M(_A1()); m.c = []; N_H = len(HO); hc = (-30., -25.4)
for i in range(N_H):
    for k in range(6):
        q = [(i, k / 6), (i + 1, k / 6), (i + 1, (k + 1) / 6), (i, (k + 1) / 6)]; T = [(hc[0] + (HO[a % N_H][0] - hc[0]) * r * 1.09, -.10, hc[1] + (HO[a % N_H][1] - hc[1]) * r * 1.09) for a, r in q]; ix = (0, 1, 2, 0, 2, 3)
        if np.cross(np.subtract(T[2], T[0]), np.subtract(T[3], T[0]))[1] < 0: ix = (0, 2, 1, 0, 3, 2)
        for a in ix: m.v.append(np.array(T[a])); m.t.append((T[a][0] - hc[0], T[a][2] - hc[1])); m.n.append(LEN); m.c.append((q[a][1], 0))
MH['ho'] = m
# ======================== nấm, khúc gỗ, cờ, bếp tàn, đá ========================
ND, NC = an('nam_do'), an('nam_cam'); khoi('nam_do_to', ND, 20, 4, 1.0); khoi('nam_do_vua', ImageOps.mirror(ND), 16, 4, .72); khoi('nam_cam_to', NC, 14, 3, 1.05); khoi('nam_cam_vua', ImageOps.mirror(NC), 12, 3, .74); khoi('nam_nho', NC, 9, 3, .42)
KG = toi(an('khuc_go'), (1.12, 1.08, 1.0)); khoi('go_0', KG, 18, 4, 1.02); khoi('go_1', ImageOps.mirror(KG), 18, 4, 1.02)
CT_ = an('co_trai'); m = M(at); phong_m(m, CT_, 5, 2); m.v = [np.asarray(p) * 1.1 for p in m.v]; h_ = CT_.height * U * DOC * 1.1; m.c = [(0, .16 * max(0, p[0] + .1) * (p[1] > h_ * .42)) for p in m.v]; MH['co_san'] = m
khoi('da_0', REU, 16, 5, .92); khoi('da_1', ImageOps.mirror(REU), 14, 5, .72); khoi('da_be', toi(REU, (.94, .98, .92)), 8, 3, .3); m = M(at)
THAN_ = toi(GO_T, (.42, .38, .40)); _qa(m, Image.fromarray(np.dstack([np.random.default_rng(3).normal(k, 9, (24, 30)).clip(0, 255) for k in (62, 56, 56)] + [np.full((24, 30), 255.)]).astype(np.uint8)), (-.85, .04, .65), (.85, .04, .65), (.85, .04, -.65), (-.85, .04, -.65), LEN)
for a in (.3, 1.5, 2.5): c_, s_ = math.cos(a) * .72, math.sin(a) * .55; ong(m, [(-c_, .10, -s_), (0, .24, 0), (c_, .12, s_)], [.10, .11, .08], THAN_, 6)
MH['bep_tan'] = m; moc('do')
