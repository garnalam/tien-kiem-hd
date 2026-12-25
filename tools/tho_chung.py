"""Đồ nghề dùng chung vùng Thổ (cao nguyên đất vàng, Trường Thành): đá xám vàng, gỗ nâu, ngói vàng đất, vách đất nhiều lớp,
   đồi có bờ lở, ruộng kê, bậc đất vòng cung, tường thành có răng, cờ hai phái. Dùng: from tho_chung import *  (sys.argv[1] = thư mục project)."""
import hoa_chung, hoa_do, hoa_dien, moc_mai
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas

AIT = G + '/gen_ai/ban_do/tho/dai_tuyen_nguoi/ai/'; aT = lambda k: Image.open(AIT + k + '.png').convert('RGBA'); aT_ = lambda k: (lambda t: t.crop(t.getbbox()))(aT(k))
# ======================== chất liệu ========================
DTB, DTN, DTT = phang((180, 165, 138)), phang((206, 191, 162)), phang((136, 122, 100))         # đá xám vàng: thân, mặt sáng, chân tối
GN = mau_lai(GO_S, (134, 88, 54), 100.); GNN = GN.rotate(90, expand=True); GNT = mau_lai(GO_T, (96, 60, 40), 74.); GNS = mau_lai(VAN_S, (160, 112, 70), 112.)
moc_mai.NGT = mau_lai(moc_mai.NGT, (232, 168, 60), 101.); moc_mai.NOC = mau_lai(moc_mai.NOC, (186, 124, 46), 77.); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True)      # ngói vàng đất
_g = aT('gach').resize((160, 100), Image.LANCZOS); GT = [toi(van_da(_g, (98, 86, 72), (164, 148, 122), (208, 192, 162), .88), (k, k, k)) for k in (.95, 1.0, 1.04)]; GT1 = GT[1]
VDAT = [toi(van_da(aT('vach_dat').resize((160, 100), Image.LANCZOS), (150, 104, 62), (204, 156, 94), (238, 198, 132), .66), (k, k, k * .98)) for k in (.93, 1.0, 1.05)]
for _m in (hoa_chung, hoa_do, hoa_dien): _m.DKB, _m.DKN, _m.DKT, _m.GKEM, _m.SON, _m.SON_N, _m.SON_T = DTB, DTN, DTT, GT1, GN, GNN, GNT      # hàm vùng Hỏa dùng lại được, chỉ đổi chất liệu
hoa_dien.gach = lambda w, h, mau, *a: gach(w, h, tuple(v * .83 for v in mau), *a)      # bậc thang cùng tông đá tường
hoa_dien.SON_C = phang((132, 84, 52)); VTD = [van_da(Image.open(G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/vach_2.png').convert('RGBA'), (96, 84, 74), (152, 138, 116), (196, 182, 156))]; DINHD = (182., 168, 140)
DATV, SOIV, DAV = (216., 166, 106), np.array((234., 190, 130)), (196., 182, 154)                 # đất sân, lối mòn, đá lát


# ======================== vân đất ========================
def dat_vang(X, Z, mau, seed):                                                             # đất nện vàng: loang màu, vệt chổi ngắn, sỏi nhỏ
    h, w = X.shape; moc_chung.rng = np.random.default_rng(seed); a, b, c = on(18, 4, (h, w)), on(6, 4, (h, w)), on(2, 4, (h, w)); g = np.random.default_rng(seed + 1)
    k = 1 + .034 * np.round(a * 1.5) / 1.5 + .022 * np.round(b * 1.5) / 1.5 + .010 * np.round(c); v = np.zeros((h // 2 + 1, w // 2 + 1)); n = v.size // 900
    for y, x, L in zip(g.integers(0, v.shape[0], n), g.integers(0, v.shape[1], n), g.integers(2, 6, n)): v[y, x:x + L] = 1
    v = np.kron(v, np.ones((2, 2)))[:h, :w]; k = np.where(v > 0, k * .925, k); s = np.kron(g.random((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; k = np.where(s < .0012, k * .84, k); k = np.where(s > .9986, k * 1.09, k); return np.array(mau) * k[..., None], a, b


def co_dat(X, Z, seed, nhieu=0.):                                                           # đồi: đất vàng lốm đốm cỏ thu ngả vàng
    a, n0, n1 = dat_vang(X, Z, (206., 162, 100), seed); h, w = X.shape; g = lat_so(1 + (moc_chung.c0 - 1) * 1.1, h, w); q = n0 * .55 + n1 * .5 + nhieu; r = np.kron(np.random.default_rng(seed + 5).random((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    for nguong, mau in ((.10, (190., 164, 88)), (.42, (168., 154, 74)), (.95, (146., 140, 66))): s = q + (r - .5) * .34 > nguong; a[s] = (np.array(mau) * np.clip(g, .72, 1.25)[..., None])[s]
    return a


def ruong_dat(X, Z, seed):                                                                  # đất ruộng kê: luống ngang, rơm vàng rụng
    a, n0, n1 = dat_vang(X, Z, (190., 142, 78), seed); a *= (1 - .09 * (np.sin(Z * 2 * math.pi / .85 + 1.3 * n1 + .8 * n0) > .3))[..., None]; r = np.kron(np.random.default_rng(seed + 9).random((X.shape[0] // 2 + 1, X.shape[1] // 3 + 1)), np.ones((2, 3)))[:X.shape[0], :X.shape[1]]; a[r < .035] = (228., 190, 96); return a


# ======================== đá lát: phiến to nhỏ so le, mép mòn, cát lấp khe ========================
SAC_DA = np.array([(198., 180, 150), (186., 169, 141), (208., 191, 161), (178., 163, 138), (194., 174, 142), (203., 188, 163)])
def phien(xl, zl, seed, cao=(.72, 1.0), rong=(.85, 1.55), bo=(.06, .16), khe=.045):         # xl, zl: tọa độ từng cột, từng hàng điểm ảnh; hàng đá chạy theo xl
    """-> d (khoảng cách tới mép viên, dương là trong viên), gx, gz (-1..1: đang ở phía nào của viên), cx, cz (tâm), r (4 số ngẫu nhiên của viên)"""
    g = np.random.default_rng(seed); H, W = len(zl), len(xl); d, gx, gz, cx, cz = (np.zeros((H, W), np.float32) for _ in range(5)); r = np.zeros((H, W, 4), np.float32); z = zl[0] - .3
    while z < zl[-1]:
        h = g.uniform(*cao); a, b = np.searchsorted(zl, (z, z + h))
        if b > a:
            e = [xl[0] - g.uniform(.1, 1.2)]
            while e[-1] < xl[-1] + .1: e.append(e[-1] + g.uniform(*rong))
            e = np.array(e); j = np.clip(np.searchsorted(e, xl, 'right') - 1, 0, len(e) - 2); n = len(e) - 1; x0, x1 = e[:-1] + khe + g.uniform(0, .035, n), e[1:] - khe - g.uniform(0, .035, n); z0, z1 = z + khe + g.uniform(0, .04, n), z + h - khe - g.uniform(0, .04, n); bk = g.uniform(*bo, n); rr = g.random((n, 4))
            mx, mz, hw, hh = ((x0 + x1) / 2)[j], ((z0 + z1) / 2)[j], ((x1 - x0) / 2)[j], ((z1 - z0) / 2)[j]; ux, uz = xl - mx, zl[a:b, None] - mz; qx, qz = np.abs(ux) - hw + bk[j], np.abs(uz) - hh + bk[j]
            d[a:b] = bk[j] - np.hypot(np.maximum(qx, 0), np.maximum(qz, 0)) - np.minimum(np.maximum(qx, qz), 0); t = np.abs(ux) - hw > np.abs(uz) - hh; gx[a:b] = np.where(t, np.sign(ux), 0); gz[a:b] = np.where(t, 0, np.sign(uz)); cx[a:b] = mx; cz[a:b] = mz; r[a:b] = rr[j]
        z += h
    return d, gx, gz, cx, cz, r


def to_da(san, giu, P, n0, n1, seed, cat=0., k=1., dem=None, nut_=.17):                               # tô các viên được giữ lên nền cát; cat: ngưỡng cát phủ (cao = phủ nhiều)
    d, gx, gz, _, _, r = P; d = d + .022 * np.round(n1 * 2) / 2; px = 1.; H, W = d.shape; g = np.random.default_rng(seed); vo = (n0 * .55 + n1 * .45) if dem is None else dem
    phu = vo > cat                                                                         # cát phủ từng vệt
    a = SAC_DA[(r[..., 0] * len(SAC_DA)).astype(int) % len(SAC_DA)] * (.95 + .10 * r[..., 1] + .028 * np.round(n1 * 1.6) / 1.6)[..., None] * k
    hat = np.kron(g.random((H // 2 + 1, W // 2 + 1)), np.ones((2, 2)))[:H, :W]; a[hat < .018] *= .90; a[hat > .986] *= 1.05                                        # rỗ mặt đá
    nut = (r[..., 2] < nut_) & (np.abs(n1 * .8 + n0 * .5 + (r[..., 3] - .5) * .5) < .045) & (d > U); a[nut] *= .74; a[np.roll(nut, 1, 0) & ~nut] *= 1.05            # vết nứt
    mep = d < 1.4 * U; a[mep & ((gz < 0) | (gx < 0))] *= 1.085; a[(d < 1.9 * U) & (gz > 0)] *= .80; a[mep & (gx > 0)] *= .87
    trong_ = (d > 0) & giu & ~phu; quanh = giu & ~phu & (d <= 0); san[quanh] *= .80
    bong_ = np.roll(trong_, (2, 1), (0, 1)) & ~trong_ & ~quanh; bong_[:3] = bong_[:, :3] = False; san[bong_] *= .84; san[trong_] = a[trong_]
    ria = trong_ & (vo > cat - .07); san[ria] = san[ria] * .55 + np.array((216., 172, 112)) * .45; return trong_                                                     # cát mỏng dần ở mép vệt


def bui_co(san, cho, seed, n):                                                              # túm cỏ khô li ti mọc trong khe, sát mép đá
    g = np.random.default_rng(seed); ys, xs = np.nonzero(cho); H, W = cho.shape; MAU = np.array([(150., 138, 62), (176., 158, 74), (128., 118, 54), (198., 176, 92)])
    for i in g.integers(0, len(ys), min(n, len(ys))):
        y, x = ys[i], xs[i]
        for _ in range(g.integers(3, 6)):
            L = g.integers(2, 6); lech = g.integers(-1, 2); x_ = x + g.integers(-3, 4)
            for t in range(L):
                u, v = y - t, x_ + (lech if t > L // 2 else 0)
                if 0 <= u < H and 0 <= v < W: san[u, v] = MAU[(i + t) % 4]


# ======================== đồi có bờ đất lở ========================
def tam_giac(P):                                                                            # cắt tai: đa giác đơn -> tam giác
    P = np.asarray(P, float); n = len(P); A = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); I = list(range(n)) if A > 0 else list(range(n))[::-1]; o = []; cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); dem = 0
    while len(I) > 3 and dem < 4000:
        for j in range(len(I)):
            dem += 1; i0, i1, i2 = I[j - 1], I[j], I[(j + 1) % len(I)]; a, b, c = P[i0], P[i1], P[i2]
            if cr(a, b, c) <= 1e-9: continue
            K = P[[i for i in I if i not in (i0, i1, i2)]]
            if len(K) and np.any((cr(a, b, K.T) >= -1e-9) & (cr(b, c, K.T) >= -1e-9) & (cr(c, a, K.T) >= -1e-9)): continue
            o.append((i0, i1, i2)); I.pop(j); break
        else: break
    o.append(tuple(I)) if len(I) == 3 else None; return o


def che(P, X0, Z0, w, h, s=2):                                                              # mặt nạ đa giác trên lưới điểm ảnh, kèm khoảng cách tới mép
    im = Image.new('1', (w // s + 1, h // s + 1)); ImageDraw.Draw(im).polygon([((x - X0) / U / s, (z - Z0) / U / s) for x, z in P], fill=1); d = nd.distance_transform_edt(np.pad(np.array(im), 1))[1:-1, 1:-1]; return np.kron(d, np.ones((s, s)))[:h, :w] * U * s


def doi(mt, mb, P, y0, y1, f, seed=1, loe=.42, lech=.24, buoc=1.15, sau=lambda im, X0, Z0: None):
    """đồi đất: P = [(x, z, bờ)] theo vòng; bờ = 1: cạnh từ đỉnh này là bờ đất lở, 0: cạnh thẳng không vẽ bờ.
       mt: khối mặt trên (atlas sân), mb: khối bờ. f(X, Z) -> màu. Trả về viền thật [(x, z)]."""
    g = np.random.default_rng(seed); V, B = [], []; n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); s_ = 1 if A > 0 else -1
    for i in range(n):
        (a, b, bo), (c, d, _) = P[i], P[(i + 1) % n]; L = math.hypot(c - a, d - b); k = max(1, round(L / buoc)) if bo else 1; nx, nz = s_ * (d - b) / L, -s_ * (c - a) / L
        for j in range(k): t = j / k; e = g.uniform(-lech, lech) if j else 0; V.append((a + (c - a) * t + nx * e, b + (d - b) * t + nz * e)); B.append(bo)
    m_ = len(V); N = []
    for i in range(m_): (a, b), (c, d) = V[i], V[(i + 1) % m_]; L = math.hypot(c - a, d - b) + 1e-9; N.append((s_ * (d - b) / L, -s_ * (c - a) / L))
    xs, zs = zip(*V); X0, Z0 = min(xs), min(zs); w, h = round((max(xs) - X0) / U) + 2, round((max(zs) - Z0) / U) + 2; v, u = np.mgrid[0:h, 0:w]; im = f((X0 + (u + .5) * U).astype(np.float32), (Z0 + (v + .5) * U).astype(np.float32)); d = che(V, X0, Z0, w, h)
    q = np.where(d < .16, 1.12, np.where(d < .30, .90, 1.)); im = YS(im * q[..., None]); sau(im, X0, Z0); ax, ay = mt.at.patch(im); uv = lambda p: (ax + min(w - .1, max(.1, (p[0] - X0) / U)), ay + min(h - .1, max(.1, (p[1] - Z0) / U)))
    for t in tam_giac(V): p = [V[i] for i in t[::-1]]; p = p + p[2:]; _quad_dinh(mt, [(x, y1, z) for x, z in p], [uv(c) for c in p], [(0, 1, 0)] * 4)
    nv = []                                                                                  # pháp tuyến tại đỉnh: trung bình hai cạnh bờ kề nhau
    for i in range(m_):
        a = [N[j] for j in (i - 1, i) if B[j]]; e = np.sum(a, 0) if a else np.zeros(2); nv.append(e / (np.linalg.norm(e) + 1e-9))
    muc = [(0., loe), (.45, loe * .62), (.84, loe * .22), (1., 0.)]; no_ = g.uniform(-.13, .13, (m_, 4)); no_[:, 0] *= .8; no_[:, 3] = 0; H = VDAT[0].height; s = 0
    for i in range(m_):
        j = (i + 1) % m_
        if not B[i]: continue
        L = math.hypot(V[j][0] - V[i][0], V[j][1] - V[i][1]); w_ = min(L / U, 90); uu = (s / U) % (VDAT[0].width - w_ - 2); s += L; T = VDAT[g.integers(3)]; tx, ty = mb.at.patch(T); a, b = (i, j) if s_ < 0 else (j, i)
        if N[i][1] < -.5: continue
        R = [[(V[k][0] + nv[k][0] * (o + no_[k][r]), y0 + (y1 - y0) * t, V[k][1] + nv[k][1] * (o + no_[k][r])) for k in (a, b)] for r, (t, o) in enumerate(muc)]
        for r in range(3):
            t0, t1 = muc[r][0], muc[r + 1][0]; vv = lambda t: ty + H - 1 - (y1 - y0) * t * .839 / U; Q = [R[r][0], R[r][1], R[r + 1][1], R[r + 1][0]]; up = (.30, .34, .70)[r]; nn = [(nv[k][0], up, nv[k][1]) for k in (a, b, b, a)]; _quad_dinh(mb, Q, [(tx + uu, vv(t0)), (tx + uu + w_, vv(t0)), (tx + uu + w_, vv(t1)), (tx + uu, vv(t1))], nn)
    return V, [(V[i], V[(i + 1) % m_]) for i in range(m_) if B[i]]


def trong(P, x, z):                                                                         # điểm nằm trong đa giác
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > z) != (e > z) and x < (d - a) * (z - b) / (e - b) + a: c = not c
    return c
def cach(P, x, z): return min(math.hypot(x - a - (d - a) * t, z - b - (e - b) * t) for (a, b), (d, e) in zip(P, P[1:] + P[:1]) for t in [min(1, max(0, ((x - a) * (d - a) + (z - b) * (e - b)) / ((d - a) ** 2 + (e - b) ** 2 + 1e-9)))])


def nho_(im, k): t = im.resize((max(3, round(im.width * k)), max(3, round(im.height * k))), Image.LANCZOS); a = np.array(t); a[..., 3] = np.where(a[..., 3] > 105, 255, 0); return Image.fromarray(a)
_k = np.array(aT_('ke')).astype(float); _k[..., :3] = np.array((90., 64, 28)) + _k[..., :3] / 255 * np.array((158., 164, 112)); _k = Image.fromarray(_k.astype(np.uint8))      # nâng phần viền đen thành nâu rơm cho cả ruộng vàng lên
KE_ = [toi(nho_(i, s), (c * 1.08, c * 1.03, c)) for i in (_k, ImageOps.mirror(_k)) for s, c in ((.36, 1.02), (.41, 1.12), (.33, .92))]


def ruong(m, P, y, seed, mep=.75, dx=1.0, dz=.86, gh=(99., 99.), la=.5, tru=()):              # ruộng kê: từng khóm một tấm nhìn về máy quay, lay theo gió
    g = np.random.default_rng(seed); xs, zs = zip(*P); n = 0
    for r, z in enumerate(np.arange(min(zs) + .5, min(max(zs), gh[1]), dz)):
        for x in np.arange(min(xs) + .4 + (r % 2) * dx / 2, min(max(xs), gh[0]), dx):
            px_, pz_ = x + g.uniform(-.2, .2), z + g.uniform(-.14, .14)
            if not trong(P, px_, pz_) or cach(P, px_, pz_) < mep or any(math.hypot(px_ - a, pz_ - b) < q for a, b, q in tru): continue
            im = KE_[g.integers(len(KE_))]; w, h = im.width * U / 2, im.height * U * DOC; i0 = len(m.v); ax, ay = m.at.patch(im); _quad_dinh(m, [(px_ - w, y - .04, pz_), (px_ + w, y - .04, pz_), (px_ + w, y + h, pz_ - .16), (px_ - w, y + h, pz_ - .16)], [(ax + .02, ay + im.height - .02), (ax + im.width - .02, ay + im.height - .02), (ax + im.width - .02, ay + .02), (ax + .02, ay + .02)], [(0, .75, .66)] * 4); vai_rung(m, i0, lambda p: la * max(0, p[1] - y) / h, 0); n += 1
    return n


# ======================== bậc đất vòng cung, tường thành ========================
TBV = [gach(400, 12, (178, 162, 134), 12, 30, s) for s in (3, 4)]; TGO = gach(400, 11, (204, 188, 158), 11, 32, 7)
_a = np.array(TBV[0]).astype(float); _a[:2, :, :3] *= .72; TBV0 = Image.fromarray(_a.astype(np.uint8))      # bóng gờ vẽ thẳng vào mặt đá, không dán dải riêng cho khỏi nhấp nháy
def cung(ms, pol, R, g0, g1, y0, y1, go=.40, buoc=3):
    """bờ đá đứng quay vào giữa ở bán kính R, từ góc g0 lùi về g1, có gờ đá sáng rộng go nằm trên mép"""
    G_ = np.linspace(g0, g1, round(abs(g1 - g0) / buoc) + 1); u = 0
    for a, b in zip(G_, G_[1:]):
        p, q = pol(R, a), pol(R, b); p1, q1 = pol(R + go, a), pol(R + go, b); w = math.hypot(p[0] - q[0], p[1] - q[1]) / U; u = u if u + w + 1 < 400 else 0; c = math.radians((a + b) / 2); n = (-math.cos(c), 0, -math.sin(c)); h = (y1 - y0) * .839 / U
        _qa(ms, TBV0.crop((round(u), 0, round(u + w), max(3, round(h)))), (q[0], y0, q[1]), (p[0], y0, p[1]), (p[0], y1 + .05, p[1]), (q[0], y1 + .05, q[1]), n); t = TGO.crop((round(u), 0, round(u + w), 11)); _qa(ms, t, (q[0], y1 + .05, q[1]), (p[0], y1 + .05, p[1]), (p1[0], y1 + .05, p1[1]), (q1[0], y1 + .05, q1[1]), (0, 1, 0)); u += w


def dau_bac(ms, A, B, y, n):                                                                 # đầu bậc: mặt đá đứng từ A tới B cao y, n: hướng nhìn (x, z)
    w = math.hypot(A[0] - B[0], A[1] - B[1]); t = lat2(TBV[1].crop((0, 0, 200, 12)), w / U, y * .839 / U); _qa(ms, t, (A[0], 0, A[1]), (B[0], 0, B[1]), (B[0], y, B[1]), (A[0], y, A[1]), (n[0], 0, n[1])); e = .38
    _qa(ms, lat2(TGO, w / U, 9), (A[0] + n[0] * .06, y + .07, A[1] + n[1] * .06), (B[0] + n[0] * .06, y + .07, B[1] + n[1] * .06), (B[0] - n[0] * e, y + .07, B[1] - n[1] * e), (A[0] - n[0] * e, y + .07, A[1] - n[1] * e), (0, 1, 0)); _qa(ms, DTN.crop((0, 0, min(120, round(w / U)), 3)), (A[0] + n[0] * .06, y - .08, A[1] + n[1] * .06), (B[0] + n[0] * .06, y - .08, B[1] + n[1] * .06), (B[0] + n[0] * .06, y + .07, B[1] + n[1] * .06), (A[0] + n[0] * .06, y + .07, A[1] + n[1] * .06), (n[0], 0, n[1]))


def thanh_dai(m, z0, z1, H, hw, ho=()):
    """tường thành chạy dọc trục z (dựng tại gốc rồi xoay): hai mặt gạch, gờ, tường chắn thấp, răng thành; ho = [(phía, za, zb)] chỗ hở"""
    L = 160 * U; n = math.ceil((z1 - z0) / L); r = np.random.default_rng(5); RG_ = GT1.crop((0, 0, 44, 18)); RG2 = GT[2].crop((40, 20, 84, 38))
    for i in range(n):
        a, b = z0 + L * i, z0 + L * (i + 1); t = GT[r.integers(3)]
        for s in (1, -1): x0, x1 = s * (hw + .34), s * hw; q = (b, a) if s > 0 else (a, b); _qa(m, t, (x0, 0, q[0]), (x0, 0, q[1]), (x1, H, q[1]), (x1, H, q[0]), (s, .07, 0)); hop6(m, *sorted((s * (hw + .52), s * (hw + .1))), 0, .5, b, a, DTT, DTB); hop6(m, *sorted((s * (hw + .16), s * (hw - .1))), H - .46, H - .24, b, a, DTB, DTN)
    P = 1.9
    for s in (1, -1):
        ds = [(z0, z1)]
        for p_, za, zb in ho:
            if p_ == s: ds = [(z0, za), (zb, z1)]
        for za, zb in ds:
            k = round((zb - za) / P); d = (zb - za) / k
            for j in range(k):
                c = za + d * (j + .5); xa, xb = sorted((s * (hw - .52), s * (hw + .02))); hop6(m, xa, xb, H - .02, H + .52, c + d / 2, c - d / 2, RG2, DTB); hop6(m, xa, xb, H + .5, H + 1.32, c + .58, c - .58, RG_, DTB); hop6(m, xa - .06, xb + .06, H + 1.32, H + 1.46, c + .64, c - .64, DTB, DTN)


def xien(m, x0, x1, za, ya, zb, yb, h, mat, tren, duoi=0.):                                  # khối dốc: mặt trên chạy từ (za, ya + h) lên (zb, yb + h), đáy ở y = duoi
    n = max(1, round((za - zb) / 2.2)); Z = np.linspace(za, zb, n + 1); Y = np.linspace(ya, yb, n + 1); no = np.array((0, za - zb, yb - ya)); no = tuple(no / np.linalg.norm(no))
    for p, q, a, b in zip(Z, Z[1:], Y, Y[1:]):
        w = (p - q) / U; _qa(m, lat2(tren, (x1 - x0) / U, w), (x0, a + h, p), (x1, a + h, p), (x1, b + h, q), (x0, b + h, q), no)
        for s, x in ((1, x1), (-1, x0)):
            H_ = (b + h - duoi) * .839 / U; t = lat2(mat, w, math.ceil(H_)); Q = [(x, duoi, p), (x, duoi, q), (x, b + h, q), (x, a + h, p)]; tx, ty = m.at.patch(t); H = t.height - .02; k = lambda y: ty + H - (y - duoi) / (b + h - duoi) * H; uv = [(tx + .02, k(duoi)), (tx + t.width - .02, k(duoi)), (tx + t.width - .02, k(b + h)), (tx + .02, k(a + h))]
            if s < 0: Q = [Q[1], Q[0], Q[3], Q[2]]; uv = [uv[1], uv[0], uv[3], uv[2]]
            _quad_dinh(m, Q, uv, [(s, 0, 0)] * 4)
    _qa(m, lat2(mat, (x1 - x0) / U, (ya + h - duoi) * .839 / U), (x0, duoi, za), (x1, duoi, za), (x1, ya + h, za), (x0, ya + h, za), (0, 0, 1))


# ======================== cờ hai phái ========================
def la_co(nen, vien, huy, w=88, h=132):
    """cờ dọc đuôi nheo: nền vải có nếp, viền, huy hiệu (ảnh PixelLab) ở nửa trên, hai vạch ngang ở dưới"""
    v, u = np.mgrid[0:h, 0:w]; r = np.random.default_rng(6); k = 1 + .07 * np.round(np.sin(u / w * 2 * math.pi * 2.2 + v * .025) * 2) / 2 + .02 * np.kron(r.standard_normal((h // 2, w // 2)), np.ones((2, 2))); d = np.minimum(np.minimum(u, w - 1 - u), v); day = h - 1 - np.abs(np.abs(u - w / 2 + .5) - w / 4) * .0; no = h - 1 - (1 - np.abs(u - w / 2 + .5) / (w / 2)) * 20; d2 = np.minimum(d, (no - v) * .8)
    a = np.array(nen, float) * k[..., None]; s = (d2 >= 3) & (d2 < 7); a[s] = (np.array(vien, float) * k[..., None])[s]; s = d2 < 2; a[s] *= .62
    for y in (h - 42, h - 36): a[y:y + 3, 10:w - 10] = (np.array(vien, float) * k[..., None])[y:y + 3, 10:w - 10]
    im = Image.fromarray(np.dstack([a.clip(0, 255), np.where(v <= no, 255., 0)]).astype(np.uint8)); huy = huy.resize((62, 62), Image.LANCZOS); b = np.array(huy); b[..., 3] = np.where(b[..., 3] > 128, 255, 0); huy = Image.fromarray(b); im.paste(huy, ((w - 62) // 2, 14), huy); return im


_h = aT_('huy_nui'); _a = np.array(_h).astype(float); _v, _u = np.mgrid[0:_h.height, 0:_h.width]; _r = np.hypot(_u - _h.width / 2 + .5, _v - _h.height / 2 + .5) / (_h.width / 2); _t = np.clip((lum(_a) - 40) / 150, 0, 1)[..., None]; _b = np.array((92., 54, 30)) * (1 - _t) + np.array((250., 208, 108)) * _t      # huy hiệu núi và răng thành, nhuộm vàng trên nâu
_b[(_r > .70) & (_r <= .80)] = (232, 184, 86); HNUI = Image.fromarray(np.dstack([_b.clip(0, 255), np.where(_r <= .80, 255., 0)]).astype(np.uint8)); HNUI = HNUI.crop(HNUI.getbbox())
CO_RIU, CO_DAN = la_co((128, 78, 46), (230, 182, 84), HNUI), la_co((244, 226, 164), (156, 100, 52), aT_('huy_song2'))


def den_doi(k, h=4.3):                                                                       # cột đèn hai bên: đế đá, cột gỗ, tay ngang, hai đèn giấy vàng
    m = M(at); hop6(m, -.46, .46, 0, .34, .46, -.46, DTT, DTB); hop6(m, -.32, .32, .34, .6, .32, -.32, DTB, DTN); hop6(m, -.13, .13, .6, h, .13, -.13, GN); hop6(m, -1.35, 1.35, h - .5, h - .32, .1, -.1, GNN); hop6(m, -.62, .62, h, h + .14, .34, -.34, GNT, moc_mai.NOC); hop6(m, -.36, .36, h + .14, h + .3, .2, -.2, moc_mai.NOC)
    for s in (-1, 1): thanh(m, (0, h - 1.15, 0), (s * .7, h - .46, 0), .1, .12, GN); hop6(m, *sorted((s * 1.28, s * 1.42)), h - .56, h - .26, .13, -.13, GNT); den_treo(m, s * 1.05, h - .5, 0, .50, .08, .07, DEN)
    MH[k] = m
def khoi_da(k, ds, seed):                                                                    # cụm đá xám vàng: ds = [(x, z, r, h)]
    m = M(at); V2 = Vach(VTD, DINHD, seed); [V2.cot(m, x, z, r, h, 0, False) for x, z, r, h in ds]; MH[k] = m
def van_hem():                                                                              # vân vách đá nâu của Cao Nguyên Gió, dùng chung cho hai đầu lối nối qua Hẻm Hoàng Thạch
    return van_da(Image.open(G + '/gen_ai/ban_do/tho/cao_nguyen_gio/ai/vach_cao_hong.png').convert('RGBA').crop((0, 30, 192, 184)), (96., 64, 46), (182., 130, 76), (232., 186, 118), .84)
def cua_hem(m, VC, x0, zt, s, y=0., rong=3.1, seed=17):
    """cửa hẻm: hai dãy cột đá nâu kẹp con đường. x0: chỗ bắt đầu, zt: tim đường, s: hướng hẻm chạy vào (1 đông, -1 tây). Dãy bắc cao, dãy nam thấp để không che đường."""
    V = Vach([VC], (198., 166, 116), seed)
    for dx, dz, r, h in ((-1.6, .5, .8, 1.5), (.6, .4, 1.4, 3.6), (3.4, .3, 1.8, 6.6), (6.9, .4, 2.1, 8.4), (10.6, .3, 2.0, 7.4), (14.2, .4, 2.3, 9.2), (18.2, .3, 2.2, 8.0), (4.8, 3.0, 1.7, 8.0), (12.4, 3.0, 1.9, 9.0)): V.cot(m, x0 + s * dx, zt - rong - r - dz, r, h, y)
    for dx, dz, r, h in ((1.0, .5, .8, 1.0), (3.4, .5, 1.3, 2.0), (6.6, .5, 1.7, 3.0), (10.2, .6, 1.9, 3.6), (14.0, .6, 2.1, 4.2), (18.0, .6, 2.1, 4.4)): V.cot(m, x0 + s * dx, zt + rong + r + dz, r, h, y)


# ======================== dùng chung từ Phố Bậc Thang (tách từ tools/tho_thach_son.py, map đã duyệt) ========================
tron_ = lambda dst, mau, t: dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
def gan_duong(X, Z, ds):                                                                    # khoảng cách tới đường gấp khúc
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(ds, ds[1:]): vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
def ke_bo(ds, seed, buoc=1.35, lech=.16):                                                   # đường mép gãy khúc tự nhiên
    g = np.random.default_rng(seed); o = []
    for (a, b), (c, d) in zip(ds, ds[1:]):
        L = math.hypot(c - a, d - b); k = max(1, round(L / buoc))
        for j in range(k): e = g.uniform(-lech, lech) if j else 0; t = j / k; o.append((a + (c - a) * t - (d - b) / L * e, b + (d - b) * t + (c - a) / L * e))
    return o + [ds[-1]]
def bong_(san, X, Z, x0, x1, z0, z1, k=.28, r=.5): q = np.hypot(np.maximum(np.maximum(x0 - X, X - x1), 0), np.maximum(np.maximum(z0 - Z, Z - z1), 0)); return san * (1 - k * np.exp(-q / r) * (q < 4))[..., None]      # bóng dồn quanh chân khối
def mat_ngang(m, x0, x1, z0, z1, y, f, buoc=22.):                                           # mặt phẳng nằm ngang tô bằng f(X, Z)
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); n = max(1, math.ceil((x1 - x0) / buoc)); e = np.linspace(0, ww, n + 1).round().astype(int)
    for a, b in zip(e, e[1:]): _qa(m, YS(t[:, a:b]), (x0 + a * U, y, z0), (x0 + b * U, y, z0), (x0 + b * U, y, z1), (x0 + a * U, y, z1), (0, 1, 0))
def lat_duong(S_, X, Z, hcn, seed=77, VIA=.50):
    """đường lát gạch liền một mạch (anh dặn 22/12/2026): hcn = [(x0, x1, z0, z1)] hợp lại thành một con đường, bó vỉa chạy mép ngoài; phần còn lại giữ nguyên"""
    LAT = np.zeros(X.shape, bool)
    for x0, x1, z0, z1 in hcn: LAT |= (X > x0) & (X < x1) & (Z > z0) & (Z < z1)
    if not LAT.any(): return S_
    moc_chung.rng = np.random.default_rng(seed); a0, b0 = on(10, 4, X.shape), on(3, 4, X.shape); LX_ = np.pad(LAT, 40, 'edge'); dt_, (iy, ix) = nd.distance_transform_edt(LX_, return_indices=True); q = np.s_[40:-40, 40:-40]; dt_ = dt_[q] * U; ix, iy = ix[q] - 40, iy[q] - 40; doc = np.abs(ix - np.arange(X.shape[1])) > np.abs(iy - np.arange(X.shape[0])[:, None])
    ria = np.zeros_like(LAT)
    for a, b in ((3, 2), (2, 1), (1, 1)): ria |= np.roll(LAT, (a, b), (0, 1))
    ria[:5] = ria[:, :5] = False; S_[ria & ~LAT] *= .80; P = phien(X[0], Z[:, 0], 31, (.62, .84), (.78, 1.30), (.05, .12), .026); S_[LAT] = np.array((190., 160, 118)); to_da(S_, dt_ > VIA + .05, P, a0, b0, 31, 9., .98, nut_=0.)
    t = np.where(doc, Z, X); k_ = np.floor(t / 1.9 + .3); m_ = t / 1.9 + .3 - k_; via = LAT & (dt_ <= VIA); goc = doc != np.roll(doc, 1, 1); goc[:, 0] = False
    kk = np.random.default_rng(8).random(997)[(k_.astype(int) * 7 + doc * 131 + (np.where(doc, X, Z) // 6).astype(int) * 29) % 997]; a = np.array((212., 196, 166)) * (.95 + .09 * kk + .022 * np.round(b0 * 1.6) / 1.6)[..., None]; a[dt_ > VIA - 1.8 * U] *= .82; a[dt_ < 1.6 * U] *= 1.06; a[(m_ < .022) | goc] *= .70; S_[via] = a[via]
    bui = a0 * .6 + b0 * .4 + .55 * np.exp(-dt_ / .7); bui = (.13 * (bui > .5) + .13 * (bui > .8))[..., None] * LAT[..., None]; S_ = S_ * (1 - bui) + np.array((216., 172, 112)) * bui; ngoai = np.zeros_like(LAT)
    for d in ((5, 0), (-5, 0), (0, 5), (0, -5)): ngoai |= np.roll(LAT, d, (0, 1))
    ngoai &= ~LAT; ngoai[:8] = ngoai[-8:] = ngoai[:, :8] = ngoai[:, -8:] = False; cho = ngoai & (b0 > .1); bui_co(S_, cho, 25, 90) if cho.any() else None; return S_
GBO = [gach(400, 26, c, 9, 21, s) for c, s in (((168, 152, 124), 4), ((178, 162, 134), 9))]; DAXEP = [phang(c) for c in ((188, 173, 146), (204, 189, 160), (172, 157, 130), (196, 178, 142))]
def bo_da_xep(m, ds, y0, y1, seed):                                                         # bờ ruộng: tường đá xếp thấp, hàng đá mũ to nhỏ không đều nằm trên mép
    g = np.random.default_rng(seed); n = len(ds); N = []
    for i in range(n): (a, b), (c, d) = ds[max(0, i - 1)], ds[min(n - 1, i + 1)]; L = math.hypot(c - a, d - b); N.append((-(d - b) / L, (c - a) / L))
    u = 0
    for i in range(n - 1):
        (a, b), (c, d) = ds[i], ds[i + 1]; w = math.hypot(c - a, d - b) / U; u = u if u + w + 1 < 400 else 0; T = GBO[int(g.integers(2))].crop((round(u), 0, round(u + w), min(26, max(3, round((y1 - y0) * .839 / U))))); u += w; e = .22; na, nb = N[i], N[i + 1]
        _qa(m, T, (a + na[0] * e, y0 - .02, b + na[1] * e), (c + nb[0] * e, y0 - .02, d + nb[1] * e), (c, y1, d), (a, y1, b), (na[0], .2, na[1])); t = 0.; L = w * U; tx, tz = (c - a) / L, (d - b) / L; goc_ = math.degrees(math.atan2(-tz, tx))
        while t < L - .2:
            r = min(L - t, g.uniform(.55, 1.15)); h, s = g.uniform(.10, .30), g.uniform(.24, .36); i0 = len(m.v); hop6(m, -r / 2 + .03, r / 2 - .03, y1 - .14, y1 + h, s * .62, -s, DAXEP[int(g.integers(4))], DAXEP[int(g.integers(4))]); xoay_m(m, goc_ + g.uniform(-5, 5), a + tx * (t + r / 2), b + tz * (t + r / 2), i0); t += r
