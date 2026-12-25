"""Ban do Moc 03 - Thanh Lam thanh: Hoa Vien Cung (anh chot gen_ai/ban_do/moc/y_tuong/hoa_vien_cung_chot.png,
   bo cuc user duyet 20/12: gen_ai/ban_do/moc/hoa_vien_cung/ban_phac_bo_cuc.png). Do nghe chung: tools/moc_chung.py.
   py tools/moc_hoa_vien.py <thu-muc-project>   ->  canh/moc/hoa_vien_cung/
   Bac: cung go mai ngoc tren nen da, gian giua buoc vao duoc, hien di doc duoc, thuy ta, canh dong; co thu khong lo moc xuyen cung,
   canh vat qua mai. Giua: duong truc, hai bai co co ghe dai quay ra nam. Hai ho nuoc dong (nen_nuoc.gdshader), hai cau go vom di qua duoc.
   Cong duy nhat: nam -> Dai Tuyen Nguoi. Khong co quai."""
from moc_chung import *
import moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI2 = G + '/gen_ai/ban_do/moc/dai_tuyen_nguoi/ai/'; AI3 = G + '/gen_ai/ban_do/moc/hoa_vien_cung/ai/'
OUT = G + '/canh/moc/hoa_vien_cung/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/hoa_vien_cung/'
rng = np.random.default_rng(303); moc_chung.rng = rng
W0, D0 = 108., 92.; CAO = 1.3
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
a2 = lambda k: anh(k, AI2); a3 = lambda k: anh(k, AI3)

# ======================== hinh hoc chung ========================
def vong(q, n=10):                                                               # noi muot qua cac diem, vong kin
    o = []; k = len(q)
    for i in range(k):
        a, b, c_, e = (np.array(q[j % k], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - e) * t * t + (3 * b - a - 3 * c_ + e) * t ** 3))
    return np.array(o)
def chia(q, buoc, kin=True):                                                     # chia deu theo do dai
    q = np.vstack([q, q[:1]]) if kin else np.array(q, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); n = max(2, round(s[-1] / buoc)); t = np.linspace(0, s[-1], n + 1)
    return np.stack([np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], -1)
HO = [vong([(-27.6, -15.6), (-14, -15.6), (-12.2, -12.6), (-16.2, -9.4), (-16.8, -5), (-15.8, .4), (-13.2, 6), (-11, 12), (-15, 15), (-22, 15.2), (-27.4, 11.6), (-27, 3.4), (-22.6, -.6), (-21.6, -5), (-25.6, -9.4)]),
      vong([(18.6, -6.4), (25.6, -6.6), (27.2, -3.4), (25.4, 1), (25.8, 5), (27, 10.4), (23.4, 15), (16, 14.8), (12.8, 12), (16.8, 7.2), (19, 3.4), (18.2, -1)]),
      vong([(23.4, -15.8), (32.6, -15.8), (32.8, -13), (28.4, -11.8), (24.0, -12.8)])]
BAI = [vong([(s * 5.4, -6), (s * 9.6, -6), (s * 12, -2), (s * 11.6, 3.6), (s * 8.6, 6.4), (s * 5.4, 6.4), (s * 5.3, 0)], 8) for s in (-1, 1)]
CAU = [(-19.2, -2.4), (22., 2.4)]; CL2, CR2, CH = 3.95, 1.5, 1.15                # cau: nua dai, nua rong, cao giua
SAN_G = (-25., 10., -26., -14.4); SAN_T = (-32., -24.6, -19.6, -14.4); SAN_D = (19.6, 32.4, -24., -14.6)
BAC_ = [(0., 6.0, -14.4, 2.3), (-30.2, 2.4, -14.4, 1.6), (20.8, 2.0, -14.6, 1.6)]   # (tam x, rong, z tren, dai)
CTL = (14.4, -17.4); CTB = [(-35., -5.4, .9), (35., -3.4, .92)]
trong = lambda r, x, z, le=0.: r[0] - le < x < r[1] + le and r[2] - le < z < r[3] + le

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2
N = lambda s, chia=4: on(s, chia, (H_, W_))
def cach(ds, q=4):                                                               # khoang cach toi duong gap khuc (luoi thua roi phong)
    X, Z = XX[q // 2::q, q // 2::q], ZZ[q // 2::q, q // 2::q]; d = np.full(X.shape, 99.)
    for (x0, z0), (x1, z1) in zip(ds, ds[1:]):
        dx, dz = x1 - x0, z1 - z0; t = np.clip(((X - x0) * dx + (Z - z0) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - x0 - t * dx, Z - z0 - t * dz))
    return nd.zoom(d, q, order=1, mode='nearest', grid_mode=True)[:H_, :W_]
def mat_na(q): im = Image.new('L', (W_, H_)); ImageDraw.Draw(im).polygon([px(*p) for p in q], fill=255); return np.array(im) > 0
san = co(H_, W_); CO_2 = co(H_, W_)
MO = lambda ds: [tuple(p) for p in cong_muot(ds, .6)]
DUONG = [([(0, -12), (0, 60)], 4.6)]
for s in (-1, 1): DUONG += [(MO([(s * 3, -9.4), (s * 9.6, -9.0), (s * 13.2, -6.6), (s * 14.5, -1.6), (s * 13.8, 4.2), (s * 11.2, 7.6), (s * 7.6, 8.8), (s * 3, 8.8)]), 1.5)]
DUONG += [(MO([(-14, -2.4), (-27, -2.4), (-29.6, -5.4), (-30.2, -9), (-30.2, -13.4)]), 1.4), (MO([(-27, -2.4), (-29.8, 2), (-30.2, 8), (-29.2, 14), (-25.6, 17.6), (-18, 18.4), (-3, 18.4)]), 1.35),
          (MO([(11.4, -8.6), (16, -9.4), (22, -9.8), (28, -9.4), (30.4, -6), (30.2, -1), (29.2, 2.4), (13.8, 2.4)]), 1.4), (MO([(29.2, 2.4), (30.2, 7), (29.4, 13.4), (26, 17.4), (18, 18.4), (3, 18.4)]), 1.35), (MO([(20.8, -9.6), (20.8, -13.2)]), 1.2)]
nh = N(1.6) * .14 + N(5) * .12; kd = np.full((H_, W_), 99.)
for ds, w in DUONG: kd = np.minimum(kd, cach(ds) - w)
kd = kd + nh
NBV = np.zeros((H_, W_), bool)
for b in BAI: NBV |= mat_na(b)
kd = np.minimum(kd, nd.distance_transform_edt(~NBV) * U - 1.5 + nh * .4)                     # duong om sat bo bai co, khong de vien co thua
DA_ = da(H_, W_, .52) * (1 + .05 * N(7) + .03 * N(2))[..., None] * np.array([1.26, 1.17, 1.10])
s_ = kd < 0; san[s_] = DA_[s_]; v_ = (kd >= 0) & (kd < .12); san[v_] *= .6; v_ = (kd < 0) & (kd > -.16); san[v_] *= .84
# --- loi giua duong truc: gach vuong nho ---
GN = lum(np.array(tho('gach_nho', AI3)).astype(float)); GN = GN / np.median(GN); GN = np.array(Image.fromarray((GN * 120).clip(0, 255).astype(np.uint8)).resize((132, 132), Image.LANCZOS)).astype(float) / 120
gl = np.clip(1 + (lat_so(GN, H_, W_) - 1) * .62, .6, 1.14); loi = (np.abs(XX) < 2.62) & (ZZ > -12.4)
san[loi] = (gl[..., None] * np.array([196., 174, 148]) * (1 + .05 * N(6) + .03 * N(1.5))[..., None])[loi]
v_ = (np.abs(np.abs(XX) - 2.62) < .05) & (ZZ > -12.4); san[v_] *= .55
reu = (kd < 0) & ~loi & (N(4) * .6 + N(1) * .35 - np.clip(-kd, 0, 2) * .9 > .45); san[reu] = san[reu] * .35 + CO_2[reu] * .62
# --- hai bai co giua sang hon ---
NB = np.zeros((H_, W_), bool)
for b in BAI: NB |= mat_na(b)
san[NB] = (CO_2 * np.array([1.22, 1.12, .92]))[NB]
# --- dat toi duoi goc cay ---
q = np.maximum.reduce([np.exp(-(((XX - x) / (6.6 * t)) ** 2 + ((ZZ - z - 1.4) / (5.6 * t)) ** 2)) * 1.25 for x, z, t in CTB + [(*CTL, 1.32)]]) + N(4) * .17 + N(1.2) * .13
DAT = np.array((128., 98, 62)) * (1 + .07 * N(3) + .06 * N(.8))[..., None]; s_ = (q > .78) & (kd > .05); san[s_] = san[s_] * .35 + DAT[s_] * .65
# --- bong la: bac dam nhat, nang xuyen tan ---
gan = np.zeros((H_, W_))
for x, z, r in ((*CTL, 13.), (-33, -3, 10.5), (33, -1, 10.5)): gan = np.maximum(gan, np.exp(-((XX - x) / r) ** 2 - ((ZZ - z - 5.0) / (r * .8)) ** 2))
gan = np.maximum(gan, np.clip((np.abs(XX) - 27) / 8, 0, .85)); gan = np.maximum(gan, np.clip((ZZ - 24) / 8, 0, .6)); gan = np.maximum(gan, np.exp(-((XX + 8) / 6.5) ** 2 - ((ZZ + 10.0) / 3.6) ** 2) * .7); gan = np.maximum(gan, np.exp(-((XX - 4) / 5.5) ** 2 - ((ZZ - 13) / 3.6) ** 2) * .6)
BONG = np.ones((H_, W_)); q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 + gan * 1.5 - 1.1
for nguong, he in ((0, .80), (.5, .86)): BONG[q > nguong] *= he
san *= BONG[..., None] * np.array([.98, 1, 1.03]); nang = (q < -.5) & (gan > .12); san[nang] *= np.array([1.13, 1.09, .98])
# --- nuoc: mau theo do sau, bong cay loang, hang toi sat bo bac; alpha = do nong cho nen_nuoc.gdshader ---
NUOC = mat_na(HO[0]) | mat_na(HO[1]) | mat_na(HO[2]); sau = nd.distance_transform_edt(NUOC) * U; k = np.clip((sau - .25) / 3.2, 0, 1) ** .8
MN_ = np.array([70., 134, 128]) * (1 - k)[..., None] + np.array([20., 66, 78]) * k[..., None]
soi = nd.gaussian_filter(np.kron(rng.standard_normal((H_ // 6 + 1, W_ // 2 + 1)), np.ones((6, 2)))[:H_, :W_], (5, 2)); soi /= soi.std()       # bong than cay: vet doc
tan_b = N(7) * .6 + N(2.2) * .5
MN_ *= (1 + .07 * np.clip(soi, -2, 2))[..., None]; v_ = tan_b > .35; MN_[v_] *= np.array([.74, .86, .80]); v_ = tan_b > .95; MN_[v_] *= np.array([.82, .92, .84]); v_ = (tan_b < -.9); MN_[v_] = MN_[v_] * np.array([1.12, 1.16, 1.0]) + np.array([14, 16, 0])
tren = nd.distance_transform_edt(np.pad(NUOC, ((0, 0), (0, 0)))); dz_ = np.zeros((H_, W_)); dem = np.zeros(W_)                              # so hang nuoc phia bac cho toi bo
for i in range(H_): dem = np.where(NUOC[i], dem + 1, 0); dz_[i] = dem
MN_ *= (1 - .5 * np.exp(-dz_ * U / .45))[..., None]                                # bong bo da phia bac
for (cx, cz) in CAU: MN_ *= (1 - .42 * np.clip(1.15 - np.maximum(np.abs(XX - cx - .6) / CL2, np.abs(ZZ - cz + .5) / 1.5), 0, .25) / .25)[..., None]
san[NUOC] = MN_[NUOC]
# --- vet toi chan vat ---
VC = np.zeros((H_, W_), bool)
for x, z, t in CTB + [(*CTL, 1.4)]: VC |= (((XX - x) / (4.2 * t)) ** 2 + ((ZZ - z) / (3.4 * t)) ** 2) < 1
for r in (SAN_G, SAN_T, SAN_D): VC |= (XX > r[0]) & (XX < r[1]) & (ZZ > r[2]) & (ZZ < r[3] + .1)
VC |= (np.abs(np.abs(XX) - 7.8) < 2.1) & (np.abs(ZZ + .3) < .6) | (np.abs(ZZ - 23.5) < .2) & (np.abs(XX) > 5.4)
san *= (1 - .42 * np.exp(-nd.distance_transform_edt(~VC) * U / .8))[..., None]
bo_ = nd.distance_transform_edt(~(NUOC | nd.binary_dilation(NUOC))) * U; san *= np.where(NUOC, 1, 1 - .3 * np.exp(-bo_ / .5))[..., None]
al = np.where(NUOC, 240 - 138 * k, 255); nen = Image.fromarray(np.dstack([san.clip(0, 255), al]).astype(np.uint8))
def rai(n, f, ds=None):
    for _ in range(n):
        x, z = f(); X, Y = px(x, z)
        if not (4 < X < W_ - 12 and 4 < Y < H_ - 12) or NUOC[Y - 2:Y + 12, X - 2:X + 12].any(): continue
        l = (ds or KL)[rng.integers(len(ds or KL))]; bg = Image.new('RGBA', l.size, (30, 34, 20, 0)); bg.putalpha(l.getchannel('A').point(lambda v: v * 90 // 255)); nen.paste(Image.alpha_composite(nen.crop((X + 1, Y + 1, X + 1 + l.width, Y + 1 + l.height)), bg), (X + 1, Y + 1)); nen.paste(l, (X, Y), l)
CHO_HONG = [(-10.4, -11.4), (-31.6, 9.6), (11.2, 15.6), (12.6, -.2), (-20.6, 21.0), (20.6, 20.8), (-12.6, 13.6)]
CANH = []                                                                        # canh hoa roi: lay mau tu anh cay hoa hong
_h = np.array(a3('cay_hong2').crop((20, 10, 100, 50)))[..., :3].reshape(-1, 3)
for i in range(24):
    c_ = np.zeros((3, 3, 4), np.uint8); c_[..., :3] = _h[rng.integers(len(_h))]; c_[rng.integers(0, 2):3, rng.integers(0, 2):3, 3] = 255; c_[2, 2, 3] = 0; CANH.append(Image.fromarray(c_))
for x, z in CHO_HONG: rai(90, lambda: (x + rng.normal(0, 2.1), z + .8 + rng.normal(0, 1.6)), CANH)
rai(220, lambda: (CTL[0] + rng.normal(0, 6), CTL[1] + 7 + rng.normal(0, 4))); rai(420, lambda: (rng.uniform(-36, 36), rng.uniform(-14, 30))); rai(130, lambda: (rng.uniform(-30, 30), rng.uniform(-12, 22)), CANH)
nen.save(OUT + 'nen.png'); Image.fromarray(co(384, 384).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); la_rung(OUT + 'la_rung.png')

# ======================== chat lieu rieng ========================
def nau(im, k=1.):                                                               # go do sam cua anh cua -> nau am cung tong cung; giu o giay sang
    a = np.array(im.convert('RGBA')).astype(float); L = lum(a); vang = (a[..., 0] > 170) & (a[..., 1] > 140); r_ = np.dstack([L * 1.75 + 8, L * 1.18 + 2, L * .80 + 4]) * k
    a[..., :3] = np.where(vang[..., None], a[..., :3] * np.array([1.04, .93, 1.25]), r_); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
VC_ = a3('vach_cua'); VC0 = tho('vach_cua', AI3); GIAN = nau(VC0.crop((59, 35, 98, 85)))         # mot gian cua: cot trai + hai canh
LC = toi(a2('lan_can'), (1.5, 1.45, 1.2)); DG_ = a2('den_go')
NGT = MC.crop((96, 30, 156, 66)); _a = np.array(NGT).astype(float)
for i in range(36): _a[i, :, :3] *= (.80, 1.0, 1.10, 1.04, 1.0, .97, .94, .9, .86)[i % 9]
_a[..., :3] *= np.array([.80, 1.02, 1.12]); NGT = Image.fromarray(_a.clip(0, 255).astype(np.uint8)); NGT = Image.fromarray(np.concatenate([np.array(NGT), np.array(ImageOps.mirror(NGT))], 1))
NOC = toi(MC.crop((84, 13, 228, 21)), (1.28, 1.22, 1.06)); NOC_N = NOC.rotate(90, expand=True)
DA_S = toi(DA_T, (1.16, 1.14, 1.14), .25); DA_G = toi(DA_K, (1.0, 1.0, 1.04), .3); DA_O = toi(DA_G, (.62, .60, .64)); DA_X = [toi(DA_G.crop((x, 2, x + 60, 32)), (k_, k_, k_)) for x, k_ in ((4, .94), (70, 1.06), (150, 1.), (220, 1.12))]
LCD = a3('lan_can_da'); TRU = a3('tru_da'); print('lan can da', LCD.size, 'tru', TRU.size)
def mat_dung(m, im, x0, x1, y0, y1, z, n=(0, 0, 1)): _qa(m, im, (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), n)

# ======================== mai ngoc co the lam rong sau tuy y ========================
def mai_lon(m, xa, xb, zc, hz, ye, RH, hoi=(2.4, 2.4), cong=.95, cat_=1., kt=1.25, sung=True):
    """mai ngoi cong bon phia. ye: cao do diem giua; RH: cao noc; hoi: do thu vao cua hai dau; cat_ < 1: chi lam tang duoi (mai hien) toi ty le do."""
    f = lambda s: .58 * s + .42 * s * s; S = np.linspace(0, cat_, 9 if cat_ == 1 else 6); w = xb - xa; nx = max(8, round(w / .75)); u_ = np.linspace(0, 1, nx + 1); doc = math.hypot(hz, RH) / U / kt
    def diem(s, t): x0, x1 = xa + hoi[0] * min(1, s / .7), xb - hoi[1] * min(1, s / .7); return x0 + (x1 - x0) * t
    def vuot(x): return cong * (max(0, (xa + 2.8 - x) / 2.8) ** 2 * (hoi[0] > 0) + max(0, (x - xb + 2.8) / 2.8) ** 2 * (hoi[1] > 0))
    tex = lat2(NGT, w / U / kt + 2, doc + 2); P = np.zeros((len(S), nx + 1, 3)); uv = np.zeros((len(S), nx + 1, 2))
    for i, s in enumerate(S):
        for j, t in enumerate(u_): x = diem(s, t); P[i, j] = (x, ye + RH * f(s) + vuot(xa + w * t) * (1 - s) ** 2.4, hz * (1 - s)); uv[i, j] = ((x - xa) / U / kt, tex.height - 1 - s * doc)
    Q = P.copy(); Q[..., 2] += zc; luoi(m, Q, tex, uv); Q = P[:, ::-1].copy(); Q[..., 2] = zc - Q[..., 2]; luoi(m, Q, tex, uv[:, ::-1])
    for j, sd, h_ in ((0, -1, hoi[0]), (-1, 1, hoi[1])):                          # hai hoi
        nz = max(6, round(2 * hz / .8)); R = np.zeros((len(S), nz + 1, 3)); ur = np.zeros((len(S), nz + 1, 2)); tr = lat2(NGT, 2 * hz / U / kt + 2, doc + 2)
        for i, s in enumerate(S):
            e = P[i, j]
            for c_, t in enumerate(np.linspace(-1, 1, nz + 1)): z_ = e[2] * t * -sd; R[i, c_] = (e[0], ye + RH * f(s) + cong * (h_ > 0) * max(0, (abs(t) - .55) / .45) ** 2 * (1 - s) ** 2.4, zc + z_); ur[i, c_] = ((z_ + hz) / U / kt, tr.height - 1 - s * doc)
        luoi(m, R, tr, ur)
    for lop, (tex_, y0, y1, ra) in enumerate(((GO_T, -.40, -.12, -.10), (GO_X, -.20, -.02, .0), (DONG, -.04, .07, .05))):                     # diem mai: hai lop go, vien vang
        for a, b in zip(P[0], P[0][1:]):
            t_ = lat2(tex_, (b[0] - a[0]) / U, max(2, (y1 - y0) / U))
            for s2 in (1, -1): A, B = (a, b) if s2 > 0 else (b, a); _qa(m, t_, (A[0], A[1] + y0, zc + s2 * (A[2] + ra)), (B[0], B[1] + y0, zc + s2 * (B[2] + ra)), (B[0], B[1] + y1, zc + s2 * (B[2] + ra)), (A[0], A[1] + y1, zc + s2 * (A[2] + ra)), (0, 0, s2))
        for j, sd in ((0, -1), (-1, 1)):
            for z0, z1 in zip(np.linspace(-hz, hz, 9), np.linspace(-hz, hz, 9)[1:]):
                yv = lambda z: ye + cong * (hoi[j] > 0) * max(0, (abs(z / hz) - .55) / .45) ** 2; A, B = (z0, z1) if sd < 0 else (z1, z0); x = P[0, j, 0] + sd * ra; _qa(m, lat2(tex_, (z1 - z0) / U, max(2, (y1 - y0) / U)), (x, yv(A) + y0, zc + A), (x, yv(B) + y0, zc + B), (x, yv(B) + y1, zc + B), (x, yv(A) + y1, zc + A), (sd, 0, 0))
    for j, sd, h_ in ((0, -1, hoi[0]), (-1, 1, hoi[1])):                          # song hoi + dau dao
        if not h_: continue
        for s2 in (1, -1):
            E = [(P[i, j, 0], P[i, j, 1] + .10, zc + s2 * P[i, j, 2]) for i in range(len(S))][::-1]; e = E[-1]; E += [(e[0] + sd * .42, e[1] + .34, e[2] + s2 * .34), (e[0] + sd * .66, e[1] + .86, e[2] + s2 * .5)]
            ong(m, E, [.17] * (len(E) - 2) + [.14, .05], NOC_N, 6)
    if cat_ == 1:
        a, b = P[-1, 0], P[-1, -1]; hop6(m, a[0] - .1, b[0] + .1, a[1] - .1, a[1] + .34, zc + .2, zc - .2, NOC); hop6(m, a[0] - .16, b[0] + .16, a[1] + .34, a[1] + .44, zc + .25, zc - .25, DONG)
        if sung:
            for p, sd, h_ in ((a, -1, hoi[0]), (b, 1, hoi[1])):
                if h_: ong(m, [(p[0] - sd * .5, p[1] + .2, zc), (p[0] + sd * .1, p[1] + .35, zc), (p[0] + sd * .5, p[1] + .8, zc), (p[0] + sd * .42, p[1] + 1.35, zc)], [.22, .24, .17, .05], NOC_N, 7)
    return P[-1, 0, 1]

# ======================== cung ========================
m = M(at); YG, YT, YD = CAO + 6.2, CAO + 4.9, CAO + 4.7                             # diem mai: gian giua, canh tay, canh dong
def cot(m, x, z, y0, y1, r=.2): hop6(m, x - r, x + r, y0, y1, z + r, z - r, GO_S); hop6(m, x - r - .1, x + r + .1, y0, y0 + .3, z + r + .1, z - r - .1, DA_S); hop6(m, x - r - .05, x + r + .05, y1 - .8, y1 - .66, z + r + .05, z - r - .05, DONG)
def san_go(x0, x1, z0, z1, chan):                                                 # san + nen: chan = [(x0, x1, 'da' | 'coc')]
    hop6(m, x0 - .1, x1 + .1, CAO - .3, CAO, z1 + .1, z0, GO_X, VAN_S)
    for a, b, kieu in chan:
        if kieu == 'da': hop6(m, a, b, 0, CAO - .28, z1 - .02, z0 + .1, DA_G, DA_S); hop6(m, a, b, CAO - .5, CAO - .28, z1 + .12, z0, DA_S)
        else:
            mat_dung(m, GO_T.resize((216, 20)), a, b, 0, CAO - .2, z1 - 1.5)
            for x in np.linspace(a + .5, b - .5, max(2, round((b - a) / 3.1) + 1)): hop6(m, x - .34, x + .34, 0, CAO - .28, z1 - .1, z1 - .8, DA_G); hop6(m, x - .42, x + .42, CAO - .52, CAO - .28, z1, z1 - .9, DA_S)
def rao_go(x0, x1, z, n=None, dung=False):                                        # lan can go giua cac cot; dung = chay theo z (x0 = x, x1 = z1)
    L = abs(x1 - x0) if not dung else abs(x1 - z); n = n or max(1, round(L / 2.9)); tl_ = .72
    doan = LC.crop((0, 0, 87, LC.height)); tl_ = L / n / (83 * U)
    for i in range(n):
        i0 = len(m.v); dun_khoi(m, doan, .16, 0, 0, 0, 1, sau=True); kx, ky = L / n / (87 * U), .82
        m.v[i0:] = [np.array((p[0] * kx, p[1] * ky, p[2])) for p in m.v[i0:]]
        if dung: xoay_m(m, 90, x0, z + (i + .5) * (x1 - z) / n, i0)
        else: xoay_m(m, 0, x0 + (i + .5) * (x1 - x0) / n, z, i0)
        m.v[i0:] = [np.array((p[0], p[1] + CAO, p[2])) for p in m.v[i0:]]
def den_hien(m, x, y, z): den_treo(m, x, y, z, .5, .3, .12, DG_)
def vach_gian(x0, x1, z, n, kieu, y1):                                            # vach n gian: 'c' cua sang, 'v' van + cua so tron
    w = (x1 - x0) / n; h = min(3.5, w / (39 * U) * 50 * U * DOC)
    for i in range(n):
        a = x0 + i * w
        if kieu[i % len(kieu)] == 'c': mat_dung(m, GIAN, a, a + w, CAO, CAO + h, z); mat_dung(m, lat2(VAN_N, w / U, (y1 - CAO - h) * .839 / U), a, a + w, CAO + h, y1, z)
        else:
            mat_dung(m, lat2(VAN_N, w / U, (y1 - CAO) * .839 / U), a, a + w, CAO, y1, z); hop6(m, a, a + w, CAO, CAO + .9, z + .08, z, VAN_D); hop6(m, a, a + w, CAO + .9, CAO + 1.02, z + .12, z, GO_X); dun_khoi(m, CSN, .12, a + w / 2, CAO + 1.35, z + .1, .78)
        hop6(m, a - .14, a + .14, CAO, y1, z + .16, z - .1, GO_S)
    hop6(m, x1 - .14, x1 + .14, CAO, y1, z + .16, z - .1, GO_S); hop6(m, x0, x1, CAO + h, CAO + h + .18, z + .2, z, GO_X); hop6(m, x0, x1, CAO, CAO + .16, z + .18, z, GO_X)
san_go(*SAN_G[:2], *SAN_G[2:], [(-25, -13.4, 'coc'), (-13.4, 10, 'da')]); san_go(*SAN_T[:2], *SAN_T[2:], [(-32, -24.6, 'coc')]); san_go(*SAN_D[:2], *SAN_D[2:], [(19.6, 22.6, 'da'), (22.6, 32.4, 'coc')])
ZH = -14.75
# canh tay
vach_gian(-24.4, -8.6, -16.9, 7, 'cvccvcc', YT); hop6(m, -24.5, -8.6, CAO, YT + .3, -17.0, -23.6, VAN_N)
for x in np.linspace(-24.6, -8.9, 6): cot(m, x, ZH, CAO, YT - .1); hop6(m, x - .12, x + .12, YT - .6, YT - .35, ZH, -16.9, GO_X)
hop6(m, -24.9, -8.6, YT - .5, YT - .12, ZH + .16, ZH - .16, GO_X)
for a, b in zip(np.linspace(-24.6, -8.9, 6), np.linspace(-24.6, -8.9, 6)[1:]):
    for x, s in ((a, 1), (b, -1)): thanh(m, (x + s * .15, YT - 1.3, ZH), (x + s * .9, YT - .5, ZH), .12, .15, GO_X)
    den_hien(m, (a + b) / 2, YT - .5, ZH + .05)
rao_go(-24.9, -8.6, ZH + .18, 6); rao_go(-8.6, -3.3, ZH + .18, 2); rao_go(3.3, 9.9, ZH + .18, 2); rao_go(9.9, -14.7, -17.2, 1, True)
mai_lon(m, -25.8, -8.2, -18.7, 4.9, YT, 2.5, (2.8, 0))
# thuy ta
for x in (-31.6, -28.2, -25.0):
    for z in (ZH, -19.2): cot(m, x, z, CAO, CAO + 3.9, .17)
for z in (ZH, -19.2): hop6(m, -32, -24.8, CAO + 3.5, CAO + 3.86, z + .14, z - .14, GO_X)
for x in (-31.6, -25.0): hop6(m, x - .14, x + .14, CAO + 3.5, CAO + 3.86, ZH, -19.2, GO_X)
rao_go(-28.8, -25.1, ZH + .16, 1); rao_go(-31.7, -25.1, -19.2, 2); rao_go(-31.7, -14.9, -19.2, 2, True); mai_lon(m, -32.8, -24.2, -17.0, 3.3, CAO + 4.0, 1.75, (2.6, 2.0), .8); den_treo(m, -28.2, CAO + 3.6, -17.0, .55, .25, .14, DG_)
# canh dong
vach_gian(20.4, 32.2, -17.3, 5, 'ccvcc', YD); hop6(m, 20.3, 32.3, CAO, YD + .3, -17.4, -23.4, VAN_N); XD = np.linspace(19.9, 32.2, 5)
for x in XD: cot(m, x, -14.95, CAO, YD - .1); hop6(m, x - .12, x + .12, YD - .6, YD - .35, -14.95, -17.3, GO_X)
hop6(m, 19.7, 32.4, YD - .5, YD - .12, -14.79, -15.11, GO_X)
for a, b in zip(XD, XD[1:]):
    for x, s in ((a, 1), (b, -1)): thanh(m, (x + s * .15, YD - 1.3, -14.95), (x + s * .9, YD - .5, -14.95), .12, .15, GO_X)
    den_hien(m, (a + b) / 2, YD - .5, -14.9)
rao_go(22.1, 32.3, -14.78, 4); rao_go(19.75, -14.9, -17.2, 1, True); mai_lon(m, 18.9, 33.6, -18.9, 4.9, YD, 2.5, (2.2, 2.8))
# bac da + tru dau tron
for x, w, z, d in BAC_:
    i0 = len(m.v); cau_thang(m, w - (.0 if w > 5 else .3), CAO, d, DA_S, DA_O, DA_G, DA_S, w_ma=.5 if w > 5 else .3, h_ma=.22, h_bac=.26); xoay_m(m, 0, x, z + d, i0)
def tru(m, x, z, y, tl):
    for q in (0, 90): i0 = len(m.v); dun_khoi(m, TRU, .7 * tl, 0, 0, .35 * tl, tl, sau=True); xoay_m(m, q, x, z, i0); m.v[i0:] = [np.array((p[0], p[1] + y, p[2])) for p in m.v[i0:]]
for s in (-1, 1): tru(m, s * 3.42, -12.0, 0, .62); tru(m, s * 3.42, -14.3, 0, .92)
# gian giua: nen, cot truoc, vach cua, noi that (phan thap: luon hien)
XG = (-8.3, -5.7, -3.1, 3.1, 5.7, 8.3)
for s in (-1, 1): a, b = sorted((s * 2.7, s * 8.6)); vach_gian(a, b, -17.2, 3, 'c', CAO + 3.4); hop6(m, s * 8.6 - .14, s * 8.6 + .14, CAO, CAO + 3.4, -17.1, -22.0, VAN_N)
hop6(m, -8.6, 8.6, CAO, CAO + 3.4, -21.8, -22.1, VAN_N); hop6(m, -8.6, 8.6, CAO, CAO + .9, -21.7, -21.9, VAN_D); hop6(m, -8.6, 8.6, CAO + .9, CAO + 1.02, -21.66, -21.9, GO_X)
hop6(m, -8.4, 8.4, CAO, CAO + .03, -17.5, -21.7, GO_X, VAN_D); THAM = toi(lat2(a2('vai_xanh').crop((4, 4, 22, 14)), 60, 30), (.9, .52, .55), .25); hop6(m, -3.6, 3.6, CAO + .03, CAO + .06, -18.0, -20.6, DONG, THAM)
hop6(m, -3.0, 3.0, CAO + .5, CAO + 3.3, -21.5, -21.66, GO_T, GO_X); hop6(m, -3.15, 3.15, CAO + 3.3, CAO + 3.46, -21.42, -21.7, DONG); dun_khoi(m, a3('binh_phong'), .1, 0, CAO + .62, -21.4, .98)          # binh phong: cay vang
dun_khoi(m, a3('ban_hop'), 1.05, 0, CAO + .06, -18.9, .78)
for s in (-1, 1):
    x = s * 3.35; hop6(m, x - .42, x + .42, CAO + .06, CAO + .78, -19.0, -19.8, GO_X, VAN_S); hop6(m, x + s * .34 - .08, x + s * .34 + .08, CAO + .78, CAO + 1.9, -19.0, -19.8, GO_S)          # hai ghe chu toa, quay vao nhau
    tl_ = .74; dun_khoi(m, anh('chau_hoa'), .6, s * 7.4, CAO, -20.6, tl_)
    hop6(m, s * 5.6 - 1.1, s * 5.6 + 1.1, CAO, CAO + 2.3, -21.1, -21.66, GO_T, GO_X)
    for r in range(3):
        hop6(m, s * 5.6 - 1.0, s * 5.6 + 1.0, CAO + .12 + r * .74, CAO + .18 + r * .74, -21.04, -21.3, GO_X)
        for i in range(9): h_ = .34 + .14 * ((i * 5 + r) % 3) / 2; x_ = s * 5.6 - .88 + i * .22; hop6(m, x_ - .08, x_ + .08, CAO + .18 + r * .74, CAO + .18 + r * .74 + h_, -21.06, -21.3, (THAM, DONG, VUA2.crop((0, 0, 24, 12)))[(i * 7 + r) % 3])                   # ke so sach
MH['cung'] = m
# gian giua: phan cao (mo khi vao trong)
m = M(at)
for x in XG: cot(m, x, ZH, CAO, YG, .24)
for s in (-1, 1):
    for x, d_ in ((s * 3.1, 1), (s * 3.1, -1), (s * 5.7, 1), (s * 5.7, -1), (s * 8.3, -1)): thanh(m, (x + d_ * .2, YG - 1.5, ZH), (x + d_ * 1.0, YG - .6, ZH), .14, .18, GO_X)
    a, b = sorted((s * 2.7, s * 8.6)); hop6(m, a, b, CAO + 3.4, YG + .6, -17.2, -17.4, VAN_N); tl_ = 2.4 / (CHAM.width * U); [dun_khoi(m, CHAM, .12, s * x, CAO + 3.7, -17.12, tl_) for x in (4.2, 7.1)]
    for x in (4.4, 7.0): den_hien(m, s * x, YG - .55, ZH + .1)
hop6(m, -8.6, 8.6, YG - .5, YG - .08, ZH + .2, ZH - .2, GO_X); hop6(m, -8.6, 8.6, YG - .62, YG - .5, ZH + .24, ZH - .1, DONG); hop6(m, -2.7, 2.7, CAO + 4.4, YG + .6, -17.2, -17.4, VAN_N); tl_ = 4.6 / (CHAM.width * U); dun_khoi(m, CHAM, .16, 0, CAO + 4.5, -17.1, tl_)
hop6(m, -2.9, 2.9, CAO + 4.24, CAO + 4.44, -17.0, -17.45, GO_X)
for x in (-1.5, 1.5): den_treo(m, x, CAO + 4.3, -16.9, .6, .1, .12, DG_)
for s in (-1, 1): hop6(m, s * 8.6 - .14, s * 8.6 + .14, CAO + 3.4, YG + 1.8, -17.1, -24.4, VAN_N)
hop6(m, -8.6, 8.6, CAO + 3.4, YG + 1.8, -21.8, -24.4, VAN_N)
YK = mai_lon(m, -10.2, 10.2, -19.4, 5.7, YG, 3.4, (3.6, 3.6), 1.1, cat_=.52); y2 = YK - .2; xk = 10.2 - 3.6 * .52 / .7
hop6(m, -xk, xk, y2, y2 + 1.5, -16.8, -22.0, VAN_N); hop6(m, -xk - .05, xk + .05, y2 + .12, y2 + .3, -16.74, -22.0, GO_X)
for i in range(7): x = -6 + i * 2.0; dun_khoi(m, CHAM.crop((6, 4, 100, 40)), .1, x, y2 + .42, -16.7, .46)
for x in np.linspace(-xk, xk, 8): hop6(m, x - .14, x + .14, y2, y2 + 1.5, -16.62, -16.9, GO_S)
YN = mai_lon(m, -xk - 1.5, xk + 1.5, -19.4, 4.2, y2 + 1.45, 2.5, (2.9, 2.9), 1.0)
MH['mai_giua'] = m

# ======================== co thu moc xuyen cung + canh vat qua mai ========================
than('co_thu', 8, False, 1.4, [((-1.6, 2.4), (-3.2, 3.6), (-4.4, 5.4), .62), ((1.4, 2.6), (2.0, 4.6), (4.0, 6.0), .6)])
than('cay_bt', 3, True, CTB[0][2], [((-2.0, 2.2), (-3.4, 3.2), (-4.8, 5.4), .62)]); than('cay_bp', 12, False, CTB[1][2], [((-2.0, 2.2), (-3.4, 3.2), (-4.8, 5.4), .62)])
def cong3(ds, n=10):
    p = [np.array(d, float) for d in ds]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; o = []
    for a, b, c_, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t * t + (3 * b - a - 3 * c_ + d) * t ** 3))
    return np.array(o + [p[-2]])
CANH_G = [([(13.2, 9.6, -16.6), (9.6, 10.6, -14.9), (6.4, 9.5, -14.3), (3.0, 10.0, -14.6), (-.6, 9.4, -14.3), (-4.2, 10.3, -14.8), (-7.4, 10.2, -15.0), (-10.2, 8.6, -14.9), (-13.6, 8.0, -14.6), (-17.0, 8.6, -15.0)], .92, .2),
          ([(13.0, 13.2, -17.4), (9.2, 14.6, -16.6), (5.2, 14.0, -16.4), (1.2, 15.0, -17.0), (-3.0, 14.4, -17.0)], .7, .16), ([(-7.0, 10.2, -15.0), (-8.8, 11.4, -15.8), (-11.6, 10.8, -16.2), (-14.4, 11.4, -16.8)], .42, .12)]
CANH_D = [([(16.0, 9.8, -16.2), (19.4, 10.0, -14.9), (22.4, 8.5, -14.5), (25.6, 8.7, -14.8), (28.6, 8.0, -14.5), (31.4, 8.6, -15.0)], .85, .18), ([(16.4, 13.0, -17.2), (20.6, 14.0, -16.8), (25.0, 12.8, -16.6)], .6, .14)]
def canh(k, ds):
    m = M(at)
    for i, (q, r0, r1) in enumerate(ds): D = cong3(q, 6); t = np.linspace(0, 1, len(D)); ong(m, D, (r0 + (r1 - r0) * t ** 1.2) * (1 + .12 * np.sin(t * 23 + i * 2)), VO_N, 9, 40 * i + 12)
    i0 = len(m.v)
    for q, r0, r1 in ds:                                                          # reu, day leo ru tu canh
        D = cong3(q, 6)
        for j in range(9, len(D) - 2, 11): x, y, z = D[j]; w, h = LEO.width * U * .5, LEO.height * U * DOC * .5; _qa(m, LEO, (x - w / 2, y - h, z + .75), (x + w / 2, y - h, z + .75), (x + w / 2, y, z + .6), (x - w / 2, y, z + .6), (0, 0, 1))
    vai_rung(m, i0, lambda p: .1); MH[k] = m
canh('canh_g', CANH_G); canh('canh_d', CANH_D)
def vien_la(im, sau_=9):                                                          # day cum la bi cat phang -> vien go ghe theo chum la
    a = np.array(im); H, W = a.shape[:2]; x = np.arange(W); r_ = np.random.default_rng(W)
    cat__ = H - 2 - sau_ * np.abs(np.sin(x * .21 + 1.1 * np.sin(x * .07))) - H * .34 * np.abs(2 * x / W - 1) ** 2.4; cat__ = np.repeat(cat__[::2], 2)[:W]
    a[np.arange(H)[:, None] > cat__[None, :], 3] = 0; return Image.fromarray(a)
CL = vien_la(CL); moc_chung.CL = CL
CLV = toi(CL, (1.0, 1.06, .84)); TLV = toi(TL, (1.22, 1.10, .86))                 # la vang nang nhu anh chot
def la_canh(k, ds):
    m = M(at)
    for i, (x, y, z, tl) in enumerate(ds): la_cum(m, (CLV, TLV, ImageOps.mirror(CLV), ImageOps.mirror(TLV))[i % 4], x, y, z, 16, 6, tl * (1 if i % 2 == 0 else .55))
    MH[k] = m
la_canh('tan_canh_g', [(7.6, 9.9, -13.9, .5), (2.2, 9.7, -13.7, .55), (-4.9, 9.9, -13.9, .6), (-9.4, 7.9, -13.9, .7), (-13.4, 8.1, -13.9, .85), (-17.6, 8.2, -14.2, .95), (-14.6, 11.0, -16.0, .9), (-9.8, 11.0, -15.2, .6), (5.6, 14.2, -15.8, .7), (-.2, 14.9, -16.4, .75), (-3.8, 14.0, -16.4, .8)])
la_canh('tan_canh_d', [(20.4, 9.4, -14.0, .6), (24.4, 8.4, -13.7, .6), (28.2, 7.7, -13.7, .7), (31.6, 8.2, -14.2, .85), (21.4, 13.6, -16.0, .8), (25.6, 12.4, -15.9, .9)])
m = M(at)                                                                         # tan lon tren cao cua co thu
for i, (im, x, y, z, tl) in enumerate(((TLV, -9, 17.6, 1.0, 1.1), (CLV, -5.4, 16.2, 3.2, 1.0), (TL, 8.6, 17.4, 1.6, 1.15), (CLV, 5.6, 15.8, 3.4, 1.0), (TL, -1, 19.4, 1.0, 1.4), (TL, -8.6, 20, -2.6, 1.5), (TLV, 8, 20.2, -2.4, 1.5), (TL, 0, 22.4, -3.6, 1.7), (TL, -15, 18.6, -2.2, 1.3), (TL, 14.4, 18.2, -2, 1.3), (CL, -2.6, 13.4, 3.6, .62), (CLV, 3.4, 12.8, 3.4, .55))):
    la_cum(m, im if i % 2 else ImageOps.mirror(im), CTL[0] + x, y, CTL[1] + z, 22, 7, tl)
MH['tan_lon'] = m
tan('tan_bt', -1, .9); tan('tan_bp', 1, .92)

# ======================== bo ho, lan can da, la sen ========================
RANH = []                                                                         # (w, d, x, z, goc)
def ranh_doan(a, b, day=.5, them=.3): a, b = np.array(a), np.array(b); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def net(im, k, b): a = np.array(im).astype(float); a[..., :3] = (a[..., :3] - 120) * k + b; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
DB = a3('da_bo'); _c = np.array(DB)[..., 3].any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0]))))
DB = [(lambda b: net(b.crop(b.getbbox()), 1.5, 98))(DB.crop((a, 0, b, DB.height))) for a, b in zip(_e[::2], _e[1::2]) if b - a > 10]
def bo_da(k, vs, rong, cao, buoc, hon=.0, bo_qua=lambda x, z: False, seed=1):
    r_ = np.random.default_rng(seed); m = M(at)
    for v in vs:
        q = chia(v, buoc)
        for a, b in zip(q, q[1:]):
            c_ = (a + b) / 2
            if bo_qua(*c_): continue
            d_ = b - a; h = cao * r_.uniform(.8, 1.25); w = rong * r_.uniform(.85, 1.2)
            if r_.random() < hon:                                                 # hon da to nam tren bo
                to = r_.random() < .5; im = REU if to else DB[r_.integers(len(DB))]; i0 = len(m.v); phong_m(m, im if r_.random() < .5 else ImageOps.mirror(im), 14 if to else 11, 4); tl = r_.uniform(.42, .68) if to else r_.uniform(1.0, 1.5); m.v[i0:] = [np.asarray(p) * tl + np.array((c_[0], 0, c_[1] - .1)) for p in m.v[i0:]]; h *= .8
            thanh(m, (a[0] + d_[0] * .03, h / 2 - .03, a[1] + d_[1] * .03), (b[0] - d_[0] * .03, h / 2 - .03, b[1] - d_[1] * .03), w, h, DA_X[r_.integers(4)])
    MH[k] = m
def che(x, z): return (trong(SAN_G, x, z, .3) or trong(SAN_T, x, z, .3) or trong(SAN_D, x, z, .3)) or any(abs(z - cz) < CR2 + .1 and abs(x - cx) < CL2 + 1 for cx, cz in CAU)
bo_da('bo_ho', HO, .62, .42, .95, .36, che, 4); bo_da('bo_bai', BAI, .3, .2, .8, 0, seed=7)
for v in HO:
    q = chia(v, 1.5)
    for a, b in zip(q, q[1:]):
        if not any(abs((a[1] + b[1]) / 2 - cz) < CR2 + .55 and abs((a[0] + b[0]) / 2 - cx) < CL2 for cx, cz in CAU) and (a[1] + b[1]) / 2 > -14.6: ranh_doan(a, b, .6)
_x = [np.flatnonzero(np.array(LCD)[:12, :, 3].any(0))]; _g = np.split(_x[0], np.flatnonzero(np.diff(_x[0]) > 3) + 1); TC_ = [float(g.mean()) for g in _g]; print('tam tru lan can', [round(t, 1) for t in TC_])
TAM = LCD.crop((round(TC_[1]) + 8, 12, round(TC_[2]) - 7, LCD.height)); TRL = LCD.crop((round(TC_[1]) - 8, 0, round(TC_[1]) + 9, LCD.height)); TRL = cat(TRL, (0, 0, *TRL.size))
m = M(at)
def hang_da(m, ds, tl=.8, ranh=True):
    """lan can da theo duong gap khuc; tru o moi dau doan"""
    buoc = 2.25; tr = []
    for a, b in zip(ds, ds[1:]):
        a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); n = max(1, round(L / buoc)); g = -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        for i in range(n):
            p, q_ = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; tr += [tuple(p), tuple(q_)]; i0 = len(m.v); dun_khoi(m, TAM, .2, 0, 0, .1, tl, sau=True); kx = (L / n) / (TAM.width * U * tl); yt = TAM.height * U * DOC * tl; hop6(m, -TAM.width * U * tl / 2, TAM.width * U * tl / 2, yt - .1, yt + .06, .14, -.14, DA_S); m.v[i0:] = [np.array((v[0] * kx, v[1], v[2])) for v in m.v[i0:]]; xoay_m(m, g, *((p + q_) / 2), i0)
        if ranh: ranh_doan(a, b, .6)
    for p in {(round(x, 2), round(z, 2)) for x, z in tr}:
        for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, TRL, .5 * tl, 0, 0, .25 * tl, tl * 1.08, sau=True); xoay_m(m, q_, *p, i0)
hang_da(m, [(-28.5, 7.2), (-28.4, 11.8), (-25.8, 14.8), (-22.2, 16.2), (-15.2, 16.2)]); hang_da(m, [(28.1, 7.2), (28.2, 11.4), (25.8, 14.8), (22.6, 16.1), (15.4, 16.0)])
for s in (-1, 1): hang_da(m, [(s * x, 23.5) for x in (5.5, 34.5)], .88)
for s in (-1, 1): tru(m, s * 5.5, 23.5, 0, .74)
MH['lan_can_da'] = m
LS = a3('la_sen2'); lb, n_ = nd.label(np.array(LS)[..., 3] > 0); LA = []
for i, o in enumerate(nd.find_objects(lb)):
    a = np.array(LS)[o].copy(); a[lb[o] != i + 1] = 0
    if a.shape[0] > 9: LA.append(Image.fromarray(a))
LA = [toi(l, k_) for l in LA for k_ in ((.95, .88, .9), (1.2, 1.02, .8))]; SN = Image.open(TC + 'hau_uyen/ai/sen_no.png').convert('RGBA'); SN = SN.crop(SN.getbbox()); SN = toi(SN, (1.22, 1.1, 1.06)); SNT = toi(SN, (1.0, 1.4, 1.1)); print('la sen', len(LA), LA[0].size, 'sen', SN.size)
m = M(at); r_ = np.random.default_rng(9); SEN = []; LAT = np.zeros((H_, W_), bool)
CUM_S = [(-24.4, 5.4, 2.2), (-21.6, 9.4, 2.4), (-16.0, 9.6, 2.0), (-25.2, 10.6, 1.4), (-18.4, 12.8, 1.8), (-19.2, -8.0, 1.5), (-23.6, -12.4, 1.8), (-15.0, -13.0, 1.2), (21.0, -4.4, 1.8), (24.6, -2.0, 1.4), (16.4, 12.2, 1.7), (21.6, 8.4, 1.7), (24.2, 11.6, 1.6), (28.6, -13.6, 1.4), (20.4, -1.0, 1.0)]
for cx, cz, r in CUM_S:
    for _ in range(round(r * 9)):
        x, z = cx + r_.normal(0, r * .55), cz + r_.normal(0, r * .42); X, Y = px(x, z); tl = r_.uniform(.55, 1.15); h = round(16 * tl)
        if not (h < X < W_ - h and h < Y < H_ - h) or sau[Y, X] < .75 * tl or LAT[Y - h:Y + h, X - h:X + h].mean() > .12: continue
        LAT[Y - h:Y + h, X - h:X + h] = True; l = LA[r_.integers(len(LA))]; w = l.width * U * tl / 2; y_ = .05 + r_.uniform(0, .03); i0 = len(m.v); _qa(m, l, (-w, y_, w), (w, y_, w), (w, y_, -w), (-w, y_, -w), (0, 1, 0)); xoay_m(m, int(r_.integers(0, 4)) * 90, x, z, i0)
        if r_.random() < .24: SEN.append((x, z, r_.uniform(.6, .95), r_.random() < .7))
for x, z, tl, hong in SEN:                                                        # hoa sen dung thang, hai mat cheo
    for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if hong else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ * .999 + 20, x, z, i0); vai_rung(m, i0, lambda p: .35 * max(0, p[1]))
MH['sen'] = m

# ======================== cau vom, ghe dai, den, cay ========================
m = M(at); vom = lambda x: CH * (1 - (x / CL2) ** 2); n = 22; xs = np.linspace(-CL2, CL2, n + 1); VC2 = toi(VAN_S, (1.1, 1.08, 1.0)); r_ = np.random.default_rng(5)
for a, b in zip(xs, xs[1:]):                                                      # van cau: tung tam
    ya, yb = vom(a), vom(b); t = lat2(VC2.crop((int(r_.integers(0, 100)), 0, 220, 96)).rotate(90, expand=True), 14, CR2 * 2 / U); g_ = .03; L = math.hypot(b - a, yb - ya); nn = (-(yb - ya) / L, (b - a) / L, 0)
    _qa(m, t, (a + g_, ya + .06, CR2), (b - g_, yb + .06, CR2), (b - g_, yb + .06, -CR2), (a + g_, ya + .06, -CR2), nn); _qa(m, GO_T.crop((0, 0, 12, 6)), (a, ya + .02, CR2), (b, yb + .02, CR2), (b, yb + .02, -CR2), (a, ya + .02, -CR2), nn)
for s in (-1, 1):
    z = s * (CR2 + .04)
    for a, b in zip(xs, xs[1:]): thanh(m, (a, vom(a) - .10, z), (b, vom(b) - .10, z), .16, .36, GO_X); thanh(m, (a, vom(a) * .86 - .36, z), (b, vom(b) * .86 - .36, z), .12, .16, GO_T)
    XC = np.linspace(-CL2 + .12, CL2 - .12, 7)
    for i, x in enumerate(XC): h = 1.45 if i in (0, 3, 6) else 1.15; hop6(m, x - .13, x + .13, vom(x) - .3, vom(x) + h, z + .13, z - .13, GO_S); hop6(m, x - .18, x + .18, vom(x) + h, vom(x) + h + .12, z + .18, z - .18, GO_X); hop6(m, x - .11, x + .11, vom(x) + h + .12, vom(x) + h + .28, z + .11, z - .11, DONG if i in (0, 3, 6) else GO_X)
    for a, b in zip(np.linspace(-CL2 + .12, CL2 - .12, 13), np.linspace(-CL2 + .12, CL2 - .12, 13)[1:]):
        for y_, w in ((1.0, .13), (.62, .09), (.3, .09)): thanh(m, (a, vom(a) + y_, z), (b, vom(b) + y_, z), .1, w, GO_X)
MH['cau'] = m
m = M(at); GS_ = toi(VAN_S, (1.18, 1.08, .92)); GX_ = toi(GO_X, (1.25, 1.3, 1.2))          # ghe dai quay ra nam
for x in (-2.05, 2.05):
    hop6(m, x - .15, x + .15, 0, 1.28, .56, .28, GO_S); hop6(m, x - .17, x + .17, 0, 2.02, -.36, -.64, GO_S); hop6(m, x - .22, x + .22, 2.02, 2.16, -.30, -.70, GX_); hop6(m, x - .17, x + .17, 1.22, 1.36, .64, -.4, GX_)
hop6(m, -2.05, 2.05, .5, .72, .46, -.46, GX_, GS_); hop6(m, -2.1, 2.1, .72, .86, .56, -.5, GX_, GS_); hop6(m, -2.05, 2.05, 1.66, 1.9, -.42, -.58, GX_); hop6(m, -2.05, 2.05, 1.02, 1.16, -.42, -.56, GX_)
for x in np.linspace(-1.75, 1.75, 11): hop6(m, x - .07, x + .07, 1.1, 1.7, -.44, -.54, GX_)
MH['ghe_dai'] = m
cot_den('cot_den_t', -1, DG_, .56); cot_den('cot_den_p', 1, DG_, .56)
khoi('cay_hong', a3('cay_hong2'), 22, 5, .84, .3); khoi('cay_hong_nho', ImageOps.mirror(a3('cay_hong2')), 20, 5, .6, .3); khoi('cay_trang', bo_co(a3('cay_trang'), 5), 18, 4, .95, .3); khoi('bui_vang', toi(a3('bui_vang'), (1., .95, .8)), 14, 4, 1.0, .35); khoi('tung_bon', toi(a3('tung_bon'), (.95, 1.12, 1.0)), 10, 3, .92, .2); khoi('da_dung', a3('da_dung'), 16, 4, .9); khoi('da_dung_nho', ImageOps.mirror(a3('da_dung')), 14, 4, .6)
def re_lon(k, s, seed):
    m = M(at); r_ = np.random.default_rng(seed)
    for ds, r0 in ((((-6.6, 1.8), (-3.2, -.6), (.6, -1.0), (4.0, .8), (6.2, .2)), .66), (((-6.2, 2.6), (-2.8, 1.5), (.8, 1.7), (3.6, 2.9)), .5), (((-4.0, -.2), (-2.6, -2.2), (-.4, -3.0), (1.6, -2.4)), .38), (((1.2, -.6), (2.4, -2.0), (4.2, -2.2)), .3)):
        D = cong_muot([(a * s, b) for a, b in ds], .45); t = np.linspace(0, 1, len(D)); ong(m, np.stack([D[:, 0], r0 * .45 + .5 * r0 * np.sin(t * 7 + seed) * (1 - t) + .12, D[:, 1]], -1), r0 * (1 - .8 * t ** 1.5), VO_N, 9, int(r_.integers(0, 60)), .9)
    MH[k] = m
re_lon('re_lon_t', 1, 2); re_lon('re_lon_p', -1, 5)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('cung', 'mai_giua', 'canh_g', 'canh_d', 'tan_canh_g', 'tan_canh_d', 'tan_lon', 'bo_ho', 'bo_bai', 'lan_can_da', 'sen'): add(k, 0, 0)
add('co_thu', *CTL); add('cay_bt', *CTB[0][:2]); add('cay_bp', *CTB[1][:2]); add('tan_bt', *CTB[0][:2]); add('tan_bp', *CTB[1][:2])
for x, z in CAU: add('cau', x, z)
for s in (-1, 1): add('ghe_dai', s * 7.8, -.3)
for x_, z_, k in ((-5.7, -11.4, 't'), (5.7, -11.4, 'p'), (-5.9, 10.9, 't'), (5.9, 10.9, 'p'), (-5.9, 21.4, 't'), (5.9, 21.4, 'p'), (-24.4, -4.8, 'p'), (27.6, 4.9, 't'), (-28.0, -11.6, 't'), (17.4, 4.9, 'p'), (-14.2, 1.2, 'p')): add('cot_den_' + k, x_, z_)
for x_, z_ in ((-4.4, -13.2), (4.4, -13.2)): add('chau_hoa', x_, z_)
for x_, z_, k in ((-9.6, -11.8, 'cay_hong'), (-12.8, -13.2, 'cay_hong_nho'), (-32.4, 9.2, 'cay_hong'), (11.4, 15.6, 'cay_hong_nho'), (10.6, 1.2, 'cay_hong'), (-20.6, 20.8, 'cay_hong'), (21.0, 20.8, 'cay_hong'), (-9.0, 14.0, 'cay_trang'), (15.4, -10.9, 'cay_trang'), (-9.2, 4.2, 'bui_vang'), (8.4, 4.4, 'bui_vang'), (19.0, -11.6, 'bui_vang'), (-7.8, -3.9, 'bui_vang'), (7.6, -4.0, 'tung_bon'), (12.0, 20.8, 'bui_vang'),
                  (-20.8, -11.2, 'da_dung'), (-13.6, 4.4, 'da_dung'), (16.0, 5.2, 'da_dung_nho'), (27.6, -2.2, 'da_dung'), (-8.6, 20.9, 'da_dung_nho'), (14.8, 21.2, 'da_dung'), (17.4, 21.6, 'da_reu'), (-6.4, 4.7, 'da_reu_nho'), (6.6, 4.9, 'da_reu_nho'), (-13.6, 20.8, 'da_reu'), (-27.8, 1.0, 'da_reu_nho'), (9.2, 11.2, 'da_reu_nho'), (9.2, -12.0, 'da_reu_nho'),
                  (-12.0, -10.8, 'hoa_hong'), (-7.4, -12.6, 'bui_hoa'), (7.2, -12.6, 'bui_vang'), (9.4, -10.8, 'hoa_hong'), (12.6, -11.4, 'duong_xi'), (17.4, -13.0, 'duong_xi_nho'), (-19.0, -6.2, 'duong_xi_nho'), (-23.6, -8.2, 'bui_vang'), (-14.4, -10.9, 'duong_xi_nho'), (-27.0, -8.4, 'duong_xi'), (-32.6, -11.4, 'bui_la_nho'), (-32.8, 1.4, 'duong_xi'), (-32.2, 5.4, 'bui_hoa'), (-25.0, .6, 'duong_xi_nho'),
                  (-10.6, -3.0, 'hoa_hong'), (9.8, -2.8, 'bui_hoa'), (-6.2, 1.6, 'duong_xi_nho'), (6.3, 1.8, 'duong_xi_nho'), (-7.4, 12.2, 'bui_hoa'), (-11.6, 16.2, 'hoa_hong'), (-8.2, 16.2, 'duong_xi_nho'), (7.6, 13.0, 'bui_vang'), (9.8, 16.2, 'bui_hoa'), (7.2, 16.2, 'hoa_hong'), (13.6, 9.0, 'duong_xi') , (17.4, -5.6, 'duong_xi_nho'), (27.4, -5.8, 'hoa_hong'), (17.0, -7.2, 'bui_hoa'), (23.6, -11.2, 'hoa_hong'), (26.6, -11.0, 'duong_xi'), (30.8, -11.2, 'bui_vang'), (32.4, -8.6, 'duong_xi'), (32.6, 5.6, 'bui_hoa'), (32.4, 10.4, 'bui_la_nho'), (32.4, 14.2, 'hoa_hong'), (-32.4, 13.4, 'bui_hoa'), (-31.0, 17.4, 'duong_xi'), (31.2, 17.6, 'duong_xi'),
                  (-25.6, 21.2, 'bui_vang'), (-17.0, 21.4, 'duong_xi'), (-10.8, 21.6, 'hoa_hong'), (-23.2, 22.2, 'bui_hoa'), (-28.6, 21.0, 'duong_xi'), (9.2, 21.6, 'bui_hoa'), (23.8, 22.0, 'duong_xi'), (25.8, 20.8, 'bui_vang'), (18.8, 22.2, 'hoa_hong'), (28.8, 21.2, 'duong_xi'), (-7.2, 22.3, 'bui_hoa'), (7.4, 22.3, 'hoa_hong')): add(k, x_, z_)
add('re_lon_t', -30.6, 20.4); add('re_lon_p', 30.6, 20.4)
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_tang_to', 'cay_xanh_to']
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-31, 28, 5.4)):
        if not -11 < z_ < -1: add(CAYS[(i * 2 + (s > 0)) % 6], s * (38.0 + rng.uniform(-.6, .8)), z_)
        add(CAYS[(i + 3) % 6], s * (43.6 + rng.uniform(-1, 1)), z_ + 2.0); add(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (50 + rng.uniform(-1, 1)), z_)
for i, x_ in enumerate(np.arange(-36, 37, 5.6)): add(CAYS[(i * 5) % 6], x_ + rng.uniform(-.8, .8), -29.6 + rng.uniform(-.8, .6)); add(CAYS[(i * 5 + 2) % 6], x_ + 3 + rng.uniform(-.8, .8), -34.6); add(('cay_xanh_to', 'cay_rung_to')[i % 2], x_ + rng.uniform(-.8, .8), -40.)
for i, x_ in enumerate(np.arange(-40, 41, 3.1)):                                  # sau tuong nam: bui thap, hoa
    if abs(x_) > 7.4: add(('hoa_hong', 'duong_xi', 'bui_hoa', 'bui_la_nho', 'bui_vang', 'da_reu_nho')[i % 6], x_ + rng.uniform(-.6, .6), 25.6 + rng.uniform(-.3, .6))
    if abs(x_) > 7.0: add(('bui_la_nho', 'bui_hoa', 'bui_la_nho', 'duong_xi', 'hoa_hong')[i % 5], x_ + 1.0 + rng.uniform(-.6, .6), 28.6 + rng.uniform(-.5, .6)); add(('bui_la_nho', 'bui_la', 'duong_xi')[i % 3], x_ + rng.uniform(-.6, .6), 31.8 + rng.uniform(-.4, .8)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x_ + rng.uniform(-.6, .6), 35.2 + rng.uniform(-.4, .8))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
def cth(sx, t): return [tuple(round(float(v), 2) for v in b) for b in ((7.0 * t, 5.4 * t, 0, 0), (3.0 * t, 1.6 * t, -3.4 * sx * t, 3.2 * t), (1.6 * t, 2.0 * t, 1.4 * sx * t, 3.6 * t), (2.4 * t, 2.4 * t, -4.6 * sx * t, -.4 * t))]
HV = dict(co_thu=[(9.4, 7.0, 0, 0), (3.0, 2.2, 3.2, 4.2), (2.4, 2.6, -2.6, 4.6), (3.0, 2.4, -.2, 4.8)], cay_bt=cth(1, CTB[0][2]), cay_bp=cth(-1, CTB[1][2]), ghe_dai=[(4.5, 1.3, 0, -.05)], cot_den_t=[(.8, .7, 0, 0)], cot_den_p=[(.8, .7, 0, 0)], chau_hoa=[(1.5, .9, 0, .1)],
          cay_hong=[(1.6, 1.1, -.3, 0)], cay_hong_nho=[(1.2, .9, .2, 0)], cay_trang=[(1.3, .9, .2, 0)], bui_vang=[(2.0, .9, 0, 0)], tung_bon=[(1.3, .9, 0, 0)], da_dung=[(3.0, 1.4, 0, 0)], da_dung_nho=[(2.0, 1.1, 0, 0)], re_lon_t=[(9.4, 3.0, -1.0, .2)], re_lon_p=[(9.4, 3.0, 1.0, .2)],
          da_reu=[(3.0, 1.3, 0, -.1)], da_reu_nho=[(1.8, .9, 0, 0)], bui_la=[(4.0, 1.2, 0, 0)], hoa_hong=[(2.2, 1.0, 0, 0)], cau=[(2 * CL2 - .3, .3, 0, -CR2 - .04), (2 * CL2 - .3, .3, 0, CR2 + .04)])
SP = (0., 25.6); tan_ = ['tan_bt', 'tan_bp', 'cay_bt', 'cay_bp']; mai_ = ['mai_giua', 'canh_g', 'tan_canh_g']; nha_ = ['cung', 'co_thu', 'canh_d', 'tan_canh_d', 'tan_lon']; cay_ = [k for k in MH if k in CAYS + ['cay_xanh', 'cay_tang']]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ + cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'HoaVienCung', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-31.6, -21.4), gioi_max=(31.6, 29.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'hoa_vien_cung.tscn')

# ======================== canh ========================
c = open(OUT + 'hoa_vien_cung.tscn', encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('tan_cay', 's_tan'), ('do_hoa_nhe', 's_nhe'), ('mat_cao', 's_cao'), ('trung_chau/hau_uyen/ho_song', 's_ho')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la'); ext('Texture2D', RES + 'nuoc_o.png', 't_nuoc_o'); ext('Texture2D', 'res://canh/trung_chau/thien_co_cac/koi.png', 't_koi')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
for k in ('mat_tan', 'mat_mai'): sua(f'[sub_resource type="ShaderMaterial" id="{k}"]\nshader = ExtResource("sh_vat")', f'[sub_resource type="ShaderMaterial" id="{k}"]\nshader = ExtResource("sh_tan")')
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_nuoc.gdshader')
for k, bk in (('mat_cg', 3.2), ('mat_cay', 4.6), ('mat_mai', 3.2)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + ('\nshader_parameter/cao_mo = 3.6' if k == 'mat_mai' else '') + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan"){NL}z_mo = -8.0{NL}bo_qua = {r2(-25, 25, -40, 0)}')
N_.append(f'[node name="MaiGiua" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_mai"){NL}chi_trong = {r2(-8.6, 8.6, -22, -15.6)}')
for i, (ten, r) in enumerate((('San', SAN_G), ('ThuyTa', SAN_T), ('SanDong', SAN_D))): x, w, z, d = BAC_[i]; N_.append(f'[node name="Mat{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(*r)}{NL}cao = {CAO:g}{NL}bac = Array[Rect2]([{r2(x - w / 2, x + w / 2, z, z + d)}]){NL}phia_thap = PackedStringArray("nam")')
for i, (x, z) in enumerate(CAU): N_.append(f'[node name="MatCau{i}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(x - CL2, x + CL2, z - CR2, z + CR2)}{NL}cao = {CH + .06:g}{NL}vom = true')
# ---- ranh va cham ----
R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
R_(-28.9, -3.15, -14.75, -14.1); R_(3.15, 10.2, -14.75, -14.1); R_(-32.4, -31.5, -14.75, -14.1); R_(-32.4, -31.7, -20, -14.2); R_(-32.4, -24.2, -19.9, -18.9); R_(-25.0, -24.2, -19.9, -16.7)
R_(-24.4, -8.4, -17.4, -16.7); R_(-8.8, -2.7, -17.5, -16.9); R_(2.7, 10.2, -17.5, -16.9); R_(9.75, 10.3, -17.4, -14.2); R_(-8.9, -8.35, -22.2, -17); R_(8.35, 8.9, -22.2, -17); R_(-8.9, 8.9, -22.4, -20.0)
R_(-3.9, 3.9, -20.0, -18.75); R_(19.2, 19.85, -17.6, -13.0); R_(19.2, 33, -17.8, -17.1); R_(21.9, 33, -14.95, -14.3); R_(32.2, 33, -18, -14.4); [R_(s * 3.3 - .3, s * 3.3 + .3, -14.5, -11.8) for s in (-1, 1)]; R_(-31.65, -31.3, -14.4, -12.8); R_(-29.1, -28.75, -14.4, -12.8); R_(21.75, 22.1, -14.6, -13.0)
[R_(min(s * 5.2, s * 5.9), max(s * 5.2, s * 5.9), 23.2, 31) for s in (-1, 1)]; R_(-34, -31.5, -14.6, -10.6)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 1.5, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(15, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(240, 192)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
# ---- den ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenGiua', 0, CAO + 3.2, -19.4, 1.5, 7.0); den('DenHienT', -5.6, CAO + 3.0, -15.4, 1.1, 5.4); den('DenHienP', 5.6, CAO + 3.0, -15.4, 1.1, 5.4); den('DenTay1', -12.8, CAO + 2.6, -15.2, 1.2, 5.6); den('DenTay2', -20.4, CAO + 2.6, -15.2, 1.2, 5.6); den('DenThuyTa', -28.2, CAO + 2.4, -16.8, .9, 4.6); den('DenDong1', 23, CAO + 2.6, -15.4, 1.1, 5.4); den('DenDong2', 29.2, CAO + 2.6, -15.4, 1.1, 5.4)
for i, (x, z) in enumerate(((-6.7, -11.4), (6.7, -11.4), (-6.9, 10.9), (6.9, 10.9), (-6.9, 21.4), (6.9, 21.4), (-23.4, -4.8), (26.6, 4.9), (-29, -11.6))): den(f'DenCot{i}', x, 2.9, z + .5, 1.0, 4.6, '1, 0.86, 0.5')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.2'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 19)')
for i, (x_, z_, q_) in enumerate(((-26, -9, 30), (-21, -5, 28), (-15.5, -8, 29), (-7, 4, 30), (9, 8, 28), (21, -3, 29), (-22, 12, 27), (2, 16, 29))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- ho: ca chep nhieu giong, gon song ----
gx, gz = np.meshgrid(np.arange(W0 * 2) / 2 - W0 / 2 + .25, np.arange(D0 * 2) / 2 - D0 / 2 + .25); O_ = np.zeros(gx.shape, np.uint8)
for i in range(gx.shape[0]):
    for j in range(gx.shape[1]):
        X, Y = px(gx[i, j], gz[i, j]); O_[i, j] = 255 if sau[min(Y, H_ - 1), min(X, W_ - 1)] > .45 and not LAT[max(0, Y - 5):Y + 6, max(0, X - 5):X + 6].mean() > .6 and gz[i, j] > -14.2 else 0
Image.fromarray(O_).save(OUT + 'nuoc_o.png')
DAN = [[-19.6, 7.4, 3.6, 2.6, .17, 0., 0, 1.7], [-19.6, 7.4, 3.6, 2.6, .17, -.55, 4, 1.6], [-21.0, 11.0, 2.6, 1.8, -.34, 1.2, 1, 1.0], [-16.4, 10.6, 2.0, 2.0, .42, 2.4, 2, .9], [-23.6, 6.6, 1.6, 1.8, -.46, 3.6, 5, .9], [-18.6, 4.6, 2.0, 1.4, .5, 4.4, 3, .8], [-19.6, -8.6, 1.2, 1.6, -.4, .8, 0, .95], [-21.6, -11.4, 2.4, 1.0, .36, 2.0, 7, 1.1],
       [21.2, 10.6, 3.2, 2.2, -.18, 0., 4, 1.6], [21.2, 10.6, 3.2, 2.2, -.18, .6, 0, 1.6], [17.6, 12.2, 1.8, 1.1, .44, 1.4, 1, .9], [23.2, 8.0, 1.5, 1.8, -.48, 2.8, 6, 1.0], [22.2, -3.2, 2.2, 1.4, .34, 3.4, 5, 1.1], [21.2, -2.6, 1.6, 1.2, -.5, 5.0, 2, .85], [23.4, -3.6, 1.4, 1.2, .56, .4, 4, .7], [28.4, -13.6, 2.2, .6, .4, 1., 0, .9]]
N_.append(f'[node name="HoSong" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_ho"){NL}muc_tieu = NodePath("../NhanVat"){NL}anh_mask = ExtResource("t_nuoc_o"){NL}sau_ban_do = {D0:g}{NL}rong_ban_do = {W0:g}{NL}dan = {DAN}{NL}anh_koi = ExtResource("t_koi"){NL}lan_noi = true{NL}co_koi = 1.25')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'
NGUOI = [('QuanGia', 'quan_gia', (1.9, CAO, -17.9), f'rieng = 0.3\n{DX}\nnhip = 6.0'), ('CungNuGhe', 'cung_nu', (-10.6, 0, .9), f'rieng = 0.75\n{DX}\nnhip = 6.0'), ('CungNuDong', 'cung_nu', (25.6, CAO, -16.0), f'rieng = 0.0\n{DX}'),
         ('CungNuHien', 'cung_nu', [(-23.4, -15.7, 3, 'xuong'), (-16.0, -15.7, 4, 'xuong'), (-9.6, -15.8, 0, ''), (-5.0, -15.9, 4, 'xuong'), (7.2, -15.9, 3, 'xuong'), (-9.6, -15.8, 0, '')], 'toc = 1.05'),
         ('LamVuon', 'lam_vuon', [(-7.2, 14.6, 6, 'rieng'), (-11.6, 14.2, 5, 'rieng'), (-9.4, 17.6, 0, ''), (-18.6, 18.6, 5, 'len'), (-9.4, 17.8, 0, '')], 'toc = 1.1\nnhip = 7.0'),
         ('BeXemCa', 'tre_con', (-18.6, 0, 17.3), 'rieng = 0.0\nhuong_dung = "len"\nco = 0.78'), ('BaXemCa', 'ba_gia', (-20.4, 0, 17.5), 'rieng = 0.0\nhuong_dung = "len"'), ('TieuThuCau', 'tieu_thu', (22.4, CH, 3.0), f'rieng = 0.35\n{DX}\nnhip = 7.0'),
         ('ThuSinhVuon', 'thu_sinh', (10.6, 0, 8.6), f'rieng = 0.35\n{DX}\nnhip = 7.0'), ('CanhVuonT', 'linh_gac', (-3.9, 0, 24.5), f'rieng = 0.3\n{DX}\nnhip = 6.0'), ('CanhVuonD', 'linh_gac', (3.9, 0, 24.5), f'rieng = 0.3\n{DX}\nnhip = 6.0'),
         ('HaiThuocVuon', 'hai_thuoc', [(29.8, 8.0, 3, 'trai'), (28.6, 14.0, 0, ''), (25.6, 17.6, 0, ''), (14.0, 18.5, 4, 'len'), (5.0, 18.4, 0, ''), (3.4, 9.0, 3, 'len'), (4.6, 18.2, 0, ''), (14.0, 18.5, 0, ''), (25.6, 17.6, 0, ''), (28.6, 14.0, 0, '')], 'toc = 1.15')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]'); SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_Nam"]{NL}size = Vector3(9.6, 5, 1.2)')
N_.append(f'[node name="Nam" type="Area3D" parent="Cong"]{NL}position = Vector3(0, 0, 28.8){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}toi = "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"{NL}cong_den = "Bac"{NL}vao = Vector3(0, 0, -3.2){NL}huong_vao = "len"'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/Nam"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_Nam")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-9.6, 2.4, -11.0), (10.6, 2.2, 2.2), (-20.6, 2.2, 21.6), (-7.8, 1.6, 4.6), (21, 2.2, 21.6)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.25, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.62, 0.66, 0.42, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.88, 0.66, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 54.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 72.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_hong", "cay_rung_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(OUT + 'hoa_vien_cung.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; noc', round(YN, 2), 'atlas', at.cur, 'ranh', len(RANH), 'sen', len(SEN), 'tam giac', {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
