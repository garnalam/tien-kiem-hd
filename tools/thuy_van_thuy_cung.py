"""Ban do Thuy 05 - Van Thuy Cung (Bich Thuy Cung): anh chot gen_ai/ban_do/thuy/y_tuong/van_thuy_cung_chot.png (ban 2),
   bo cuc user duyet 21/12/2026: gen_ai/ban_do/thuy/van_thuy_cung/ban_phac_bo_cuc.png. Do nghe: tools/thuy_chung.py, phan ho nuoc ngot cua tools/thuy_cho_noi.py.
   py -X utf8 tools/thuy_van_thuy_cung.py <thu-muc-project>   ->  canh/thuy/van_thuy_cung/
   Cung giua ho: nen cao, chinh dien ba tang mai, hai dien phu, san da bon day bia tron, ho tap (de tu tap truong duoi nuoc), bac nam xuong ho (ben cut),
   kho niem phong tren nen rieng chi qua cong sat, thuy ta tay bac (thuyen di Suong Ho, khoa), ben dong (thuyen ve Dai Tuyen Nguoi).
   Nuoc ngot: sen, ca chep, koi, vit, chuon chuon. Dung xong nuong lai bong soi nuoc: tools/_nuong_phan_chieu.gd."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

TH_ = G + '/gen_ai/ban_do/thuy/'; AI5 = TH_ + 'van_thuy_cung/ai/'; a5 = lambda k: Image.open(AI5 + k + '.png').convert('RGBA'); AI9 = TH_ + 'cho_noi/ai/'; a9 = lambda k: anh(k, AI9)
AI8 = TH_ + 'pho_kenh/ai/'; a8 = lambda k: anh(k, AI8); AI7 = TH_ + 'dai_tuyen_nguoi/ai/'; a7 = lambda k: anh(k, AI7)
OUT = G + '/canh/thuy/van_thuy_cung/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/van_thuy_cung/'
rng = np.random.default_rng(905); moc_chung.rng = rng
W0, D0 = 100., 84.; NUOC = -1.5; YN = 1.4; BC, BS_, BT = 1.15, 3.4, 1.0                 # nen dien cao YN; bac xuong ho: cao, dai doc, chieu nghi
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== cac vung ========================
cn4 = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
VUNG = [dict(ten='san', q=cn4(-32, 32, -19, 14), loai='da'), dict(ten='dien', q=cn4(-18, 18, -31, -19), loai='cao'), dict(ten='loi_kho', q=cn4(17.9, 20.8, -23.6, -21.4), loai='cao'),
        dict(ten='loi_go', q=cn4(-32, -27, -24.2, -18.6), loai='z'), dict(ten='thuy_ta', q=cn4(-40, -27, -30, -24), loai='x'), dict(ten='ben', q=cn4(31.6, 41, -.8, 5.6), loai='x'),
        dict(ten='bac', q=cn4(-21, 21, 14, 14 + BS_ + BT), loai='bac')]
HO = (-8.6, 8.6, -11.6, .6)                                                             # long ho tap (nuoc)
KHO = (21., 39., -32., -21.)                                                            # nen kho: khong vao duoc
def canh_cua(q): return zip(q, q[1:] + q[:1])
def trong(v, x, z, t=0.):
    o = np.ones_like(np.asarray(x, float), bool)
    for (a, b), (c_, d) in canh_cua(v['q']): L = math.hypot(c_ - a, d - b); o = o & (((c_ - a) * (z - b) - (d - b) * (x - a)) / L > -t)
    return o
def o_vung(x, z, bo=None, t=0.): return any(bool(trong(v, x, z, t)) for v in VUNG if v is not bo)
def trong_ho(x, z, t=0.): return (x > HO[0] - t) & (x < HO[1] + t) & (z > HO[2] - t) & (z < HO[3] + t)

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_)); n1, n2 = N(6), N(2)
SG_ = np.array(Image.open(AI9 + 'san_go.png').convert('RGB').resize((128, 128), Image.LANCZOS)).astype(float); SG_ = lum(SG_); SG_ = np.clip(SG_ / np.median(SG_), .3, 1.3); HV_ = 128 / 7
def van_go(u, v, mau, k=.78, seed=5):
    u, v = u / U, v / U; hg = np.floor(v / HV_).astype(int); r_ = np.random.default_rng(seed); tr = r_.uniform(-.07, .07, 211)[hg % 211]; dl = r_.integers(0, 128, 211)[hg % 211]; s = SG_[np.floor(v).astype(int) % 128, (np.floor(u).astype(int) + dl) % 128]
    return np.array(mau) * (1 + (s - 1) * k + tr + .03 * np.round(n1 * 1.4) / 1.4 + .012 * np.round(n2))[..., None]
L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .5
def lat_so2(u, v, mau, k=1., seed=5):
    i, j = np.floor(v).astype(int), np.floor(u).astype(int); r_ = np.random.default_rng(seed).uniform(-.05, .05, (211, 197))
    return np.array(mau) * (1 + (L_[i % L_.shape[0], j % L_.shape[1]] - 1) * k + r_[(i // 21) % 211, (j // 36) % 197] + .03 * np.round(n1[i % H_, j % W_] * 1.4) / 1.4 + .016 * np.round(n2[i % H_, j % W_]))[..., None]
san = lat_so2(xx, yy, (198., 189, 173)).astype(np.float32); M_V = {v['ten']: trong(v, XX, ZZ) for v in VUNG}
LN = da(H_, W_, .5); LN = lum(LN); LN = np.clip(LN / np.median(LN), .5, 1.2); LN = np.array((214., 204, 186)) * (1 + (LN - 1) * .5 + .03 * np.round(n1 * 1.4) / 1.4)[..., None]
s_ = M_V['san'] & (np.abs(XX) < 3.2) & ((ZZ > .6) | (ZZ < -11.6)); san[s_] = LN[s_]                                              # loi giua: da lat nho tu bac nam toi ho toi bac dien
for d_ in (np.abs(np.abs(XX) - 3.2),): s_ = M_V['san'] & (d_ < .14) & ((ZZ > .9) | (ZZ < -11.9)); san[s_] = (222, 214, 198)
s_ = M_V['san'] & (np.abs(np.minimum(np.minimum(XX + 32, 32 - XX), np.minimum(ZZ + 19, 14 - ZZ)) - .45) < .16); san[s_] = (220, 212, 196)      # vien da sat mep san
R_HO = np.maximum(np.maximum(HO[0] - .9 - XX, XX - HO[1] - .9), np.maximum(HO[2] - .9 - ZZ, ZZ - HO[3] - .9)); s_ = (R_HO < 0) & ~trong_ho(XX, ZZ); san[s_] = (lat_so2(xx, yy, (214., 205, 188), .6, 7))[s_]    # vanh da quanh ho
s_ = np.abs(R_HO) < .06; san[s_] *= .72
GO_M = dict(x=(214., 156, 104), z=(214., 156, 104))
m_go = np.zeros((H_, W_), bool)
for v in VUNG:
    if v['loai'] in GO_M: s_ = M_V[v['ten']] & ~M_V['san']; a = van_go(ZZ if v['loai'] == 'x' else XX, XX if v['loai'] == 'x' else ZZ, GO_M[v['loai']], seed=len(v['ten']) + 3); san[s_] = a[s_]; m_go |= s_
for x in (-25.8, -20.6, 20.6, 25.8):                                                     # bong chan bia
    for z in (-14.4, -11.8, -9.2, -6.6, -4.0, -1.4): s_ = (np.abs(XX - x) < 1.25) & (ZZ > z - .2) & (ZZ < z + .85); san[s_] *= (.80 + .2 * np.clip((ZZ[s_] - z - .2) / .65, 0, 1))[:, None]
VC = np.zeros((H_, W_), bool); VC |= (XX > -18.2) & (XX < 18.2) & (ZZ < -19) & (ZZ > -19.9); san *= (1 - .30 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]     # bong chan tuong nen dien
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.7
for nguong, he in ((0, .90), (.5, .92)): san[(q > nguong)] *= he
m_di = (M_V['san'] | m_go) & ~trong_ho(XX, ZZ) & ~M_V['bac']
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214)) for h, w in ((2, 2), (2, 3), (3, 2))]
def rai(n, f):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and m_di[Y, X]: nen.paste(CANH_[rng.integers(6)], (X, Y))
rai(120, lambda: (-14 + rng.normal(0, 2.6), -15.8 + rng.normal(0, 1.4))); rai(120, lambda: (14 + rng.normal(0, 3), -17.6 + rng.normal(0, 1.6))); rai(90, lambda: (rng.normal(0, 14), rng.uniform(-18, 13)))
_a = np.array(nen); _a[..., 3] = np.where(m_di, 255, 0); Image.fromarray(_a).save(OUT + 'nen.png')
def mat_tren(x0, x1, z0, z1, mau, seed, loi=None):
    """anh mat tren nen cao: cung kieu lat da voi san"""
    w, h = round((x1 - x0) / U), round((z1 - z0) / U); v_, u_ = np.mgrid[0:h, 0:w]; t = lat_so2(u_ + 37, v_ + 11, mau, 1., seed)
    if loi: X_ = x0 + (u_ + .5) * U; s_ = np.abs(X_ - loi[0]) < loi[1]; t[s_] = LN[v_[s_] % H_, u_[s_] % W_]; t[np.abs(np.abs(X_ - loi[0]) - loi[1]) < .12] = (224, 216, 200)
    t[:4] = t[:4] * .86; return Image.fromarray(np.dstack([t.clip(0, 255), np.full((h, w), 255.)]).astype(np.uint8))
del san

# ======================== chat lieu ========================
SAN_N = toi(VAN_S, (1.16, 1.08, .96), .05); GC = toi(GO_S, (1.28, .92, .82)); SAT = phang((58, 60, 68)); SAT2 = phang((84, 86, 94)); VXD = phang((44, 70, 128))
GT = gach(256, 78, (204., 196, 182), 13, 32, 3); GT2 = gach(256, 78, (176., 172, 166), 13, 28, 4); GD_ = gach(150, 60, (192., 184, 170), 12, 30, 5)
KE2 = toi(KE, (1.08, 1.05, 1.0))
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox())
def co_song(m, x, y, z, tl, g=.46, goc=0):
    i0 = len(m.v); w, h = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl; n = 7; H = CO_S.height
    for i in range(n): r0, r1 = H * i // n, H * (i + 1) // n; b = CO_S.crop((0, r0, CO_S.width, r1)); ya, yb = y - r1 * U * DOC * tl, y - r0 * U * DOC * tl; _qa(m, b, (-w, ya, 0), (w, ya, 0), (w, yb, 0), (-w, yb, 0), (0, 0, 1))
    vai_rung(m, i0, lambda p: g * max(0, y - p[1]) / h); xoay_m(m, goc, x, z, i0)
def nang(m, i0, dy): m.v[i0:] = [np.asarray(p, float) + (0, dy, 0) for p in m.v[i0:]]
RANH = []; TRU = []
def ranh(a_, b_, day=.9): d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, day, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))
def R_(x0, x1, z0, z1): RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
def ke_thang(m, a, b, y_tren, goc_n):
    """tuong ke da tu y_tren xuong duoi nuoc, chay tu a toi b, mat nhin ve goc_n (0 = nam)"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); i0 = len(m.v); k = max(1, round(L / 1.5)); X = np.linspace(-L / 2, L / 2, k + 1)
    for j, (u, w) in enumerate(zip(X, X[1:])): hop6(m, u + .012, w - .012, -.16, .10 + .015 * (j % 3), .14, -.42, (DAB, DAN_, DAB)[j % 3]); t = KE2.crop((36 * (j % 8), 0, 36 * (j % 8) + 37, 64)); _qa(m, t, (u, -64 * U * DOC, 0), (w, -64 * U * DOC, 0), (w, 0, 0), (u, 0, 0), (0, 0, 1))
    nang(m, i0, y_tren); xoay_m(m, goc_n, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, i0)
def lc(m, a, b, y=0.):
    """lan can da tu a toi b (song song truc), dat o do cao y"""
    i0 = len(m.v); lan_can(m, a, b, 'x' if abs(b[1] - a[1]) < 1e-6 else 'z'); nang(m, i0, y)

# ======================== mep san: ke da, lan can, san go ========================
mk, ml, mg = M(at), M(at), M(at); GV = [toi(VG1, (1.06, 1.0, .9)), toi(VG2, (1.0, .92, .82)), toi(VG3, (1.0, .95, .86))]
CHO_LEN = [(36.6, -.8, 3.0), (36.6, 5.6, 3.0), (-40.0, -27.0, 3.4)]                     # cho len thuyen: khong chang day
def mep(v):
    o = []
    for p, r in canh_cua(v['q']):
        p, r = np.array(p, float), np.array(r, float); L = np.hypot(*(r - p)); u = (r - p) / L; n = np.array((u[1], -u[0])); t = np.arange(.05, L, .1); ok = [not o_vung(*(p + u * s + n * .15), bo=v) for s in t]; f = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0]))))
        for a_, b_ in zip(f[::2], f[1::2]):
            if (b_ - a_) * .1 > .3: o.append((p + u * a_ * .1, p + u * min(L, b_ * .1), n))
    return o
for v in VUNG:
    if v['loai'] in ('cao', 'bac'): continue
    for a_, b_, n in mep(v):
        L = np.hypot(*(b_ - a_)); goc = math.degrees(math.atan2(n[0], n[1])); c_ = (a_ + b_) / 2; cg, sg = math.cos(math.radians(goc)), math.sin(math.radians(goc)); at_ = lambda x, z: (c_[0] + x * cg + z * sg, c_[1] - x * sg + z * cg)
        if v['loai'] == 'da':
            ke_thang(mk, a_, b_, 0., goc)
            if L > 4: i0 = len(ml.v); lan_can(ml, (-L / 2 + .3, -.28), (L / 2 - .3, -.28), 'x'); xoay_m(ml, goc, *c_, i0)
            ranh(at_(-L / 2, -.3), at_(L / 2, -.3)); continue
        i0 = len(mg.v); x = -L / 2; j = 0; doc = abs(n[1]) > .5 if v['loai'] == 'x' else abs(n[0]) > .5
        while doc and x < L / 2 - .05:
            w = min(L / 2, x + .76); ra = rng.uniform(.04, .16); t = GV[rng.integers(3)]; hop6(mg, x + .02, w - .02, -.10, .045 + rng.uniform(0, .02), ra, -.20, t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 6)), t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 12)), GO_D); x = w; j += 1
        if not doc: hop6(mg, -L / 2, L / 2, -.12, .07, .10, -.24, GV[0], GV[2])
        hop6(mg, -L / 2, L / 2, -.48, -.10, .0, -.30, GO_T); hop6(mg, -L / 2, L / 2, -1.02, -.84, -.06, -.24, GO_T)
        k = max(1, round(L / 2.9)); X = np.linspace(-L / 2 + .12, L / 2 - .12, k + 1); ho = [any(math.hypot(at_(x, 0)[0] - hx, at_(x, 0)[1] - hz) < hr for hx, hz, hr in CHO_LEN) for x in X]
        for x, h in zip(X, ho):
            if any(math.hypot(at_(x, -.05)[0] - a, at_(x, -.05)[1] - b) < .42 for a, b in TRU): continue
            tru_go(mg, x, -.02, .42 if h else 1.1, .19); TRU.append(at_(x, -.05))
        for a1, b1, h1, h2 in zip(X, X[1:], ho, ho[1:]):
            if not (h1 or h2): day_vong(mg, (a1, .90, 0), (b1, .90, 0), .26)
            if n[1] > .3 and b1 - a1 > 1.6: thanh(mg, (a1 + .1, -.5, -.1), (b1 - .1, -1.5, -.1), .1, .12, GO_T); thanh(mg, (b1 - .1, -.5, -.16), (a1 + .1, -1.5, -.16), .1, .12, GO_T)
        xoay_m(mg, goc, *c_, i0); ranh(at_(-L / 2, -.3), at_(L / 2, -.3), .9)
for x in np.arange(-39.4, -27.1, 2.4):                                                  # coc chong san go thuy ta, loi go
    for z in (-29.6, -26.8, -24.4): hop6(mg, x - .2, x + .2, -3, -.1, z + .2, z - .2, GO_S)
for z in np.arange(-23.4, -18.9, 2.2):
    for x in (-31.6, -27.4): hop6(mg, x - .2, x + .2, -3, -.1, z + .2, z - .2, GO_S)
for x in np.arange(32.4, 41, 2.2):
    for z in (-.4, 2.4, 5.2): hop6(mg, x - .2, x + .2, -3, -.1, z + .2, z - .2, GO_S)

# ======================== ho tap: vanh, tuong trong, bac xuong nuoc ========================
def bac_xuong(m, w, cao, sau, n, tham, MAT=GD_):
    """bac da ha dan xuong nuoc: z = 0 mep tren (y 0), z duong ra nuoc; chieu nghi o cuoi"""
    d, h = sau / n, cao / n
    for i in range(n): z = i * d; y = -(i + 1) * h; hop6(m, -w / 2, w / 2, -3.2, y + .02, z + d + .02, z, MAT, toi(DAN_, (1.0 - .03 * i, 1.0 - .03 * i, 1.0 - .02 * i)))
    hop6(m, -w / 2, w / 2, -3.2, -cao, sau + tham, sau + .02, MAT, DAN_)      # thap hon bac cuoi .02 va bat dau sau no: khong trung mat
    for e in (-1, 1):
        x0, x1 = sorted((e * (w / 2 - .02), e * (w / 2 + .42)))
        for i in range(n): hop6(m, x0, x1, -3.2, -(i + .5) * h + .52, (i + 1) * d + .005, i * d, MAT, DAN_)
        hop6(m, x0, x1, -3.2, -cao + .52, sau + tham + .02, sau, MAT, DAN_); hop6(m, x0 - .06, x1 + .06, .4, .52, .3, -.3, DAN_)
MATC = []
def bac_nuoc(ten, m, cx, z_mep, huong, w, cao, sau, n, tham):
    """bac xuong nuoc ve phia nam (huong 1) hoac bac (huong -1); MatCao di xuong duoc"""
    i0 = len(m.v); bac_xuong(m, w, cao, sau, n, tham); xoay_m(m, 0 if huong > 0 else 180, cx, z_mep, i0)
    z1, z2 = z_mep + huong * sau, z_mep + huong * (sau + tham)
    MATC.append((ten, (cx, 0, z_mep), (cx, -cao, z1), w - .05, -cao, [(cx - w / 2, z1), (cx + w / 2, z1), (cx + w / 2, z2), (cx - w / 2, z2)]))
    for e in (-1, 1): ranh((cx + e * (w / 2 + .2), z_mep), (cx + e * (w / 2 + .2), z2), .4)
    ranh((cx - w / 2, z2 + huong * .2), (cx + w / 2, z2 + huong * .2), .4)
mh = M(at)
for (a, b), goc in ((((HO[0], HO[2]), (HO[1], HO[2])), 0), (((HO[1], HO[3]), (HO[0], HO[3])), 180), (((HO[0], HO[3]), (HO[0], HO[2])), 90), (((HO[1], HO[2]), (HO[1], HO[3])), -90)): ke_thang(mh, a, b, 0., goc)      # tuong ho: mat ke nhin vao long ho
mb = M(at); bac_nuoc('HoBac', mb, 0, HO[2], 1, 6.0, BC, 2.4, 6, .8); bac_nuoc('HoNam', mb, 0, HO[3], -1, 6.0, BC, 2.4, 6, .8)
for (a, b), lo in ((((HO[0] - .32, HO[2] - .32), (HO[1] + .32, HO[2] - .32)), (-3.4, 3.4)), (((HO[0] - .32, HO[3] + .32), (HO[1] + .32, HO[3] + .32)), (-3.4, 3.4))):
    for x0, x1 in ((a[0], lo[0]), (lo[1], b[0])): lc(ml, (x0, a[1]), (x1, a[1]))
for x in (HO[0] - .32, HO[1] + .32): lc(ml, (x, HO[2] - .32), (x, HO[3] + .32))
for z, s in ((HO[2], -1), (HO[3], 1)):
    for x0, x1 in ((HO[0], -3.2), (3.2, HO[1])): ranh((x0, z + s * .1), (x1, z + s * .1), .5)
for x, s in ((HO[0], -1), (HO[1], 1)): ranh((x + s * .1, HO[2]), (x + s * .1, HO[3]), .5)
bac_nuoc('BacNam', mb, 0, 14., 1, 42.0, BC, BS_, 6, BT)
MH['ke_san'], MH['lan_can'], MH['san_go'], MH['ho_tap'], MH['bac_da'] = mk, ml, mg, mh, mb

# ======================== nen dien, loi sang kho, nen kho, cong sat ========================
m = M(at); ZF = -19.
for (a, b), goc in ((((-18, -31), (-18, ZF)), -90), (((18, -31), (-18, -31)), 180), (((18, ZF), (18, -21.4)), 90), (((18, -23.6), (18, -31)), 90), (((17.9, -23.6), (20.8, -23.6)), 180), (((20.8, -21.4), (17.9, -21.4)), 0)): ke_thang(m, a, b, YN, goc)
for x0, x1 in ((-18, -3.2), (3.2, 18)):                                                # mat truoc nen dien nhin xuong san: da xay, go chan, mui da
    _qa(m, lat2(GT, (x1 - x0) / U, YN * .839 / U), (x0, 0, ZF), (x1, 0, ZF), (x1, YN, ZF), (x0, YN, ZF), (0, 0, 1)); hop6(m, x0, x1, 0, .22, ZF + .14, ZF - .1, DAM_); hop6(m, x0 - .05, x1 + .05, YN - .14, YN + .06, ZF + .16, ZF - .2, DAN_)
    for x in np.arange(x0 + 2.2, x1 - 1.4, 3.6): hop6(m, x - 1.2, x + 1.2, .36, YN - .34, ZF + .06, ZF, toi(GT, (.92, .92, .94))); hop6(m, x - 1.3, x + 1.3, YN - .34, YN - .26, ZF + .1, ZF, DAN_)
_qa(m, mat_tren(-18, 18, -31, ZF, (206., 198, 184), 11, (0, 2.6)), (-18, YN, ZF), (18, YN, ZF), (18, YN, -31), (-18, YN, -31), (0, 1, 0))
_qa(m, mat_tren(17.9, 20.8, -23.6, -21.4, (206., 198, 184), 12), (17.9, YN, -21.4), (20.8, YN, -21.4), (20.8, YN, -23.6), (17.9, YN, -23.6), (0, 1, 0))
i0 = len(m.v); cau_thang(m, 6.0, YN, 2.4, DAN_, DAB, DAB, DAN_, .46, .34); xoay_m(m, 0, 0, ZF + 2.4, i0)
for x0, x1 in ((-17.7, -3.4), (3.4, 17.7)): lc(m, (x0, ZF - .3), (x1, ZF - .3), YN)
lc(m, (-17.7, ZF - .3), (-17.7, -30.7), YN); lc(m, (17.7, ZF - .3), (17.7, -21.6), YN); lc(m, (17.7, -23.4), (17.7, -30.7), YN); lc(m, (-17.7, -30.7), (17.7, -30.7), YN)
for z in (-23.3, -21.7): lc(m, (18.2, z), (20.4, z), YN)
for x in (-3.4, 3.4): hop6(m, x - .34, x + .34, YN, YN + 1.5, ZF - .0, ZF - .7, DAB, DAN_); hop6(m, x - .42, x + .42, YN + 1.5, YN + 1.66, ZF + .08, ZF - .78, DAN_); tien(m, [(.26, YN + 1.66), (.3, YN + 1.9), (.18, YN + 2.12), (0, YN + 2.2)], DAN_, 10, 40, x, ZF - .35)
for x0, x1 in ((-18, -3.2), (3.2, 18)): ranh((x0, ZF - .1), (x1, ZF - .1), .5)
for e in (-1, 1): ranh((e * 3.3, ZF), (e * 3.3, ZF + 2.4), .3)
ranh((-17.7, ZF), (-17.7, -31), .6); ranh((-18, -30.8), (18, -30.8), .6); ranh((17.7, ZF), (17.7, -21.4), .6); ranh((17.7, -23.6), (17.7, -31), .6); ranh((17.9, -23.5), (20.8, -23.5), .3); ranh((17.9, -21.5), (20.8, -21.5), .3)
# nen kho: da xam, ke bon phia, lan can
for (a, b), goc in ((((KHO[0], KHO[3]), (KHO[1], KHO[3])), 0), (((KHO[1], KHO[3]), (KHO[1], KHO[2])), 90), (((KHO[1], KHO[2]), (KHO[0], KHO[2])), 180), (((KHO[0], KHO[2]), (KHO[0], -23.6)), -90), (((KHO[0], -21.4), (KHO[0], KHO[3])), -90)): ke_thang(m, a, b, YN, goc)
_qa(m, mat_tren(KHO[0], KHO[1], KHO[2], KHO[3], (184., 180, 172), 13, (30, 1.6)), (KHO[0], YN, KHO[3]), (KHO[1], YN, KHO[3]), (KHO[1], YN, KHO[2]), (KHO[0], YN, KHO[2]), (0, 1, 0))
lc(m, (KHO[0] + .3, KHO[3] - .3), (KHO[1] - .3, KHO[3] - .3), YN); lc(m, (KHO[1] - .3, KHO[3] - .3), (KHO[1] - .3, KHO[2] + .3), YN); lc(m, (KHO[0] + .3, KHO[3] - .3), (KHO[0] + .3, -21.5), YN); lc(m, (KHO[0] + .3, -23.5), (KHO[0] + .3, KHO[2] + .3), YN)
XS = 20.8                                                                              # cong sat: hai tru da, song sat, xich, khoa dong
for z in (-23.75, -21.25): hop6(m, XS - .4, XS + .4, YN, YN + 3.0, z + .4, z - .4, GT2, DAN_); hop6(m, XS - .5, XS + .5, YN + 3.0, YN + 3.2, z + .5, z - .5, DAN_); tien(m, [(.34, YN + 3.2), (.38, YN + 3.46), (.2, YN + 3.7), (0, YN + 3.8)], DAM_, 10, 40, XS, z)
hop6(m, XS - .14, XS + .14, YN + 2.5, YN + 2.72, -21.25, -23.75, SAT); hop6(m, XS - .14, XS + .14, YN + .14, YN + .3, -21.25, -23.75, SAT); hop6(m, XS - .12, XS + .12, YN + 1.3, YN + 1.42, -21.25, -23.75, SAT)
for z in np.arange(-23.4, -21.5, .24): hop6(m, XS - .05, XS + .05, YN, YN + 2.95, z + .045, z - .045, SAT2); tien(m, [(.07, YN + 2.95), (0, YN + 3.12)], SAT2, 6, 10, XS, z)
for a_, b_ in (((XS - .18, YN + .6, -23.3), (XS - .18, YN + 2.2, -21.7)), ((XS - .18, YN + 2.2, -23.3), (XS - .18, YN + .6, -21.7))): thanh(m, a_, b_, .07, .07, phang((118, 112, 104)))
LOCK = a5('cua_kho').crop((38, 34, 58, 62))
MH['nen_dien'] = m; R_(XS - .3, XS + .3, -23.8, -21.2)
m = M(at); dun_khoi(m, LOCK, .12, 0, YN + 1.0, 0, .62); xoay_m(m, -90, XS - .24, -22.5); MH['khoa_sat'] = m

# ======================== chinh dien ba tang mai ========================
CD = a5('cua_dien').crop((0, 0, 192, 83)); FA = Image.fromarray(np.concatenate([np.array(CD)] * 3, 1))
def chinh_dien():
    m = M(at); y0 = YN; XB0, XB1, ZF_, ZB_ = -8.6, 8.6, -25.4, -30.4
    hop6(m, -10.4, 10.4, y0, y0 + .30, -23.6, -31.0, GD_, DAN_); hop6(m, -10.5, 10.5, y0 + .26, y0 + .40, -23.5, -31.1, DAN_); y1 = y0 + .40
    hop6(m, -2.6, 2.6, y0, y0 + .2, -23.2, -23.6, DAN_)
    h1 = 3.5; pw = round((XB1 - XB0) / U); ph = round(h1 * .839 / U); sc = ph / 83; f_ = FA.resize((round(FA.width * sc), ph), Image.NEAREST); x_ = (f_.width - pw) // 2; f_ = f_.crop((x_, 0, x_ + pw, ph))
    _qa(m, f_, (XB0, y1, ZF_), (XB1, y1, ZF_), (XB1, y1 + h1, ZF_), (XB0, y1 + h1, ZF_), (0, 0, 1)); hop6(m, XB0, XB1, y1 + h1, y1 + h1 + .9, ZF_, ZF_ - .2, VXD)
    for x, n_ in ((XB0, -1), (XB1, 1)): A, B = (ZB_, ZF_) if n_ < 0 else (ZF_, ZB_); _qa(m, lat2(TB, (ZF_ - ZB_) / U, (h1 + .9) * .839 / U), (x, y1, A), (x, y1, B), (x, y1 + h1 + .9, B), (x, y1 + h1 + .9, A), (n_, 0, 0))
    _qa(m, lat2(TG, (XB1 - XB0) / U, (h1 + .9) * .839 / U), (XB1, y1, ZB_), (XB0, y1, ZB_), (XB0, y1 + h1 + .9, ZB_), (XB1, y1 + h1 + .9, ZB_), (0, 0, -1))
    XC = np.linspace(-9.6, 9.6, 7); yc = y1 + h1 + .7
    for x in XC:
        for z in (-24.2, -30.6): hop6(m, x - .2, x + .2, y1, yc, z + .2, z - .2, GC); hop6(m, x - .3, x + .3, y1, y1 + .24, z + .3, z - .3, DAN_); hop6(m, x - .25, x + .25, yc - .62, yc - .5, z + .25, z - .25, DONG)
        hop6(m, x - .1, x + .1, yc - .3, yc - .06, -24.2, ZF_, GO_X)
    for z in (-24.2, -30.6): hop6(m, -9.9, 9.9, yc - .14, yc + .2, z + .22, z - .22, GO_X); hop6(m, -9.8, 9.8, yc - .5, yc - .36, z + .16, z - .16, VXD)
    for x in (-9.6, 9.6): hop6(m, x - .14, x + .14, yc - .14, yc + .2, -24.2, -30.6, GO_X)
    for a, b in zip(XC, XC[1:]):
        for x, s in ((a, 1), (b, -1)): thanh(m, (x + s * .18, yc - 1.25, -24.2), (x + s * .95, yc - .45, -24.2), .12, .15, GO_X)
        den_treo(m, (a + b) / 2, yc - .45, -24.15, .6, .14, .12)
    MH['chinh_dien'] = m
    m = M(at); Y1 = mai_lon(m, -11.5, 11.5, -27.4, 4.6, yc + .3, 2.7, (3.4, 3.4), 1.05, cat_=.5, kt=1.3)
    y2 = Y1 - .25; X2 = 7.6; h2 = 1.75
    hop6(m, -X2, X2, y2, y2 + h2, -25.9, -29.0, VAN_N); hop6(m, -X2 - .05, X2 + .05, y2 + .1, y2 + .26, -25.84, -29.06, GO_X)
    for x in np.linspace(-X2, X2, 9): hop6(m, x - .15, x + .15, y2, y2 + h2, -25.76, -26.06, GC)
    for x in np.linspace(-X2 + .95, X2 - .95, 8): hop6(m, x - .46, x + .46, y2 + .5, y2 + 1.3, -25.82, -25.9, phang((236, 226, 196))); [hop6(m, x + o_ - .03, x + o_ + .03, y2 + .5, y2 + 1.3, -25.78, -25.84, GO_T) for o_ in (-.24, 0, .24)]; hop6(m, x - .46, x + .46, y2 + .88, y2 + .94, -25.78, -25.84, GO_T)
    BH = phang((34, 52, 102)); hop6(m, -1.9, 1.9, y2 + .2, y2 + 1.6, -25.6, -25.76, BH); [hop6(m, -2.0, 2.0, y_, y_ + .12, -25.56, -25.8, DONG) for y_ in (y2 + .14, y2 + 1.6)]; [hop6(m, x - .06, x + .06, y2 + .14, y2 + 1.72, -25.56, -25.8, DONG) for x in (-2.0, 2.0)]
    dun_khoi(m, a7('huy_vang'), .08, 0, y2 + .36, -25.5, .32)
    Y2 = mai_lon(m, -9.5, 9.5, -27.45, 3.3, y2 + h2 - .15, 2.3, (2.9, 2.9), 1.0, cat_=.5, kt=1.3)
    y3 = Y2 - .25; X3 = 5.6; h3 = 1.45
    hop6(m, -X3, X3, y3, y3 + h3, -26.4, -28.6, VAN_N)
    for x in np.linspace(-X3, X3, 7): hop6(m, x - .14, x + .14, y3, y3 + h3, -26.3, -26.56, GC)
    for x in np.linspace(-X3 + .95, X3 - .95, 6): hop6(m, x - .4, x + .4, y3 + .35, y3 + 1.0, -26.36, -26.42, phang((236, 226, 196))); hop6(m, x - .03, x + .03, y3 + .35, y3 + 1.0, -26.3, -26.36, GO_T)
    Y3 = mai_lon(m, -7.3, 7.3, -27.5, 2.6, y3 + h3 - .12, 2.2, (2.5, 2.5), .95, kt=1.3)
    yr = y3 + h3 - .12 + 2.2 + .44; tien(m, [(.36, yr), (.42, yr + .2), (.24, yr + .42), (.34, yr + .66), (.16, yr + .96), (0, yr + 1.2)], DONG, 12, 46, 0, -27.5)      # ho lo vang giua noc
    MH['mai_dien'] = m
chinh_dien()
dai_nha('dien_t', -14.2, -25.6, -30.2, 4.2); dai_nha('dien_p', 14.2, -25.6, -30.2, 4.2)
for e in (-1, 1): R_(*sorted((e * 11.1, e * 17.3)), -30.8, -23.8)
R_(-10.5, 10.5, -31.0, -23.6)

# ======================== nha kho niem phong ========================
def nha_kho():
    m = M(at); y0 = YN; X0_, X1_, ZF_, ZB_ = 24., 36., -25., -31.2; h = 3.6
    hop6(m, X0_ - .4, X1_ + .4, y0, y0 + .3, ZF_ + .5, ZB_ - .4, GT2, DAN_)
    y1 = y0 + .3
    for x0, x1 in ((X0_, 28.4), (31.6, X1_)): _qa(m, lat2(GT2, (x1 - x0) / U, h * .839 / U), (x0, y1, ZF_), (x1, y1, ZF_), (x1, y1 + h, ZF_), (x0, y1 + h, ZF_), (0, 0, 1))
    hop6(m, 28.4, 31.6, y1 + 3.1, y1 + h, ZF_, ZF_ - .2, GT2); CK = a5('cua_kho'); tl = 3.2 / (CK.width * U); _qa(m, CK, (28.4, y1, ZF_ - .25), (31.6, y1, ZF_ - .25), (31.6, y1 + 3.1, ZF_ - .25), (28.4, y1 + 3.1, ZF_ - .25), (0, 0, 1))
    for x in (28.4, 31.6): hop6(m, x - .16, x + .16, y1, y1 + 3.2, ZF_ + .1, ZF_ - .28, DAM_)
    hop6(m, 28.2, 31.8, y1 + 3.1, y1 + 3.34, ZF_ + .14, ZF_ - .28, DAM_)
    NP = phang((242, 238, 226)); DOS = phang((184, 44, 40))                                # hai dai giay niem chéo qua cua, dau son do
    for a_, b_ in (((28.7, y1 + .6), (31.3, y1 + 2.6)), ((28.7, y1 + 2.6), (31.3, y1 + .6))): thanh(m, (a_[0], a_[1], ZF_ + .02), (b_[0], b_[1], ZF_ + .02), .2, .02, NP)
    hop6(m, 29.75, 30.25, y1 + 1.36, y1 + 1.84, ZF_ + .06, ZF_ + .03, DOS)
    for x in (26.0, 34.0):                                                                 # cua so nho song sat
        hop6(m, x - .7, x + .7, y1 + 1.9, y1 + 2.8, ZF_ + .02, ZF_ - .05, phang((30, 30, 36)))
        for xx_ in np.linspace(x - .55, x + .55, 5): hop6(m, xx_ - .04, xx_ + .04, y1 + 1.9, y1 + 2.8, ZF_ + .06, ZF_ + .0, SAT2)
        hop6(m, x - .82, x + .82, y1 + 1.78, y1 + 1.9, ZF_ + .1, ZF_ - .06, DAN_); hop6(m, x - .82, x + .82, y1 + 2.8, y1 + 2.92, ZF_ + .1, ZF_ - .06, DAN_)
    for x, n_ in ((X0_, -1), (X1_, 1)): A, B = (ZB_, ZF_) if n_ < 0 else (ZF_, ZB_); _qa(m, lat2(GT2, (ZF_ - ZB_) / U, h * .839 / U), (x, y1, A), (x, y1, B), (x, y1 + h, B), (x, y1 + h, A), (n_, 0, 0))
    _qa(m, lat2(GT2, (X1_ - X0_) / U, h * .839 / U), (X1_, y1, ZB_), (X0_, y1, ZB_), (X0_, y1 + h, ZB_), (X1_, y1 + h, ZB_), (0, 0, -1))
    hop6(m, X0_ - .1, X1_ + .1, y1 + h - .2, y1 + h + .1, ZF_ + .12, ZB_ - .12, GO_X)
    for x in (27.6, 32.4): den_treo(m, x, y1 + 3.4, ZF_ + .3, .58, .12, .1)
    MH['nha_kho'] = m; m = M(at); mai_lon(m, X0_ - 1.3, X1_ + 1.3, (ZF_ + ZB_) / 2, (ZF_ - ZB_) / 2 + 1.1, y1 + h + .2, 2.4, (2.6, 2.6), .8, kt=1.3); MH['mai_kho'] = m
nha_kho()

# ======================== thuy ta tay bac ========================
def thuy_ta():
    m = M(at); x0, x1, z0, z1, h = -38.8, -31.2, -29.2, -24.8, 3.4
    for x in (x0, (x0 + x1) / 2, x1):
        for z in (z0, z1): hop6(m, x - .17, x + .17, 0, h, z + .17, z - .17, GC); hop6(m, x - .26, x + .26, 0, .2, z + .26, z - .26, GO_T); hop6(m, x - .22, x + .22, h - .6, h - .48, z + .22, z - .22, DONG)
    for z in (z0, z1): hop6(m, x0 - .2, x1 + .2, h - .1, h + .2, z + .16, z - .16, GO_X)
    for x in (x0, x1): hop6(m, x - .16, x + .16, h - .1, h + .2, z1, z0, GO_X)
    for a, b, z in ((x0, x1, z0),): hop6(m, a, b, .42, .52, z + .08, z - .08, GO_X); hop6(m, a, b, .9, 1.0, z + .1, z - .1, GO_X); [hop6(m, xx_ - .04, xx_ + .04, .52, .9, z + .05, z - .05, GO_S) for xx_ in np.arange(a + .3, b, .4)]
    for x in (-37.0, -33.0): hop6(m, x - .8, x + .8, 0, .46, z0 + 1.0, z0 + .5, GO_X, SAN_N)      # ghe dai sat lan can sau
    hop6(m, -35.6, -34.4, 0, .66, -26.6, -27.4, GO_X, SAN_N); dun_khoi(m, LDA[1], .2, -35.0, .66, -26.9, .2)
    for x in (x0 + 1.9, x1 - 1.9): den_treo(m, x, h - .1, z1 + .02, .58, .14, .12)
    co_song(m, x1 + .1, h - .2, z1 + .1, .4, .5)
    MH['thuy_ta'] = m; m = M(at); mai_lon(m, x0 - 1.4, x1 + 1.4, (z0 + z1) / 2, (z1 - z0) / 2 + 1.2, h + .3, 1.9, (2.2, 2.2), .95, kt=1.3); MH['mai_thuy_ta'] = m
thuy_ta(); R_(-38.9, -31.1, -29.5, -28.9); R_(-37.9, -32.1, -28.9, -28.1); R_(-35.7, -34.3, -27.5, -26.5)

# ======================== thuyen ========================
THUYEN = [('do_dong_b', 36.6, 8.0, -90, 2.6, 7.4), ('do_dong_n', 36.6, -3.2, 90, 2.6, 7.4), ('do_suong', -42.4, -27.0, 0, 2.4, 6.8), ('do_nam_t', -14.0, 20.8, 90, 2.2, 6.4), ('do_nam_p', 14.0, 20.8, -90, 2.2, 6.4)]
for k, x, z, g, B, L in THUYEN: thuyen_nho(k, L, B, dict(do_suong=phang((70, 66, 76)), do_dong_n=phang((52, 46, 44))).get(k, SON_L), False)
m = MH['do_suong']; hop6(m, -.5, .5, .62, .74, 1.6, 1.0, VG2); co_song(m, 0, 2.3, -2.4, .34, .5)
co_song(MH['do_dong_b'], 0, 2.32, -3.0, .34, .5); thung(MH['do_dong_b'], .3, .34, 2.6, .5, 1, 6)
NIEM, DAU_ = phang((242, 238, 226)), phang((184, 44, 40))
def thung_niem(m, x, y, z, s, k, q):
    """thung hang lau da niem: hai dai giay cheo, dau son do"""
    thung(m, x, y, z, s, k, q); i0 = len(m.v); h = s * .92; f = s / 2 + .10
    for a_, b_ in (((-s * .42, .16, f), (s * .42, h - .1, f)), ((-s * .42, h - .1, f + .02), (s * .42, .16, f + .02))): thanh(m, a_, b_, .13 * s, .02, NIEM)
    hop6(m, -s * .13, s * .13, h / 2 - s * .1, h / 2 + s * .14, f + .06, f + .035, DAU_); nang(m, i0, y); xoay_m(m, q, x, z, i0)
for d_ in ((.2, .34, 2.5, .62, 0, 8), (-.4, .34, -2.3, .58, 1, -10)): thung_niem(MH['do_dong_n'], *d_)      # thuyen lau vua bat: than den, khong co, con hai thung chua khieng
m = M(at)
for d_ in ((-.62, 0, 0, 1.0, 0, -4), (.58, 0, .08, .95, 1, 6), (-.02, .94, .02, .86, 2, 3)): thung_niem(m, *d_)
MH['thung_lau'] = m

# ======================== do dac ========================
BIA = a5('bia_da'); BIA_ = [toi(BIA.crop(o), k_) for o, k_ in (((6, 4, 63, 125), (1.0, 1.0, 1.0)), ((68, 4, 125, 125), (.98, 1.0, 1.02)), ((128, 4, 185, 125), (1.02, 1.0, .97)))]
for i, b in enumerate(BIA_):
    m = M(at); tl = .56; dun_khoi(m, b, .3, 0, .32, .15, tl, sau=True); hop6(m, -.92, .92, 0, .2, .55, -.45, DAB); hop6(m, -.8, .8, .2, .34, .44, -.34, DAN_); MH[f'bia_{i}'] = m
LH = a5('lu_huong'); LUH, NHANG, DINH = [LH.crop(o) for o in ((9, 9, 79, 89), (88, 10, 112, 88), (117, 35, 179, 89))]
m = M(at); hop6(m, -1.0, 1.0, 0, .34, 1.0, -1.0, DAB, DAN_); hop6(m, -.86, .86, .34, .46, .86, -.86, DAN_); dun_khoi(m, LUH, .9, 0, .46, .45, .78, sau=True); MH['lu_huong'] = m
m = M(at); dun_khoi(m, NHANG, .16, 0, 0, .08, .7, sau=True); MH['gia_nhang'] = m
m = M(at); hop6(m, -.9, .9, 0, .2, .7, -.7, DAB); dun_khoi(m, DINH, .9, 0, .2, .45, .62, sau=True); MH['dinh_vuong'] = m
TC = a5('tung_canh'); TCH, NONB, TDA = [TC.crop(o) for o in ((4, 4, 66, 93), (70, 4, 121, 93), (127, 4, 189, 93))]
khoi('tung_chau', TCH, 18, 4, 1.05); khoi('non_bo', NONB, 16, 4, 1.0); khoi('tung_da', TDA, 18, 4, 1.15)
CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.4, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 5, 1.5, .3)
m = M(at); hop6(m, -1.5, 1.5, 0, .18, 1.5, -1.5, DAM_, DAN_); hop6(m, -1.4, 1.4, .18, .72, 1.4, -1.4, GT); hop6(m, -1.42, 1.42, .34, .54, 1.42, -1.42, VXD); hop6(m, -1.22, 1.22, .60, .76, 1.22, -1.22, phang((92, 70, 52)))
for a_ in (-1, 1): hop6(m, -1.52, 1.52, .72, .88, a_ * 1.38 + .14, a_ * 1.38 - .14, DAN_); hop6(m, *sorted((a_ * 1.24, a_ * 1.52)), .72, .87, 1.23, -1.23, DAN_)
MH['bon_cay'] = m                                                                      # bon da vuong, dai gach xanh, dat nau: thay ro bon
m = M(at)                                                                             # den da: long den tren tru da
hop6(m, -.26, .26, 0, .2, .26, -.26, DAM_); hop6(m, -.17, .17, .2, 1.5, .17, -.17, DAB); hop6(m, -.32, .32, 1.5, 1.64, .32, -.32, DAN_)
_d = np.array(phang((255, 214, 138))).astype(float); GIAY = Image.fromarray(_d.astype(np.uint8)).crop((0, 0, 18, 20)); GIAY.paste((255, 246, 206, 255), (6, 6, 12, 13)); hop6(m, -.24, .24, 1.64, 2.24, .24, -.24, GIAY)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .27 - .045, a * .27 + .045, 1.64, 2.28, b * .27 + .045, b * .27 - .045, DAB)
hop6(m, -.46, .46, 2.26, 2.38, .46, -.46, DAN_); hop6(m, -.34, .34, 2.38, 2.52, .34, -.34, DAB); hop6(m, -.16, .16, 2.52, 2.68, .16, -.16, DAB); hop6(m, -.07, .07, 2.68, 2.86, .07, -.07, DAN_); MH['den_da'] = m
m = M(at); hop6(m, -.46, .46, 0, .3, .46, -.46, DAB); hop6(m, -.34, .34, .3, .5, .34, -.34, DAN_); hop6(m, -.11, .11, .5, 4.6, .11, -.11, GO_S); hop6(m, -.82, .82, 4.2, 4.36, .09, -.09, GO_X); hop6(m, -.16, .16, 4.6, 4.74, .16, -.16, DONG); hop6(m, -.08, .08, 4.74, 4.96, .08, -.08, DONG)
for e in (-1, 1): hop6(m, e * .82 - .07, e * .82 + .07, 4.14, 4.46, .12, -.12, DONG)
co_song(m, 0, 4.18, .16, .5); MH['cot_co'] = m
m = M(at)                                                                             # gia truong: hai dau go, hai xa, truong dung nghieng
for e in (-1, 1): hop6(m, e * 2.6 - .12, e * 2.6 + .12, 0, 2.4, .12, -.12, GO_S); hop6(m, e * 2.6 - .14, e * 2.6 + .14, 0, .16, .7, -.7, GO_X); hop6(m, e * 2.6 - .16, e * 2.6 + .16, 2.4, 2.54, .16, -.16, DONG)
for y in (.5, 1.95): hop6(m, -2.66, 2.66, y, y + .14, .08, -.08, GO_X)      # dau xa thut vao trong cot: khong trung mat
for i, x in enumerate(np.linspace(-2.25, 2.25, 13)): thanh(m, (x - .04, .1, .42), (x + .05, 3.0 + .1 * (i % 3), .12), .07, .07, (GO_S, VG2, GO_D)[i % 3]); hop6(m, x - .02 - .05, x - .02 + .1, 2.86 + .1 * (i % 3), 3.02 + .1 * (i % 3), .2, .06, DONG)
MH['gia_truong'] = m
CHIEU = Image.fromarray(np.array(phang((214, 192, 138))).astype(np.uint8)); _c = np.array(CHIEU).astype(float); _c[::3, :, :3] *= .86; _c[:, ::7, :3] *= .92; CHIEU = Image.fromarray(_c.clip(0, 255).astype(np.uint8))
m = M(at); hop6(m, -2.0, 2.0, 0, .04, 1.1, -1.1, CHIEU)                                  # chieu chep luat: chieu coi, ban thap, giay, nghien, the tre
hop6(m, -.42, .42, .04, .46, .55, -.55, GO_X, SAN_N); hop6(m, -.36, .36, .46, .49, .4, -.4, VOI); hop6(m, -.2, .02, .49, .55, -.18, -.38, phang((46, 46, 54)))
for z in (.32, .14): tien(m, [(.07, .49), (.07, .82), (0, .82)], GO_T, 6, 12, .26, z)
hop6(m, -1.9, -1.4, .04, .22, .9, .4, toi(VG1, (.9, .84, .7))); hop6(m, 1.4, 1.9, .04, .22, -.4, -.9, toi(VG1, (.9, .84, .7)))
MH['chieu'] = m
DAO = toi(a6('dao'), (.86, .94, .98), .08)
for k, im, tl in (('dao_a', DAO, 2.2), ('dao_b', ImageOps.mirror(DAO), 1.6)): m = M(at); phong_m(m, im, 20, 8); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m

# ======================== ban do nuoc, day ho, sen ========================
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS - W0 / 2, (by + .5) * BS - D0 / 2
che_ = np.zeros((bh, bw), bool); bo_ = np.zeros((bh, bw), bool)
for v in VUNG: t = trong(v, bx, bz); che_ |= t; bo_ |= t & (v['loai'] in ('da', 'cao', 'bac'))
k_ = (bx > KHO[0]) & (bx < KHO[1]) & (bz > KHO[2]) & (bz < KHO[3]); che_ |= k_; bo_ |= k_; ho_ = trong_ho(bx, bz); bo_ &= ~ho_; che_ &= ~ho_
vat_ = bo_.copy()
for x, z in TRU: vat_ |= np.hypot(bx - x, bz - z) < .28
def bau(x, z, g, B, L): c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, w = (bx - x) * c_ - (bz - z) * s_, (bx - x) * s_ + (bz - z) * c_; return (np.abs(u) / (B / 2)) ** 2.4 + (np.abs(w) / (L / 2)) ** 2.4 < .92
for _, x, z, g, B, L in THUYEN: vat_ |= bau(x, z, g, B, L)
dv = nd.distance_transform_edt(~(vat_ | che_)) * BS; dn_ = nd.distance_transform_edt(~vat_) * BS; tra_dv = lambda x, z: float(dv[int((z + D0 / 2) / BS), int((x + W0 / 2) / BS)])
r_ = np.clip(1 - dn_ / 1.7, 0, 1); _rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 24 + 2, bw // 24 + 2)), 24, order=3)[:bh, :bw]; g_ = np.clip(.13 + .06 * _n + .34 * np.exp(-nd.distance_transform_edt(~bo_) * BS / 2.2), 0, .52)
g_[ho_] = .46; r_[ho_] = np.clip(1 - (nd.distance_transform_edt(ho_) * BS) / .7, 0, 1)[ho_] * .45
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.2), nd.gaussian_filter(g_, 1.4), np.ones_like(r_)]) * 255).clip(0, 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')
def ve_day():
    q = 12; h, w = round(D0 * q), round(W0 * q); r_ = np.random.default_rng(45); n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2_ = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .07 * np.round(n * 2) / 2 + .04 * n2_; im = Image.fromarray((np.array((140., 140, 110)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA'); D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(5200):
        X, Y = r_.uniform(-48, 48), r_.uniform(-40, 40); i, j = int((Y + D0 / 2) / BS), int((X + W0 / 2) / BS)
        if not bo_[i, j] and not ho_[i, j]: V.append((Y, X, r_.choice(6, p=(.28, .20, .06, .24, .17, .05)), r_.uniform(.22, .5)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X + W0 / 2) * q) - w_ // 2, round((Y + D0 / 2) * q) - h_), o)
    X0, Y0 = round((HO[0] + W0 / 2) * q), round((HO[2] + D0 / 2) * q); w_, h_ = round((HO[1] - HO[0]) * q), round((HO[3] - HO[2]) * q)      # day ho tap: lat da vuong, huy hieu song giua
    yy_, xx_ = np.mgrid[0:h_, 0:w_]; t = np.array((112., 128, 118)) * (1 + .05 * ((xx_ // 18 + yy_ // 18) % 2) + .03 * r_.standard_normal((h_, w_)))[..., None]; t[(xx_ % 18 == 0) | (yy_ % 18 == 0)] *= .8
    a = Image.fromarray(np.dstack([t.clip(0, 255), np.full((h_, w_), 255.)]).astype(np.uint8)); hh = a6('huy_hieu').resize((96, 93), Image.LANCZOS); hh = toi(hh, (.8, .84, .8)); a.alpha_composite(hh, ((w_ - 96) // 2, (h_ - 93) // 2)); im.paste(a, (X0, Y0))
    im.convert('RGB').save(OUT + 'day_ho.png')
ve_day()
LS_ = a3('la_sen2'); lb, n_ = nd.label(np.array(LS_)[..., 3] > 0); LA = []
for i, o in enumerate(nd.find_objects(lb)):
    a = np.array(LS_)[o].copy(); a[lb[o] != i + 1] = 0
    if a.shape[0] > 9: LA.append(Image.fromarray(a))
LA = [toi(l, k_) for l in LA for k_ in ((1.0, 1.02, .9), (1.3, 1.16, .8))]; SN = a9('sen_cat'); SN = SN.crop((0, 0, 64, 96)); SN = SN.crop(SN.getbbox()); SN = np.array(SN.resize((30, round(30 * SN.height / SN.width)), Image.LANCZOS)); SN[..., 3] = np.where(SN[..., 3] > 120, 255, 0); SN = Image.fromarray(SN); SNT = toi(SN, (1.04, 1.28, 1.16))
m = M(at); r_ = np.random.default_rng(9); DAT = []; SEN = []
CUM_S = [(-38.4, 17.6, 2.4), (-35.2, 24.6, 2.6), (-28.6, 25.2, 2.2), (38.4, 17.8, 2.4), (35.0, 24.4, 2.6), (28.8, 25.2, 2.2), (-38.6, 6.4, 1.8), (39.0, 12.0, 1.8), (-44.6, -12.0, 2.4), (45.0, -16.0, 2.2), (-22.0, 27.0, 1.6), (22.6, 27.4, 1.6), (-44, 2.6, 1.6), (44.4, 1.6, 1.4)]
for cx, cz, r in CUM_S:
    for _ in range(round(r * 18)):
        x, z = cx + r_.normal(0, r * .7), cz + r_.normal(0, r * .45); tl = r_.uniform(.5, 1.05); R__ = .36 * tl
        if tra_dv(x, z) < R__ + .3 or any(math.hypot(x - a, z - b) < (R__ + c) * .9 for a, b, c in DAT): continue
        DAT.append((x, z, R__)); l = LA[r_.integers(len(LA))]; w = l.width * U * tl / 2; y_ = r_.uniform(0, .03); i0 = len(m.v); _qa(m, l, (-w, y_, w), (w, y_, w), (w, y_, -w), (-w, y_, -w), (0, 1, 0)); xoay_m(m, int(r_.integers(0, 4)) * 90, x, z, i0)
        if r_.random() < .3: SEN.append((x, z, r_.uniform(.65, .95), r_.random() < .75))
for x, z, tl, hong in SEN:
    for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if hong else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ * .999 + 20, x, z, i0); vai_rung(m, i0, lambda p: .35 * max(0, p[1]))
MH['sen'] = m; print('sen', len(DAT), len(SEN))

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('ke_san', 'lan_can', 'san_go', 'ho_tap', 'bac_da', 'nen_dien', 'khoa_sat', 'chinh_dien', 'mai_dien', 'nha_kho', 'mai_kho', 'thuy_ta', 'mai_thuy_ta'): add(k, 0, 0)
for k in ('dien_t', 'mai_dien_t', 'dien_p', 'mai_dien_p'): add(k, 0, 0, YN)
add('sen', 0, 0, NUOC + .07)
BIA_XZ = [(x, z) for x in (-25.8, -20.6, 20.6, 25.8) for z in (-14.4, -11.8, -9.2, -6.6, -4.0, -1.4)]
for i, (x, z) in enumerate(BIA_XZ): add(f'bia_{i % 3}', x, z)
add('lu_huong', 0, -14.4); add('dinh_vuong', 0, -22.8, YN); add('gia_nhang', -2.2, -22.8, YN); add('gia_nhang', 2.2, -22.8, YN)
for e in (-1, 1): add('tung_chau', e * 8.6, -17.9); add('bon_cay', e * 14.0, -17.3); add('cay_hong_to' if e < 0 else 'cay_hong', e * 14.0, -17.3, .74)      # user 21/12: nen dien de trong cho de di, cay dua chan tuong, cay nao cung co bon
add('non_bo', -28.4, 12.0); add('non_bo', 28.4, 12.0); add('tung_chau', 38.2, -24.0, YN); add('non_bo', 23.0, -26.4, YN)
DEN_D = [(-9.6, -12.4), (9.6, -12.4), (-9.9, -.2), (9.9, -.2), (-21.8, 13.2), (21.8, 13.2), (-31.2, 13.2), (31.2, 13.2), (-31.2, -18.2), (31.2, -18.2), (-4.4, -17.4), (4.4, -17.4)]
for x, z in DEN_D: add('den_da', x, z)
for x, z in ((-24.6, -18.0), (24.6, -18.0), (-17.6, -18.0), (17.6, -18.0), (-15.2, 13.2), (15.2, 13.2), (-31.0, -9.6), (31.0, -9.6), (-31.0, 9.6), (31.0, 9.6)): add('cot_co', x, z)
add('gia_truong', -30.6, 0, q=90); add('gia_truong', 30.6, -13.8, q=-90); add('cot_co', 30.9, -1.7)
den_ben()
for x in (32.1, 40.5):
    for z in (-.3, 5.1): add('den_ben', x, z)
for x in (-24.2, 24.2): add('chieu', x, 7.4)
add('thung_lau', 30.2, -4.6)
for k, x, z, tl in (('dao_a', -30., -41.0, 0), ('dao_b', -15., -43.0, 0), ('dao_b', 33., -42.0, 0)): add(k, x, z, NUOC - .5)
dung = {p[0] for p in P} | {t[0] for t in THUYEN}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = {f'bia_{i}': [(1.7, .8, 0, 0)] for i in range(3)}
HV.update(lu_huong=[(2.0, 2.0, 0, 0)], dinh_vuong=[(1.8, 1.4, 0, 0)], gia_nhang=[(.5, .5, 0, 0)], tung_chau=[(1.6, 1.2, 0, 0)], bon_cay=[(3.0, 3.0, 0, 0)], tung_da=[(1.6, 1.2, 0, 0)], non_bo=[(1.4, 1.0, 0, 0)], den_da=[(.7, .7, 0, 0)], cot_co=[(.8, .8, 0, 0)], gia_truong=[(5.6, .9, 0, 0)], chieu=[(.84, 1.1, 0, 0)], thung_lau=[(2.3, 1.2, 0, 0)], den_ben=[(.5, .5, 0, 0)])
SP = (37.4, 2.4); cay_ = [k for k in MH if k.startswith(('cay_', 'tung_', 'non_bo'))]; mai_ = [k for k in MH if k.startswith('mai_')]; nha_ = ['chinh_dien', 'nha_kho', 'thuy_ta', 'dien_t', 'dien_p']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'VanThuyCung', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.0, -31.5), gioi_max=(41.0, 19.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'van_thuy_cung.tscn')

# ======================== canh ========================
TEP = OUT + 'van_thuy_cung.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('mat_cao', 's_cao'), ('vit_boi', 's_vit'), ('chuon_chuon', 's_chuon'), ('hoi_nong', 's_hoi'), ('bot_sui', 's_sui'), ('chuong_nuoc', 's_chuong')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'day_ho.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan')
for k_ in ('ca_bien', 'vong_nuoc', 'suong'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
ext('Texture2D', 'res://canh/trung_chau/hau_uyen/suong.png', 't_suong')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 4.2), ('mat_mai', 3.8)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({-W0 / 2:g}, {-D0 / 2:g}){NL}shader_parameter/co = Vector2({W0:g}, {D0:g}){NL}shader_parameter/sau = Color(0.03, 0.24, 0.42, 1){NL}shader_parameter/vua = Color(0.05, 0.40, 0.57, 1){NL}shader_parameter/nong = Color(0.20, 0.60, 0.64, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(130, 110){NL}subdivide_width = 64{NL}subdivide_depth = 54')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, -4){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.42')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = 1.4{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
for x in (-41.6, 41.6): RANH.append((1., 12., x, -8., 0.))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
DG_ = [(-18, -31), (18, -31), (18, -23.6), (20.8, -23.6), (20.8, -21.4), (18, -21.4), (18, -19), (-18, -19)]
N_.append(f'[node name="MatDien" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {YN}{NL}da_giac = {V2(DG_)}{NL}bac = Array[Rect2]([Rect2(-3, -19, 6, 2.4)]){NL}phia_thap = PackedStringArray("nam")')
for ten, A, B, w, cao, dg in MATC: N_.append(f'[node name="Mat{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {float(cao)}{NL}cau = {V3([A, B])}{NL}cau_rong = {w:g}{NL}cau_vong = 0.0{NL}da_giac = {V2(dg)}')
def cao_d(x, z):
    if trong(VUNG[1], x, z) or trong(VUNG[2], x, z): return YN
    for ten, A, B, w, cao, dg in MATC:
        if abs(x - A[0]) < w / 2 and min(A[2], dg[2][1]) <= z <= max(A[2], dg[2][1]): return round(cao * min(1, abs(z - A[2]) / abs(B[2] - A[2])), 2)
    return 0.
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenDien', 0, YN + 4.2, -23.4, 1.5, 7.5); den('DenKho', 30, YN + 3.0, -24.2, .9, 5.0); den('DenThuyTa', -35, 2.8, -26.4, 1.0, 5.0)
for i, (x, z) in enumerate(DEN_D[:10]): den(f'DenDa{i}', x, 2.2, z + .3, .5, 3.4)
# ---- ca, vit, chuon chuon, toe nuoc, khoi nhang, suong ----
CA = [('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.25, 11.0, .10, 3.8, [(-26, 20.6, 5.0, 2.4), (26, 21.0, 5.0, 2.4), (-40.6, -8, 2.2, 5.0)]), ('CaKoi', 'ca_koi', 'dan', 5, .75, .36, 1.1, 14.0, .10, 3.8, [(0, 24.6, 6.0, 1.8), (44.0, -8.0, 2.2, 4.0), (-22.4, -24.6, 3.0, 1.8)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vung_ in CA:
    for x, z, rx, rz in vung_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
            if tra_dv(*p_) < .3: print('CA CHUI SAN', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.06, 0.34, 0.48, 1)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
for k in ('vit_duc', 'vit_cai', 'chuon'): ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
VIT = [(-26.0, 30.0, 5.0, 1.6), (25.4, 30.4, 5.0, 1.5), (-45.0, -2.0, 1.6, 4.0), (44.6, -22.0, 1.6, 3.0)]
for x, z, rx, rz in VIT:
    for a in np.linspace(0, 6.28, 40):
        p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
        if tra_dv(*p_) < .5: print('VIT SAT VAT', x, z, [round(v, 1) for v in p_]); break
N_.append(f'[node name="VitBoi" type="Node3D" parent="."]{NL}script = ExtResource("s_vit"){NL}luoi_duc = ExtResource("mb_vit_duc"){NL}luoi_cai = ExtResource("mb_vit_cai"){NL}chat_duc = SubResource("m_vit_duc"){NL}chat_cai = SubResource("m_vit_cai"){NL}vat_vong = SubResource("m_vong"){NL}vung = {V4(VIT)}')
CC = [(CUM_S[i][0], CUM_S[i][1], j * 1.3) for j, i in enumerate((0, 1, 3, 4, 6, 7, 10, 11))]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
for i, (x, z, ng_, l_) in enumerate(((-4.6, -7.4, 1.3, 1.7), (5.2, -3.8, 1.6, 1.5))): N_.append(f'[node name="NuocTap{i}" type="Node3D" parent="."]{NL}position = Vector3({x}, 0, {z}){NL}script = ExtResource("s_sui"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot"){NL}nghi = {ng_}{NL}lau = {l_}')      # nuoc xao quanh chan hai cap tap
N_.append(f'[node name="KhoiNhang" type="Node3D" parent="."]{NL}position = Vector3(0, 2.0, -14.4){NL}script = ExtResource("s_hoi"){NL}co = 0.55')
for i, (l_, toc, mh_) in enumerate(((5, .005, .22), (3, -.004, .3))): SR_.append(f'[sub_resource type="ShaderMaterial" id="m_suong{i}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({l_}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {mh_}')
for ten, sr, x, y, z, w, h in (('SuongTayBac', 'm_suong1', -26, .9, -39.0, 52, 4.0), ('SuongXa', 'm_suong0', 6, 1.4, -45.0, 110, 5.0)):
    SR_.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w}, {h})'); rx = math.radians(-33); N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D(1, 0, 0, 0, {math.cos(rx):.4f}, {math.sin(rx):.4f}, 0, {-math.sin(rx):.4f}, {math.cos(rx):.4f}, {x}, {y}, {z}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
# ---- nguoi ----
def RG(v, n_, them=''): return f'rieng = {v}\nhuong_dung = "xuong"\nnhip = {n_}' + them
def DUNG(h, t=''): return f'rieng = 0.0\nhuong_dung = "{h}"' + t
def CAP(h, ck, xa=''): return f'huong_dung = "{h}"\nnhip = 7.0\nchu_ky = {ck}' + xa
def v_(x, z, y=None): return (round(float(x), 2), cao_d(x, z) if y is None else round(y, 2), round(float(z), 2))
def NGOI_(h, v=.3, n_=6.0, xa=.6): return f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}\nxa_them = {xa}' + ('\nlat_rieng = true' if h == 'phai' else '')
YH = NUOC - .5; XH = '\nxa_them = 3.6'
NGUOI = [('VtcTruongLaoLuat', 'truong_lao_luat', v_(-5.4, -13.0), RG(.55, 5.0)),
         ('VtcTapHoA', 'de_tu_truong_danh', v_(-7.6, -7.4, YH), CAP('phai', 2.8, XH)), ('VtcTapHoB', 'de_tu_truong_nu', v_(-1.9, -7.4, YH), CAP('trai', 2.8, XH)),
         ('VtcTapHoC', 'de_tu_truong_danh', v_(2.6, -3.8, YH), CAP('phai', 3.2, XH)), ('VtcTapHoD', 'de_tu_truong_nu', v_(8.0, -3.8, YH), CAP('trai', 3.2, XH)), ('VtcDeTuTruongHo', 'de_tu_truong', v_(-.8, -4.6, YH), RG(.4, 6.0, XH)),
         ('VtcTapSanA', 'de_tu_truong_danh', v_(-10.6, 7.0), CAP('phai', 2.6)), ('VtcTapSanB', 'de_tu_truong_nu', v_(-4.4, 7.0), CAP('trai', 2.6)), ('VtcTapSanC', 'de_tu_truong_danh', v_(4.4, 7.4), CAP('phai', 3.0)), ('VtcTapSanD', 'de_tu_truong_nu', v_(10.6, 7.4), CAP('trai', 3.0)),
         ('VtcDocTap', 'de_tu_truong', v_(0, 9.6), RG(.3, 6.0)),
         ('VtcHocLuatA', 'thu_sinh_ngoi_tay', v_(-25.2, 7.4), NGOI_('phai')), ('VtcHocLuatB', 'ban_nu_ngoi_tay', v_(-23.2, 7.4), NGOI_('trai', .25)), ('VtcHocLuatC', 'ban_nam_ngoi_tay', v_(23.2, 7.4), NGOI_('phai', .25)), ('VtcHocLuatD', 'tieu_thu_ngoi_tay', v_(25.2, 7.4), NGOI_('trai', .3)),
         ('VtcLauTruong', 'de_tu_truong_nu', v_(-29.0, -3.6), DUNG('trai')), ('VtcCanhKho', 'de_tu_truong', v_(19.5, -22.5), RG(.25, 6.0)), ('VtcGacDien', 'de_tu_truong', v_(-4.6, -23.0), RG(.25, 6.0)),
         ('VtcLaiDoDong', 'lao_cheo', v_(39.2, .3), RG(.45, 5.0)), ('VtcDonKhach', 'de_tu_truong_nu', v_(33.2, .2), DUNG('phai')), ('VtcSuGiaQuat', 'su_gia_quat', v_(34.9, .2), 'rieng = 0.55\nhuong_dung = "trai"\nnhip = 6.0'), ('VtcDoiTruongSong', 'doi_truong_song', v_(36.7, .2), 'rieng = 0.4\nhuong_dung = "trai"\nnhip = 6.0'), ('VtcLaiDoSuong', 'ngu_dan', v_(-38.4, -25.4), RG(.35, 6.5)),
         ('VtcQuetSan', 'quet_san', v_(-12.4, 10.4), RG(.6, 6.0)), ('VtcBaLaoTham', 'ba_gia', v_(-12.0, 18.0, -BC), DUNG('xuong')), ('VtcLaiDoNam', 'thuy_thu', v_(12.4, 17.9, -BC), RG(.4, 6.5)),
         ('VtcTuanSan', 'de_tu_truong_nu', [(-23.2, -13.1, 2, 'len'), (-23.2, -6.6, 0, ''), (-23.2, 3.6, 2, 'trai'), (-17.6, 3.6, 0, ''), (-17.6, -6.0, 0, ''), (-17.6, -13.1, 3, 'phai')], 'toc = 1.15'),
         ('VtcDeTuDiKho', 'de_tu_truong', [(23.2, -13.1, 2, 'len'), (13.0, -14.4, 0, ''), (12.0, -12.6, 0, ''), (12.0, 3.4, 2, 'trai'), (23.2, 2.6, 0, ''), (23.2, -13.1, 0, '')], 'toc = 1.1')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    for p_ in ([(cho[0], cho[2])] if isinstance(cho, tuple) else [d[:2] for d in cho]):
        if isinstance(cho, tuple) and cho[1] < 0: continue
        if not (any(bool(trong(v, *p_, -.5)) for v in VUNG if v['loai'] != 'bac') and not trong_ho(*p_, .4)): print('NGUOI SAT MEP', ten, p_)
        for k, x, y, z, q_ in P:
            hv = HV.get(k)
            if hv and abs(p_[0] - x) < (hv[0][0] if q_ == 0 else hv[0][1]) / 2 + .4 and abs(p_[1] - z) < (hv[0][1] if q_ == 0 else hv[0][0]) / 2 + .35: print('NGUOI DUNG TREN VAT', ten, p_, k)
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# phai Truong danh xa: tung cap cung ban chuong nuoc, hai cau cham nhau o giua (canh/chuong_nuoc.gd)
for k_ in ['[node name="ChuongHo0" type="Node3D" parent="."]\nscript = ExtResource("s_chuong")\ntrai = Vector3(-5.95, -0.29, -7.35)\nphai = Vector3(-3.85, -0.48, -7.35)\ncho_vo = Vector3(-4.9, -0.39, -7.3)\nchu_ky = 2.8\nnhip = 7.0\nkhung_tu = 2.0\nkhung_tha = 3.6\nco = 0.62\nvat_giot = SubResource("m_giot")\ntren_nuoc = NodePath("../ToeNuoc")\n', '[node name="ChuongHo1" type="Node3D" parent="."]\nscript = ExtResource("s_chuong")\ntrai = Vector3(4.25, -0.29, -3.75)\nphai = Vector3(6.05, -0.48, -3.75)\ncho_vo = Vector3(5.15, -0.39, -3.7)\nchu_ky = 3.2\nnhip = 7.0\nkhung_tu = 2.0\nkhung_tha = 3.6\nco = 0.62\nvat_giot = SubResource("m_giot")\ntren_nuoc = NodePath("../ToeNuoc")\n', '[node name="ChuongSan0" type="Node3D" parent="."]\nscript = ExtResource("s_chuong")\ntrai = Vector3(-8.95, 1.71, 7.05)\nphai = Vector3(-6.35, 1.52, 7.05)\ncho_vo = Vector3(-7.65, 1.61, 7.1)\nchu_ky = 2.6\nnhip = 7.0\nkhung_tu = 2.0\nkhung_tha = 3.6\nco = 0.62\nvat_giot = SubResource("m_giot")\n', '[node name="ChuongSan1" type="Node3D" parent="."]\nscript = ExtResource("s_chuong")\ntrai = Vector3(6.05, 1.71, 7.45)\nphai = Vector3(8.65, 1.52, 7.45)\ncho_vo = Vector3(7.35, 1.61, 7.5)\nchu_ky = 3.0\nnhip = 7.0\nkhung_tu = 2.0\nkhung_tha = 3.6\nco = 0.62\nvat_giot = SubResource("m_giot")\n']: N_.append(k_.rstrip())
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hai mươi bốn tấm bia trên sân, không tấm nào khắc một chữ."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 40.4, 2.4, 1.0, 6.0, 'toi = "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3, 0, 0)\nhuong_vao = "trai"'),
                                  ('TayBac', -39.4, -27.0, 1.0, 4.0, 'khoa = "Thuyền sang Sương Hồ chỉ đi khi trưởng lão cho phép."', 'vao = Vector3(3, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-14.0, 2.4, -16.4), (14.0, 2.4, -16.4), (-36.6, 1.4, -25.6), (8.6, 2.0, -17.4)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.76, 0.86, 0.92, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.84, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
for k_ in ('dao_a', 'dao_b'): sua(f'mesh = ExtResource("m_{k_}")', f'cast_shadow = 0{NL}mesh = ExtResource("m_{k_}")', -1)
i_ = c.index('script = ExtResource("', c.index('type="Camera3D"')); j_ = c.index('\n', i_); c = c[:j_] + '\nvung_lui = Rect2(-19, -32, 38, 14)\nlui_them = 1.6' + c[j_:]      # gan dien thi may quay lui ra de thay tron ba tang mai
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
