"""Ban do Thuy 03 - Thuy Do: Pho Kenh (anh chot gen_ai/ban_do/thuy/y_tuong/pho_kenh_chot.png,
   bo cuc user duyet 21/12/2026: gen_ai/ban_do/thuy/pho_kenh/ban_phac_bo_cuc.png). Do nghe: tools/thuy_chung.py.
   py -X utf8 tools/thuy_pho_kenh.py <thu-muc-project>   ->  canh/thuy/pho_kenh/
   Ho tron giua pho, kenh cong vao tu tay bac, ra o phia dong. Bo ke uon theo duong vien nuoc (tinh tu ban do khoang cach).
   Nuoc ngot: sen, ca chep, vit, chuon chuon; khong ca bien, khong mong bien, song nho.
   Dung xong nuong lai bong soi nuoc: tools/_nuong_phan_chieu.gd."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI8 = G + '/gen_ai/ban_do/thuy/pho_kenh/ai/'; a8 = lambda k: anh(k, AI8); AI7 = G + '/gen_ai/ban_do/thuy/dai_tuyen_nguoi/ai/'; a7 = lambda k: anh(k, AI7)
OUT = G + '/canh/thuy/pho_kenh/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/pho_kenh/'
rng = np.random.default_rng(703); moc_chung.rng = rng
W0, D0 = 128., 104.; NUOC = -1.5; HA, HB, HZ = 21., 12., 1.                          # ho: nua truc dong tay, bac nam, tam z
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
el = lambda g, k=0.: ((HA + k) * math.cos(math.radians(g)), HZ + (HB + k) * math.sin(math.radians(g)))
def duong(q, n=30):                                                                 # duong cong Catmull qua cac diem
    q = [q[0]] + q + [q[-1]]; o = []
    for i in range(1, len(q) - 2):
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * q[i][k] + (q[i + 1][k] - q[i - 1][k]) * t + (2 * q[i - 1][k] - 5 * q[i][k] + 4 * q[i + 1][k] - q[i + 2][k]) * t * t + (3 * q[i][k] - q[i - 1][k] - 3 * q[i + 1][k] + q[i + 2][k]) * t ** 3) for k in (0, 1)))
    return np.array(o + [q[-1]])
TAY = duong([(-14, 0), (-22, -5), (-26.6, -15), (-31, -23), (-46, -27), (-74, -29)]); DONG_ = duong([(14, 2), (21, 3), (28, 4), (46, 6), (74, 8)])

# ======================== vien nuoc: ban do khoang cach -> duong vien ========================
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS - W0 / 2, (by + .5) * BS - D0 / 2
def cach(q):
    o = np.full((bh, bw), 1e9)
    for x, z in q: o = np.minimum(o, (bx - x) ** 2 + (bz - z) ** 2)
    return np.sqrt(o)
def edt(m): return (nd.distance_transform_edt(~m) - nd.distance_transform_edt(m)) * BS
_n = ((bx / HA) ** 2 + ((bz - HZ) / HB) ** 2 < 1) | (cach(TAY) < 4.1) | (cach(DONG_) < 3.9)
_d = edt(_n); _d = nd.gaussian_filter(_d, 5.5, mode='nearest')                       # bo tron hai goc kenh gap ho
DN = edt(_d < 0); DN = nd.gaussian_filter(DN, 1.2, mode='nearest')                   # cach mep nuoc: am = duoi nuoc
DX, DZ = 5.6, 5.0; dao_ = (bx / DX) ** 2 + (bz / DZ) ** 2 < 1
def lay(a, x, z): return float(nd.map_coordinates(a, [[(z + D0 / 2) / BS - .5], [(x + W0 / 2) / BS - .5]], order=1, mode='nearest')[0])
def vien(a, buoc=.5):
    """duong muc 0 cua a (am = trong), moi duong la day diem cach deu, di sao cho phia am nam ben phai phap tuyen (-uz, ux)"""
    s = a < 0; doan = {}
    E = lambda i0, j0, i1, j1: (lambda t: (round((j0 + (j1 - j0) * t + .5) * BS - W0 / 2, 4), round((i0 + (i1 - i0) * t + .5) * BS - D0 / 2, 4)))(a[i0, j0] / (a[i0, j0] - a[i1, j1]))
    for i, j in zip(*np.nonzero((s[:-1, :-1] + s[1:, :-1] * 1 + s[:-1, 1:] + s[1:, 1:]) % 4)):
        c_ = [s[i, j], s[i, j + 1], s[i + 1, j + 1], s[i + 1, j]]; K = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; ra, vao = [], []
        for k in range(4):
            p, q = K[k], K[(k + 1) % 4]
            if c_[k] != c_[(k + 1) % 4]: (ra if c_[k] else vao).append(E(*min(p, q), *max(p, q)))
        for p, q in zip(ra, vao): doan[p] = q
    o = []
    while doan:
        dau = set(doan) - set(doan.values()); p = min(dau) if dau else next(iter(doan)); ch = [p]
        while p in doan: p = doan.pop(p); ch.append(p)
        o.append(np.array(ch))
    ra_ = []
    for ch in o:
        L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(ch, axis=0).T))))
        if L[-1] < 3: continue
        kin = np.hypot(*(ch[0] - ch[-1])) < .3; n = max(4, round(L[-1] / buoc)); t = np.linspace(0, L[-1], n + 1); q = np.stack([np.interp(t, L, ch[:, k]) for k in (0, 1)], 1)
        q = nd.gaussian_filter1d(q[:-1] if kin else q, 1.4, axis=0, mode='wrap' if kin else 'nearest'); q = np.concatenate([q, q[:1]]) if kin else q; ra_.append(q)
    return ra_
class Duong:
    """duong vien: s = chieu dai chay doc; phap tuyen (-uz, ux) nhin ra phia 'am'"""
    def __init__(s, q, a=None):
        s.q = np.array(q); s.s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(s.q, axis=0).T)))); s.L = s.s[-1]
        if a is not None:
            k = len(s.q) // 2; p, n = s.tai(s.s[k])[:2]
            if lay(a, *(p + n * .6)) > 0: s.q = s.q[::-1].copy(); s.s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(s.q, axis=0).T))))
    def tai(s, t):
        p = np.array([np.interp(t, s.s, s.q[:, k]) for k in (0, 1)]); a, b = [np.array([np.interp(np.clip(t + e, 0, s.s[-1]), s.s, s.q[:, k]) for k in (0, 1)]) for e in (-.45, .45)]; u = (b - a) / (np.hypot(*(b - a)) + 1e-9); return p, np.array((-u[1], u[0])), u
    def gan(s, x, z): d = np.hypot(s.q[:, 0] - x, s.q[:, 1] - z); return s.s[d.argmin()], d.min()
    def uon(s, m, i0, s0):
        nho = {}
        for i in range(i0, len(m.v)):
            x, y, z = m.v[i]; k = round(float(x), 3); t = nho.get(k)
            if t is None: t = nho[k] = s.tai(s0 + x)
            p, n, u = t; m.v[i] = np.array((p[0] + n[0] * z, y, p[1] + n[1] * z)); a = m.n[i]; m.n[i] = (a[0] * u[0] + a[2] * n[0], a[1], a[0] * u[1] + a[2] * n[1])
BO = [Duong(q, DN) for q in vien(DN)]; print('bo nuoc', [round(b.L, 1) for b in BO])
BAC, NAM = sorted(BO, key=lambda b: b.q[:, 1].mean())[:2]
def ven(x, z, ra=0.):
    """diem tren bo gan (x, z) nhat, lui ra phia nuoc 'ra' -> (x, z, goc nhin ra nuoc, goc doc bo)"""
    b = min(BO, key=lambda b: b.gan(x, z)[1]); p, n, u = b.tai(b.gan(x, z)[0]); p = p + n * ra; return (p[0], p[1], math.degrees(math.atan2(n[0], n[1])), math.degrees(math.atan2(u[0], u[1])))

# ---- cau, bac nuoc ----
CAU = dict(tay=(-26.9, -15., 14.8, 6.2, 2.3, 0), dong=(28., 4.0, 13.4, 6.2, 2.4, 90))     # tam, dai, rong, cao, goc
CNX, CNZ0, CNZ1 = 1.75, 4.2, 13.7                                                        # cau nho ra dao
def trong_cau(x, z, t=0.): return any(abs(x - cx) < (L if g == 0 else w) / 2 + t and abs(z - cz) < (w if g == 0 else L) / 2 + t for cx, cz, L, w, h, g in CAU.values())
BNC, BNL, BNS, BNT = 1.25, 1.3, 2.7, 1.15                                                # bac nuoc: cao, lui vao bo, dai doc, tham duoi
BAC_N = [(*ven(-11., -9.2)[:3], 4.6), (*ven(14.0, -7.9)[:3], 4.2), (*ven(-16.4, 8.6)[:3], 4.2)]
def ve_bac(b, x, z): g = math.radians(b[2]); dx, dz = x - b[0], z - b[1]; return dx * math.cos(g) - dz * math.sin(g), dx * math.sin(g) + dz * math.cos(g)      # the gioi -> dia phuong (x doc bo, z ra nuoc)
def tu_bac(b, x, z): g = math.radians(b[2]); return (b[0] + x * math.cos(g) + z * math.sin(g), b[1] - x * math.sin(g) + z * math.cos(g))
def trong_bac(x, z, t=0.):
    for b in BAC_N:
        u, w = ve_bac(b, x, z)
        if abs(u) < b[3] / 2 + t and -BNL < w < 3: return True
    return False

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_))
to_ra = lambda a: nd.map_coordinates(a.astype(np.float32), [(yy + .5) * U / BS - .5, (xx + .5) * U / BS - .5], order=1, mode='nearest')
def da_giac(q): im = Image.new('1', (bw, bh)); ImageDraw.Draw(im).polygon([((x + W0 / 2) / BS, (z + D0 / 2) / BS) for x, z in q], fill=1); return np.array(im)
cn = lambda x0, x1, z0, z1: (bx > x0) & (bx < x1) & (bz > z0) & (bz < z1)
NHA = dict(den=(-12.2, -22.6, 11.6, 6.4, 0), tra=(12.4, -22.6, 11.6, 6.4, 0), thuoc=(28.4, -19.6, 10.4, 6., -34))      # tam, rong, sau, goc
def T_(k, x, z): xc, zc, w, d, g = NHA[k]; c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); return (xc + x * c_ + z * s_, zc - x * s_ + z * c_)
E_HO = np.hypot(bx / HA, (bz - HZ) / HB); vong_ = edt(E_HO < 1)
lat_ = cn(-99, 99, -18.4, -10.2) | cn(-3.7, 3.7, -99, -12) | cn(-3.7, 3.7, 12, 99) | ((vong_ < 7.) & (bz > -14)) | cn(19, 99, -14, 0) | da_giac([(19, 9), (34.4, 8), (34.4, 13.8), (30, 15.4), (24, 16.8), (17, 18.4), (9, 18.6)]) | da_giac([(-99, -18.4), (-99, -10.2), (-38, -9.8), (-27.5, 5.6), (-20, 13.4), (-14, 8), (-18, -18)])
for k, (xc, zc, w, d, g) in NHA.items(): e = .5; lat_ |= da_giac([T_(k, -w / 2 - e, -d / 2 - .3), T_(k, w / 2 + e, -d / 2 - .3), T_(k, w / 2 + e, d / 2 + 3.4), T_(k, -w / 2 - e, d / 2 + 3.4)])
DP = edt(lat_ | (DN < .2)); DP = nd.gaussian_filter(DP, 4.5, mode='nearest')                # am = duong da, vuon = duong
dn, dp = to_ra(DN), to_ra(DP); m_da = dn > 0; DAO_E = np.hypot(XX / DX, ZZ / DZ); m_dao = DAO_E < 1; da_ = m_da & (dp < 0)
n1, n2 = N(6), N(2); L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .42
def lat_so2(u, v, mau, k=1.): i, j = np.floor(v).astype(int), np.floor(u).astype(int); r_ = np.random.default_rng(5).uniform(-.045, .045, (211, 197)); return np.array(mau) * (1 + (L_[i % L_.shape[0], j % L_.shape[1]] - 1) * k + r_[(i // 21) % 211, (j // 36) % 197] + .03 * np.round(n1 * 1.4) / 1.4 + .016 * np.round(n2))[..., None]
san = lat_so2(xx, yy, (206., 193, 174))
GH = np.arctan2((ZZ - HZ) / HB, XX / HA); VH = to_ra(vong_); s_ = (VH < 6.7) & (ZZ > -8.6) & m_da; VC_ = lat_so2(GH * 21. / U, VH / U + 20, (208., 195, 176)); san[s_] = VC_[s_]      # duong vong quanh ho: lat theo cung
VC_ = lat_so2(np.arctan2(ZZ / DZ, XX / DX) * 4.4 / U, DAO_E * 5.3 / U, (212., 200, 182)); san[m_dao] = VC_[m_dao]; del VC_
LN = da(H_, W_, .5); LN = lum(LN); LN = np.clip(LN / np.median(LN), .5, 1.2); LN = np.array((214., 203, 185)) * (1 + (LN - 1) * .45 + .03 * np.round(n1 * 1.4) / 1.4)[..., None]; s_ = (np.abs(XX) < 2.9) & ((ZZ < -10.6) | (ZZ > 14.4)); san[s_] = LN[s_]; del LN
def vach(d, mau, w): s_ = np.abs(d) < w; b_ = 1 - .24 * (np.abs(np.abs(d[s_]) - w) < .05); return s_, np.array(mau) * b_[:, None]
xa_cau = ~((np.abs(XX) < 3.2) & ((ZZ < -10.6) | (ZZ > 14.4)))
for d, dk in ((np.abs(XX) - 3.1, da_ & ((ZZ < -10.6) | (ZZ > 14.4))), (dn - 1.05, da_ & xa_cau), (VH - 6.1, da_ & xa_cau & (ZZ > -7)), (dp + .32, m_da), (DAO_E * 5.3 - 4.3, m_dao), (ZZ + 18.0, da_ & (dp < -.3) & (np.abs(XX) < 60) & xa_cau & (np.abs(XX) > 3.2))):
    s_, m_ = vach(np.where(dk, d, 9.), (224., 216, 200), .26); san[s_] = m_
HH = a6('huy_hieu')
def dat_huy_hieu(x, z, R):
    w = round(2 * R / U); a = np.array(toi(HH.resize((w, w), Image.LANCZOS), (1.26, 1.21, 1.12), .1)).astype(float); X, Y = px(x - R, z - R); al = (a[..., 3:] > 120) * .8; san[Y:Y + w, X:X + w] = san[Y:Y + w, X:X + w] * (1 - al) + a[..., :3] * al
for z in (-33, -24.6, -14.4, 17.4, 25.6, 36): dat_huy_hieu(0, z, 2.2)
CO_ = co(H_, W_) * np.array([1.10, 1.28, 1.02]); s_ = m_da & (dp >= 0); san[s_] = CO_[s_]; s_ = s_ & (dp < .5); san[s_] *= (.74 + .26 * dp[s_] / .5)[:, None]
# bong chan nha, gan mep
VC = np.zeros((bh, bw), bool)
for k, (xc, zc, w, d, g) in NHA.items(): VC |= da_giac([T_(k, -w / 2 - .6, -d / 2), T_(k, w / 2 + .6, -d / 2), T_(k, w / 2 + .6, d / 2 + 1.5), T_(k, -w / 2 - .6, d / 2 + 1.5)])
san *= (1 - .36 * np.exp(-np.maximum(0, to_ra(edt(VC))) / .8))[..., None]
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.85
for nguong, he in ((0, .90), (.5, .93)): san[(q > nguong) & da_] *= he
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214), (170, 190, 84)) for h, w in ((2, 2), (2, 3), (3, 2))]
def rai(n, f, la=False):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and m_da[Y, X]: nen.paste(CANH_[(6 if la else 0) + (rng.integers(3) if la else rng.integers(6))], (X, Y))
CAY = [(-21.2, -27.2, 'cay_hong_to'), (21.6, -27.6, 'lieu_to'), (-39.6, -19.8, 'lieu'), (38.4, -18.4, 'lieu_to'), (-5.2, -28.4, 'cay_hong'), (-42.6, 1.0, 'lieu_to'), (-36.2, 5.6, 'cay_hong_to'), (37.6, 16.2, 'cay_hong'), (5.4, -29.6, 'cay_hong'), (45.6, -19, 'cay_hong_to'), (-28.6, 14.4, 'lieu'), (-50, -15.6, 'cay_hong_to')]
for x, z, k in CAY:
    rai(110, lambda: (x + rng.normal(0, 3.4), z + 1.4 + rng.normal(0, 2.2)), 'lieu' in k)
al = (m_da | m_dao)
for b in BAC_N: u, w = ve_bac(b, XX, ZZ) if False else (lambda g, dx, dz: (dx * math.cos(g) - dz * math.sin(g), dx * math.sin(g) + dz * math.cos(g)))(math.radians(b[2]), XX - b[0], ZZ - b[1]); al &= ~((np.abs(u) < b[3] / 2) & (w > -BNL) & (w < 4))
_a = np.array(nen); _a[..., 3] = np.where(al, 255, 0); Image.fromarray(_a).save(OUT + 'nen.png'); del CO_, san, _a

# ======================== bo ke, lan can, va cham ========================
RANH, TRU, DINH_TRU = [], [], []; mk, ml, mb = M(at), M(at), M(at)
def ranh(a_, b_, day=.9): d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, day, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))
DAO_D = Duong([(DX * math.cos(t), DZ * math.sin(t)) for t in np.linspace(math.pi / 2, -1.5 * math.pi, 73)])
MAT_DA = gach(400, 18, (206., 196, 180), 18, 38, 5); KE2 = toi(KE, (1.10, 1.06, 1.0))
def khoang(L, ok, dt=.1):
    t = np.arange(0, L, dt) + dt / 2; f = np.flatnonzero(np.diff(np.concatenate(([0], np.array([ok(x) for x in t], int), [0])))); return [(a * dt, min(L, b * dt)) for a, b in zip(f[::2], f[1::2])]
def trong_nho(x, z, t=0.): return abs(x) < CNX + t and CNZ0 - .4 < z < CNZ1 + .4
XT, ZT = 43., 46.                                                                        # ngoai khung nay khong can lan can, va cham
for b in BO + [DAO_D]:
    la_dao = b is DAO_D; n = round(b.L / 1.5); X = np.linspace(0, b.L, n + 1)
    for j, (u, w) in enumerate(zip(X, X[1:])):
        c_ = b.tai((u + w) / 2)[0]
        if abs(c_[0]) > 62 or trong_bac(*c_, .1): continue
        i0 = len(mk.v); h = (w - u) / 2; hop6(mk, -h + .012, h - .012, -.16, (.26 if la_dao else .10) + .015 * (j % 3), .14, -.42, (DAB, DAN_, DAB)[j % 3]); t = KE2.crop((36 * (j % 8), 0, 36 * (j % 8) + 37, 64)); _qa(mk, t, (-h, -64 * U * DOC, 0), (h, -64 * U * DOC, 0), (h, 0, 0), (-h, 0, 0), (0, 0, 1)); chia_x(mk, i0, .8); b.uon(mk, i0, (u + w) / 2)
    mo = lambda x, t=0.: (lambda p: not (trong_bac(*p, t) or trong_nho(*p, t) or trong_cau(*p, t - .35) or abs(p[0]) > 60))(b.tai(x)[0])
    for u, w in khoang(b.L, lambda x: mo(x, .12)):
        if not la_dao and w - u > .8:
            k = max(1, round((w - u) / 7.5))
            for j in range(k):                                                           # lan can: tung quang ngan roi uon
                a_, b_ = u + (w - u) * j / k, u + (w - u) * (j + 1) / k
                if min(abs(b.tai(a_)[0][0]), abs(b.tai(b_)[0][0])) > 56: continue
                i0 = len(ml.v); h = (b_ - a_) / 2; lan_can(ml, (-h, -.28), (h, -.28), 'x'); chia_x(ml, i0, .8); b.uon(ml, i0, (a_ + b_) / 2); nn = max(1, round(2 * h / 2.5)); DINH_TRU += [tuple(b.tai(a_ + 2 * h * e / nn)[0] - b.tai(a_ + 2 * h * e / nn)[1] * .28) for e in range(nn + 1)]
        if la_dao and w - u > .8:
            n = round((w - u) / 1.5)
            for j in range(n + 1):                                                       # dao: coc da thap noi day thung
                p, nn, _ = b.tai(min(b.L - .01, u + (w - u) * j / n)); p = p - nn * .24; hop6(ml, p[0] - .15, p[0] + .15, .2, .82, p[1] + .15, p[1] - .15, DAB); hop6(ml, p[0] - .2, p[0] + .2, .82, .94, p[1] + .2, p[1] - .2, DAN_)
                if j: day_vong(ml, (*cu, .74)[0:1] + (.74,) + (cu[1],), (p[0], .74, p[1]), .16, .05)
                cu = p
        k = max(1, round((w - u) / 1.7))
        for j in range(k):
            a_, b_ = [b.tai(u + (w - u) * e / k) for e in (j, j + 1)]; a_, b_ = a_[0] - a_[1] * .3, b_[0] - b_[1] * .3
            if min(abs(a_[0]), abs(b_[0])) < XT: ranh(a_, b_)
MH['bo_ke'], MH['lan_can'] = mk, ml
# bo da thap quanh vuon: chan o mep duong da
DP2 = np.where(DN < 1.2, -5., DP); VU = [Duong(q, DP2) for q in vien(DP2)]; mv = M(at)
for b in VU:
    n = max(1, round(b.L / 1.3)); X = np.linspace(0, b.L, n + 1)
    for j, (u, w) in enumerate(zip(X, X[1:])):
        c_ = b.tai((u + w) / 2)[0]
        if abs(c_[0]) > 60 or trong_cau(*c_, .3) or lay(DN, *c_) < 1.5: continue
        i0 = len(mv.v); h = (w - u) / 2; hop6(mv, -h + .02, h - .02, -.05, .34 + .02 * (j % 3), .0, -.36, (DAN_, DAB, DAN_)[j % 3]); chia_x(mv, i0, .7); b.uon(mv, i0, (u + w) / 2)
    k = max(1, round(b.L / 2.2))
    for j in range(k):
        a_, b_ = [b.tai(b.L * e / k)[0] for e in (j, j + 1)]
        if min(abs(a_[0]), abs(b_[0])) < XT and max(a_[1], b_[1]) > -38 and not trong_cau(*((a_ + b_) / 2), -.2): ranh(a_, b_, .6)
MH['bo_vuon'] = mv

# ======================== cau vom da, cau nho, bac xuong nuoc ========================
GD = gach(400, 60, (200., 190, 174), 15, 30, 8); GD_T = toi(GD, (.52, .52, .58)); LD = so_ra(da(153, 307, .5)); LD = toi(LD, (1.24, 1.2, 1.12), .25)
def cau_vom(k, L, w, h, a):
    m = M(at); y = lambda x: max(0., h * (1 - (2 * x / L) ** 2)); R = h - .55 - (NUOC - .6); duoi = lambda x: NUOC - .6 + R * math.sqrt(max(0, 1 - (x / a) ** 2)) if abs(x) < a else -3.2; X = np.linspace(-L / 2, L / 2, 41)
    for j, (u, v) in enumerate(zip(X, X[1:])):
        yu, yv = y(u) + .03, y(v) + .03; t = LD.crop((int(j * 14) % 280, 0, int(j * 14) % 280 + 20, 140)); _qa(m, t, (u, yu, w / 2), (v, yv, w / 2), (v, yv, -w / 2), (u, yu, -w / 2), (0, 1, 0))
        if j % 2 == 0: hop6(m, u - .03, u + .05, yu - .1, yu + .045, w / 2 - .5, -w / 2 + .5, DAM_)                                   # go bac chong tron
        for e in (1, -1):
            A, B = ((u, yu), (v, yv)) if e > 0 else ((v, yv), (u, yu)); t = GD.crop(((j * 9) % 360, 0, (j * 9) % 360 + 12, 60)); _qa(m, t, (A[0], duoi(A[0]), e * w / 2), (B[0], duoi(B[0]), e * w / 2), (B[0], B[1], e * w / 2), (A[0], A[1], e * w / 2), (0, 0, e))
            _qa(m, lat2(DAN_, 12, 8), (A[0], A[1] - .34, e * (w / 2 + .1)), (B[0], B[1] - .34, e * (w / 2 + .1)), (B[0], B[1] + .06, e * (w / 2 + .1)), (A[0], A[1] + .06, e * (w / 2 + .1)), (0, 0, e)); _qa(m, lat2(DAN_, 12, 8), (u, yu + .06, e * (w / 2 + .1)) if e > 0 else (v, yv + .06, -w / 2 - .1), (v, yv + .06, w / 2 + .1) if e > 0 else (u, yu + .06, -w / 2 - .1), (v, yv + .06, w / 2 - .5) if e > 0 else (u, yu + .06, -w / 2 + .5), (u, yu + .06, w / 2 - .5) if e > 0 else (v, yv + .06, -w / 2 + .5), (0, 1, 0))
        if abs(u) < a and abs(v) < a: _qa(m, GD_T.crop((0, 0, 14, 60)), (v, duoi(v), w / 2), (u, duoi(u), w / 2), (u, duoi(u), -w / 2), (v, duoi(v), -w / 2), (0, -1, 0))
    for e in (1, -1):                                                                    # vong da cuon, tru cuon chim xuong nuoc
        n = 17
        for j in range(n):
            t0, t1 = [math.pi * q_ / n for q_ in (j, j + 1)]; P = [(-(a + o_) * math.cos(t), NUOC - .6 + (R + o_) * math.sin(t)) for t, o_ in ((t0, 0), (t1, 0), (t1, .42), (t0, .42))]
            if e < 0: P = [P[1], P[0], P[3], P[2]]
            _qa(m, toi((DAB, DAN_)[j % 2], (1.04, 1.02, .98)).crop((4, 4, 20, 16)), *[(x_, y_, e * (w / 2 + .07)) for x_, y_ in P], (0, 0, e))
        i0 = len(m.v); lan_can(m, (-L / 2 + .2, e * (w / 2 - .24)), (L / 2 - .2, e * (w / 2 - .24)), 'x'); chia_x(m, i0, .5); m.v[i0:] = [np.array((p[0], p[1] + y(p[0]), p[2])) for p in m.v[i0:]]
    MH[k] = m
for k, (cx, cz, L, w, h, g) in CAU.items():
    cau_vom('cau_' + k, L, w, h, 4.5 if k == 'tay' else 4.1)
    for e in (1, -1): q = (lambda x, z: (cx + x, cz + z)) if g == 0 else (lambda x, z: (cx + z, cz - x)); ranh(q(-L / 2 - .1, e * (w / 2 - .24)), q(L / 2 + .1, e * (w / 2 - .24)), .7)
m = M(at)                                                                                # cau nho phang ra dao
for j, z in enumerate(np.arange(CNZ0, CNZ1 - .01, .95)): hop6(m, -CNX, CNX, -.34, .03 + .012 * (j % 2), min(CNZ1, z + .93), z, GD.crop((0, 0, 120, 9)), LD.crop((20 * (j % 8), 0, 20 * (j % 8) + 84, 24)))
for z in (5.6, 8.9, 12.2):
    for x in (-1.2, 1.2): hop6(m, x - .3, x + .3, -3.2, -.34, z + .3, z - .3, GD.crop((0, 0, 20, 60)))
    hop6(m, -1.7, 1.7, -.66, -.34, z + .36, z - .36, DAB)
for x in (-CNX + .2, CNX - .2): lan_can(m, (x, CNZ0 + .9), (x, CNZ1 - .5), 'z'); ranh((x, CNZ0 - .2), (x, CNZ1 + .3), .5)
MH['cau_nho'] = m
def bac_nuoc(k, w):
    """bac da ha dan xuong mat nuoc; z duong = phia nuoc"""
    m = M(at); n = 6; d = BNS / n; h = BNC / n; hop6(m, -w / 2, w / 2, -h - .1, .03, -BNL + .02, -BNL - .3, DAN_)
    for i in range(n):
        z = -BNL + i * d; hop6(m, -w / 2, w / 2, -3.2, -(i + 1) * h + .02, z + d + .02, z, GD.crop((0, 0, 150, 60)), toi(LD, (1.02, 1.0, .98)).crop((30 * i, 10, 30 * i + 110, 22))); hop6(m, -w / 2, w / 2, -(i + 1) * h - .02, -(i + 1) * h + .05, z + d + .06, z + d - .08, DAN_)
    z1 = -BNL + BNS; hop6(m, -w / 2, w / 2, -3.2, -BNC + .02, z1 + BNT, z1, GD.crop((0, 0, 150, 60)), toi(LD, (.96, .98, .98))); hop6(m, -w / 2 - .1, w / 2 + .1, -BNC - .1, -BNC + .06, z1 + BNT + .1, z1 + BNT - .25, DAN_)
    for e in (-1, 1):                                                                    # ma bac hai ben
        x0, x1 = sorted((e * (w / 2 - .02), e * (w / 2 + .34)))
        for i in range(n): z = -BNL + i * d; y_ = -(i + .5) * h + .52; hop6(m, x0, x1, -3.2, y_, z + d + .005, z, GD.crop((0, 0, 20, 60)), DAN_)
        hop6(m, x0 - .05, x1 + .05, -3.2, .34, -BNL + .18, -BNL - .34, DAB); hop6(m, x0 - .1, x1 + .1, .34, .48, -BNL + .24, -BNL - .4, DAN_); hop6(m, x0 - .04, x1 + .04, -3.2, -BNC + .62, z1 + .34, z1 - .1, DAB); hop6(m, x0 - .09, x1 + .09, -BNC + .62, -BNC + .74, z1 + .4, z1 - .16, DAN_)
    MH[k] = m
MATC = []
for i, b in enumerate(BAC_N):
    w = b[3]; bac_nuoc(f'bac_{i}', w); z1 = -BNL + BNS; T = lambda x, z: tu_bac(b, x, z)
    for e in (-1, 1): ranh(T(e * (w / 2 + .16), -BNL - .2), T(e * (w / 2 + .16), z1 + BNT), .4)
    ranh(T(-w / 2, z1 + BNT - .1), T(w / 2, z1 + BNT - .1), .4); A, B = T(0, -BNL), T(0, z1); MATC.append((f'Bac{i}', (A[0], 0, A[1]), (B[0], -BNC, B[1]), w - .05, 0, -BNC, [T(-w / 2, z1 - .01), T(w / 2, z1 - .01), T(w / 2, z1 + BNT), T(-w / 2, z1 + BNT)]))
for k, (cx, cz, L, w, h, g) in CAU.items(): A, B = ((cx - L / 2, 0, cz), (cx + L / 2, 0, cz)) if g == 0 else ((cx, 0, cz - L / 2), (cx, 0, cz + L / 2)); MATC.append(('Cau' + k.title(), A, B, w, -h, 0, []))
def cao_d(x, z):
    for k, (cx, cz, L, w, h, g) in CAU.items():
        u, v = (x - cx, z - cz) if g == 0 else (z - cz, x - cx)
        if abs(u) < L / 2 and abs(v) < w / 2: return round(h * (1 - (2 * u / L) ** 2), 2)
    for b in BAC_N:
        u, v = ve_bac(b, x, z)
        if abs(u) < b[3] / 2 and -BNL < v < 3: return round(-BNC * min(1, (v + BNL) / BNS), 2)
    return 0.

# ======================== nha ========================
TT = Image.open(AI8 + 'tuong_tiem.png').convert('RGBA'); CSH = TT.crop((16, 13, 104, 77)); KEH = TT.crop((132, 20, 226, 77)); KTH = tho('ke_thuoc', G + '/gen_ai/ban_do/moc/cho_thao_duoc/ai/'); TRT = TB.resize((120, 96), 0); TRT = toi(TRT, (1.06, 1.04, 1.0))
_s = Image.new('RGBA', (64, 60)); ImageDraw.Draw(_s).rectangle([0, 0, 63, 59], fill=(240, 244, 250, 255)); [ImageDraw.Draw(_s).rectangle([x, 0, x + 7, 59], fill=(74, 118, 196, 255)) for x in range(0, 64, 16)]; SOC = _s
DL_ = Image.open(AI8 + 'den_long.png').convert('RGBA'); DLG = [(lambda b: b.crop(b.getbbox()))(DL_.crop((64 * i, 80 * j, 64 * i + 64, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; print('den long', [d.size for d in DLG])
BH = a8('bon_hoa'); DQ = a8('do_quyen')
def mai_vai(m, x0, x1, y, z, ra=1.5, ha=.62, n=13):
    """mai hien vai soc lam trang, riem luon song"""
    i0 = len(m.v); w = (x1 - x0) / U; t = lat2(SOC, w, 60); P = np.zeros((4, n, 3)); uv = np.zeros((4, n, 2))
    for j, u in enumerate(np.linspace(0, 1, n)):
        for i, (zz, yy_) in enumerate(((ra, -ha - .34 - .10 * (j % 2)), (ra, -ha), (ra * .5, -ha * .42), (0, 0))): P[i, j] = (x0 + (x1 - x0) * u, y + yy_, z + zz); uv[i, j] = (min(w - 1, u * (w - 1)), (58, 50, 26, 2)[i])
    luoi(m, P, t, uv); luoi(m, P[:, ::-1], toi(t, (.7, .72, .8)), uv[:, ::-1]); vai_rung(m, i0, lambda p: .30 * max(0, (p[2] - z) / ra) ** 2 if p[1] < y - ha - .05 else 0)
    for x in (x0 + .06, x1 - .06): thanh(m, (x, y - ha - .02, z + ra - .02), (x, y - ha - .5, z + .05), .06, .06, GO_S)
    hop6(m, x0, x1, y - ha - .05, y - ha + .03, z + ra + .03, z + ra - .05, GO_X)
def bang_hieu(m, x, y, z, im, tl):
    hop6(m, x - 1.15, x + 1.15, y, y + .92, z + .08, z - .08, GO_D); hop6(m, x - 1.22, x + 1.22, y + .86, y + .98, z + .13, z - .1, DONG); hop6(m, x - 1.22, x + 1.22, y - .06, y + .06, z + .13, z - .1, DONG)
    for e in (-1, 1): hop6(m, x + e * 1.17 - .07, x + e * 1.17 + .07, y, y + .92, z + .13, z - .1, DONG); hop6(m, x + e * .8 - .02, x + e * .8 + .02, y + .98, y + 1.4, z + .02, z - .02, GO_S)
    for e in (-.72, 0, .72): dun_khoi(m, im, .04, x + e, y + .46 - im.height * U * DOC * tl / 2, z + .13, tl)
def tiem(k, loai, hw=3.9):
    xc, zc, w, d, g = NHA[k]; m = M(at); x0, x1, zf, zb = -w / 2, w / 2, d / 2, -d / 2; y0 = .46; yt = y0 + hw; xm = x0 + w * .40; GC = toi(GO_S, (1.2, 1.0, .9))
    hop6(m, x0 - .5, x1 + .5, 0, y0 - .1, zf + 1.5, zb - .3, DAB, DAM_); hop6(m, x0 - .6, x1 + .6, y0 - .12, y0 + .02, zf + 1.6, zb - .4, DAN_, toi(LD, (.98, .96, .92)))
    for i in range(2): hop6(m, xm + .4, x1 - .2, 0, y0 * (2 - i) / 3, zf + 1.86 + i * .32, zf + 1.5, DAN_)
    xt = x0 + w / 2                                                                      # tuong trai: vach trang, cua so hoa
    T = CSH.resize((round((xm - x0) / U), round(hw * .839 / U)), 0); _qa(m, T, (x0, y0, zf), (xm, y0, zf), (xm, yt, zf), (x0, yt, zf), (0, 0, 1))
    zr = zf - 1.9; ke = KTH if loai == 'thuoc' else KEH; _qa(m, ke.resize((round((x1 - xm) / U), round(hw * .839 / U)), 0), (xm, y0, zr), (x1, y0, zr), (x1, yt, zr), (xm, yt, zr), (0, 0, 1))      # gian hang lui vao trong
    _qa(m, lat2(TRT, 1.9 / U, 94), (xm, y0, zf), (xm, y0, zr), (xm, yt, zr), (xm, yt, zf), (1, 0, 0)); _qa(m, lat2(TRT, 1.9 / U, 94), (x1, y0, zr), (x1, y0, zf), (x1, yt, zf), (x1, yt, zr), (-1, 0, 0)); hop6(m, xm, x1, yt - .1, yt, zf, zr, GO_D); hop6(m, xm, x1, y0, y0 + .04, zf, zr, VAN_S)
    for x, n in ((x0, -1), (x1, 1)): A, B = (zb, zf) if n < 0 else (zf, zb); _qa(m, lat2(TRT, d / U, 94), (x, y0, A), (x, y0, B), (x, yt, B), (x, yt, A), (n, 0, 0)); [hop6(m, x + n * .05 - .06, x + n * .05 + .06, y0, yt, z + .12, z - .12, GC) for z in (zb + .1, 0)]; hop6(m, x + n * .05 - .06, x + n * .05 + .06, y0 + 1.5, y0 + 1.66, zf, zb, GO_X)
    _qa(m, lat2(TRT, w / U, 94), (x1, y0, zb), (x0, y0, zb), (x0, yt, zb), (x1, yt, zb), (0, 0, -1))
    for x in (x0 + .04, xm, x1 - .04): hop6(m, x - .17, x + .17, y0 + .22, yt, zf + .17, zf - .17, GC); hop6(m, x - .27, x + .27, y0, y0 + .22, zf + .27, zf - .27, DAN_); hop6(m, x - .21, x + .21, yt - .66, yt - .53, zf + .21, zf - .21, DONG); hop6(m, x - .09, x + .09, yt - .28, yt - .06, zf + 1.3, zf, GO_X)
    hop6(m, x0 - .2, x1 + .2, yt - .14, yt + .16, zf + .26, zf - .2, GO_X); hop6(m, x0 - .4, x1 + .4, yt - .12, yt + .14, zf + 1.4, zf + 1.16, GO_X); hop6(m, xm, x1, yt - .5, yt - .36, zf + .12, zf - .08, GO_T)
    hop6(m, xm + .34, x1 - 1.5, y0, y0 + .98, zf + .10, zf - .5, VAN_S); hop6(m, xm + .24, x1 - 1.4, y0 + .98, y0 + 1.1, zf + .22, zf - .6, GO_X, toi(SAN_N, (.95, .9, .86)))      # quay, chua loi ra ben phai
    mai_vai(m, xm + .1, x1 + .1, yt - .46, zf + .2); bang_hieu(m, (x0 + xm) / 2 + .1, yt - .56, zf + 1.42, *{'den': (DLG[5], .44), 'tra': (LDA[1], .30), 'thuoc': (a4('coi_gia'), .40)}[loai])
    bz_ = zf + .34
    for e in (-.5, .5): [dun_khoi(m, LC_H if j else ImageOps.mirror(LC_H), .04, (x0 + xm) / 2 + e * (xm - x0) * .46, y0 + .95 - .05 * j, zf + .2 + .2 * j, .62) for j in (0, 1)]                     # bon hoa duoi cua so
    hop6(m, x0 + .5, xm - .4, y0 + .78, y0 + .98, zf + .5, zf + .05, VG1)
    if loai == 'den':
        for j, x in enumerate(np.linspace(x0 + .4, x1 - .5, 8)): i_ = (0, 1, 2, 3, 5, 4, 0, 1)[j]; dt_ = DLG[i_]; tl = .62; hh = dt_.height * U * DOC * tl; i0 = len(m.v); dun_khoi(m, dt_, .26, x, yt - .30 - hh - (.1 if j % 2 else 0), zf + 1.42, tl, sau=True); vai_rung(m, i0, lambda p: .12 * max(0, yt - .2 - p[1]))
    elif loai == 'tra':
        for j, x in enumerate((.0, .8, 1.6, 2.4)): dun_khoi(m, LDA[1], .3, xm + .8 + x, y0 + 1.1, zf - .1, (.30, .24, .3, .24)[j])
        for x in (x0 + .5, x1 - .4): den_treo(m, x, yt - .16, zf + 1.3, .6, .14, .12)
    else:
        for j, (t_, tl) in enumerate(((a4('coi_gia'), .40), (a4('chum'), .40), (cat(a4('lo_thuoc'), (0, 0, 32, 60)), .42))): dun_khoi(m, t_, .25, xm + .9 + j * .95, y0 + 1.1, zf - .05, tl)
        BT = a4('bo_thuoc'); dun_khoi(m, BT, .08, (xm + x1) / 2 - .4, yt - 1.75, zf - .5, .62)
        for x in (x0 + .5, x1 - .4): den_treo(m, x, yt - .16, zf + 1.3, .6, .14, .12)
    MH['nha_' + k] = m; m = M(at); mai_lon(m, x0 - 1.4, x1 + 1.4, .5, d / 2 + 1.75, yt + .30, 3.2, (3.0, 3.0), 1.0, kt=1.3); MH['mai_' + k] = m
    q = [T_(k, *p) for p in ((x0 - .4, zb - .3), (x1 + .4, zb - .3), (x1 + .4, zf + 1.1), (x0 - .4, zf + 1.1))]; c_ = T_(k, 0, .4); RANH.append((w + 1.2, d + 1.9, c_[0], c_[1], float(g)))
SAN_N = toi(VAN_S, (1.16, 1.08, .96), .05); VTR = phang((238, 240, 242)); VXD = phang((70, 108, 184))
_b = DQ.copy(); LC_H = DQ.resize((round(DQ.width * .9), round(DQ.height * .62)), Image.LANCZOS); _b = np.array(LC_H); _b[..., 3] = np.where(_b[..., 3] > 120, 255, 0); LC_H = Image.fromarray(_b)
for k in NHA: tiem(k, k)
dai_nha('nha_dan', 36.4, -27.6, -32.6, 10.0)
for k, x, zf, w in (('nha_b1', -33.6, -38.6, 11.), ('nha_b2', -14.4, -38.0, 12.), ('nha_b3', 13.6, -38.4, 11.), ('nha_b4', 52.4, -24.4, 10.)): dai_nha(k, x, zf, zf - 6., w)

# ======================== choi soat thuyen, xa chan, xich ========================
CX0, CX1, CZ0, CZ1, CY = -2.9, 2.9, -3.7, 1.3, .5
m = M(at); hop6(m, CX0, CX1, 0, CY - .12, CZ1, CZ0, DAB, DAM_); hop6(m, CX0 - .1, CX1 + .1, CY - .14, CY, CZ1 + .1, CZ0 - .1, DAN_, toi(SAN_N, (1.04, 1.02, .98)))
for i in range(2): hop6(m, -1.5, 1.5, 0, CY * (2 - i) / 3, CZ1 + .42 + i * .36, CZ1, DAN_)
GC = toi(GO_S, (1.2, 1.0, .9)); yc = 4.2
for x in (CX0 + .4, CX1 - .4):
    for z in (CZ0 + .4, CZ1 - .35): hop6(m, x - .18, x + .18, CY + .24, yc, z + .18, z - .18, GC); hop6(m, x - .29, x + .29, CY, CY + .24, z + .29, z - .29, DAN_); hop6(m, x - .23, x + .23, yc - .66, yc - .52, z + .23, z - .23, DONG)
for z in (CZ0 + .4, CZ1 - .35): hop6(m, CX0 + .2, CX1 - .2, yc - .2, yc + .12, z + .14, z - .14, GO_X); hop6(m, CX0 + .5, CX1 - .5, yc - .5, yc - .38, z + .08, z - .08, GO_T)
for x in (CX0 + .4, CX1 - .4):
    hop6(m, x - .14, x + .14, yc - .2, yc + .12, CZ1 - .2, CZ0 + .2, GO_X); hop6(m, x - .08, x + .08, CY, CY + .9, CZ1 - .5, CZ0 + .5, VAN_S); hop6(m, x - .12, x + .12, CY + .9, CY + 1.02, CZ1 - .4, CZ0 + .4, GO_X)
hop6(m, CX0 + .5, CX1 - .5, CY, CY + 1.5, CZ0 + .5, CZ0 + .34, VAN_S); hop6(m, CX0 + .5, CX1 - .5, CY + 1.5, CY + 1.62, CZ0 + .56, CZ0 + .28, GO_X)
hop6(m, -1.1, 1.1, CY, CY + .92, -1.9, -2.7, VXD); hop6(m, -1.25, 1.25, CY + .92, CY + 1.04, -1.8, -2.8, GO_X, toi(SAN_N, (.9, .84, .8)))      # ban so sach: so, nghien, den
for x in (-.6, .1): hop6(m, x - .26, x + .26, CY + 1.04, CY + 1.1, -2.05, -2.5, VOI)
hop6(m, .62, .92, CY + 1.04, CY + 1.14, -2.1, -2.4, phang((58, 60, 70))); den_treo(m, 0, yc - .1, -1.0, .66, .2, .12)
for x in (CX0 + .1, CX1 - .1): den_treo(m, x, yc - .05, CZ1 + .1, .56, .16, .12)
MH['choi'] = m; m = M(at); ym = mai_lon(m, -4.05, 4.05, -1.2, 3.55, yc + .30, 2.7, (3.75, 3.75), 1.0, kt=1.25, sung=False); tien(m, [(.42, ym + .3), (.46, ym + .5), (.2, ym + .62), (.36, ym + .95), (.30, ym + 1.2), (.1, ym + 1.36), (.05, ym + 1.9), (0, ym + 1.95)], DONG, 12, 46, 0, -1.2); MH['mai_choi'] = m
RANH += [(.5, 4.8, CX0 + .3, -1.2, 0.), (.5, 4.8, CX1 - .3, -1.2, 0.), (5.6, .6, 0, CZ0 + .3, 0.), (2.6, 1.1, 0, -2.3, 0.), (1.5, .4, CX0 + .7, CZ1, 0.), (1.5, .4, CX1 - .7, CZ1, 0.)]; MATC.append(('Choi', None, None, (CX0, CZ0, CX1 - CX0, CZ1 - CZ0), (-1.5, CZ1, 3., .78), CY, []))
XX0, XZ0, XY = 4.75, -1.35, 1.12; XL = 6.9                                               # xa: truc quay o mep dong dao
m = M(at); hop6(m, -1.5, XL, -.17, .17, .18, -.18, GO_X, GO_X); [hop6(m, x - .07, x + .07, -.21, .21, .22, -.22, DONG) for x in (-.5, .9, 3.0, 5.1, XL - .12)]; hop6(m, -1.95, -1.15, -.36, .36, .42, -.42, DAB); hop6(m, -2.0, -1.1, -.06, .06, .46, -.46, GO_S); hop6(m, -.12, .12, -.12, .12, .5, -.5, DONG); i0 = len(m.v)
for x in (2.0, 4.0, 6.0): hop6(m, x - .16, x + .16, -.62, -.17, .03, -.03, SON_D if x != 4 else VTR); vai_rung(m, i0, lambda p: .0)
MH['xa'] = m
m = M(at)
for e in (-1, 1): hop6(m, XX0 - .17, XX0 + .17, 0, XY + .42, XZ0 + e * .42 + .14, XZ0 + e * .42 - .14, GO_S); hop6(m, XX0 - .24, XX0 + .24, XY + .42, XY + .54, XZ0 + e * .42 + .2, XZ0 + e * .42 - .2, DONG); hop6(m, XX0 - .3, XX0 + .3, 0, .26, XZ0 + e * .42 + .24, XZ0 + e * .42 - .24, DAN_)
PX, PZ = 12.2, -1.35; hop6(m, PX - 1.25, PX + 1.25, -3.2, .18, PZ + 1.05, PZ - 1.05, GD.crop((0, 0, 120, 60)), toi(LD, (1., .98, .95))); hop6(m, PX - 1.35, PX + 1.35, .1, .3, PZ + 1.15, PZ - 1.15, DAN_, toi(LD, (1.04, 1.02, .98)))
for e in (-1, 1): hop6(m, PX - .75 - .15, PX - .75 + .15, .3, XY + .5, PZ + e * .38 + .13, PZ + e * .38 - .13, GO_S); hop6(m, PX - .97, PX - .53, XY + .5, XY + .62, PZ + e * .38 + .2, PZ + e * .38 - .2, DONG)
hop6(m, PX - .85, PX - .65, XY - .36, XY - .2, PZ + .4, PZ - .4, GO_X); hop6(m, PX + .42, PX + .78, .3, 1.5, PZ + .18, PZ - .18, GO_S); hop6(m, PX + .34, PX + .86, 1.5, 1.64, PZ + .26, PZ - .26, DONG); hop6(m, PX + .42, PX + .78, 1.64, 2.14, PZ + .18, PZ - .18, phang((255, 226, 150))); hop6(m, PX + .28, PX + .92, 2.14, 2.28, PZ + .32, PZ - .32, GO_X)
xv = ven(18.1, -5.2, -.3); XA, XB = np.array((PX + .9, .75, PZ - .5)), np.array((xv[0], .8, xv[1])); n = 34; P_ = [XA + (XB - XA) * t - np.array((0, 1.9 * 4 * t * (1 - t), 0)) for t in np.linspace(0, 1, n)]; SAT = phang((92, 96, 108))
for j, (a_, b_) in enumerate(zip(P_, P_[1:])): thanh(m, tuple(a_ - (b_ - a_) * .1), tuple(b_ + (b_ - a_) * .1), .17 if j % 2 else .07, .07 if j % 2 else .17, SAT)
hop6(m, XB[0] - .2, XB[0] + .2, 0, 1.3, XB[2] + .2, XB[2] - .2, DAM_); MH['tru_xa'] = m

# ======================== thuyen ========================
THUYEN = []
for k, x, z, ra, g_, B, L in (('do_a', -4.6, -10.4, 1.3, 180, 2.0, 6.2), ('do_b', 17.9, -5.0, 2.9, 0, 2.0, 5.8), ('do_c', -8.6, 11.6, 1.6, 0, 2.0, 6.2), ('do_d', 36.6, 9, 1.4, 180, 2.1, 6.4)):
    v = ven(x, z, ra); THUYEN.append((k, v[0], v[1], v[3] + g_, B, L))
for (k, *_, B, L), son, seed in zip(THUYEN, (SON_L, SON_D, SON_L, SON_D), range(4)):
    thuyen_nho(k, L, B, son, False); z_ = lambda t: L / 2 - L * t; thung(MH[k], .2, .32, z_(.74), .55, seed, 12); thung(MH[k], -.35, .32, z_(.24), .5, seed + 1, -8)
thuyen_nho('do_chay', 7.0, 2.2, SON_L, False); thung(MH['do_chay'], .1, .32, -1.9, .6, 1, 10)
DUONG_DO = duong([(-74, -29), (-46, -27), (-31.4, -22.6), (-26.8, -14.6), (-22.6, -5.6), (-15.5, -3.2), (-7.6, -5.4), (-3.6, -6.4), (0, -6.8), (5.6, -5.9), (8.35, -1.35), (10.4, 2.4), (15.4, 3.4), (21, 3.1), (28, 3.9), (46, 5.2), (74, 7.6)], 24)
_s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(DUONG_DO, axis=0).T)))); DD = np.stack([np.interp(np.arange(0, _s[-1], .5), _s, DUONG_DO[:, k]) for k in (0, 1)], 1); S_XA = float(np.argmin(np.hypot(DD[:, 0] - 8.35, DD[:, 1] + 1.35)) * .5)
for p in DD:                                                                             # do khong duoc quet vao bo, dao, thuyen dau
    if abs(p[0]) < 44:
        c_ = -lay(DN, *p); e_ = (math.hypot(p[0] / DX, p[1] / DZ) - 1) * 5.2
        if c_ < 1.5 or e_ < 1.3: print('DO SAT BO', p.round(1), round(c_, 2), round(e_, 2))
        for t in THUYEN:
            if math.hypot(p[0] - t[1], p[1] - t[2]) < 2.3: print('DO SAT THUYEN', t[0], p.round(1))

# ======================== ban do nuoc, day kenh, sen ========================
vat_ = (DN > 0) | dao_
for _, x, z, g, B, L in THUYEN: c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, w = (bx - x) * c_ - (bz - z) * s_, (bx - x) * s_ + (bz - z) * c_; vat_ |= (u / (B / 2)) ** 2 + (w / (L / 2)) ** 2 < .9
vat_ |= cn(PX - 1.25, PX + 1.25, PZ - 1.05, PZ + 1.05)
for b in BAC_N: g = math.radians(b[2]); u, w = (bx - b[0]) * math.cos(g) - (bz - b[1]) * math.sin(g), (bx - b[0]) * math.sin(g) + (bz - b[1]) * math.cos(g); vat_ |= (np.abs(u) < b[3] / 2 + .3) & (np.abs(w) < BNS - BNL + BNT)
for z in (5.6, 8.9, 12.2): vat_ |= cn(-1.5, 1.5, z - .3, z + .3)
dv = nd.distance_transform_edt(~vat_) * BS; r_ = np.clip(1 - dv / 2.2, 0, 1); _rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 24 + 2, bw // 24 + 2)), 24, order=3)[:bh, :bw]; g_ = np.clip(.15 + .05 * _n + .34 * np.exp(-np.maximum(0, -DN) / 1.5) + .24 * np.exp(-np.maximum(0, (np.hypot(bx / DX, bz / DZ) - 1) * 5.2) / 1.2), 0, .52)
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.2), nd.gaussian_filter(g_, 2), np.ones_like(r_)]) * 255).clip(0, 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')
def ve_day():
    q = 12; h, w = round(D0 * q), round(W0 * q); r_ = np.random.default_rng(45); y, x = np.mgrid[0:h, 0:w] / q; n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2_ = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .07 * np.round(n * 2) / 2 + .04 * n2_; im = Image.fromarray((np.array((146., 142, 108)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA'); D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(5200):
        X, Y = r_.uniform(-62, 62), r_.uniform(-34, 20); i, j = int((Y + D0 / 2) / BS), int((X + W0 / 2) / BS)
        if DN[i, j] > -.3 or dao_[i, j]: continue
        V.append((Y, X, r_.choice(6, p=(.26, .18, .05, .26, .20, .05)), r_.uniform(.22, .5)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X + W0 / 2) * q) - w_ // 2, round((Y + D0 / 2) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_kenh.png')
ve_day()
LS_ = a3('la_sen2'); lb, n_ = nd.label(np.array(LS_)[..., 3] > 0); LA = []
for i, o in enumerate(nd.find_objects(lb)):
    a = np.array(LS_)[o].copy(); a[lb[o] != i + 1] = 0
    if a.shape[0] > 9: LA.append(Image.fromarray(a))
LA = [toi(l, k_) for l in LA for k_ in ((1.0, 1.02, .9), (1.3, 1.16, .8))]; SN = Image.open(TC + 'hau_uyen/ai/sen_no.png').convert('RGBA'); SN = SN.crop(SN.getbbox()); SN = toi(SN, (1.22, 1.1, 1.06)); SNT = toi(SN, (1.0, 1.4, 1.1))
m = M(at); r_ = np.random.default_rng(9); DAT = []; SEN = []
CUM_S = [(*ven(-19.6, 1.6, 1.7)[:2], 1.8), (*ven(-13.0, 9.6, 1.5)[:2], 1.4), (*ven(7.6, 12.4, 1.7)[:2], 1.9), (*ven(16.2, 8.6, 1.6)[:2], 1.8), (*ven(-3.6, 12.8, 1.3)[:2], 1.2), (*ven(8.0, -10.2, 1.3)[:2], 1.5), (*ven(-17.4, -6.4, 1.4)[:2], 1.5), (*ven(-33.6, -19.6, 1.3)[:2], 1.2), (*ven(39.6, 1.2, 1.2)[:2], 1.4), (3.9, 5.4, 1.1), (-4.2, 5.2, 1.0)]
for cx, cz, r in CUM_S:
    for _ in range(round(r * 15)):
        x, z = cx + r_.normal(0, r * .7), cz + r_.normal(0, r * .45); tl = r_.uniform(.5, 1.05); R_ = .36 * tl; i, j = int((z + D0 / 2) / BS), int((x + W0 / 2) / BS)
        if dv[i, j] < R_ + .2 or np.hypot(DD[:, 0] - x, DD[:, 1] - z).min() < 1.7 or any(math.hypot(x - a, z - b) < (R_ + c) * .9 for a, b, c in DAT): continue
        DAT.append((x, z, R_)); l = LA[r_.integers(len(LA))]; w = l.width * U * tl / 2; y_ = r_.uniform(0, .03); i0 = len(m.v); _qa(m, l, (-w, y_, w), (w, y_, w), (w, y_, -w), (-w, y_, -w), (0, 1, 0)); xoay_m(m, int(r_.integers(0, 4)) * 90, x, z, i0)
        if r_.random() < .26: SEN.append((x, z, r_.uniform(.6, .9), r_.random() < .72))
for x, z, tl, hong in SEN:
    for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if hong else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ * .999 + 20, x, z, i0); vai_rung(m, i0, lambda p: .35 * max(0, p[1]))
MH['sen'] = m; print('sen', len(DAT), len(SEN))

# ======================== do dac, cay ========================
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox())
def co_song(m, x, y, z, tl, g=.46, goc=0):
    i0 = len(m.v); w, h = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl; n = 7; H = CO_S.height
    for i in range(n): r0, r1 = H * i // n, H * (i + 1) // n; b = CO_S.crop((0, r0, CO_S.width, r1)); ya, yb = y - r1 * U * DOC * tl, y - r0 * U * DOC * tl; _qa(m, b, (-w, ya, 0), (w, ya, 0), (w, yb, 0), (-w, yb, 0), (0, 0, 1))
    vai_rung(m, i0, lambda p: g * max(0, y - p[1]) / h); xoay_m(m, goc, x, z, i0)
m = M(at); hop6(m, -.46, .46, 0, .3, .46, -.46, DAB); hop6(m, -.34, .34, .3, .5, .34, -.34, DAN_); hop6(m, -.11, .11, .5, 4.5, .11, -.11, GO_S); hop6(m, -.82, .82, 4.1, 4.26, .09, -.09, GO_X); hop6(m, -.16, .16, 4.5, 4.64, .16, -.16, DONG); hop6(m, -.08, .08, 4.64, 4.86, .08, -.08, DONG)
for e in (-1, 1): hop6(m, e * .82 - .07, e * .82 + .07, 4.04, 4.36, .12, -.12, DONG)
co_song(m, 0, 4.08, .16, .50); MH['cot_co'] = m
_d = np.array(phang((255, 214, 138))).astype(float); _y = np.arange(64)[:, None]; _k = 1.02 - .24 * np.abs(_y - 10) / 20; _d[..., :3] = (_d[..., :3] * _k[..., None] + np.array((8, 2, -10))).clip(0, 255); GIAY = Image.fromarray(_d.astype(np.uint8)).crop((0, 0, 18, 20)); GIAY.paste((255, 246, 206, 255), (6, 6, 12, 13))
m = M(at); hop6(m, -.3, .3, 0, .24, .3, -.3, DAM_); hop6(m, -.15, .15, .24, 1.7, .15, -.15, GO_S); hop6(m, -.32, .32, 1.7, 1.84, .32, -.32, GO_X); hop6(m, -.24, .24, 1.84, 2.44, .24, -.24, GIAY)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .27 - .045, a * .27 + .045, 1.84, 2.48, b * .27 + .045, b * .27 - .045, GO_S)
hop6(m, -.46, .46, 2.46, 2.58, .46, -.46, DONG); hop6(m, -.34, .34, 2.58, 2.72, .34, -.34, GO_X); hop6(m, -.16, .16, 2.72, 2.88, .16, -.16, GO_X); hop6(m, -.07, .07, 2.88, 3.06, .07, -.07, DONG); MH['den_tru'] = m
m = M(at); [dun_khoi(m, LC_H if j % 2 else ImageOps.mirror(LC_H), .04, .05 * (j - 1), .50 - .05 * j, -.22 + .22 * j, (.80, .74, .70)[j]) for j in range(3)]; hop6(m, -.95, .95, 0, .5, .36, -.36, VG1); hop6(m, -1.02, 1.02, .44, .56, .42, -.42, GO_X); [hop6(m, x - .06, x + .06, 0, .5, .4, -.4, GO_S) for x in (-.9, 0, .9)]; MH['bon_hoa'] = m
m = M(at); tien(m, [(.72, .74), (.76, .8), (.76, .88), (0, .9)], VG1, 16, 120); tien(m, [(.34, 0), (.12, .1), (.1, .74)], GO_S, 8, 20); dun_khoi(m, LDA[1], .2, -.18, .9, .1, .24); [tien(m, [(.07, .9), (.1, 1.04), (.085, 1.04)], phang((236, 240, 246)), 7, 20, x, z) for x, z in ((.3, .24), (.42, -.2), (-.4, -.3))]; MH['ban_tra'] = m
m = M(at); tien(m, [(.28, 0), (.36, .2), (.30, .40), (.36, .44), (0, .46)], VG2, 12, 70); MH['don'] = m
m = M(at)                                                                                # gia phoi thuoc: ba nia tren gian
for x in (-1.1, 1.1): thanh(m, (x, 0, .5), (x, 1.5, -.5), .1, .1, GO_S); thanh(m, (x, 0, -.5), (x, 1.5, .1), .1, .1, GO_S)
for y, z in ((.42, .28), (1.0, -.14)): hop6(m, -1.3, 1.3, y, y + .07, z + .32, z - .32, VG2)
NI = a4('nia'); NI2 = [cat(NI, (0, 0, NI.width // 2, NI.height)), cat(NI, (NI.width // 2, 0, NI.width, NI.height))]
for j, (x, y, z) in enumerate(((-.66, .5, .28), (.66, .5, .28), (0, 1.08, -.14))): w = .56; t = NI2[j % 2]; _qa(m, t, (x - w, y - .02, z + w * .8), (x + w, y - .02, z + w * .8), (x + w, y + .34, z - w * .5), (x - w, y + .34, z - w * .5), (0, .9, .4))
MH['gia_thuoc'] = m
m = M(at)                                                                                # gia den long truoc tiem
for x in (-1.5, 1.5): hop6(m, x - .08, x + .08, 0, 2.5, .08, -.08, GO_S); hop6(m, x - .1, x + .1, 0, .12, .5, -.5, GO_X)
for y in (1.36, 2.44): hop6(m, -1.6, 1.6, y, y + .1, .06, -.06, GO_X)
for j, (x, y) in enumerate([(x, 2.4) for x in (-1.1, -.36, .38, 1.1)] + [(x, 1.32) for x in (-.8, 0, .8)]): d_ = DLG[(3, 0, 5, 1, 2, 4, 0)[j]]; tl = .50; hh = d_.height * U * DOC * tl; i0 = len(m.v); dun_khoi(m, d_, .22, x, y - hh, .12, tl, sau=True); yt_ = y; vai_rung(m, i0, lambda p: .12 * max(0, yt_ - p[1]))
MH['gia_den'] = m
m = M(at); tien(m, [(.4, 0), (.46, .1), (.5, .62), (.54, .66), (.46, .66), (.42, .5), (0, .46)], VG2, 14, 90); tien(m, [(.5, .2), (.51, .26)], DONG, 14, 40); ong(m, [(-.46, .6, 0), (-.3, 1.0, 0), (.3, 1.0, 0), (.46, .6, 0)], [.035] * 4, GO_S, 5); MH['xo'] = m
m = M(at); hop6(m, -.5, .5, 0, .26, .34, -.34, VG1); [hop6(m, x - .2, x + .2, .26, .46 + .06 * j, .26, -.24, phang(c_)) for j, (x, c_) in enumerate(((-.24, (236, 240, 246)), (.22, (130, 170, 220))))]; MH['ro_ao'] = m
m = M(at)                                                                                # thuyen giay
_qa(m, VTR, (-.2, .02, .07), (.2, .02, .07), (.34, .16, .1), (-.34, .16, .1), (0, .3, 1)); _qa(m, VTR, (.2, .02, -.07), (-.2, .02, -.07), (-.34, .16, -.1), (.34, .16, -.1), (0, .3, -1)); _qa(m, phang((214, 222, 234)), (-.2, .05, .03), (.2, .05, .03), (.02, .34, 0), (-.02, .34, 0), (0, .3, 1)); _qa(m, phang((214, 222, 234)), (.2, .05, -.03), (-.2, .05, -.03), (-.02, .34, 0), (.02, .34, 0), (0, .3, -1)); MH['thuyen_giay'] = m
khoi('chum', LDA[1], 16, 4, .60); m = M(at); [thung(m, *d) for d in ((-.72, 0, 0, 1.2, 1, -3), (.66, 0, .05, 1.15, 2, 5), (-.1, 1.1, 0, 1.0, 0, 12))]; MH['thung_2'] = m
CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.5, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 5, 1.9, .3)
LIEU = toi(a8('lieu'), (.74, .98, .92)); khoi('lieu', LIEU, 26, 5, .92, .4); khoi('lieu_to', ImageOps.mirror(LIEU), 26, 5, 1.08, .4)
BX_ = toi(bo_co(anh('bui_la'), 8), (.70, .86, .74), .0); khoi('bui', BX_, 18, 5, 1.0, .4); khoi('bui_nho', ImageOps.mirror(BX_), 16, 5, .66, .4); khoi('hoa_do', DQ, 18, 5, .92, .3); khoi('hoa_do_nho', ImageOps.mirror(DQ), 16, 5, .62, .3); khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.06, .96)), 12, 4, .9, .3)
DV = bo_co(a8('da_vuon'), 12); khoi('da_vuon', DV, 18, 4, .95); khoi('da_vuon_to', ImageOps.mirror(DV), 18, 4, 1.25); khoi('da_dung', toi(a3('da_dung'), (1.08, 1.05, 1.0)), 14, 4, .62)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('bo_ke', 'lan_can', 'bo_vuon', 'cau_nho', 'choi', 'mai_choi', 'tru_xa', 'nha_dan', 'mai_nha_dan', 'nha_b1', 'mai_nha_b1', 'nha_b2', 'mai_nha_b2', 'nha_b3', 'mai_nha_b3', 'nha_b4', 'mai_nha_b4'): add(k, 0, 0)
add('sen', 0, 0, NUOC + .07)
for k, (cx, cz, L, w, h, g) in CAU.items(): add('cau_' + k, cx, cz, q=g)
for i, b in enumerate(BAC_N): add(f'bac_{i}', b[0], b[1], q=b[2])
for k, (xc, zc, w, d, g) in NHA.items(): add('nha_' + k, xc, zc, q=g); add('mai_' + k, xc, zc, q=g)
DEN_T = [(*ven(x, z, -.85)[:2],) for x, z in ((-4.4, -10.6), (4.4, -10.6), (-4.4, 13.2), (4.4, 13.2), (-13.6, 10.6), (12.4, 11.4), (-21.4, 3.2), (20.0, -3.2))] + [(24.2, -3.2), (31.8, -3.2), (24.2, 11.4), (31.8, 11.4), (-35.0, -11.2), (-35.0, -18.6), (-18.8, -18.6), (-4.2, 23.6), (4.2, 23.6), (-4.2, -24), (4.2, -24), (38, -12.8)]
for x, z in DEN_T: add('den_tru', x, z)
CO_C = [(-4.3, -27.6), (4.3, -27.6), (-4.2, -1.9), (4.1, -3.0), (21.2, -10.6), (*el(152, 1.6),), (*el(36, 1.6),), (-4.4, 19.4), (4.4, 19.4), (-18.4, -13.2), (-4.4, 28.2), (4.4, 28.2)]
for x, z in CO_C: add('cot_co', x, z)
for x, z in ((-7.4, -10.6), (9.4, -10.0), (-9.2, 12.4), (9.2, 12.4), (20.8, 5.8), (-20.8, -2.6)): v = ven(x, z, -.95); add('bon_hoa', v[0], v[1], q=v[2])
for x, z, k in CAY: add(k, x, z)
add('gia_den', -15.6, -16.4, q=4)
for x, z in ((10.6, -15.4), (16.4, -15.2)): add('ban_tra', x, z); add('don', x - 1.45, z + .05); add('don', x + 1.45, z + .05)
p = T_('thuoc', -2.6, 6.2); add('gia_thuoc', *p, q=-34); p = T_('thuoc', 4.6, 5.2); add('chum', *p); add('chum', 7.2, -17.0)
b = BAC_N[0]; p = tu_bac(b, -1.7, 1.9); add('ro_ao', *p, -BNC, 10); b = BAC_N[1]; p = tu_bac(b, 1.4, 1.9); add('xo', *p, -BNC); p = tu_bac(b, -2.9, -2.4); add('xo', *p)
add('thung_2', -7.0, -12.0, q=-8)
# vuon: bui, da, hoa; xa duong thi day va cao hon
r_ = np.random.default_rng(77); VG_ = []
for _ in range(5200):
    x, z = r_.uniform(-50, 50), r_.uniform(-31, 40); c_ = lay(DP, x, z)
    if c_ < .95 or lay(DN, x, z) < 1.8 or (z < -19 and abs(x - 12 * np.sign(x)) < 8 and z > -27) or any(math.hypot(x - a, (z - b) * 1.2) < 1.6 for a, b, _ in CAY) or trong_cau(x, z, 1.2): continue
    if z < -24 and r_.random() < .6 or (abs(x - 36.4) < 6 and -34 < z < -24): continue
    sau_ = min(1, c_ / 5); kc = 1.75 + .5 * r_.random() + (1.0 if z < -20 else 0)
    if any(math.hypot(x - a, (z - b) * 1.35) < kc for a, b, _ in VG_): continue
    u = r_.random(); k = ('da_vuon_to' if sau_ > .55 else 'da_vuon') if u < .13 else ('hoa_do' if sau_ > .3 else 'hoa_do_nho') if u < .44 else ('bui' if sau_ > .35 else 'bui_nho') if u < .80 else 'hoa_trang' if u < .95 else 'da_dung'; VG_.append((x, z, k))
for x, z, k in VG_: add(k, x, z)
for x, z, k in ((-24, -38, 'cay_hong_to'), (-41, -35, 'lieu_to'), (4.8, -42, 'lieu'), (-5.4, -43, 'cay_hong_to'), (25.4, -38, 'lieu_to'), (46, -34, 'cay_hong_to'), (-52, 6, 'lieu_to'), (52, 14, 'cay_hong_to')): add(k, x, z)
print('vuon', len(VG_), 'ranh', len(RANH))
dung = {p[0] for p in P} | {t[0] for t in THUYEN} | {'do_chay', 'xa', 'thuyen_giay'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(den_tru=[(.7, .7, 0, 0)], cot_co=[(.8, .8, 0, 0)], bon_hoa=[(2.0, .9, 0, 0)], gia_den=[(3.4, .9, 0, 0)], ban_tra=[(1.5, 1.3, 0, 0)], don=[(.7, .6, 0, 0)], gia_thuoc=[(2.8, 1.3, 0, 0)], chum=[(1.5, 1.0, 0, -.1)], thung_2=[(2.6, 1.3, 0, 0)], xo=[(1.0, .9, 0, 0)], ro_ao=[(1.1, .8, 0, 0)])
SP = (0., -28.0); cay_ = [k for k in MH if k.startswith(('cay_', 'bui', 'hoa_', 'lieu', 'da_vuon', 'da_dung'))]; mai_ = ['mai_den', 'mai_tra', 'mai_thuoc', 'mai_choi']; nha_ = [k for k in MH if 'nha_' in k and k not in mai_] + ['choi']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'PhoKenh', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.0, -32.0), gioi_max=(41.0, 30.4), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'pho_kenh.tscn')

# ======================== canh ========================
TEP = OUT + 'pho_kenh.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('mat_cao', 's_cao'), ('den_troi', 's_troi'), ('do_chay', 's_do'), ('vit_boi', 's_vit'), ('chuon_chuon', 's_chuon')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'day_kenh.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan')
for k_ in ('ca_bien', 'vong_nuoc'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
BX0, BZ0, BW, BD = -W0 / 2, -D0 / 2, W0, D0
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 4.2), ('mat_mai', 3.8)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g}){NL}shader_parameter/sau = Color(0.03, 0.27, 0.42, 1){NL}shader_parameter/vua = Color(0.05, 0.42, 0.55, 1){NL}shader_parameter/nong = Color(0.22, 0.62, 0.62, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(140, 62){NL}subdivide_width = 69{NL}subdivide_depth = 30')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, -8){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.42')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = 1.1{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
# ---- xa chan, do chay ----
ext('ArrayMesh', mesh['xa'], 'mt_xa'); ext('ArrayMesh', mesh['do_chay'], 'mt_do_chay')
N_.append(f'[node name="Xa" type="MeshInstance3D" parent="."]{NL}position = Vector3({XX0}, {XY}, {XZ0}){NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_xa")')
N_.append(f'[node name="DoChay" type="Node3D" parent="."]{NL}position = Vector3({DD[0][0]:.2f}, {NUOC}, {DD[0][1]:.2f}){NL}script = ExtResource("s_do"){NL}diem = {V2(DD)}{NL}dung_o = {S_XA - 5.2:.1f}{NL}qua_o = {S_XA + 5.5:.1f}{NL}bat_dau = {float(np.argmin(np.hypot(DD[:, 0] + 24.6, DD[:, 1] + 10)) * .5):.1f}{NL}xa = NodePath("../Xa"){NL}nguoi = NodePath("../CoLaiDo")'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="DoChay"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_do_chay")')
ext('ArrayMesh', mesh['thuyen_giay'], 'mb_giay'); b = BAC_N[2]; TG_ = [tu_bac(b, *p) for p in ((-.8, 4.0), (1.6, 4.9), (.3, 6.2))]
N_.append(f'[node name="ThuyenGiay" type="Node3D" parent="."]{NL}script = ExtResource("s_troi"){NL}luoi = ExtResource("mb_giay"){NL}chat = SubResource("mat_cc"){NL}cho = {V3([(x, z, i * 1.9 + .4) for i, (x, z) in enumerate(TG_)])}')
# ---- ranh, mat cao ----
R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
R_(-4.4, 4.4, -33.2, -32.2); R_(-4.4, 4.4, 30.6, 31.6); R_(-42.4, -41.4, -19, -9); R_(41.4, 42.4, -15, 1)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
for ten, A, B, w, vg, cao, dg in MATC:
    if A is None: N_.append(f'[node name="Mat{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2({", ".join(f"{v:g}" for v in w)}){NL}cao = {cao}{NL}bac = Array[Rect2]([Rect2({", ".join(f"{v:g}" for v in vg)})]){NL}phia_thap = PackedStringArray("nam")'); continue
    N_.append(f'[node name="Mat{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {float(cao)}{NL}cau = {V3([A, B])}{NL}cau_rong = {w:g}{NL}cau_vong = {float(vg)}' + (f'{NL}da_giac = {V2(dg)}' if dg else ''))
# ---- den ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
for k, e in (('den', 1.5), ('tra', 1.1), ('thuoc', 1.1)): p = T_(k, 2.2, 2.2); den('DenTiem' + k.title(), p[0], 3.0, p[1], e, 5.6)
den('DenChoi', 0, 3.4, -1.0, 1.1, 5.4)
for i, (x, z) in enumerate(DEN_T[:13]): den(f'DenTru{i}', x, 2.2, z + .2, .5, 3.4)
# ---- ca, vit, chuon chuon ----
CA = [('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.25, 11.0, .10, 3.8, [(-12.6, 3.4, 3.4, 2.8), (9.6, 6.6, 3.2, 2.0), (-38, -24.6, 5, 1.8)]), ('CaKoi', 'ca_koi', 'dan', 4, .75, .36, 1.1, 14.0, .10, 3.8, [(-8.6, 6.2, 2.4, 2.2), (15.6, 2.0, 2.4, 2.4), (37, 4.4, 4.5, 1.6)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vung_ in CA:
    for x, z, rx, rz in vung_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .5) * math.cos(a), z + (rz + .5) * math.sin(a))
            if lay(DN, *p_) > -.5 or math.hypot(p_[0] / DX, p_[1] / DZ) < 1.06: print('CA CHUI BO', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.06, 0.36, 0.46, 1)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
for k in ('vit_duc', 'vit_cai', 'chuon'): ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
N_.append(f'[node name="VitBoi" type="Node3D" parent="."]{NL}script = ExtResource("s_vit"){NL}luoi_duc = ExtResource("mb_vit_duc"){NL}luoi_cai = ExtResource("mb_vit_cai"){NL}chat_duc = SubResource("m_vit_duc"){NL}chat_cai = SubResource("m_vit_cai"){NL}vat_vong = SubResource("m_vong"){NL}vung = {V4([(-12.4, 5.0, 3.6, 1.7), (9.4, 8.4, 3.0, 1.2)])}')
CC = [(x, z, i * 1.3) for i, (x, z, r) in enumerate([CUM_S[i] for i in (0, 2, 3, 4, 5, 6)])]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
# ---- nguoi ----
DX_ = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX_}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'
def v_(x, z, y=None): return (round(float(x), 2), cao_d(x, z) if y is None else y, round(float(z), 2))
def bo_(x, z, lui): return v_(*ven(x, z, -lui)[:2], 0.)
b0, b1, b2 = BAC_N
NGUOI = [('QuanSoatThuyen', 'quan_soat', v_(-1.9, 3.0), RG(.45, 5.5)), ('LinhChoiSoat', 'linh_ben', v_(3.4, 2.6), RG(.25, 6.0)), ('CoLaiDo', 'co_lai_do', (DD[0][0].round(2), -1.1, DD[0][1].round(2)), 'rieng = 1.0\nhuong_dung = "phai"\nnhip = 7.0\nchu_ky = 1.15\nxa_them = 2.7'),
         ('ChuTiemDen', 'ban_den', v_(-12.6, -16.6), RG(.45, 6.0)), ('KhachMuaDen', 'tieu_thu', v_(-10.4, -16.2), DUNG('trai')), ('CoBanTra', 'ban_tra', v_(8.3, -16.6), RG(.4, 6.0)),
         ('KhachTraGia', 'ba_gia_ngoi_tay', v_(17.85, -15.15), 'rieng = 0.3\nhuong_dung = "trai"\nnhip = 5.0\nxa_them = 0.6'), ('KhachTraKe', 'thu_sinh_ngoi_tay', v_(14.95, -15.15), 'rieng = 0.3\nhuong_dung = "phai"\nlat_rieng = true\nnhip = 6.0\nxa_them = 0.6'), ('KhachTraLe', 'ban_nam_ngoi_tay', v_(12.05, -15.35), 'rieng = 0.25\nhuong_dung = "trai"\nnhip = 6.0\nxa_them = 0.6'),
         ('ThayThuoc', 'chu_thuoc', v_(*T_('thuoc', .6, 5.6)), RG(.4, 6.0)), ('NguoiXinThuoc', 'ban_nu', v_(*T_('thuoc', 2.4, 6.6)), DUNG('trai')),
         ('CoGiatAo', 'giat_ao', v_(*tu_bac(b0, -.4, 1.75)), RG(1.0, 8.0)), ('LaoCheoDo', 'lao_cheo', v_(*tu_bac(b0, 1.6, 1.5)), RG(.5, 5.0)), ('NguoiGanhNuoc', 'phu_ganh', v_(*tu_bac(b1, -.6, -2.6)), DUNG('xuong')), ('BeThaThuyen', 'be_thuyen', v_(*tu_bac(b2, .2, 1.8)), 'rieng = 0.8\nhuong_dung = "phai"\nnhip = 5.0\nco = 0.78'), ('MeBeThuyen', 'ban_nu', v_(*tu_bac(b2, -.9, -2.6)), DUNG('len')),
         ('DeTuCauTay', 'de_tu_truong', v_(-26.9, -13.2), RG(.4, 5.0)), ('LinhPhoTay', 'linh_ben', v_(-38.6, -17.2), RG(.25, 6.0)), ('CauCaKenh', 'lao_chai', bo_(-19.4, -10.2, 1.1), 'rieng = 0.4\nhuong_dung = "trai"\nnhip = 6.0'), ('BocVac', 'thuy_thu', v_(-8.9, -12.9), RG(.4, 6.5)), ('LinhPhoDong', 'linh_ben', v_(39.0, -10.6), RG(.25, 6.0)),
         ('DeTuCanhCau', 'de_tu_thuy', v_(28.0, 4.6), RG(.4, 6.0)), ('BaBanCa', 'ban_ca', bo_(21.6, -2.6, 2.0), RG(.4, 6.5)), ('NguoiGiuCong', 'de_tu_truong', v_(-2.3, 27.2), RG(.35, 5.0)), ('LinhLoiNam', 'linh_ben', v_(2.4, 21.6), RG(.25, 6.0)), ('LaoNgamKenh', 'ba_gia', bo_(10.6, 12.6, 1.2), DUNG('len')),
         ('KhachDaoPho', 'ban_nam', [(-8, -14.2, 3, 'xuong'), (-16.4, -14.4, 2, 'len'), (0, -14.8, 0, ''), (9.2, -13.4, 3, 'len'), (20, -12.8, 2, 'xuong'), (0, -13.2, 0, '')], 'toc = 1.2'),
         ('ThuSinhNgamCanh', 'thu_sinh', [(1.6, -20, 2, 'xuong'), (1.4, -13.6, 4, 'xuong'), (-1.6, -16, 0, ''), (-1.5, -24, 2, 'phai')], 'toc = 1.1'),
         ('BeChayPho', 'tre_con', [(*[round(v, 1) for v in el(150, 3.9)], 1, 'phai'), (*[round(v, 1) for v in el(128, 3.9)], 0, ''), (*[round(v, 1) for v in el(106, 3.9)], 2, 'len'), (*[round(v, 1) for v in el(128, 3.4)], 0, '')], 'toc = 2.2\nco = 0.78'),
         ('DiQuaCauDong', 'tieu_thu', [(28.6, -6.4, 2, 'trai'), (28.8, 4, 0, ''), (28.6, 12.4, 0, ''), (*[round(v, 1) for v in el(46, 4.0)], 0, ''), (*[round(v, 1) for v in el(70, 4.0)], 4, 'len'), (*[round(v, 1) for v in el(46, 4.6)], 0, ''), (27.2, 12.6, 0, ''), (27.0, 4, 0, '')], 'toc = 1.2'),
         ('TuanBoNam', 'de_tu_thuy', [(*[round(v, 1) for v in el(98, 5.0)], 2, 'xuong'), (*[round(v, 1) for v in el(72, 5.2)], 0, ''), (*[round(v, 1) for v in el(52, 5.0)], 3, 'len'), (*[round(v, 1) for v in el(72, 5.2)], 0, '')], 'toc = 1.15')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    for p_ in ([cho[::2]] if isinstance(cho, tuple) else [d[:2] for d in cho]):
        if a_ != 'co_lai_do' and lay(DN, *p_) < .5 and not (trong_cau(*p_) or trong_bac(*p_) or math.hypot(p_[0] / DX, p_[1] / DZ) < 1): print('NGUOI DUOI NUOC', ten, p_)
        if lay(DP, *p_) > -.3 and not trong_cau(*p_): print('NGUOI TREN CO', ten, p_)
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Thuyền nào vào phố cũng dừng trước xà gỗ, đợi người trong chòi gật đầu."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0, -31.4, 6.6, 1.0, 'toi = "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3)\nhuong_vao = "xuong"'), ('Nam', 0, 29.8, 6.6, 1.0, 'khoa = "Đường xuống Ải Thủy Môn đang được chuẩn bị."', 'vao = Vector3(0, 0, -3)\nhuong_vao = "len"'),
                                  ('Tay', -40.4, -14.4, 1.0, 7.0, 'toi = "res://canh/thuy/cho_noi/cho_noi.tscn"\ncong_den = "Dong"', 'vao = Vector3(3, 0, 0)\nhuong_vao = "phai"'), ('Dong', 40.4, -7.4, 1.0, 11.0, 'khoa = "Đường ra Cầu Cổng Đông đang được chuẩn bị."', 'vao = Vector3(-3, 0, 0)\nhuong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-18, 1.6, 17.6), (16, 1.6, 19.6), (-7.4, 1.5, -11.6), (24, 1.7, 18.4)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.86, 0.92, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
