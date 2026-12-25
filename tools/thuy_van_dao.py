"""Ban do Thuy 06 - Van Dao (Bang Tam Cac): anh chot gen_ai/ban_do/thuy/y_tuong/van_dao_chot.png (ban 2),
   bo cuc user duyet 21/12/2026: gen_ai/ban_do/thuy/van_dao/ban_phac_bo_cuc.png. Do nghe: tools/thuy_chung.py.
   py -X utf8 tools/thuy_van_dao.py <thu-muc-project>   ->  canh/thuy/van_dao/
   Dao da giua bien, mat co cao hon bien 3.2. Go tay bac (cao 2.0) co dinh mai quat; bai cat tay nam thap hon 1.6 dong thuyen; ben dong (thuyen khach ve Ben Cang);
   bac nam xuong Lang Chai (khoa). Nuoc MAN: khong sen, khong beo. Dung xong nuong bong soi nuoc: tools/_nuong_phan_chieu.gd (muc nuoc -3.2)."""
from thuy_chung import *
import moc_mai, moc_chung, thuy_chung
from ban_do import _qa
from PIL import ImageDraw

TH_ = G + '/gen_ai/ban_do/thuy/'; AI5 = TH_ + 'van_dao/ai/'; v5 = lambda k: Image.open(AI5 + k + '.png').convert('RGBA')
AI9 = TH_ + 'cho_noi/ai/'; AI7 = TH_ + 'dai_tuyen_nguoi/ai/'; a7 = lambda k: anh(k, AI7)
OUT = G + '/canh/thuy/van_dao/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/van_dao/'
rng = np.random.default_rng(906); moc_chung.rng = rng
W0, D0 = 108., 92.; NUOC = -3.2; YB, YG, YL, YP = -1.6, 2.0, -1.4, -1.6; YS = YG + .3          # cat, go, loi nam, ben; san dinh
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== hinh dao ========================
def huong_ra(V):
    """xep chieu sao cho phap tuyen ra ngoai = (-tz, tx)"""
    s = (V[:, 0] * np.roll(V[:, 1], -1) - np.roll(V[:, 0], -1) * V[:, 1]).sum(); return V[::-1].copy() if s > 0 else V
DAO_ = huong_ra(vong([(-37, -4), (-36.4, -14), (-34, -23), (-27, -29.4), (-14, -31.4), (-4, -27), (1, -21.6), (8, -23.4), (18, -24), (24.6, -18.6), (28.4, -12.4), (29.4, -5), (33.0, 3.4), (32.4, 10.6), (30.6, 15), (22, 15.6), (10, 17.4), (-3, 18), (-9, 15.4), (-10.6, 10), (-14.6, 4.4), (-23, 1.4), (-31, 4.6), (-37.4, 3)], 6))
GO_ = huong_ra(vong([(-34.8, -12.2), (-34.4, -22), (-27, -28.6), (-14, -30.4), (-5.4, -26.4), (-5.6, -21), (-10, -16.6), (-18, -13), (-27, -10.0)], 6))
BAI_ = huong_ra(vong([(-31, 2), (-22.6, 0), (-13, 3), (-7, 10), (-6, 16.4), (-12.6, 21.4), (-22.6, 21), (-30.4, 16.4), (-33.6, 9.4)], 6))
LT_ = [(20.6, 13.4), (20.8, 18), (21.2, 23), (20.6, 29), (19.4, 36), (18.4, 46)]; LP_ = [(30.2, 13.4), (30.0, 18), (30.2, 23), (31.6, 29), (33.6, 36), (35.2, 46)]      # hai mep loi nam
LOI_ = huong_ra(np.array(LT_ + LP_[::-1], float))
def trong_da(V, x, z):
    X, Z = V[:, 0], V[:, 1]; X2, Z2 = np.roll(X, -1), np.roll(Z, -1); c_ = (Z > z) != (Z2 > z); return bool((c_ & (x < (X2 - X) * (z - Z) / np.where(Z2 == Z, 1, Z2 - Z) + X)).sum() % 2)
def mep_gan(V, x, z):
    """diem tren mep gan (x, z) nhat va goc phap tuyen ra ngoai (0 = nam, 90 = dong)"""
    Q = chia(V, .1); i = int(np.hypot(Q[:, 0] - x, Q[:, 1] - z).argmin()); t = Q[(i + 6) % len(Q)] - Q[i - 6]; n = np.array((-t[1], t[0])) / np.hypot(*t); return Q[i], math.degrees(math.atan2(n[0], n[1]))
def toi_(p, goc, u, v): g = math.radians(goc); return (p[0] + u * math.cos(g) + v * math.sin(g), p[1] - u * math.sin(g) + v * math.cos(g))      # diem lech (u ngang, v ra ngoai)
BD_P, BD_G = mep_gan(GO_, -13.6, -14.6)                                                # bac da go xuong bai
BC_P, BC_G = mep_gan(DAO_, -12.4, 7.4)                                                 # bac go xuong bai cat
BN_P, BN_G = np.array((25.4, mep_gan(DAO_, 25.4, 15.6)[0][1] - .1)), 0.; BP_P, BP_G = np.array((mep_gan(DAO_, 29, -8.5)[0][0] - .1, -8.5)), 90.      # bac nam, bac ben dong
BAC = dict(da=(BD_P, BD_G, 5.2, 0., 3.8, YG), cat=(BC_P, BC_G, 3.4, 0., 3.4, YB), nam=(BN_P, BN_G, 5.0, 0., 3.4, YL), ben=(BP_P, BP_G, 4.6, 0., 3.3, YP))      # diem dau, goc, rong, _, dai, cao
BEN = (float(BP_P[0]) + 3.2, 42.4, -11.2, -5.8)

# ======================== mat dat (mot anh phu ca dao, cat, go, ben: moi mat lay mau theo x z) ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)
N = lambda s, chia=4: on(s, chia, (H_, W_)); n1, n2, n3 = N(6), N(2), N(.7); hat = np.kron(np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_]
def mat_na(V): im = Image.new('L', (W_, H_)); ImageDraw.Draw(im).polygon([((x + W0 / 2) / U, (z + D0 / 2) / U) for x, z in V], fill=1); return np.array(im) > 0
M_DAO, M_GO, M_BAI, M_LOI = (mat_na(V) for V in (DAO_, GO_, BAI_, LOI_)); P8 = 4
_s = M_BAI[::P8, ::P8]; _f = (nd.distance_transform_edt(~_s) - nd.distance_transform_edt(_s)) * U * P8; F_ = np.kron(_f, np.ones((P8, P8)))[:H_, :W_]      # > 0: ngoai bai cat
san = co(H_, W_) * np.array([1.34, 1.36, 1.16]); san *= (1 + .05 * np.round(n1 * 1.6) / 1.6)[..., None]
def cat_(mau, gon=.05): b = 1 + gon * np.round(n1 * 1.5) / 1.5 + gon * .7 * np.round(n2 * 1.4) / 1.4 + np.where(hat > .988, .13, 0) - np.where(hat < .014, .16, 0) - np.where(n3 > 1.6, .06, 0); return np.array(mau) * b[..., None]
def doan(ds):
    d = np.full((H_, W_), 99., np.float32)
    for a, b in zip(ds, ds[1:]):
        ux, uz = b[0] - a[0], b[1] - a[1]; t = np.clip(((XX - a[0]) * ux + (ZZ - a[1]) * uz) / (ux * ux + uz * uz), 0, 1); d = np.minimum(d, np.hypot(XX - a[0] - ux * t, ZZ - a[1] - uz * t))
    return d
DD_ = toi_(BD_P, BD_G, 0, 3.8); CC_ = tuple(BC_P)
mon = np.zeros((H_, W_), np.float32)                                                   # do mon co: 1 = dat tran
for cx, cz, rx, rz, k in ((-1, -3.6, 11.5, 6.0, .95), (11, .6, 8.5, 4.8, .9), (3, 5, 9, 3.6, .7)): mon = np.maximum(mon, k * np.exp(-(((XX - cx) / rx) ** 2 + ((ZZ - cz) / rz) ** 2) ** 1.6))
for ds, w in (([(-14.6, -16.2), DD_, (-8, -7.4), (-3, -4)], 1.7), ([(12, -1), (20, -6.6), (29, -8.5)], 1.6), ([(12, 2), (19, 8), (25.4, 14.6)], 1.6), ([(-2, 2), (-8, 5.4), CC_], 1.5), ([(-20, -13.4), (-14.6, -16.2), (-9, -20)], 1.3), ([(25.4, 17), (25.8, 23), (26.4, 30), (27, 46)], 1.7), ([(-30, .2), (-24, -.6), (-12, 4)], 1.0)): mon = np.maximum(mon, 1.0 - .55 * (doan(ds) / w) ** 1.5)
mon += .16 * n1 + .13 * n2 + .05 * n3
DAT = cat_((222., 190, 126)); s_ = mon > .60; san[s_] = DAT[s_]; s_ = (mon > .46) & (mon <= .60); san[s_] = (san[s_] * .52 + DAT[s_] * .48) * (.96 + .08 * (hat[s_] > .5))[:, None]
v_ = (mon > .60) & ~nd.binary_erosion(mon > .60, iterations=2); san[v_] *= .93
m_cat = (F_ < 9) & ~M_DAO & (XX < 4); CAT = cat_((238., 212, 160)); san[m_cat] = CAT[m_cat]; uot = np.clip((F_ + .4) / 1.6, 0, 1)[..., None]; san = np.where(m_cat[..., None], san * (1 - .30 * uot * np.array([.9, .8, .5])), san)
s_ = m_cat & (F_ > -5) & (np.sin(F_ * 5.2 + n1 * 1.8) > .93) & (n2 > -.6); san[s_] *= .94
VB_ = (XX > BEN[0] - .3) & (XX < BEN[1] + .2) & (ZZ > BEN[2] - .2) & (ZZ < BEN[3] + .2) & ~M_DAO
SG_ = lum(np.array(Image.open(AI9 + 'san_go.png').convert('RGB').resize((128, 128), Image.LANCZOS)).astype(float)); SG_ = np.clip(SG_ / np.median(SG_), .3, 1.3); HV_ = 128 / 7
def van_go(u, v, mau, k=.78, seed=5):
    u, v = u / U, v / U; hg = np.floor(v / HV_).astype(int); r_ = np.random.default_rng(seed); tr = r_.uniform(-.07, .07, 211)[hg % 211]; dl = r_.integers(0, 128, 211)[hg % 211]; s = SG_[np.floor(v).astype(int) % 128, (np.floor(u).astype(int) + dl) % 128]
    return np.array(mau) * (1 + (s - 1) * k + tr + .03 * np.round(n1 * 1.4) / 1.4 + .012 * np.round(n2))[..., None]
san[VB_] = van_go(ZZ, XX, (214., 156, 104))[VB_]
s_ = M_DAO & ~M_GO; san[s_] *= (1 - .30 * np.exp(-nd.distance_transform_edt(~M_GO) * U / .9))[s_][:, None]                                                      # toi chan go, chan vach tren cat
san[m_cat] *= (1 - .30 * np.exp(-nd.distance_transform_edt(~M_DAO) * U / .9))[m_cat][:, None]
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.7
for nguong, he in ((0, .90), (.5, .92)): san[(q > nguong)] *= he
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); dn = ImageDraw.Draw(nen); del san
def phien(x, z, a, b, g):                                                              # da lat duong: khoi tron det, vien toi duoi, sang tren
    r_ = np.random.default_rng(int(abs(x * 100 + z * 7)) + 1); th = np.linspace(0, 2 * math.pi, 11)[:-1]; k = r_.uniform(.84, 1.1, 10); c_, s__ = math.cos(g), math.sin(g); m_ = int(r_.integers(-10, 10))
    for dy, mau in ((.13, (112, 118, 62)), (.07, (150, 142, 124)), (0, (208 + m_, 200 + m_, 180 + m_))): dn.polygon([px(x + a * k_ * math.cos(t) * c_ - b * k_ * math.sin(t) * s__, z + dy + a * k_ * math.cos(t) * s__ + b * k_ * math.sin(t) * c_) for t, k_ in zip(th, k)], fill=mau + (255,))
    for _ in range(5): X, Y = px(x + r_.uniform(-.5, .5) * a, z + r_.uniform(-.5, .5) * b); dn.rectangle([X, Y, X + 3, Y + 1], fill=(190 + m_, 182 + m_, 162 + m_, 255))
for ds in ([(13.6, 3.6), (19, 8), (25.4, 13.6)], [(25.4, 19.4), (25.8, 24), (26.4, 30), (26.8, 40)], [DD_, (-8.6, -8.4)], [(-14.4, -16.4), (-17.6, -15.6)], [(18.6, -5.4), (27.4, -8.4)]):
    for i, (x, z) in enumerate(chia(np.array(ds), 1.45, False)): phien(x + .18 * (-1) ** i, z + rng.uniform(-.12, .12), rng.uniform(.56, .74), rng.uniform(.40, .50), rng.uniform(-.4, .4))
_an = np.array(nen); CH_ = [(255, 255, 255), (250, 206, 222), (255, 236, 150)]
def rai(n, f, mau, dk):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and dk[Y, X]: _an[Y:Y + 2, X:X + 2, :3] = mau[rng.integers(len(mau))]
co_xanh_ = (mon < .44) & (M_DAO | M_LOI)
for _ in range(110):                                                                   # khom hoa dai li ti o cho co con xanh
    cx, cz = rng.uniform(-36, 33), rng.uniform(-30, 40); k = CH_[rng.integers(3)]; rai(14, lambda: (cx + rng.normal(0, .5), cz + rng.normal(0, .35)), [k], co_xanh_)
rai(420, lambda: (-29.6 + rng.normal(0, 3.4), -14.6 + rng.normal(0, 3)), [(240, 158, 186), (250, 198, 214)], M_DAO)
Image.fromarray(_an[..., :3]).save(OUT + 'nen_phu.png'); _an[..., 3] = np.where(M_DAO, 255, 0); Image.fromarray(_an).save(OUT + 'nen.png'); del _an

# ======================== mat phu: cat, go, loi nam, ben (anh nen_phu, khong khoet) ========================
class _A: n = 1.
mb = M(_A()); uv_ = lambda p: ((p[0] + W0 / 2) / W0, (p[2] + D0 / 2) / D0)
def mat3(ds, n=None):
    ds = [np.array(d, float) for d in ds]; n = n if n is not None else np.cross(ds[1] - ds[0], ds[2] - ds[0]); n = np.array(n, float) / (np.linalg.norm(n) + 1e-9); n = -n if n[1] < 0 else n
    for d in ds: mb.v.append(d); mb.t.append(uv_(d)); mb.n.append(tuple(n))
def tu(a, b, c_, d): mat3((a, b, c_)); mat3((a, c_, d))
def cao_cat(f): return YB - 3.0 * (1 - math.cos(min(1, max(0, (f + 2.4) / 7.4)) * math.pi)) / 2
bu = .8; gx, gz = np.arange(-42, 1, bu), np.arange(-4, 31, bu); FF = nd.map_coordinates(_f, [((gz[:, None] + D0 / 2) / U / P8 - .5).repeat(len(gx), 1), ((gx[None] + W0 / 2) / U / P8 - .5).repeat(len(gz), 0)], order=1, mode='nearest'); YC = np.vectorize(cao_cat)(FF)
_sd = nd.distance_transform_edt(M_DAO[::P8, ::P8]) * U * P8
for i in range(len(gz) - 1):
    for j in range(len(gx) - 1):
        c_ = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]
        if min(FF[a] for a in c_) > 5 or _sd[int((gz[i] + D0 / 2) / U / P8), int((gx[j] + W0 / 2) / U / P8)] > 1.8: continue
        tu(*[(gx[b], YC[a, b], gz[a]) for a, b in c_])
def quat_mat(V, y):                                                                    # da giac hinh sao: quat tam giac tu tam
    Q = chia(V, .8)[:-1]; c_ = Q.mean(0)
    for a, b in zip(Q, np.roll(Q, -1, 0)): mat3(((c_[0], y, c_[1]), (b[0], y, b[1]), (a[0], y, a[1])), (0, 1, 0))
quat_mat(GO_, YG); cao_loi = lambda z: YL - max(0, z - 28) * .085
_zl = np.arange(13.4, 46.1, .8); _xt, _xp = np.interp(_zl, [p[1] for p in LT_], [p[0] for p in LT_]), np.interp(_zl, [p[1] for p in LP_], [p[0] for p in LP_])
for i in range(len(_zl) - 1): ya, yb = cao_loi(_zl[i]), cao_loi(_zl[i + 1]); tu((_xt[i + 1], yb, _zl[i + 1]), (_xp[i + 1], yb, _zl[i + 1]), (_xp[i], ya, _zl[i]), (_xt[i], ya, _zl[i]))
tu((BEN[0], YP, BEN[3]), (BEN[1], YP, BEN[3]), (BEN[1], YP, BEN[2]), (BEN[0], YP, BEN[2])); mb.save(OUT + 'mat_phu.obj')

# ======================== vach da ========================
VACH = v5('vach'); _a = np.array(VACH).astype(float); _l = lum(_a); _xanh = (_a[..., 1] > _a[..., 0] * 1.12) & (_a[..., 1] > _a[..., 2] * 1.2); _t = (np.arange(96) / 95.)[:, None]
_m = np.dstack([_l * k for k in (1.06, 1.02, 1.10)]) * .55 + _a[..., :3] * .45 * np.array((1.06, 1.02, 1.08)); _m *= (1.10 - .30 * np.clip((_t - .55) / .45, 0, 1))[..., None]; _m = np.where(_xanh[..., None], _a[..., :3] * np.array((1.34, 1.18, 1.0)), _m)
VACH = np.concatenate([_m, _m[:, ::-1]], 1); _cg = co(20, 512) * np.array([1.30, 1.32, 1.1]); _r = np.random.default_rng(8); _mep = np.repeat(np.clip(6 + 2.4 * np.sin(np.arange(256) * .5) + _r.integers(-2, 4, 256), 3, 12), 2).astype(int)
for j in range(20): s_ = _mep > j; VACH[j, s_] = _cg[j, s_] * (1. if j < 3 else .88); s_ = _mep == j; VACH[j, s_] *= .55
VACH = Image.fromarray(np.dstack([VACH.clip(0, 255), np.full(VACH.shape[:2], 255.)]).astype(np.uint8)); VL_ = nd.gaussian_filter(lum(np.array(VACH).astype(float)), 2.2, mode='wrap') / 128.
def vach(m, V, yt, yd, loe=.55):
    """vach da quanh da giac: mep co chia ra, da loi lom theo do sang cua anh, chan loe ra; yt: cao tren (so hoac ham theo z)"""
    Q = chia(V, .5)[:-1]; T = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); T = nd.gaussian_filter1d(T, 1.2, axis=0, mode='wrap'); T /= np.hypot(T[:, 0], T[:, 1])[:, None] + 1e-9; NN = np.stack([-T[:, 1], T[:, 0]], -1); Q, NN = np.vstack([Q, Q[:1]]), np.vstack([NN, NN[:1]])
    s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T)))) / U; Yt = np.array([yt(z) if callable(yt) else yt for z in Q[:, 1]]); HG = [(-.04, .03, 0), (.20, -.01, 1), (.24, -.20, 5), (.03, -.42, 11)]; K = len(HG) + 8
    def diem(i, h):
        if h < 4: o, dy, v = HG[h]; y = Yt[i] + dy
        else:
            k = (h - 3) / 8; y = Yt[i] - .42 - (Yt[i] - .42 - yd) * k; v = min(95, (Yt[i] - y) * .839 / U); b = VL_[int(v), int(s[i]) % 512]
            o = .03 + loe * k ** 1.3 + (b - .9) * .62 * min(1, k * 4) + (.16 * math.sin(s[i] * .021 + k * 2.2) + .10 * math.sin(s[i] * .047 + 1)) * min(1, loe * 2)
        return (Q[i, 0] + NN[i, 0] * o, y, Q[i, 1] + NN[i, 1] * o), v
    c0, g0 = 0, 0
    while c0 < len(Q) - 1:
        s[c0:] += g0 - s[c0]; c1 = c0 + 1
        while c1 < len(Q) - 1 and s[c1 + 1] - g0 < 511: c1 += 1
        cs = range(c0, c1 + 1); P = np.zeros((K, len(cs), 3)); uv = np.zeros((K, len(cs), 2))
        for r in range(K):
            for j, i in enumerate(cs): p, v = diem(i, K - 1 - r); P[r, j] = p; uv[r, j] = (min(511, max(0, s[i] - g0)), v)
        luoi(m, P, VACH, uv); c0 = c1; g0 += 512
mv = M(at); vach(mv, DAO_, 0., -4.5); MH['vach_dao'] = mv; mv = M(at); vach(mv, GO_, YG, -.12, loe=.22); MH['vach_go'] = mv; mv = M(at)
_zz = np.arange(13.4, 46.1, 1.); vach(mv, huong_ra(np.array([(np.interp(z, [p[1] for p in LT_], [p[0] for p in LT_]), z) for z in _zz] + [(np.interp(z, [p[1] for p in LP_], [p[0] for p in LP_]), z) for z in _zz[::-1]])), cao_loi, -4.6, loe=.4); MH['vach_loi'] = mv

# ======================== chat lieu ========================
SAN_N = toi(VAN_S, (1.16, 1.08, .96), .05); GC = toi(GO_S, (1.28, .92, .82)); GV = [toi(VG1, (1.06, 1.0, .9)), toi(VG2, (1.0, .92, .82)), toi(VG3, (1.0, .95, .86))]; TRANG = phang((240, 244, 250)); LAM1, LAM2 = phang((96, 150, 226)), phang((58, 96, 178)); VANG = phang((226, 178, 86))
NGOI_L = moc_mai.NGT; _a = np.array(NGOI_L).astype(float); _a[..., :3] *= np.array((.86, 1.04, 1.16)); NGOI_L = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox())
def nang(m, i0, dy): m.v[i0:] = [np.asarray(p, float) + (0, dy, 0) for p in m.v[i0:]]
def co_song(m, x, y, z, tl, g=.46, goc=0):
    i0 = len(m.v); w, h = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl; n = 7; H = CO_S.height
    for i in range(n): r0, r1 = H * i // n, H * (i + 1) // n; b = CO_S.crop((0, r0, CO_S.width, r1)); ya, yb = y - r1 * U * DOC * tl, y - r0 * U * DOC * tl; _qa(m, b, (-w, ya, 0), (w, ya, 0), (w, yb, 0), (-w, yb, 0), (0, 0, 1))
    vai_rung(m, i0, lambda p: g * max(0, y - p[1]) / h); xoay_m(m, goc, x, z, i0)
def rao_go(m, a, b, y=0., h=1.05, cach=2.4):
    """lan can go: tru vuong dau dong, hai thanh, chan song"""
    a, b = np.array(a, float), np.array(b, float); L = float(np.hypot(*(b - a))); n = max(1, round(L / cach)); i0 = len(m.v)
    for i in range(n + 1): x = -L / 2 + L * i / n; hop6(m, x - .13, x + .13, 0, h + .12, .13, -.13, GC); hop6(m, x - .17, x + .17, h + .12, h + .22, .17, -.17, DONG)
    hop6(m, -L / 2, L / 2, h - .16, h, .09, -.09, GO_X); hop6(m, -L / 2, L / 2, .22, .34, .07, -.07, GO_X)
    for x in np.arange(-L / 2 + .4, L / 2 - .2, .4): hop6(m, x - .04, x + .04, .34, h - .16, .045, -.045, GO_S)
    nang(m, i0, y); xoay_m(m, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), *((a + b) / 2), i0)
def bac_go(m, ten, n, MAT, sam, lan=True):
    """bac thang ha tu mep ra ngoai: diem dau (cao 0) o z = 0, thap dan ve +z"""
    (x, z), goc, w, _, sau, cao = BAC[ten]; i0 = len(m.v); d, h = sau / n, abs(cao) / n
    for i in range(n): y = -(i + 1) * h; hop6(m, -w / 2, w / 2, y - .16, y + .02, (i + 1) * d + .06, i * d - .02, MAT[i % len(MAT)]); hop6(m, -w / 2 + .1, w / 2 - .1, y - h - .1, y - .16, (i + 1) * d - .06, i * d, sam)
    for e in (-1, 1):
        xt = e * (w / 2 + .1); thanh(m, (xt, -.10, -.1), (xt, cao - .10, sau + .1), .2, .34, GO_X)
        if lan:
            for t in (.02, .5, .98): hop6(m, xt - .12, xt + .12, cao * t - .3, cao * t + 1.1, sau * t + .12, sau * t - .12, GC); hop6(m, xt - .16, xt + .16, cao * t + 1.1, cao * t + 1.2, sau * t + .16, sau * t - .16, DONG)
            thanh(m, (xt, .92, 0), (xt, cao + .92, sau), .13, .13, GO_X); thanh(m, (xt, .42, 0), (xt, cao + .42, sau), .09, .09, GO_X)
    xoay_m(m, goc, x, z, i0)
m = M(at); bac_go(m, 'cat', 6, GV, GO_T); bac_go(m, 'nam', 6, GV, GO_T); bac_go(m, 'ben', 6, GV, GO_T); MH['bac_go'] = m
m = M(at); (x, z), g, w, _, sau, cao = BAC['da']; i0 = len(m.v); cau_thang(m, w, cao, sau, DAN_, DAB, DAB, DAN_, .46, .34); xoay_m(m, g, *toi_((x, z), g, 0, sau - .12), i0); MH['bac_da'] = m

# ======================== dinh mai quat ========================
DC, DG_ = (-19.8, -20.4), 16.                                                           # tam dinh, goc quay (nhin ve dong nam)
D_ = lambda u, v: toi_(DC, DG_, u, v)
_im = Image.open(AI5 + 'so_tra.png').convert('RGBA'); _o = lambda a, b: (lambda q: q.crop(q.getbbox()))(_im.crop((a, 0, b, 96))); SO_MO, SO_CHONG, TRA, HOPD = _o(0, 84), _o(85, 142), _o(144, 193), _o(194, 256)
BC_IM = v5('bia_chong')
def dinh():
    m = M(at); HW, HZ = 8.7, 4.3; h = 3.9; ye = YS + h
    hop6(m, -HW, HW, YG - .2, YS - .06, HZ, -HZ, DAB, DAN_); hop6(m, -HW - .14, HW + .14, YS - .14, YS - .02, HZ + .14, -HZ - .14, DAN_)
    for i, x in enumerate(np.arange(-HW + .1, HW - .2, .85)): t = GV[(i * 7) % 3]; hop6(m, x + .015, min(HW - .1, x + .835), YS - .06, YS, HZ - .1, -HZ + .1, t, t.rotate(90, expand=True))      # san van ghep doc
    hop6(m, -2.4, 2.4, YG, YG + .15, HZ + .5, HZ, DAN_); ms = m; m = M(at)      # san de rieng: mai voi cot tu mo khi nguoi dung trong, san thi khong
    XC = (-7.9, -2.9, 2.9, 7.9)
    for z, y1 in ((3.6, ye), (-3.6, ye + 1.2)):
        for x in XC: hop6(m, x - .2, x + .2, YS, y1, z + .2, z - .2, GC); hop6(m, x - .3, x + .3, YS, YS + .24, z + .3, z - .3, DAN_); hop6(m, x - .25, x + .25, ye - .84, ye - .70, z + .25, z - .25, DONG)
        hop6(m, -8.6, 8.6, ye - .2, ye + .12, z + .23, z - .23, GO_X); hop6(m, -8.4, 8.4, ye - .56, ye - .42, z + .14, z - .14, LAM2)
        for a, b in zip(XC, XC[1:]):
            for x, s in ((a, 1), (b, -1)): thanh(m, (x + s * .18, ye - 1.3, z), (x + s * 1.0, ye - .5, z), .12, .15, GO_X)
    for x in (-7.9, 7.9): hop6(m, x - .15, x + .15, ye - .18, ye + .10, 3.6, -3.6, GO_X)
    for a, b in (((-7.7, 3.6), (-3.1, 3.6)), ((3.1, 3.6), (7.7, 3.6)), ((-7.9, -3.4), (-7.9, 3.4)), ((7.9, -3.4), (7.9, 3.4)), ((-7.7, -3.6), (7.7, -3.6))): rao_go(m, a, b, YS)
    for x in (-5.4, 5.4): den_treo(m, x, ye - .56, 3.62, .62, .14, .12)
    CH = BC_IM.crop((196, 6, 244, 116)); CH = CH.crop(CH.getbbox())                         # chuong gio
    for x in (-6.9, -4.0, -1.5, 1.5, 4.0, 6.9): i0 = len(m.v); hh = CH.height * U * DOC * .36; dun_khoi(m, CH, .12, x, ye - .24 - hh, 4.3, .36, sau=True); hop6(m, x - .02, x + .02, ye - .26, ye + .06, 4.27, 4.23, GO_T); y_ = ye - .2; vai_rung(m, i0, lambda p: .34 * max(0, y_ - p[1]) / hh)
    for x, z, dx, tex, dai_, ph in ((8.0, 3.7, 1, TRANG, 5.2, 0), (8.0, 3.7, 1, LAM1, 4.2, 1.4), (7.9, -3.5, 1, LAM1, 4.8, 2.2), (-8.0, 3.7, -1, TRANG, 3.6, .8), (-8.0, 3.7, -1, LAM1, 2.9, 2.6)):      # dai lua bay
        i0 = len(m.v); R_, C_ = 4, 15; P = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2))
        for i in range(R_):
            for j in range(C_): t = j / (C_ - 1); P[i, j] = (x + dx * dai_ * t, ye - .8 - .8 * t ** 1.3 + .34 * math.sin(t * 7 + ph) * t + (i / (R_ - 1) - .5) * .62 * (1 - .45 * t), z + .30 * math.sin(t * 6 + ph + 1) * t + .1 * ph); uv[i, j] = (2 + t * 120, 60 - i * 18)
        luoi(m, P if dx > 0 else P[:, ::-1], tex, uv if dx > 0 else uv[:, ::-1]); vai_rung(m, i0, lambda p: .9 * min(1, abs(p[0] - x) / dai_))
    hop6(ms, -1.7, 1.7, YS + .80, YS + .94, -.7, -2.0, GO_X, SAN_N); [hop6(ms, x - .1, x + .1, YS, YS + .8, z + .1, z - .1, GO_S) for x in (-1.5, 1.5) for z in (-.86, -1.84)]; hop6(ms, -1.4, 1.4, YS + .30, YS + .80, -.84, -.92, GO_X)      # ban so no
    dun_khoi(ms, SO_MO, .3, .25, YS + .94, -1.0, .30, sau=True); dun_khoi(ms, SO_CHONG, .3, -1.15, YS + .94, -1.1, .30, sau=True); dun_khoi(ms, SO_CHONG, .3, 1.3, YS + .94, -1.5, .26, sau=True)
    for x in (-5.4, 5.4): hop6(ms, x - 1.5, x + 1.5, YS + .44, YS + .56, -2.5, -3.2, GO_X, SAN_N); [hop6(ms, x + s * 1.3 - .08, x + s * 1.3 + .08, YS, YS + .44, -2.6, -3.1, GO_S) for s in (-1, 1)]
    dun_khoi(ms, SO_CHONG, .3, -5.9, YS + .56, -2.7, .28, sau=True); dun_khoi(ms, SO_CHONG, .3, -4.7, YS + .56, -2.7, .24, sau=True)
    xoay_m(m, DG_, *DC); MH['dinh'] = m; xoay_m(ms, DG_, *DC); MH['dinh_san'] = ms
    # ---- mai: chiec quat khong lo xoe ra tu diem giua mep truoc ----
    m = M(at); zf, RX, RZ, H, ye = 5.3, 11.4, 10.6, 3.7, ye + .20; NEP = 18
    def mat(phi, r, nep=0.): s_ = max(0., math.sin(phi)); g = min(phi, math.pi - phi); y = ye + H * s_ ** .72 * math.sin(min(1.06, r * 1.02) * math.pi / 2) + nep * .20 * r + .95 * max(0, (.34 - g) / .34) ** 2 * max(0, (r - .55) / .45) ** 1.6; return np.array((-math.cos(phi) * RX * r, y, zf - s_ * RZ * r))
    RR = np.linspace(.27, 1., 9); tx = lat2(NGOI_L, 30, 230); T1, T2 = toi(tx, (1.05,) * 3), toi(tx, (.88, .9, .94)); goc_ = np.linspace(0, math.pi, NEP * 2 + 1)
    for k in range(NEP * 2):
        a, b = goc_[k], goc_[k + 1]; na, nb = (1, -1) if k % 2 == 0 else (-1, 1); P = np.array([[mat(a, r, na), mat(b, r, nb)] for r in RR]); luoi(m, P, T1 if k % 2 == 0 else T2, np.array([[(1, 228 - 226 * (r - .27) / .73), (29, 228 - 226 * (r - .27) / .73)] for r in RR]))
    for k in range(0, NEP * 2 + 1, 2): ong(m, [mat(goc_[k], r, 1) + (0, .05, 0) for r in np.linspace(.25, 1.02, 8)], [.10] * 7 + [.13], VANG if k % 6 == 0 else GO_X, 6)
    ong(m, [mat(p, 1.0, .6) + (0, .04, 0) for p in np.linspace(0, math.pi, 40)], [.17] * 40, VANG, 6); ong(m, [mat(p, 1.005, .6) - (0, .22, 0) for p in np.linspace(0, math.pi, 40)], [.17] * 40, GO_X, 6)
    RI = np.linspace(.03, .285, 4); TR1, TR2 = TRANG, toi(TRANG, (.88, .90, .94)); f = lambda p, r, e: mat(p, r, e * 2.2) + (0, .16, 0)      # quat trang nho o giua, vien xanh
    for k in range(NEP * 2):
        a, b = goc_[k], goc_[k + 1]; na, nb = (1, -1) if k % 2 == 0 else (-1, 1)
        luoi(m, np.array([[f(a, r, na), f(b, r, nb)] for r in RI]), TR1 if k % 2 == 0 else TR2, np.array([[(2, 60 - 18 * i), (40, 60 - 18 * i)] for i in range(4)]))
        for r0, r1, t_ in ((.17, .195, LAM1), (.225, .262, LAM2)): luoi(m, np.array([[f(a, r, na) + (0, .025, 0), f(b, r, nb) + (0, .025, 0)] for r in (r0, r1)]), t_, np.array([[(2, 40), (30, 40)], [(2, 20), (30, 20)]]))
    ong(m, [mat(p, .285, 0) + (0, .18, 0) for p in np.linspace(0, math.pi, 28)], [.09] * 28, VANG, 6)
    pts = [mat(0, 1.05) + (-.5, .75, 0)] + [mat(0, r) for r in (1.0, .85, .7, .5, .25)] + [np.array((0, ye, zf))] + [mat(math.pi, r) for r in (.25, .5, .7, .85, 1.0)] + [mat(math.pi, 1.05) + (.5, .75, 0)]
    ong(m, [p + (0, -.06, .04) for p in pts], [.07] + [.21] * 11 + [.07], GO_X, 7); ong(m, [p + (0, .16, .10) for p in pts], [.05] + [.11] * 11 + [.05], VANG, 6)
    i0 = len(m.v); tien(m, [(.62, 0), (.62, .22), (.44, .30), (.40, .44), (0, .5)], VANG, 16, 60); m.v[i0:] = [np.array((p[0], ye + .20 + p[1] * .6 - p[2] * .8, zf + .05 + p[1] * .8 + p[2] * .6)) for p in map(np.asarray, m.v[i0:])]      # chot quat
    xoay_m(m, DG_, *DC); MH['mai_quat'] = m
dinh()

# ======================== ben dong ========================
m = M(at); x0, x1, z0, z1 = BEN; XB = np.linspace(x0 + .3, x1 - .2, 5); HO_T = (34.4, 37.6)      # khoang ho de xuong thuyen
for x in XB:                                                                             # coc chong, coc neo
    for z in (z0, z1): hop6(m, x - .2, x + .2, -6.5, YP + 1.05, z + .2, z - .2, GO_S); hop6(m, x - .26, x + .26, YP + 1.05, YP + 1.18, z + .26, z - .26, DONG); hop6(m, x - .24, x + .24, YP + .62, YP + .74, z + .24, z - .24, DONG)
for z in (z1, z0): hop6(m, x0, x1, YP - .34, YP - .02, z + .1, z - .1, GO_X); hop6(m, x0, x1, -2.9, -2.72, z + .08, z - .08, GO_T)
hop6(m, x1 - .1, x1 + .1, YP - .34, YP - .03, z1, z0, GO_X)
for z in (z0, z1):
    for a, b in zip(XB, XB[1:]):
        if not (HO_T[0] < (a + b) / 2 < HO_T[1]): day_vong(m, (a, YP + .86, z), (b, YP + .86, z), .24)
        if z == z1: thanh(m, (a + .1, YP - .4, z), (b - .1, -3.1, z), .1, .12, GO_T)
MH['ben_go'] = m

# ======================== thuyen ========================
_im2 = Image.open(AI9 + 'mui_lam.png').convert('RGBA').resize((170, 85), Image.LANCZOS); _cot = thuy_chung.COT; thuy_chung.COT = lat2(toi(_im2, (1.06, 1.16, 1.42)), 170, 112)
THUYEN = [('do_dong_b', 36.2, -13.5, 90, 2.7, 8.4), ('do_dong_n', 36.2, -3.4, -90, 2.7, 8.4)]
for k, x, z, g, B, L in THUYEN: thuyen_nho(k, L, B, LAM2, False); co_song(MH[k], 0, 2.32, -3.4, .34, .5)
thuy_chung.COT = _cot; thung(MH['do_dong_b'], .3, .34, 3.0, .5, 1, 6)
def thuyen_dong():
    """thuyen dang dong: day va man duoi da ghep van, suon go con tro ra"""
    m = M(at); L, B = 11.4, 4.3; z_ = lambda t: L / 2 - L * t; be = lambda t: B / 2 * (.62 + .38 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.05, 1 - ((t - .42) / .58) ** 2.2))
    thap = lambda t: .62 + .30 * max(0, (.3 - t) / .3) ** 1.5 + .85 * max(0, (t - .55) / .45) ** 2.; cao = lambda t: thap(t) + 1.15 + .25 * max(0, (t - .6) / .4)
    vo_thuyen(m, L, B, be, thap, toi(VG1, (1.10, 1.02, .90)), GV[2], -.75, 26, .85)
    for i, t in enumerate(np.linspace(.07, .90, 11)):                                     # suon
        for s in (-1, 1): b, y0, y1 = be(t), thap(t), cao(t) - (.0 if i % 3 else .18); ong(m, [(s * b * .55, y0 - .80, z_(t)), (s * b * .88, y0 - .5, z_(t)), (s * b * .98, y0 + .05, z_(t)), (s * (b * 1.0 + .06), y1, z_(t))], [.10, .11, .10, .08], (GO_X, GO_D)[i % 2], 6)
        hop6(m, -be(t) * .6, be(t) * .6, thap(t) - .84, thap(t) - .66, z_(t) + .1, z_(t) - .1, GO_X)
    for s in (-1, 1):                                                                     # nep man tren: ben phai moi go toi nua than
        T = np.linspace(.05, .97 if s < 0 else .56, 16); ong(m, [(s * (be(t) + .10), cao(t) - .16, z_(t)) for t in T], [.085] * 16, VG3, 5); ong(m, [(s * (be(t) + .09), thap(t) + .56, z_(t)) for t in T], [.075] * 16, VG3, 5)
    ong(m, [(0, -.72, z_(.06)), (0, -.85, z_(.4)), (0, -.80, z_(.75)), (0, .2, z_(.965)), (0, 2.2, z_(1.03)), (0, 3.3, z_(1.05))], [.17, .17, .17, .17, .15, .10], GO_D, 7); hop6(m, -.12, .12, -.6, 2.3, z_(0) + .2, z_(0) - .06, GO_D)
    for t in (.22, .5, .76):
        for s in (-1, 1): b = be(t); thanh(m, (s * (b + 1.25), -1.24, z_(t)), (s * (b * .96), thap(t) - .55, z_(t)), .13, .15, GO_X); hop6(m, min(s * (b + 1.0), s * (b + 1.5)), max(s * (b + 1.0), s * (b + 1.5)), -1.3, -1.14, z_(t) + .25, z_(t) - .25, GO_T)
        hop6(m, -.6, .6, -1.3, -.78, z_(t) + .22, z_(t) - .22, GO_X)
    MH['thuyen_dong'] = m
    m = M(at); yr = lambda z: -max(0, z - 5.6) * .20                                       # duong truot: hai ray, ta vet
    for s in (-1, 1): [thanh(m, (s * .95, yr(a) + .26, a), (s * .95, yr(b) + .26, b), .26, .26, GO_X) for a, b in ((-6, 5.6), (5.6, 14.4))]
    for z in np.arange(-5.4, 14.2, 1.35): hop6(m, -1.9, 1.9, yr(z) - .12, yr(z) + .14, z + .2, z - .2, GO_T if int(z * 3) % 2 else GO_X)
    MH['duong_truot'] = m
thuyen_dong(); TD, TDG = (-23.6, 9.6), -45.
def xuong():
    """mai vai trang vong giua bon cot, duoi co van xe va gia cua"""
    m = M(at); W, D = 7.6, 4.2; C, R_ = 17, 8; P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); xs = np.linspace(-W / 2 - .5, W / 2 + .5, C); t = np.linspace(0, 1, R_)
    for x in (-W / 2, W / 2):
        for z, h in ((D / 2, 3.0), (-D / 2, 3.7)): hop6(m, x - .13, x + .13, -.1, h, z + .13, z - .13, GO_S); hop6(m, x - .17, x + .17, h, h + .12, z + .17, z - .17, DONG)
    for z, h in ((D / 2, 2.84), (-D / 2, 3.5)): hop6(m, -W / 2 - .3, W / 2 + .3, h, h + .13, z + .07, z - .07, GO_X)
    for r in range(R_): P[r, :, 0] = xs; P[r, :, 2] = D / 2 + .55 - t[r] * (D + 1.1); P[r, :, 1] = 3.26 + .74 * t[r] - .30 * np.sin(math.pi * t[r]) * np.sin(np.linspace(0, math.pi, C)) + .05 * np.sin(xs * 2.4); uv[r, :, 0] = np.linspace(1, 126, C); uv[r, :, 1] = 62 - t[r] * 60
    i0 = len(m.v); vai_ = np.array(phang((226, 230, 232))).astype(float); vai_[:, (np.arange(vai_.shape[1]) // 16) % 2 == 1, :3] *= np.array((.52, .70, .92)); luoi(m, P, Image.fromarray(vai_.clip(0, 255).astype(np.uint8)), uv); e = P[0]
    for a, b in zip(e, e[1:]): _qa(m, LAM1.crop((0, 0, 11, 8)), a - (0, .30, -.02), b - (0, .30, -.02), b + (0, .01, .02), a + (0, .01, .02), (0, 0, 1))
    vai_rung(m, i0, lambda p: .10 + .14 * max(0, (p[2] + D / 2) / D))
    for i in range(9): j, k = i % 3, i // 3; hop6(m, -3.3 + .02 * k, .1 - .05 * k, .02 + k * .17, .17 + k * .17, -.55 - j * .42, -.93 - j * .42, GV[(i * 2) % 3])      # chong van
    for x in (1.3, 3.0):                                                                  # gia cua go
        for s in (-1, 1): thanh(m, (x, .95, -.6), (x + s * .5, 0, -.6), .1, .1, GO_X); thanh(m, (x, .95, -1.4), (x + s * .5, 0, -1.4), .1, .1, GO_X)
        hop6(m, x - .12, x + .12, .9, 1.04, -.5, -1.5, GO_X)
    thanh(m, (.7, 1.14, -1.0), (3.7, 1.14, -1.0), .30, .16, VG3); MH['xuong'] = m
xuong()

# ======================== do tren bai ========================
QUAT = a7('quat')
m = M(at)                                                                                # khung treo hai quat
for e in (-1, 1): hop6(m, e * 2.0 - .13, e * 2.0 + .13, 0, 2.5, .13, -.13, GO_S); hop6(m, e * 2.0 - .15, e * 2.0 + .15, 0, .16, .66, -.66, GO_X); thanh(m, (e * 2.0, .7, 0), (e * 2.0, .1, .55), .1, .1, GO_X); hop6(m, e * 2.0 - .17, e * 2.0 + .17, 2.5, 2.62, .17, -.17, DONG)
for y in (.55, 2.2): hop6(m, -2.06, 2.06, y, y + .14, .08, -.08, GO_X)
for x in (-.98, .98):
    i0 = len(m.v); tl = .72; h_ = QUAT.height * U * DOC * tl; dun_khoi(m, QUAT, .07, x, 2.0 - h_, .05, tl, sau=True); [hop6(m, x + s - .02, x + s + .02, 1.8, 2.26, .04, 0, DAY) for s in (-.45, .45)]; vai_rung(m, i0, lambda p: .12 * max(0, 2.2 - p[1]) / h_)
MH['khung_quat'] = m
_k = np.array(BC_IM.crop((18, 14, 100, 112))); KHB = _k.copy(); KHB[17:84, 13:69, 3] = 0; BIA = np.zeros_like(_k); BIA[17:78, 13:69] = _k[17:78, 13:69]; BIA = Image.fromarray(BIA); BIA = BIA.crop(BIA.getbbox()); KHB = Image.fromarray(KHB); print('bia', KHB.size, BIA.size)
m = M(at); dun_khoi(m, KHB, .24, 0, 0, .12, .66, sau=True); [hop6(m, e * .98 - .14, e * .98 + .14, 0, .14, .62, -.62, GO_X) for e in (-1, 1)]; MH['khung_bia'] = m; Y_BIA = (98 - 17) * U * DOC * .66
m = M(at); dun_khoi(m, BIA, .10, 0, -BIA.height * U * DOC * .66, .05, .66, sau=True); MH['bia_giay'] = m
CCH = BC_IM.crop((118, 4, 186, 74)); _a = np.array(CCH); _y, _x = np.mgrid[0:70, 0:68]; _a[(_a[..., 1] > _a[..., 2] * 1.25) & (_a[..., 1] > 60), 3] = 0; _a[(np.hypot(_x - 34, _y - 35) > 34), 3] = 0; _a[(_y > 48) & (_x > 22) & (_x < 45) & (_a[..., 2].astype(int) < _a[..., 0].astype(int) + 14) & (_a[..., :3].max(-1) < 170), 3] = 0; _lb = nd.label(_a[..., 3] > 0)[0]; _a[_lb != np.bincount(_lb[_lb > 0]).argmax(), 3] = 0; CCH = Image.fromarray(_a)
m = M(at); dun_khoi(m, CCH, .08, 0, -35 * U * DOC * .86, .04, .86, sau=True); MH['chong_chong'] = m
m = M(at); tien(m, [(.34, 0), (.30, .2), (.12, .26)], DAM_, 8, 40); tien(m, [(.085, .1), (.08, 3.6), (0, 3.62)], phang((128, 158, 74)), 8, 24); [tien(m, [(.0, y - .05), (.115, y - .04), (.115, y + .04), (.0, y + .05)], phang((98, 128, 58)), 8, 24) for y in (.9, 1.8, 2.7)]; MH['cot_chong'] = m
m = M(at); hop6(m, -.46, .46, 0, .3, .46, -.46, DAB); hop6(m, -.34, .34, .3, .5, .34, -.34, DAN_); hop6(m, -.11, .11, .5, 4.6, .11, -.11, GO_S); hop6(m, -.82, .82, 4.2, 4.36, .09, -.09, GO_X); hop6(m, -.16, .16, 4.6, 4.74, .16, -.16, DONG); hop6(m, -.08, .08, 4.74, 4.96, .08, -.08, DONG)
for e in (-1, 1): hop6(m, e * .82 - .07, e * .82 + .07, 4.14, 4.46, .12, -.12, DONG)
co_song(m, 0, 4.18, .16, .5); MH['cot_co'] = m
m = M(at); hop6(m, -.26, .26, 0, .2, .26, -.26, DAM_); hop6(m, -.17, .17, .2, 1.5, .17, -.17, DAB); hop6(m, -.32, .32, 1.5, 1.64, .32, -.32, DAN_)
GIAY = phang((255, 214, 138)).crop((0, 0, 18, 20)); GIAY.paste((255, 246, 206, 255), (6, 6, 12, 13)); hop6(m, -.24, .24, 1.64, 2.24, .24, -.24, GIAY)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .27 - .045, a * .27 + .045, 1.64, 2.28, b * .27 + .045, b * .27 - .045, DAB)
hop6(m, -.46, .46, 2.26, 2.38, .46, -.46, DAN_); hop6(m, -.34, .34, 2.38, 2.52, .34, -.34, DAB); hop6(m, -.16, .16, 2.52, 2.68, .16, -.16, DAB); hop6(m, -.07, .07, 2.68, 2.86, .07, -.07, DAN_); MH['den_da'] = m
m = M(at); hop6(m, -.3, .3, 0, .24, .3, -.3, DAB); hop6(m, -.13, .13, .24, 3.5, .13, -.13, GO_S); hop6(m, -.2, .95, 3.1, 3.24, .09, -.09, GO_X); thanh(m, (0, 2.6, 0), (.6, 3.12, 0), .1, .1, GO_X); hop6(m, -.18, .18, 3.5, 3.62, .18, -.18, DONG); den_treo(m, .72, 3.12, 0, .62, .1, .12); MH['cot_den_go'] = m
_c = np.array(phang((206, 222, 232))).astype(float); _c[::3, :, :3] *= .88; _c[:, ::7, :3] *= .93; CHIEU = Image.fromarray(_c.clip(0, 255).astype(np.uint8))
m = M(at); hop6(m, -3.0, 3.0, 0, .05, 1.7, -1.7, CHIEU); [hop6(m, -3.04, 3.04, .0, .07, z + .08, z - .08, LAM1) for z in (-1.66, 1.66)]; hop6(m, -1.0, 1.0, .46, .58, .62, -.62, GO_X, SAN_N); [hop6(m, x - .08, x + .08, .05, .46, z + .08, z - .08, GO_S) for x in (-.86, .86) for z in (-.48, .48)]; dun_khoi(m, TRA, .3, 0, .58, .16, .42, sau=True)
for x in (-1.9, 1.9): tien(m, [(.52, .05), (.56, .13), (.48, .22), (0, .24)], LAM2, 14, 60, x, -.1)
MH['chieu_tra'] = m
m = M(at); dun_khoi(m, HOPD, .7, 0, 0, .35, .60, sau=True); MH['hop_do'] = m
m = M(at)                                                                                # gia dung cu tho thuyen
for e in (-1, 1): hop6(m, e * 1.25 - .1, e * 1.25 + .1, 0, 2.3, .1, -.1, GO_S); hop6(m, e * 1.25 - .11, e * 1.25 + .11, 0, .14, .5, -.5, GO_X)
for y in (1.1, 2.05): hop6(m, -1.4, 1.4, y, y + .12, .07, -.07, GO_X)
THEP = phang((176, 184, 194))
for x, kieu in ((-.95, 'cua'), (-.35, 'bua'), (.2, 'duc'), (.6, 'duc'), (1.0, 'bua')):
    if kieu == 'cua': hop6(m, x - .16, x + .16, .75, 1.75, .16, .12, THEP); hop6(m, x - .12, x + .12, 1.75, 2.05, .18, .1, GO_D)
    elif kieu == 'bua': hop6(m, x - .05, x + .05, .95, 1.95, .18, .1, GO_D); hop6(m, x - .22, x + .22, .75, 1.0, .24, .04, VG2)
    else: hop6(m, x - .05, x + .05, 1.0, 1.6, .16, .12, THEP); hop6(m, x - .07, x + .07, 1.6, 1.98, .19, .09, GO_D)
MH['gia_do'] = m
m = M(at); [hop6(m, -2.2 + .06 * i, 2.1 - .1 * (i % 2), .02 + .2 * (i // 3), .2 + .2 * (i // 3), .5 - .46 * (i % 3), .08 - .46 * (i % 3), GV[i % 3]) for i in range(8)]; MH['chong_van'] = m
for k, ds in (('thung_1', ((0, 0, 0, 1.2, 0, 4),)), ('thung_2', ((-.68, 0, 0, 1.2, 1, -3), (.68, 0, .05, 1.15, 2, 5), (-.1, 1.12, 0, 1.0, 0, 12)))): m = M(at); [thung(m, *d) for d in ds]; MH[k] = m
cuon_day('cuon_day', .66, 5); khoi('chum', LDA[1], 16, 4, .56)
m = M(at); tl = .46; dun_khoi(m, QUAT, .10, 0, -QUAT.height * U * DOC * tl / 2, .05, tl, sau=True); MH['quat_bay'] = m      # quat nem di vong ve
# ---- cay, da, co ----
TH = v5('thong'); TA, TB_ = (lambda q: q.crop(q.getbbox()))(TH.crop((0, 0, 125, 160))), (lambda q: q.crop(q.getbbox()))(TH.crop((128, 0, 256, 160))); TA, TB_ = (toi(t, (1.10, 1.22, 1.0)) for t in (TA, TB_))
khoi('cay_thong_a', TA, 22, 4, 1.35, .22); khoi('cay_thong_b', TB_, 22, 4, 1.35, .22); khoi('cay_thong_to', TB_, 24, 4, 1.75, .22)
BTH = Image.open(G + '/canh/thong.png').convert('RGBA'); BTH = BTH.crop(BTH.getbbox()); BTH = toi(BTH.crop((0, 0, BTH.width, BTH.height - 8)), (1.02, .80, .74)); khoi('cay_bach', BTH, 22, 5, 1.5, .25); khoi('cay_bach_nho', ImageOps.mirror(BTH), 20, 5, 1.15, .25)
CHG = a3('cay_hong2'); khoi('cay_hong_to', CHG, 26, 5, 2.0, .3)
DD = toi(a3('da_dung'), (1.12, 1.08, 1.14)); khoi('da_dung', DD, 16, 4, 1.5); khoi('da_dung_nho', ImageOps.mirror(DD), 14, 4, .9); RX_ = toi(REU, (1.04, 1.0, 1.12), .25); khoi('da_to', RX_, 18, 4, 1.8); khoi('da_vua', ImageOps.mirror(RX_), 16, 4, 1.1)
CHO = v5('co_hoa'); BU = []
for a, b in ((4, 54), (54, 104), (148, 200), (200, 252)):
    p = np.array(CHO.crop((a, 0, b, 64))); h = np.where((p[..., 3] > 0).any(1))[0]; duoi = np.arange(64)[:, None] > h[-1] - 13; nau = (p[..., 0].astype(int) > p[..., 1].astype(int) + 4) & (p[..., 0] < 150); p[duoi & nau, 3] = 0; p[h[-1] - 4:, :, 3] = 0; q_ = Image.fromarray(p); BU.append(q_.crop(q_.getbbox()))
for k, im, tl in (('co_cao', BU[0], .85), ('bui_hong', BU[1], 1.0), ('cuc_trang', BU[2], .8)): khoi(k, toi(im, (1.24, 1.16, 1.0)), 9, 4, tl, .4)
khoi('da_reu_nho', RX_, 12, 4, .52)
DAX = toi(a6('dao'), (.86, .94, .98), .08)
for k, im, tl in (('dao_a', DAX, 2.0), ('dao_b', ImageOps.mirror(DAX), 1.5)): m = M(at); phong_m(m, im, 20, 8); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
def cao_d(x, z):
    """do cao mat di duoc o (x, z), giong cac nut MatCao"""
    for (a, b), g, w, _, sau, cao in BAC.values():
        dx, dz = x - a, z - b; c_, s__ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, v = dx * c_ - dz * s__, dx * s__ + dz * c_
        if abs(u) < w / 2 and 0 <= v <= sau: return round(cao * (1 - v / sau) if cao > 0 else cao * v / sau, 2)
    dx, dz = x - DC[0], z - DC[1]; c_, s__ = math.cos(math.radians(DG_)), math.sin(math.radians(DG_)); u, v = dx * c_ - dz * s__, dx * s__ + dz * c_
    if abs(u) < 8.7 and abs(v) < 4.3: return YS
    if trong_da(GO_, x, z): return YG
    if trong_da(DAO_, x, z): return 0.
    if BEN[0] - .1 <= x <= BEN[1] and BEN[2] <= z <= BEN[3]: return YP
    if trong_da(LOI_, x, z): return round(cao_loi(z), 2)
    return YB
def ad(k, x, z, q=0.): add(k, x, z, cao_d(x, z), q)
for k in ('vach_dao', 'vach_go', 'vach_loi', 'bac_go', 'bac_da', 'dinh_san', 'dinh', 'mai_quat', 'ben_go'): add(k, 0, 0)
add('thuyen_dong', *TD, YB + 1.62, TDG); add('duong_truot', *TD, YB + .06, TDG); add('xuong', -27.4, -.6, 0, -6)
for x, z, q in ((1.2, -13.6, -4), (6.0, -13.2, -6), (12.0, -11.0, -10), (16.8, -9.8, -12)): add('khung_quat', x, z, 0, q)
BIA_XZ = [(-1.6, 9.6, -6), (2.2, 10.2, -6)]; [add('khung_bia', x, z, 0, q) for x, z, q in BIA_XZ]
CC_XZ = [(20.6, -2.0), (-9.4, 1.0), (22.8, -15.2)]; [add('cot_chong', x, z) for x, z in CC_XZ]
for x, z in ((-16.6, -8.2), (-5.4, -14.8), (-18.6, -2.6), (21.6, -5.0), (24.6, 1.8), (8.6, 9.6), (26.4, -13.4)): add('cot_co', x, z)
add('chieu_tra', 11.8, -16.2, 0, -8)
for p in (toi_(BD_P, BD_G, -3.5, -.8), toi_(BD_P, BD_G, 3.5, -.8)): add('den_da', *p, YG)
for x, z in ((-6.6, -9.4), (30.0, 9.4)): add('den_da', x, z)
for x, z, q in ((21.9, 13.7, 180), (28.9, 13.7, 0), (27.4, -11.9, 180), (27.4, -5.1, 180)): add('cot_den_go', x, z, 0, q)
add('cot_den_go', 41.6, -10.6, YP, 180); add('cot_den_go', 41.6, -6.4, YP, 180)
ad('gia_do', -11.9, 13.6, -40); ad('hop_do', -14.6, 15.2); ad('chong_van', -17.2, 16.4, 12); ad('thung_1', -29.6, 7.6, 8); ad('cuon_day', -27.4, 5.6); ad('chum', -31.4, -.4); ad('thung_2', -32.6, 1.2, 4)
add('thung_1', 25.0, -11.6, 0, 6); add('thung_1', 41.0, -8.4, YP, -4); add('cuon_day', 33.6, -10.4, YP)
add('cay_thong_b', 11.9, -20.6); add('cay_thong_a', 16.8, -20.5); add('cay_thong_to', -7.4, -25.4, YG); add('cay_hong_to', -32.2, -19.8, YG)
for k, x, z in (('cay_bach', -34.4, -9.0), ('cay_bach_nho', -31.6, -7.6), ('cay_bach', -35.0, -5.0), ('cay_bach_nho', -32.8, -3.6), ('cay_bach_nho', -35.6, -.6)): add(k, x, z)
for k, x, z in (('bui_hong', -28.6, -9.0), ('co_cao', -27.0, -8.4), ('cuc_trang', -21.0, -11.0), ('bui_hong', -8.2, -14.2), ('co_cao', -7.0, -15.4), ('da_reu_nho', -5.0, -20.0), ('co_cao', -2.2, -22.0), ('bui_hong', 3.0, -20.2), ('cuc_trang', 5.6, -21.2), ('co_cao', 7.6, -21.8), ('cuc_trang', 14.4, -22.4), ('bui_hong', 21.4, -19.6), ('co_cao', 23.6, -17.8), ('da_reu_nho', 25.6, -15.6), ('cuc_trang', 27.4, -3.0), ('co_cao', 29.0, -1.4), ('bui_hong', 30.6, 2.4), ('da_reu_nho', 31.0, 5.6), ('co_cao', 31.0, 7.4), ('bui_hong', 28.8, 12.0), ('cuc_trang', 19.6, 13.8), ('bui_hong', 15.6, 14.8), ('co_cao', 13.0, 15.4), ('da_reu_nho', 8.6, 15.6), ('cuc_trang', 5.0, 16.2), ('bui_hong', .4, 16.6), ('co_cao', -2.6, 16.4), ('cuc_trang', -6.0, 14.6), ('bui_hong', -8.6, 11.8), ('co_cao', -9.4, 9.0), ('cuc_trang', -16.6, 2.4), ('co_cao', -22.8, -3.4), ('da_reu_nho', -13.0, .8), ('bui_hong', -33.6, 2.8), ('cuc_trang', -24.2, -27.0), ('co_cao', -28.6, -11.6), ('bui_hong', -31.0, -13.4), ('cuc_trang', -7.2, -21.4),
                ('bui_hong', 21.6, 19.8), ('co_cao', 21.8, 24.4), ('cuc_trang', 29.4, 20.6), ('bui_hong', 30.2, 25.4), ('da_reu_nho', 21.4, 28.6), ('co_cao', 31.4, 30.4), ('cuc_trang', 20.6, 32.6), ('bui_hong', 32.6, 36.0), ('co_cao', -30.2, 9.8), ('co_cao', -10.6, 16.8)): ad(k, x, z)
DA_NUOC = [(-3.6, 19.6, 'da_dung'), (3.4, 20.0, 'da_vua'), (8.8, 19.6, 'da_dung'), (15.4, 18.8, 'da_to'), (18.4, 18.4, 'da_dung_nho'), (34.6, 13.2, 'da_dung'), (35.8, 8.8, 'da_dung_nho'), (35.6, 3.6, 'da_vua'), (33.6, 19.8, 'da_to'), (34.2, 27.4, 'da_dung'), (17.6, 26.6, 'da_dung'), (16.2, 33.8, 'da_to'), (37.0, 36.4, 'da_to'), (-38.6, 5.0, 'da_dung'), (-40.4, -4.4, 'da_vua'), (-39.8, -13.6, 'da_dung'), (-37.6, 2.0, 'da_to'), (27.2, -20.6, 'da_dung'), (22.4, -25.6, 'da_to'), (31.8, -15.8, 'da_vua'), (-6.4, 21.4, 'da_vua'), (-37.8, -24.4, 'da_to'), (1.6, -26.0, 'da_dung')]
for x, z, k in DA_NUOC: add(k, x, z, NUOC - .5)
for k, x, z in (('dao_a', -34., -48.0), ('dao_b', 6., -52.0), ('dao_a', 40., -47.0)): add(k, x, z, NUOC - .5)
VO = v5('vong'); TLV = .55; m = M(at); hv_ = VO.height * U * DOC * TLV; dun_khoi(m, VO, .26, 0, -hv_, .13, TLV, sau=True); MH['vong'] = m; VONG_P = (14.35, 2.95, -20.3)      # nguoi ngu tren vong, treo giua hai cay thong
dung = {p[0] for p in P} | {t[0] for t in THUYEN} | {'bia_giay', 'chong_chong', 'quat_bay', 'vong'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}

# ======================== ban do nuoc, day bien ========================
BX0, BZ0, BW, BD, BS = -60., -56., 120., 108., .25; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS + BX0, (by + .5) * BS + BZ0
def mb_na(V): im = Image.new('L', (bw, bh)); ImageDraw.Draw(im).polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1); return np.array(im) > 0
DAT_N = mb_na(DAO_) | mb_na(LOI_); _s = mb_na(BAI_); f_ = (nd.distance_transform_edt(~_s) - nd.distance_transform_edt(_s)) * BS; dat_ = DAT_N | (f_ < 1.3); vat_ = DAT_N & ~nd.binary_dilation(_s, iterations=8)
for x, z, k in DA_NUOC: w_ = dict(da_to=2.4, da_vua=1.5, da_dung=1.9, da_dung_nho=1.1)[k]; vat_ |= ((bx - x) / w_) ** 2 + ((bz - z) / 1.0) ** 2 < 1
for x in XB:
    for z in BEN[2:]: vat_ |= np.hypot(bx - x, bz - z) < .4
for _, x, z, g, B, L in THUYEN: vat_ |= ((bx - x) / (L / 2)) ** 2 + ((bz - z) / (B / 2)) ** 2 < .9
r_ = np.clip(1 - nd.distance_transform_edt(~vat_) * BS / 3.0, 0, 1); d_dat = nd.distance_transform_edt(~DAT_N) * BS; _rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 14 + 2, bw // 14 + 2)), 14, order=3)[:bh, :bw]
g_ = np.maximum(np.clip(1 - (f_ - 1.3) / 8.5, 0, 1), np.clip(.50 * np.exp(-d_dat / 4.2) + (.12 + .05 * _n), 0, .55)); g_ = np.clip(nd.gaussian_filter(g_, 1.2), 0, 1); dv = nd.distance_transform_edt(~(vat_ | dat_)) * BS
tra_dv = lambda x, z: float(dv[min(bh - 1, max(0, int((z - BZ0) / BS))), min(bw - 1, max(0, int((x - BX0) / BS)))])
def ve_day_bien():
    q = 12; h, w = round(BD * q), round(BW * q); r_ = np.random.default_rng(45); y, x = np.mgrid[0:h, 0:w] / q; n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .05 * np.round(n * 2) / 2 + .025 * n2 - .07 * (np.sin(y * 5.2 + n * 2.2 + np.sin(x * .9) * .8) > .72); im = Image.fromarray((np.array((214., 190, 140)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    R = a6('rong'); lb, c_ = nd.label(np.array(R)[..., 3] > 0); O = [np.array(R)[o] * (lb[o] == i + 1)[..., None].astype(np.uint8) for i, o in sorted(enumerate(nd.find_objects(lb)), key=lambda t: (t[1][0].start > R.height * .4, t[1][1].start)) if (o[0].stop - o[0].start) > 20]; O = [Image.fromarray(a) for a in O]; V = []
    for _ in range(3000):
        X, Y = r_.uniform(BX0 + 2, BX0 + BW - 2), r_.uniform(BZ0 + 2, BZ0 + BD - 2); i, j = int((Y - BZ0) / BS), int((X - BX0) / BS); gs = g_[i, j]
        if gs < .15 or vat_[i, j] or DAT_N[i, j] or f_[i, j] < 3 or r_.random() > .30 + gs * .7: continue
        l = r_.choice(6, p=(.20, .14, .28, .20, .13, .05)); V.append((Y, X, l, r_.uniform(.5, .95)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .24 if l == 5 else .72 if l in (2, 3) else .9; w_, h_ = max(6, round(o.width * t * .45)), max(6, round(o.height * t * .45 * (1 if l == 5 else 1.5))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_bien.png')
ve_day_bien(); Image.fromarray((np.dstack([nd.gaussian_filter(r_, .7), g_, np.zeros((bh, bw))]) * 255).astype(np.uint8)).save(OUT + 'ban_do_nuoc.png')

# ======================== canh ========================
HV = dict(khung_quat=[(4.4, 1.0, 0, 0)], khung_bia=[(2.6, .9, 0, 0)], cot_chong=[(.7, .6, 0, 0)], cot_co=[(.9, .9, 0, 0)], chieu_tra=[(2.2, 1.4, 0, 0)], den_da=[(.7, .7, 0, 0)], cot_den_go=[(.7, .7, 0, 0)], gia_do=[(2.8, .8, 0, 0)], hop_do=[(1.5, .8, 0, 0)], chong_van=[(4.5, 1.5, 0, 0)],
          thung_1=[(1.4, 1.3, 0, 0)], thung_2=[(2.8, 1.4, 0, 0)], cuon_day=[(1.5, 1.3, 0, 0)], chum=[(1.6, 1.0, 0, 0)], cay_thong_a=[(1.0, .9, 0, 0)], cay_thong_b=[(1.0, .9, 0, 0)], cay_thong_to=[(1.4, 1.1, 0, 0)], cay_hong_to=[(1.5, 1.2, 0, 0)], cay_bach=[(1.4, 1.1, 0, 0)], cay_bach_nho=[(1.2, 1.0, 0, 0)], da_reu_nho=[(1.6, .8, 0, 0)])
SP = (36.2, -8.6); cay_ = [k for k in MH if k.startswith(('cay_', 'bui_', 'co_cao', 'cuc_'))]; mai_ = ['mai_quat']; nha_ = ['dinh', 'xuong', 'thuyen_dong']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'VanDao', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-37.0, -30.4), gioi_max=(42.0, 33.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'van_dao.tscn')
TEP = OUT + 'van_dao.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('hai_au', 's_au'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('gio_bien', 's_gio'), ('mat_cao', 's_cao'), ('quat_bay', 's_quat'), ('chong_chong', 's_cc'), ('nguoi_vong', 's_vong')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_bai'); ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'nen_phu.png', 't_nen'); SV = 'res://canh/thuy/sinh_vat/'
ext('Texture2D', RES + 'day_bien.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan'); ext('Texture2D', SV + 'mong_dau.png', 't_au_dau'); ext('Texture2D', SV + 'mong_bien.png', 't_au'); ext('ArrayMesh', SV + 'mong_bien.obj', 'mb_au'); ext('Texture2D', 'res://canh/trung_chau/hau_uyen/suong.png', 't_suong')
for k_ in ('hai_au', 'ca_bien', 'vong_nuoc', 'vet_gio', 'suong'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
ext('ArrayMesh', RES + 'mat_phu.obj', 'mb_bai')
for k in ('bia_giay', 'chong_chong', 'quat_bay', 'vong'): ext('ArrayMesh', mesh[k], f'mv_{k}')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 4.8), ('mat_cay', 3.6), ('mat_mai', 7.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(230, 190){NL}subdivide_width = 114{NL}subdivide_depth = 94')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, -30){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bai"]{NL}shader = ExtResource("sh_bai"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaiCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_bai"){NL}mesh = ExtResource("mb_bai")')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = 1.5{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
# ---- ranh va cham ----
RANH = []                                                                              # (rong, sau, x, z, goc)
def ranh_doan(a, b, day=.4, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def hop_xoay(p, g, u0, u1, v0, v1): x, z = toi_(p, g, (u0 + u1) / 2, (v0 + v1) / 2); RANH.append((u1 - u0, v1 - v0, x, z, g))
def o_bac(x, z, ten, le=.05):
    """(u, v) cua diem trong khung bac, None neu ngoai be ngang"""
    (a, b), g, w, _, sau, cao = BAC[ten]; dx, dz = x - a, z - b; c_, s__ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, v = dx * c_ - dz * s__, dx * s__ + dz * c_
    return (u, v) if abs(u) < w / 2 - le and -1.6 < v < 1.6 else None
def ranh_vong(V, lech, day, ho=(), bo=lambda x, z: False):
    Q = chia(V, .7)[:-1]
    for a, b in zip(Q, np.roll(Q, -1, 0)):
        t = (b - a) / (np.hypot(*(b - a)) + 1e-9); nn = np.array((-t[1], t[0])); p, q = a + nn * lech, b + nn * lech
        if any(o_bac(*r, h) for h in ho for r in (p, q, (p + q) / 2, a, b)) or bo(*((p + q) / 2)): continue
        ranh_doan(p, q, day, .12)
ranh_vong(DAO_, .10, 1.0, ('cat', 'nam', 'ben')); ranh_vong(GO_, .05, .8, ('da',)); ranh_vong(BAI_, -1.3, .7, (), lambda x, z: trong_da(DAO_, x, z))
for ten, them in (('da', 0), ('cat', 0), ('nam', 2.6), ('ben', 1.0)):                  # hai ben bac
    p, g, w, _, sau, cao = BAC[ten]
    for e in (-1, 1): u0, u1 = sorted((e * w / 2, e * (w / 2 + .3 + them))); hop_xoay(p, g, u0, u1, .1 if them else -.1, sau + (.1 if not them else 0))
for ds, e in ((LT_, 1), (LP_, -1)):
    for a, b in zip(ds[1:], ds[2:]): ranh_doan((a[0] + e * .35, a[1]), (b[0] + e * .35, b[1]), .7)
RANH.append((16., 1., 26., 33.4, 0.))
x0, x1, z0, z1 = BEN; RANH += [(x1 - x0 + .4, .5, (x0 + x1) / 2, z0 - .05, 0.), (x1 - x0 + .4, .5, (x0 + x1) / 2, z1 + .05, 0.), (.5, z1 - z0, x1, (z0 + z1) / 2, 0.)]
hop_xoay(TD, TDG, -3.1, 3.1, -5.9, 5.8); hop_xoay(TD, TDG, -2.0, 2.0, 5.8, 14.6)        # thuyen dang dong, duong truot
for u0, u1, v0, v1 in ((-8.1, -2.9, 3.4, 3.8), (2.9, 8.1, 3.4, 3.8), (-8.1, -7.7, -3.8, 3.8), (7.7, 8.1, -3.8, 3.8), (-8.1, 8.1, -3.8, -3.4), (-1.75, 1.75, -2.05, -.65), (-7.0, -3.8, -3.3, -2.4), (3.8, 7.0, -3.3, -2.4)): hop_xoay(DC, DG_, u0, u1, v0, v1)
XU = (-27.4, -.6)
for u0, u1, v0, v1 in ((-4.0, -3.6, 1.9, 2.3), (3.6, 4.0, 1.9, 2.3), (-4.0, -3.6, -2.3, -1.9), (3.6, 4.0, -2.3, -1.9), (-3.4, .1, -1.8, -.5), (.6, 3.8, -1.6, -.4)): hop_xoay(XU, -6, u0, u1, v0, v1)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 12, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
# ---- mat cao thap ----
def mat_cao(ten, cao, dg=None, cau=None, w=0): N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {float(cao)}' + (f'{NL}da_giac = {V2(dg)}' if dg is not None else '') + (f'{NL}cau = {V3(cau)}{NL}cau_rong = {w:g}{NL}cau_vong = 0.0' if cau else ''))
def day_ngoai(V, trong, W):
    """doan lien tuc cua vong V nam ngoai (trong=False) hay trong (True) da giac W, bat dau dung cho cat"""
    Q = chia(V, .5)[:-1]; m_ = np.array([trong_da(W, *p) == trong for p in Q]); k = next(i for i in range(len(Q)) if m_[i] and not m_[i - 1]); Q, m_ = np.roll(Q, -k, 0), np.roll(m_, -k); return Q[:int(np.argmin(m_)) if not m_.all() else len(Q)]
ngoai, mep_ = day_ngoai(BAI_, False, DAO_), day_ngoai(DAO_, True, BAI_)
if np.hypot(*(ngoai[-1] - mep_[0])) > np.hypot(*(ngoai[-1] - mep_[-1])): mep_ = mep_[::-1]
_p, _g, _w, _, _sau, _ = BAC['cat']; mm, vao_ = [], False                               # khoet cho bac go ra khoi mat cat
for p in mep_:
    if o_bac(*p, 'cat', -.12):
        if not vao_: vao_ = True; u_ = np.sign(o_bac(*p, 'cat', -.12)[0]); mm += [toi_(_p, _g, u_ * (_w / 2 + .1), 0), toi_(_p, _g, u_ * (_w / 2 + .1), _sau), toi_(_p, _g, -u_ * (_w / 2 + .1), _sau), toi_(_p, _g, -u_ * (_w / 2 + .1), 0)]
        continue
    mm.append(tuple(p))
DG_CAT = [tuple(p) for p in ngoai] + mm; mat_cao('MatCat', YB, DG_CAT); mat_cao('MatGo', YG, [tuple(p) for p in chia(GO_, .6)[:-1]]); mat_cao('MatDinh', YS, [D_(u, v) for u, v in ((-8.7, -4.3), (8.7, -4.3), (8.7, 4.3), (-8.7, 4.3))])
for ten, (p, g, w, _, sau, cao) in BAC.items():
    a, b = toi_(p, g, 0, 0), toi_(p, g, 0, sau); mat_cao('Bac' + ten.capitalize(), cao, None, [(a[0], max(0, cao), a[1]), (b[0], min(0, cao), b[1])], w + .1)
a, b = toi_(BD_P, BD_G, 0, -1.2), toi_(BD_P, BD_G, 0, .06); mat_cao('BacDaTren', YG, None, [(a[0], YG, a[1]), (b[0], YG, b[1])], 5.3)
zb = float(BN_P[1]) + 3.4; mat_cao('MatLoi', YL, [(19, zb), (33, zb), (33, 28), (19, 28)], [(26, YL, 28), (26, cao_loi(46), 46)], 18); mat_cao('MatBen', YP, [(x0 - .05, z0), (x1, z0), (x1, z1), (x0 - .05, z1)])
# ---- den, hai au, ca ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenDinhTrai', *[(p[0], YS + 2.6, p[1]) for p in (D_(-5.0, 2.8),)][0], 2.2, 7.0); den('DenDinhPhai', *[(p[0], YS + 2.6, p[1]) for p in (D_(5.0, 2.8),)][0], 2.2, 7.0); den('DenDinhGiua', *[(p[0], YS + 2.4, p[1]) for p in (D_(0, 4.6),)][0], 3.4, 8.5, '1, 0.88, 0.68'); den('DenBanSo', *[(p[0], YS + 2.4, p[1]) for p in (D_(0, -.2),)][0], 1.8, 4.5, '1, 0.86, 0.62')
for i, p in enumerate((toi_(BD_P, BD_G, -3.5, -.5), toi_(BD_P, BD_G, 3.5, -.5))): den(f'DenBac{i}', p[0], YG + 2.2, p[1], .5, 3.4)
for i, (x, z, y) in enumerate(((-6.6, -9.1, 0), (30.0, 9.7, 0), (21.2, 14.0, 0), (29.6, 14.0, 0), (26.7, -11.5, 0), (26.7, -4.7, 0), (40.9, -10.2, YP), (40.9, -6.0, YP))): den(f'DenCot{i}', x, y + 2.5, z, .5, 3.6)
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_au"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_au")')
AU = [(38, 6.4, -20, 8), (4, 7.6, -30, 10), (-20, 7.0, 24, 9), (12, 6.0, 24, 8), (40, 6.6, 14, 8)]; DAU_ = [(float(XB[0]), YP + 1.2, z0), (float(XB[4]), YP + 1.2, z1), (-23.4, YB, 17.6), (-27.6, YB, 13.0)]
N_.append(f'[node name="HaiAu" type="Node3D" parent="."]{NL}script = ExtResource("s_au"){NL}luoi = ExtResource("mb_au"){NL}chat = SubResource("m_au"){NL}anh_dau = ExtResource("t_au_dau"){NL}vung = {V4(AU)}{NL}cho_dau = {V3(DAU_)}')
CA = [('CaDoi', 'ca_doi', 'dan', 0, 8, 1.25, .42, 1.30, 6.0, .10, 3.6, [(37.0, -18.4, 4.0, 1.8), (47.6, -8.0, 2.0, 4.4), (-20.0, 31.6, 6.4, 2.4), (6.0, 25.6, 5.0, 2.2), (39.4, 5.0, 1.8, 3.4)]),
      ('CaTrich', 'ca_trich', 'dan', 0, 20, 2.3, .46, .62, 0, .10, 4.4, [(14, -33, 8, 2.6), (49, 8, 3.0, 6.0), (-46.5, 6, 3.0, 6.0)]),
      ('CaThia', 'ca_thia', 'dan', 0, 8, .62, .30, .78, 0, .07, 4.2, [(39.0, 11.4, 1.2, 1.4), (12.4, 21.4, 1.8, .9), (13.6, 30.0, 1.4, 1.6)]),
      ('CaBuom', 'ca_buom', 'doi', 0, 2, .42, .26, .80, 0, .05, 3.6, [(38.0, 16.6, 1.2, .9), (13.6, 25.0, 1.0, .8), (-.4, 22.6, 1.4, .7)]),
      ('CaChuon', 'ca_chuon', 'chuon', 2, 3, 1., 0, 1.45, 0, .05, 5.0, [(4, -42, 13, 4), (52, -26, 5, 5)]),
      ('CaDuoi', 'ca_duoi', 'duoi', 1, 1, 1.15, .95, 3.4, 0, 0, 1., [(12, -37, 15, 3.0), (-6, 36, 9, 3.0)])]
for ten, k, kieu, kd, so, toc, sau, co_, nhay, uon, song_, vung_ in CA:
    for x, z, rx, rz in vung_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .3) * math.cos(a), z + (rz + .3) * math.sin(a))
            if tra_dv(*p_) < .3: print('CA CHUI DAT', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = {kd}{NL}shader_parameter/uon = {uon}{NL}shader_parameter/song = {song_}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co_}{NL}nhay = {float(nhay)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
DAP = [(x, z + .9, dict(da_to=1.5, da_dung=1.3, da_vua=1.0, da_dung_nho=.8)[k]) for x, z, k in DA_NUOC[:12]]; N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot"){NL}cho_dap = {V3(DAP)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio")'); N_.append(f'[node name="GioBien" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
for i, (l_, toc, mh_) in enumerate(((5, .005, .22), (3, -.004, .32))): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_suong{i}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({l_}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {mh_}')
for ten, sr, x, y, z, w, h in (('MayTayBac', 'm_suong1', -42, -1.6, -34.0, 50, 4.6), ('MayXa', 'm_suong0', 6, -1.0, -46.0, 130, 5.4), ('MayDongBac', 'm_suong1', 46, -1.8, -27.0, 40, 4.0)):      # may thap om chan dao
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w}, {h})'); rx = math.radians(-33); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D(1, 0, 0, 0, {math.cos(rx):.4f}, {math.sin(rx):.4f}, 0, {-math.sin(rx):.4f}, {math.cos(rx):.4f}, {x}, {y}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
# ---- do choi gio: chong chong, bia giay ----
N_.append(f'[node name="DoGio" type="Node3D" parent="."]{NL}script = ExtResource("s_cc")')
for i, (x, z) in enumerate(CC_XZ): N_.append(f'[node name="Cc{i}" type="MeshInstance3D" parent="DoGio"]{NL}position = Vector3({x:g}, 3.62, {z + .16:g}){NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mv_chong_chong")')
for i, (x, z, q_) in enumerate(BIA_XZ): N_.append(f'[node name="Bia{i}" type="MeshInstance3D" parent="DoGio"]{NL}position = Vector3({x:g}, {Y_BIA:.3f}, {z:g}){NL}rotation_degrees = Vector3(0, {q_:g}, 0){NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mv_bia_giay")')
# ---- nguoi ----
def RG(v, n_, them=''): return f'rieng = {v}\nhuong_dung = "xuong"\nnhip = {n_}' + them
def DUNG(h, t=''): return f'rieng = 0.0\nhuong_dung = "{h}"' + t
def CAP(h, ck, n_=9.0, xa=''): return f'huong_dung = "{h}"\nnhip = {float(n_)}\nchu_ky = {float(ck)}' + xa
def v_(x, z, y=None): return (round(float(x), 2), cao_d(x, z) if y is None else round(y, 2), round(float(z), 2))
def NGOI_(h, v=.3, n_=6.0, xa=.6): return f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}\nxa_them = {xa}' + ('\nlat_rieng = true' if h == 'phai' else '')
CT = (11.8, -16.2); g8 = -8.; NEM = (17.4, 3.4)
NGUOI = [('VdGiuSoNo', 'so_no', v_(*D_(0, -2.75)), RG(.5, 5.0, '\nxa_them = 1.6')), ('VdKhachVay', 'ban_nam', v_(*D_(-.9, .9)), DUNG('len')),
         ('VdThoThuyen', 'tho_thuyen', v_(*toi_(TD, TDG, 4.1, -1.0)), CAP('trai', 2.0, 7.0)), ('VdPhuTho', 'thuy_thu', v_(-22.6, .0), RG(.45, 6.0)),
         ('VdMuaQuatA', 'de_tu_quat', v_(-3.4, -5.6), CAP('trai', 3.0, 6.0)), ('VdMuaQuatB', 'de_tu_quat', v_(.6, -5.6), CAP('trai', 3.0, 6.0)), ('VdMuaQuatC', 'de_tu_quat', v_(-1.4, -2.6), CAP('trai', 3.0, 6.0)), ('VdSuTy', 'de_tu_thuy', v_(-7.2, -4.4), RG(.35, 6.0)),
         ('VdNemQuat', 'de_tu_quat_nu', v_(*NEM), CAP('trai', 5.0, 3.0)), ('VdBeChongChong', 'tre_con', v_(19.0, -.8), DUNG('phai', '\nco = 0.78')),
         ('VdKhachTraA', 'tieu_thu_ngoi_tay', v_(*toi_(CT, g8, 1.9, .0)), NGOI_('trai')), ('VdKhachTraB', 'ban_nam_ngoi_tay', v_(*toi_(CT, g8, -1.9, .0)), NGOI_('phai', .25)),
         ('VdLaiDo', 'lao_cheo', v_(38.8, -9.6), RG(.45, 5.0)), ('VdBaLaoCho', 'ba_gia', v_(24.6, -9.4), DUNG('xuong')), ('VdGacBacNam', 'de_tu_thuy', v_(20.2, 11.8), RG(.3, 6.0)),
         ('VdPhuGanh', 'phu_ganh', [(31.0 + 5.4, -7.4, 3, 'phai'), (29.0, -8.4, 0, ''), (20.0, -7.2, 0, ''), (12.2, -.8, 0, ''), (-4.6, .6, 0, ''), (-13.0, -1.4, 0, ''), (-21.6, -1.6, 4, 'trai'), (-13.0, -.6, 0, ''), (-4.6, 1.4, 0, ''), (12.4, .2, 0, ''), (20.4, -6.6, 0, ''), (29.0, -8.0, 0, '')], 'toc = 1.2'),
         ('VdDiTuan', 'de_tu_quat', [(5.4, 13.2, 2, 'xuong'), (15.0, 12.4, 0, ''), (16.4, 8.6, 2, 'phai'), (10.6, 6.6, 0, ''), (-2.6, 6.4, 3, 'trai'), (4.9, 7.4, 0, '')], 'toc = 1.15')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
def cham(x, z, le=.42):
    """diem (x, z) co vuong hop va cham nao khong"""
    o_ = []
    for w, d, cx, cz, q_ in RANH + [(hv[0], hv[1], x_, z_, q_) for k, x_, y_, z_, q_ in P for hv in HV.get(k, [])]:
        dx, dz = x - cx, z - cz; c_, s__ = math.cos(math.radians(q_)), math.sin(math.radians(q_)); u, v = dx * c_ - dz * s__, dx * s__ + dz * c_
        if abs(u) < w / 2 + le and abs(v) < d / 2 + le: o_.append((round(cx, 1), round(cz, 1)))
    return o_
for ten, a_, cho, them in NGUOI:
    ds = [(cho[0], cho[2])] if isinstance(cho, tuple) else [d[:2] for d in cho]
    if not isinstance(cho, tuple): ds = [tuple(np.array(p) + (np.array(q) - p) * t) for p, q in zip(ds, ds[1:] + ds[:1]) for t in np.linspace(0, 1, 24)]
    v_x = {str(cham(*p, .3)) for p in ds if cham(*p, .3)}
    if v_x: print('VUONG', ten, v_x)
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="VdNguoiNguVong" type="Node3D" parent="."]{NL}position = Vector3({VONG_P[0]:g}, {VONG_P[1]:g}, {VONG_P[2]:g}){NL}script = ExtResource("s_vong")'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="VdNguoiNguVong"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mv_vong")')
N_.append(f'[node name="QuatBay" type="Node3D" parent="."]{NL}position = Vector3({NEM[0] - .9:g}, 1.5, {NEM[1] + .05:g}){NL}script = ExtResource("s_quat"){NL}luoi = ExtResource("mv_quat_bay"){NL}chat = SubResource("mat_cc"){NL}chu_ky = 5.0{NL}nhip = 3.0')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Bến này không ai hỏi giấy thông hành. Họ chỉ hỏi khách có say sóng không."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 36.2, -10.75, 3.0, .7, 'toi = "res://canh/thuy/ben_cang/ben_cang.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, 2.2)\nhuong_vao = "xuong"'), ('XoayNuoc', 36.2, -6.2, 3.0, .6, 'khoa = "Thuyền ra Xoáy Nước chờ gió đổi chiều mới đi."', 'vao = Vector3(0, 0, -2.2)\nhuong_vao = "len"'),
                                  ('Nam', 26.2, 32.3, 12.0, 1.2, 'khoa = "Đường xuống Làng chài Vân Đảo chưa mở."', 'vao = Vector3(0, 0, -3)\nhuong_vao = "len"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 9, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-28.6, 1.6, -9.0), (30.0, 1.4, 2.4), (15.6, 1.4, 14.8), (3.0, 1.4, -20.2)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.70, 0.86, 0.94, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
for k_ in ('dao_a', 'dao_b'): sua(f'mesh = ExtResource("m_{k_}")', f'cast_shadow = 0{NL}mesh = ExtResource("m_{k_}")', -1)
i_ = c.index('script = ExtResource("', c.index('type="Camera3D"')); j_ = c.index('\n', i_); c = c[:j_] + '\nvung_lui = Rect2(-32, -30, 27, 17)\nlui_them = 1.4' + c[j_:]      # len go thi may quay lui ra cho thay tron mai quat
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
if '--so-do' in sys.argv:                                                                # so do kiem: va cham, nguoi, mat cao thap
    im = Image.open(OUT + 'nen_phu.png').convert('RGB').resize((round(W0 * 14), round(D0 * 14))); d_ = ImageDraw.Draw(im, 'RGBA'); q_x = lambda x, z: ((x + W0 / 2) * 14, (z + D0 / 2) * 14); d_.polygon([q_x(*p) for p in DG_CAT], outline=(0, 0, 255), fill=(0, 0, 255, 30))
    for w, d, cx, cz, g in RANH + [(hv[0], hv[1], x_, z_, q_) for k, x_, y_, z_, q_ in P for hv in HV.get(k, [])]: d_.polygon([q_x(*toi_((cx, cz), g, u * w / 2, v * d / 2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=(255, 0, 0, 110))
    for ten, a_, cho, _ in NGUOI:
        for p in ([(cho[0], cho[2])] if isinstance(cho, tuple) else [d[:2] for d in cho]): X, Y = q_x(*p); d_.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(255, 255, 0)); d_.text((X + 7, Y - 5), ten[2:], fill=(0, 0, 0))
    im.save(sys.argv[sys.argv.index('--so-do') + 1])
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI) + 1, 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
