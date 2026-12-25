"""Bản đồ Hỏa 06 - Xích Viêm Giáo, nhà phái Phi tiêu ở Thạch Lâm Đỏ (ảnh chốt gen_ai/ban_do/hoa/y_tuong/xich_viem_giao_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hoa/xich_viem_giao/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_do.py, tools/hoa_dien.py.
   py -X utf8 tools/hoa_xich_viem_giao.py <thu-muc-project>   ->  canh/hoa/xich_viem_giao/
   Chiều tối giữa rừng cột đá: sân tập tròn lõm sâu 1,5, bậc vòng quanh nên xuống chỗ nào cũng được; điện thờ lửa khoét trong đá ở phía bắc, hai dãy phòng hai bên.
   Cửa tây tạm nối cổng nam Phố Đá Đỏ (sau này chèn Rừng Hồ Dương, Thạch Lâm Đỏ). Cửa đá sau bệ lửa khóa kín: trong giáo không ai biết nó dẫn đi đâu."""
from hoa_dien import *
from ban_do import _qa, _quad_dinh, Atlas
from scipy.spatial import cKDTree
import moc_chung

OUT = G + '/canh/hoa/xich_viem_giao/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/xich_viem_giao/'
rng = np.random.default_rng(1106); moc_chung.rng = rng
AIP = G + '/gen_ai/ban_do/hoa/xich_viem_giao/ai/'; ap = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); ap_ = lambda k: (lambda t: t.crop(t.getbbox()))(ap(k))
W0, D0 = 112., 96.; CX, CZ = 0., 3.; HS = 1.5; BR = (17.0, 15.8, 14.6); TT = 1.2            # tâm sân, độ sâu, bán kính ba bậc, độ cao điện thờ
XT, ZT, ZS = 10.6, -22.4, -31.6; at2 = Atlas(4096); px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
ZC0, ZC1 = 1.6, 8.6; ZCG = (ZC0 + ZC1) / 2                                                  # lối vào phía tây
PH = [(-25.3, -19.3, 41.), (25.3, -19.3, -41.)]                                             # hai dãy phòng: tâm mặt trước, góc xoay
VUNG = [(-60, ZC0 - .2), (-33.6, ZC0 - .2), (-33.2, -8.6), (-30.4, -14.8), (-20.2, -23.8), (-11.4, -23.4), (-XT, -32), (XT, -32), (11.4, -23.4), (20.2, -23.8), (30.4, -14.8), (34.4, -8.), (35.4, 5.), (33.8, 15.6), (29.2, 23.4), (21, 28.6), (9, 30.6), (-9, 30.6), (-21, 28.6), (-29.2, 23.4), (-33.2, 15.4), (-33.4, ZC1 + .2), (-60, ZC1 + .2)]
COT = [(CX + 10 * math.cos(i * math.pi / 3), CZ + 10 * math.sin(i * math.pi / 3)) for i in range(6)]
DEN8 = [(CX + 21.9 * math.cos(math.radians(g)), CZ + 21.9 * math.sin(math.radians(g))) for g in (28, 62, 118, 150, 208, 238, 302, 332)]

# ======================== màu đất, ánh đèn hắt lên nền ========================
DA_, VIEN, SOI, CAT = (142., 112, 108), (170., 136, 124), (200., 158, 130), np.array((182., 122, 90))
LUA = [(0., -26.6, 1.2, 17.0), (-5.1, -23.2, .3, 5.), (5.1, -23.2, .3, 5.), (0., -19., .35, 10.)] + [(x, z, .85, 5.2) for x, z in DEN8] + [(x + s * 4.4 * math.cos(math.radians(g)) + 1.6 * math.sin(math.radians(g)), z - s * 4.4 * math.sin(math.radians(g)) + 1.6 * math.cos(math.radians(g)), .7, 5.) for x, z, g in PH for s in (-.7, .7)] + [(27.4, -3.6, .8, 5.), (-32.2, .3, .9, 6.0), (-32.0, 9.9, .9, 6.0)]


def den_hat(a, X, Z):                                                                      # quầng cam quanh đèn, bệ lửa, chia nấc cho đúng nét điểm ảnh
    f = np.zeros(X.shape)
    for x, z, s, r in LUA: d = np.hypot(X - x, (Z - z) * 1.1); f += s * np.clip(1 - d / r, 0, 1) ** 1.6
    f = np.round(np.minimum(f, 1.5) * 16) / 16; return a * (1 + f[..., None] * np.array((1.0, .62, .22)))


def da_lat(X, Z, mau, seed, o=2.3, lech=.07):                                              # đá phiến to nhỏ không đều, mạch tối, mép bắt sáng
    h, w = X.shape; g = np.random.default_rng(seed); x0, x1, z0, z1 = X.min() - 6, X.max() + 6, Z.min() - 6, Z.max() + 6; gx, gz = np.meshgrid(np.arange(x0, x1, o), np.arange(z0, z1, o * .82)); P = np.stack([gx.ravel(), gz.ravel()], 1) + g.uniform(-.36, .36, (gx.size, 2)) * o
    n = on(6, 4, (h, w)); n2 = on(2, 4, (h, w)); Xs, Zs = X[::2, ::2] + .07 * np.round(n[::2, ::2]), Z[::2, ::2] + .07 * np.round(n2[::2, ::2]); d, i = cKDTree(P).query(np.stack([Xs.ravel(), Zs.ravel()], 1), k=2, workers=2)
    e = ((d[:, 1] ** 2 - d[:, 0] ** 2) / (2 * np.linalg.norm(P[i[:, 0]] - P[i[:, 1]], axis=1) + .01)).reshape(Xs.shape); tn = g.uniform(-lech, lech, len(P))[i[:, 0]].reshape(Xs.shape); up = lambda q: np.kron(q, np.ones((2, 2)))[:h, :w]
    m = e < .07; s = np.roll(m, (1, 1), (0, 1)) & ~m; k = 1 + up(tn) + .022 * np.round(n * 1.5) / 1.5 + .012 * np.round(n2); k = np.where(up(m) > .5, k * .74, k); k = np.where(up(s) > .5, k * 1.07, k); return np.array(mau) * k[..., None], n, n2


KEY = np.array([[int(c) for c in r] for r in ('1111111110', '1000000010', '1011111010', '1010001010', '1010101010', '1010111010', '1010000010', '1011111110', '1000000000', '1111111111')])      # ô hoa văn hồi


def vanh_da(a, X, Z, n):                                                                   # vành lát quanh lòng sân: gờ đá, dải hoa văn hồi, viền ngoài
    R = np.hypot(X - CX, Z - CZ); T = (np.arctan2(X - CX, Z - CZ) / (2 * math.pi)) % 1; g = np.random.default_rng(12)
    for r0, r1, so, mau in ((BR[0], 17.55, 66, SOI), (17.55, 18.3, 44, VIEN), (18.3, 20.3, 60, (134., 104, 102)), (20.3, 21.2, 52, VIEN)):
        s = (R >= r0) & (R < r1); u = T[s] * so; r = R[s]; k = 1 + g.uniform(-.05, .05, so)[np.floor(u).astype(int) % so] + .014 * np.round(n[s]); mach = np.minimum(u % 1, 1 - u % 1) * 2 * math.pi * r / so
        if r0 != 18.3: k = np.where(mach < .05, k * .76, k)
        k = np.where((r - r0 < .07) | (r1 - r < .05), k * .72, k); k = np.where((r - r0 >= .07) & (r - r0 < .14), k * 1.08, k); c = np.array(mau) * k[..., None]
        if r0 == 18.3: i = np.clip(((r - 18.46) / 1.68 * 10).astype(int), 0, 9); o = (r > 18.46) & (r < 20.14); v = (KEY[9 - i, ((u % 1) * 10).astype(int)] > 0) & o; c[v] = np.array((190., 148, 120)) * k[v][..., None]
        a[s] = c
    return a


H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); san, n0, n1 = da_lat(XX, ZZ, DA_, 5)
def tron_(dst, mau, t): return dst * (1 - t[..., None]) + np.asarray(mau) * t[..., None]
_im = Image.new('1', (W_ // 2, H_ // 2)); ImageDraw.Draw(_im).polygon([((x + W0 / 2) / U / 2, (z + D0 / 2) / U / 2) for x, z in VUNG], fill=1); TR = np.array(_im); d_ = np.kron(nd.distance_transform_edt(TR), np.ones((2, 2))) * U * 2; RR = np.hypot(XX - CX, ZZ - CZ)
kem = lat_vuong(XX, ZZ, (196., 150, 138), 1.5, 9, .05, .82); s_ = (np.abs(ZZ - ZCG) < 2.9 + .22 * np.round(n1)) & (XX < -20); san[s_] = kem[s_]                       # đường lát từ cửa tây vào
s_ = (np.abs(XX) < 5.3) & (ZZ < -13) & (ZZ > -20.4); san[s_] = kem[s_]
san = tron_(san, CAT, np.clip(1 - d_ / 3.4 + .34 * np.round(n1 * 1.5) / 1.5, 0, 1) * .62)      # cát đỏ dồn ở chân vách
san *= (1 - .34 * np.exp(-d_ / .9))[..., None]; san = vanh_da(san, XX, ZZ, n0); san *= (1 - .10 * np.exp(-np.clip(RR - 21.2, 0, 9) / .3) * (RR > 21.2))[..., None]
CAYV = [(-30.6, -11.4, 'ho_duong_g'), (31.8, 17.2, 'ho_duong_g'), (-25.6, 25.2, 'ho_duong_g')]; LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((230, 160, 50), (206, 126, 40), (240, 186, 90)) for w, h in ((3, 2), (2, 3), (2, 2))]
nen = YS(den_hat(san, XX, ZZ))
for x, z, _k in CAYV:
    for _ in range(120): X, Y = px(x + rng.normal(.8, 2.6), z + 1.0 + rng.normal(0, 1.7)); nen.paste(LAV[rng.integers(9)], (X, Y))
_a = np.array(nen); _a[RR < BR[0] - .04, 3] = 0; Image.fromarray(_a).save(OUT + 'nen.png')      # khoét lòng sân

# ======================== lòng sân lõm ========================
def ve_long(X, Z):
    R = np.hypot(X - CX, Z - CZ); A = np.arctan2(X - CX, Z - CZ); T = (A / (2 * math.pi)) % 1; h, w = X.shape; g = np.random.default_rng(8); n = on(6, 4, (h, w)); n2 = on(2, 4, (h, w)); a = np.zeros((h, w, 3)); a[:] = (106., 92, 94)
    vg = [0, 2.0, 5.6, 6.3, 9.2, 12.0, 12.7, BR[2]]; sl = [1, 16, 32, 18, 26, 44, 34]
    for r0, r1, so in zip(vg, vg[1:], sl): s = (R >= r0) & (R < r1); u = T[s] * so; k = 1 + g.uniform(-.055, .055, so)[np.floor(u).astype(int) % so]; mach = np.minimum(u % 1, 1 - u % 1) * 2 * math.pi * R[s] / so; k = np.where((mach < .05) & (so > 1), k * .78, k); k = np.where(R[s] - r0 < .06, k * .74, k); a[s] *= (k * (1.12 if so in (32, 44) else 1.))[..., None]
    for so, r0, r1, c, le, w0 in ((8, 1.98, 5.5, (146., 122, 104), 0., .60), (8, 1.98, 4.3, (126., 106, 98), .5, .42)):      # mặt trời khắc: tám tia lớn, tám tia nhỏ, nhọn thẳng
        u = np.abs((T * so + le) % 1 - .5) * 2; u = 1 - u if le else u; t = (R - r0) / (r1 - r0); s = (R > r0) & (R < r1) & (u * math.pi * R / so < (1 - t) * w0); a[s] = np.array(c) * (1 + .014 * np.round(n[s]))[..., None]
    s = R < 1.9; a[s] = np.array((152., 126, 106)) * (1 + .014 * np.round(n[s]))[..., None]; s = (R > 1.2) & (R < 1.32); a[s] *= .74
    for i, (r1, r0) in enumerate(((BR[0] + .2, BR[1]), (BR[1], BR[2]))): s = (R >= r0) & (R < r1); so = 72; u = T[s] * so + .5 * i; mach = np.minimum(u % 1, 1 - u % 1) * 2 * math.pi * R[s] / so; k = (1.02 - .06 * i) * (1 + g.uniform(-.05, .05, so)[np.floor(u).astype(int) % so]); k = np.where(mach < .045, k * .78, k); k *= 1 - .34 * np.exp(-(r1 - R[s]) / .35); k = np.where(R[s] - r0 < .13, k * 1.2, k); a[s] = np.array((158., 120, 122)) * k[..., None]
    s = R < BR[2]; a[s] *= (1 - .36 * np.exp(-(BR[2] - R[s]) / .6))[..., None]; a *= (1 + .02 * np.round(n * 1.5) / 1.5 + .012 * np.round(n2))[..., None]
    for x, z in COT: q = np.hypot(np.maximum(np.abs(X - x) - 1.05, 0), np.maximum(np.abs(Z - z) - 1.05, 0)); a *= (1 - .34 * np.exp(-q / .4) * (q < 3))[..., None]
    for _ in range(150):                                                                  # vết tiêu sượt mặt đá
        t, r = g.uniform(0, 2 * math.pi), 13.6 * math.sqrt(g.random()); x, z, b = r * math.sin(t), r * math.cos(t), g.uniform(0, math.pi); L = g.uniform(.25, .7); i, j = np.array([(z + L * q * math.sin(b) + BR[0] + .2) / U for q in np.linspace(0, 1, 18)]).astype(int), np.array([(x + L * q * math.cos(b) + BR[0] + .2) / U for q in np.linspace(0, 1, 18)]).astype(int); a[i, j] *= .80
    return den_hat(a, X, Z)


RL = BR[0] + .2; n_ = round(2 * RL / U); v, u = np.mgrid[0:n_, 0:n_]; LONG = YS(ve_long((CX - RL + (u + .5) * U).astype(np.float32), (CZ - RL + (v + .5) * U).astype(np.float32))); m = M(at2); ax_, ay_ = at2.patch(LONG); NV_ = 72; TH = [2 * math.pi * i / NV_ for i in range(NV_ + 1)]
tq = lambda r, t: (CX + r * math.sin(t), CZ + r * math.cos(t)); uvl = lambda x, z: (ax_ + (x - CX + RL) / U, ay_ + (z - CZ + RL) / U)
for (r0, r1, y) in ((BR[1], BR[0] + .06, -HS / 3), (BR[2], BR[1] + .02, -2 * HS / 3)):
    for a, b in zip(TH, TH[1:]): Q = [tq(r1, a), tq(r1, b), tq(r0, b), tq(r0, a)]; _quad_dinh(m, [(x, y, z) for x, z in Q], [uvl(*q) for q in Q], [(0, 1, 0)] * 4)
q = [tq(BR[2] + .02, t) for t in TH[:-1]]
for i in range(0, NV_ - 2, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % NV_]]; _quad_dinh(m, [(x, -HS, z) for x, z in t], [uvl(*p) for p in t], [(0, 1, 0)] * 4)
TB = gach(400, 14, (150, 110, 112), 7, 26, 4)
for r, y1 in zip(BR, (0., -HS / 3, -2 * HS / 3)):
    w = 2 * math.pi * r / NV_ / U
    for i, (a, b) in enumerate(zip(TH, TH[1:])):
        c = (a + b) / 2
        if math.cos(c) > .35: continue                                                    # mặt đứng quay lưng về máy quay
        (xa, za), (xb, zb) = tq(r, a), tq(r, b); u0 = int(i * w) % (400 - int(w) - 1); _qa(m, TB.crop((u0, 0, u0 + round(w), 11)), (xb, y1 - HS / 3, zb), (xa, y1 - HS / 3, za), (xa, y1, za), (xb, y1, zb), (-math.sin(c), 0, -math.cos(c)))
MH['long_san'] = m

# ======================== vách và rừng cột đá ========================
VT = [van_da(ap('../../phuong_hoang_son/ai/vach_2'), (80., 42, 46), (150., 82, 66), (204., 130, 96)), van_da(ap('../../phuong_hoang_son/ai/vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (70., 38, 46), (136., 74, 64), (190., 118, 90))]; DINH = (126., 80, 70); V_ = Vach(VT, DINH, 21); vr = np.random.default_rng(41)
gx, gz = np.arange(-60, 60.1, .5), np.arange(-54, 52.1, .5); _im = Image.new('1', (len(gx), len(gz))); ImageDraw.Draw(_im).polygon([((x + 60) * 2, (z + 54) * 2) for x, z in VUNG], fill=1); TG = np.array(_im); NG_ = nd.distance_transform_edt(~TG) * .5
ngoai = lambda x, z: NG_[min(len(gz) - 1, max(0, round((z + 54) * 2))), min(len(gx) - 1, max(0, round((x + 60) * 2)))]
def khong_che(x, z):                                                                       # cao tối đa để không che chỗ đi được ở ngay phía bắc
    i, j = round((z + 54) * 2), round((x + 60) * 2); c = TG[:max(0, min(i, len(gz))), max(0, j - 3):j + 4].any(1); k = np.nonzero(c)[0]; return 99. if len(k) == 0 else max(1.0, (z - (k[-1] * .5 - 54)) * .56 + .5)
DAT_ = [(-37.8, -5.6, 3.3, 15.0), (-39.4, 14.4, 2.5, 99.), (36.6, -20.6, 3.0, 14.), (40.4, -4.4, 2.7, 12.5), (-36.6, -20.4, 3.0, 14.)]      # cột lớn đặt tay (x, z, bán kính, cao)
ds = [(x, z, r) for x, z, r, h in DAT_]; TRONG_ = [(x - 1.6 * math.sin(math.radians(g)), z - 1.6 * math.cos(math.radians(g)), 5.2) for x, z, g in PH]; nhom = {k: M(at) for k in ('vach_bac', 'vach_tay', 'vach_dong', 'vach_nam')}
nh = lambda x, z: 'vach_bac' if z < -14 else 'vach_nam' if z > 22 else 'vach_tay' if x < 0 else 'vach_dong'
for x, z, r, h in DAT_: V_.cot(nhom[nh(x, z)], x, z, r, min(h, khong_che(x, z)))
nc_ = nd.gaussian_filter(vr.standard_normal((len(gz), len(gx))), 9); nc_ /= nc_.std(); them_ = lambda x, z: math.floor(2.2 * float(nc_[min(len(gz) - 1, max(0, round((z + 54) * 2))), min(len(gx) - 1, max(0, round((x + 60) * 2)))]) + .5) / 2.2      # thềm đá cao thấp từng mảng
so_cot = len(ds)
for lop, (d0, d1, r0, r1, thu) in enumerate(((3.4, 40., 3.4, 4.6, 260), (1.9, 14., 2.1, 3.0, 1600), (1.0, 24., 1.05, 1.9, 4200), (.7, 9., .6, 1.0, 5200))):
    for x, z in vr.uniform((-56, -47), (56, 47), (thu, 2)):
        d = ngoai(x, z); r = vr.uniform(r0, r1)
        if not max(d0, r * .8) <= d < d1 or any((x - a) ** 2 + (z - b) ** 2 < (.80 * (r + c)) ** 2 for a, b, c in ds) or any((x - a) ** 2 + (z - b) ** 2 < (c + max(0, r - 1.6)) ** 2 for a, b, c in TRONG_): continue
        if abs(x) < 13.5 + max(0, r - 2) and z < -32 + max(0, r - 2) and d < 3.5: continue                # sau điện thờ dựng tay
        h = 7.4 + .34 * d + 2.6 * them_(x, z) + (2.4 if z < -10 else 0) + r * .5; h *= (1., 1., vr.uniform(.45, 1.05), vr.uniform(.25, .7))[lop]; h += 4.5 * (lop == 1 and vr.random() < .12)
        tr = khong_che(x, z); h = min(max(1.0, h), tr * (vr.uniform(.86, 1.0) if lop < 2 else vr.uniform(.45, 1.0)))
        if lop < 2 and h < r * 1.9: continue                                              # to mà thấp thì thành tấm phản: để đá nhỏ lấp vào
        V_.cot(nhom[nh(x, z)], x, z, r, h, 0., lop in (1, 2)); ds.append((x, z, r)); so_cot += 1
print('cot da', so_cot)
for k, r, h, sd in (('da_nho', .62, .62, 3), ('da_nho_b', .44, .42, 4), ('da_vua', .95, 1.15, 5)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h, 0, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55, 0, False); MH[k] = m

# ======================== điện thờ lửa ========================
GD, GS, GT = phang((172, 118, 102)), phang((206, 148, 122)), phang((118, 74, 74)); GDK = gach(400, 60, (178., 120, 102), 15, 34, 9); DEN_ = phang((58, 50, 62)); DEN_S = phang((92, 80, 92))
def mat_ngang(m, x0, x1, z0, z1, y, f):
    hh, ww = round((z0 - z1) / U), round((x1 - x0) / U); v, u = np.mgrid[0:hh, 0:ww]; t = f((x0 + (u + .5) * U).astype(np.float32), (z1 + (v + .5) * U).astype(np.float32)); _qa(m, YS(t), (x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), (0, 1, 0))


def ve_dien(X, Z):
    a = lat_vuong(X, Z, (176., 116, 100), 1.4, 31, .05, .78); r = np.hypot(X, Z + 26.6); s = (r > 2.7) & (r < 2.9); a[s] = (214., 150, 96); s = (r > 3.2) & (r < 3.3); a[s] = (206., 142, 96); q = np.minimum(XT - np.abs(X), Z - ZS); a *= (1 - .30 * np.exp(-np.clip(q, 0, 9) / .7))[..., None]; a *= (1 - .3 * np.exp(-np.clip(r - 2.0, 0, 9) / .4))[..., None]; return den_hat(a, X, Z)
m = M(at2); mat_ngang(m, -XT - .6, XT + .6, ZT, ZS - .3, TT, ve_dien); MH['san_dien'] = m
def bac_toi(m, w, cao, sau, y, z, x=0.):                                                   # bậc thang đá sẫm, chân ở z, lên dần về phía bắc
    i0 = len(m.v); BM_, BT_ = gach(300, 14, (204, 146, 124), 14, 40, 3), gach(300, 7, (148, 96, 88), 7, 40, 8); n = max(1, round(cao / .2)); h, d = cao / n, sau / n; x0, x1 = -w / 2, w / 2
    for i in range(n): yb, zb = i * h, -i * d; _qa(m, lat2(BT_, w / U, max(2, h * .839 / U)), (x0, yb, zb), (x1, yb, zb), (x1, yb + h, zb), (x0, yb + h, zb), (0, 0, 1)); _qa(m, lat2(BM_, w / U, d * .8 / U + 1), (x0, yb + h, zb), (x1, yb + h, zb), (x1, yb + h, zb - d), (x0, yb + h, zb - d), (0, 1, 0))
    m.v[i0:] = [p + np.array((x, y, z)) for p in m.v[i0:]]


BWD, SAUB = 5.4, 2.9; m = M(at); bac_toi(m, 2 * BWD, TT, SAUB, 0, ZT + SAUB)
for e in (-1, 1):
    a, b = sorted((e * BWD, e * (BWD + .8))); hop6(m, a, b, 0, TT + .42, ZT + .7, ZT - .1, GDK, GS); hop6(m, a, b, 0, .84, ZT + 1.8, ZT + .7, GDK, GS); hop6(m, a - .06, b + .06, 0, .5, ZT + SAUB, ZT + 1.8, GDK, GS)      # má bậc ba nấc
    a, b = sorted((e * (BWD + .8), e * XT)); hop6(m, a, b, 0, TT - .02, ZT, ZT - .3, GDK, GD); hop6(m, a, b, 0, .22, ZT + .14, ZT - .1, GT, GD); hop6(m, a, b, TT - .16, TT + .05, ZT + .12, ZT - .3, GS)
    k = 3; d = (b - a) / k; [hop6(m, a + d * (j + .12), a + d * (j + .88), .32, TT - .26, ZT + .06, ZT - .02, phang((150, 74, 66)), GS) for j in range(k)]
VL = ap('vach_lua'); VL = VL.resize((round(256 * .82), round(176 * .82)), Image.LANCZOS); hl = VL.height * U / .839; wl = VL.width * U / 2; _qa(m, VL, (-wl, TT, ZS), (wl, TT, ZS), (wl, TT + hl, ZS), (-wl, TT + hl, ZS), (0, 0, 1))
GV_ = VL.crop((0, 12, 44, VL.height)); GV_ = Image.fromarray(np.concatenate([np.array(GV_), np.array(ImageOps.mirror(GV_))], 1))      # gạch trơn hai bên lấy từ mép ảnh vách
for e in (-1, 1): a, b = sorted((e * wl, e * (XT + .6))); _qa(m, lat2(GV_, (b - a) / U, hl * .839 / U), (a, TT, ZS), (b, TT, ZS), (b, TT + hl, ZS), (a, TT + hl, ZS), (0, 0, 1))
def tru_dien(m, x, z, y0, y1, r):
    hop6(m, x - r - .24, x + r + .24, y0, y0 + .4, z + r + .24, z - r - .24, GT, GD); hop6(m, x - r - .1, x + r + .1, y0 + .4, y0 + .62, z + r + .1, z - r - .1, GD, GS); hop6(m, x - r, x + r, y0 + .62, y1 - .5, z + r, z - r, GDK, GD); hop6(m, x - r - .12, x + r + .12, y1 - .5, y1 - .26, z + r + .12, z - r - .12, GD, GS); hop6(m, x - r - .28, x + r + .28, y1 - .26, y1, z + r + .28, z - r - .28, GS)
for e in (-1, 1): tru_dien(m, e * (wl + .35), ZS + .35, TT, TT + 6.6, .42); tru_dien(m, e * 9.6, -28.6, TT, TT + 4.6, .74)
# vòm đá: hàng đá nêm, phía trên là mặt đá tự nhiên
XV, YV, HV_ = 9.6, TT + 4.5, 3.5; TA = [math.pi * i / 15 for i in range(16)]; cung = [(XV * math.cos(t), YV + HV_ * math.sin(t)) for t in TA]
for i, (a, b) in enumerate(zip(cung, cung[1:])): thanh(m, (a[0], a[1], -28.6), (b[0], b[1], -28.6), 2.3, 1.15, (GD, GS)[i % 2], GD)
TR_ = lat2(VT[0], 500, 300); axv, ayv = m.at.patch(TR_); YTOP = YV + HV_ + 2.4
for a, b in zip(cung, cung[1:]):
    Q = [(b[0], b[1] + .4), (a[0], a[1] + .4), (a[0], YTOP), (b[0], YTOP)]; _quad_dinh(m, [(x, y, -27.7) for x, y in Q], [(axv + 250 + x / U, ayv + 298 - (y - YV) * .839 / U) for x, y in Q], [(0, 0, 1)] * 4)
for i, x in enumerate(np.linspace(-8.4, 8.4, 8)): y = YV + HV_ * math.sqrt(max(0, 1 - (x / XV) ** 2)) + .9; V_.cot(m, x, -28.6, 1.35, YTOP - y + vr.uniform(.2, 1.8), y, False)
for x in np.linspace(-11, 11, 7): V_.cot(m, x + vr.uniform(-.3, .3), -34.2, 2.6, vr.uniform(13., 16.), 0, False)
for e in (-1, 1):
    for x, z, r, h in ((12.3, -29.6, 1.6, 11.), (12.6, -26.6, 1.5, 9.2), (12.7, -24.4, 1.2, 6.8), (14.6, -25.4, 1.4, 8.)): V_.cot(m, e * x, z, r, h * vr.uniform(.92, 1.08))
TS = ap_('tieu'); THEP = lambda n: Image.fromarray((lambda a: np.dstack([np.clip(np.where(((a[..., 0] > a[..., 2] * 1.5) & (a[..., 0] > 110))[..., None], a[..., :3] * 1.1, np.array((112., 112, 128)) + (np.array((246., 248, 255)) - np.array((112., 112, 128))) * np.clip(lum(a) / 190., 0, 1)[..., None] ** .8), 0, 255), np.where(a[..., 3] > 120, 255, 0)]))(np.array(TS.resize((n, n), Image.LANCZOS)).astype(float)).astype(np.uint8)); DO_VANG = lambda im: Image.fromarray((lambda a: np.dstack([np.clip(np.array((236., 176, 88)) * (.45 + .75 * lum(a.astype(float))[..., None] / 200.), 0, 255), a[..., 3:]]))(np.array(im)).astype(np.uint8))
tr_ = TS.resize((46, 46), Image.LANCZOS); i0 = len(m.v); tien(m, [(1.35, -.2), (1.45, 0), (1.35, .2), (1.2, .24)], GS, 24, 100); dia(m, 1.22, .23, phang((150, 74, 66)), 24); m.v[i0:] = [np.array((p[0], YV + HV_ + .35 - p[2], -27.35 + p[1])) for p in m.v[i0:]]; m.n[i0:] = [(n[0], -n[2], n[1]) for n in m.n[i0:]]; dun_khoi(m, DO_VANG(tr_), .1, 0, YV + HV_ + .35 - 23 * U * DOC, -27.0, 1.)      # huy hiệu phái trên đỉnh vòm
CD = ap_('cua_da'); CD = CD.resize((round(CD.width * .68), round(CD.height * .68)), Image.LANCZOS); XCD = 7.25; print('cua da', CD.size); dun_khoi(m, CD, .34, XCD, TT, ZS + .36, 1.)
hop6(m, XCD - 1.4, XCD + 1.4, TT, TT + .14, ZS + 1.0, ZS + .1, GD, GS); MH['dien_tho'] = m
# bệ lửa: chảo gang đen, quai đồng
m = M(at); tien(m, [(2.05, 0), (2.05, .26), (1.96, .30), (1.7, .31)], gach(260, 40, (190, 136, 116), 13, 32, 3), 8, 230); dia(m, 2.0, .30, GS, 8); tien(m, [(1.62, .30), (1.62, .62), (1.7, .64), (1.7, .74), (1.3, .76)], gach(260, 40, (170, 116, 104), 13, 32, 5), 8, 200); dia(m, 1.66, .75, GD, 8)
for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); ong(m, [(c * .92, .74, s * .92), (c * 1.06, .92, s * 1.06), (c * .92, 1.2, s * .92), (c * 1.0, 1.46, s * 1.0)], [.22, .16, .14, .22], DEN_S, 8)
tien(m, [(.3, 1.12), (.88, 1.2), (1.24, 1.46), (1.42, 1.82), (1.4, 2.06), (1.34, 2.18), (1.52, 2.26), (1.56, 2.38), (1.52, 2.44), (1.32, 2.46), (1.26, 2.24)], DEN_S, 26, 180); tien(m, [(1.44, 1.72), (1.50, 1.76), (1.50, 1.88), (1.44, 1.92)], VANG, 26, 120); tien(m, [(1.28, 2.24), (.7, 2.32), (0, 2.36)], phang((255, 150, 60)), 20, 110)
r_ = np.random.default_rng(3)
for i in range(20): a, q = i * .77, r_.uniform(.1, 1.05); hop6(m, q * math.cos(a) - .15, q * math.cos(a) + .15, 2.22, 2.36 + r_.uniform(.04, .16), q * math.sin(a) + .12, q * math.sin(a) - .12, CHI if i % 3 else DODEN)
for e in (-1, 1): ong(m, [(e * 1.42, 1.72, .32), (e * 1.82, 1.74, .3), (e * 1.92, 1.98, .28), (e * 1.92, 1.98, -.28), (e * 1.82, 1.74, -.3), (e * 1.42, 1.72, -.32)], [.08] * 6, VANG, 7)
MH['be_lua'] = m

# ======================== hai dãy phòng ========================
RM_ = ap_('rem_do'); RM_ = RM_.resize((72, 74), Image.LANCZOS); a_ = np.array(RM_); a_[..., 3] = np.where(a_[..., 3] > 110, 255, 0); a_[..., :3] = np.clip(a_[..., :3].astype(float) * (1.75, 1.35, 1.4) + (26, 6, 8), 0, 255); RM_ = Image.fromarray(a_)
def phong(k, fx, fz, goc):
    m = M(at); g = math.radians(goc); c, s = math.cos(g), math.sin(g); W = lambda u, w: (fx + u * c + w * s, fz - u * s + w * c); i0 = len(m.v)
    _qa(m, lat2(VT[1], 11 / U, 5.6 * .839 / U), (-5.5, 0, 0), (5.5, 0, 0), (5.5, 5.6, 0), (-5.5, 5.6, 0), (0, 0, 1)); hop6(m, -1.6, 1.6, 0, 3.7, .06, 0, phang((44, 24, 34)))
    for e in (-1, 1): a, b = sorted((e * 1.5, e * 2.15)); hop6(m, a, b, 0, 3.75, .62, 0, GDK, GD); hop6(m, a - .1, b + .1, 0, .36, .74, 0, GT, GD); hop6(m, a - .06, b + .06, 3.0, 3.2, .7, 0, GS)
    hop6(m, -2.6, 2.6, 3.72, 4.5, .74, 0, GDK, GD); hop6(m, -2.75, 2.75, 4.5, 4.72, .86, 0, GS); hop6(m, -2.75, 2.75, 3.62, 3.76, .82, 0, GS); hop6(m, -2.3, 2.3, 0, .16, 1.5, 0, GD, GS)
    q = Image.new('RGBA', (100, 10), (118, 74, 74, 255)); a_ = np.array(q); [a_.__setitem__((slice(0, 10), slice(j * 10, j * 10 + 10)), np.where(KEY[..., None] > 0, np.array((214, 156, 128, 255)), a_[:, j * 10:j * 10 + 10])) for j in range(10)]; _qa(m, Image.fromarray(a_.astype(np.uint8)), (-2.1, 3.88, .76), (2.1, 3.88, .76), (2.1, 4.38, .76), (-2.1, 4.38, .76), (0, 0, 1))      # dải hoa văn hồi
    i1 = len(m.v); h = RM_.height * U * DOC; dun_khoi(m, RM_, .1, 0, .12, .34, 1.); vai_rung(m, i1, lambda p: .10 * max(0, 3.5 - p[1]) / h)
    for e in (-1, 1): hop6(m, *sorted((e * 2.15, e * 3.05)), 3.32, 3.44, .5, .38, GO_S); den_treo(m, e * 2.9, 3.34, .44, .42, .1, .05, DENG)
    xoay_m(m, goc, fx, fz, i0)
    for u, w, r, h in ((-4.2, -.5, 1.15, 5.2), (4.2, -.5, 1.15, 5.6), (-5.8, -.6, 1.25, 6.4), (5.8, -.6, 1.25, 6.2)): V_.cot(m, *W(u, w), r, h * vr.uniform(.94, 1.1), 0., False)
    for u in (-2.6, -.6, 1.4, 3.0): V_.cot(m, *W(u, -.9), 1.25, vr.uniform(2.0, 3.2), 4.4, False)
    for u in (-5, -1.8, 1.6, 5): V_.cot(m, *W(u, -3.4), 1.9, vr.uniform(7.6, 9.6), 0., False)
    MH[k] = m
phong('phong_t', *PH[0]); phong('phong_d', *PH[1])

# ======================== đồ sân ========================
CS = np.array(ap('cot_seo')).astype(float); L_ = lum(CS); L_ = np.clip((L_ - np.percentile(L_, 3)) / (np.percentile(L_, 97) - np.percentile(L_, 3)), 0, 1); L_ = nd.uniform_filter1d(L_, 3, axis=1) * .35 + L_ * .65; CSM = YS(np.array((112., 84, 88)) + (np.array((226., 190, 172)) - np.array((112., 84, 88))) * (.18 + .82 * L_)[..., None]); TN24 = THEP(26)
for k, im in (('cot_a', CSM), ('cot_b', Image.fromarray(np.roll(np.array(CSM), 47, 1)))):      # cột đá đầy vết tiêu, vài chiếc còn cắm
    m = M(at); hop6(m, -1.05, 1.05, 0, .28, 1.05, -1.05, GT, GD); hop6(m, -.94, .94, .28, .92, .94, -.94, gach(120, 40, (196, 154, 140), 16, 40, 3), GS); hop6(m, -1.02, 1.02, .92, 1.08, 1.02, -1.02, GS)
    tien(m, [(.80, 1.08), (.80, 1.24), (.70, 1.30), (.68, 4.0), (.74, 4.06), (.74, 4.18), (.62, 4.3)], im, 16, 126); dia(m, .64, 4.29, phang((214, 180, 164)), 16)
    for a, y, t in (((-28, 2.5, 20), (40, 3.3, -30)) if k == 'cot_a' else ((14, 2.2, 35), (-52, 3.4, 10))):
        i0 = len(m.v); dun_khoi(m, TN24.rotate(t, Image.NEAREST), .10, 0, -13 * U * DOC, .10, .82); m.v[i0:] = [np.array((p[0], y + p[1], .70 + p[2] + .16 * p[1])) for p in m.v[i0:]]; xoay_m(m, a, 0, 0, i0)
    MH[k] = m
m = M(at)                                                                                  # giá treo phi tiêu bốn cánh
for e in (-1, 1): hop6(m, e * 2.0 - .11, e * 2.0 + .11, 0, 2.7, .11, -.11, GO_X, GO_S); hop6(m, e * 2.0 - .14, e * 2.0 + .14, 0, .16, .7, -.7, GO_S); hop6(m, e * 2.0 - .15, e * 2.0 + .15, 2.7, 2.84, .15, -.15, VANG)
for y in (1.22, 2.44): hop6(m, -2.1, 2.1, y, y + .14, .08, -.08, GO_X, VAN_S)
for r in range(2):
    for i in range(4):
        if (r, i) == (0, 2): continue                                                      # một chỗ trống: chiếc này đang cắm trên cột
        x = -1.38 + .92 * i; y = 1.22 + 1.22 * r; hop6(m, x - .03, x + .03, y - .12, y, .2, .06, CHI); dun_khoi(m, THEP(22), .08, x, y - .06 - 22 * U * DOC, .22, 1.)
MH['gia_tieu'] = m
m = M(at); hop6(m, -2.6, 2.6, .92, 1.12, 1.0, -1.0, GD, GS); hop6(m, -2.46, 2.46, .80, .92, .88, -.88, GT)      # bàn đá
for e in (-1, 1): hop6(m, e * 1.85 - .32, e * 1.85 + .32, 0, .82, .74, -.74, GDK, GD); hop6(m, e * 1.85 - .4, e * 1.85 + .4, 0, .16, .84, -.84, GT, GD)
VD_ = phang((112, 28, 42)); hop6(m, -.72, .72, 1.12, 1.15, 1.02, -1.02, VD_); hop6(m, -.72, .72, .42, 1.14, 1.05, 1.01, VD_); hop6(m, -.72, .72, .42, .5, 1.07, 1.01, VANG); dun_khoi(m, DO_VANG(TS.resize((18, 18), Image.LANCZOS)), .03, 0, .56, 1.09, .62)
DB = tach(ap('do_ban')); print('do ban', [t.size for t in DB])
for im, x, z, tl in ((DB[0], -.05, .42, .30), (DB[1], 1.35, .34, .34), (DB[2], 2.12, -.1, .42), (DB[3], 1.98, .62, .28)): dun_khoi(m, im, .3 * tl / .34, x, 1.15 if abs(x) < .7 else 1.12, z, tl, sau=True)
dun_khoi(m, DENG, .3, -1.8, 1.12, .2, .42, sau=True); MH['ban_da'] = m
m = M(at); tien(m, [(.46, 0), (.56, .10), (.58, .40), (.54, .60), (.48, .66)], gach(160, 40, (176, 124, 108), 9, 28, 6), 14, 110); dia(m, .49, .66, GS, 14); MH['ghe_da'] = m
m = M(at); hop6(m, -.5, .5, 0, .2, .5, -.5, GT, GD); hop6(m, -.36, .36, .2, .74, .36, -.36, GDK, GD); hop6(m, -.5, .5, .74, .86, .5, -.5, GS)      # đèn đá thấp quanh sân
SG = phang((255, 226, 140)); hop6(m, -.3, .3, .86, 1.42, .3, -.3, SG)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .33 - .07, a * .33 + .07, .86, 1.42, b * .33 + .07, b * .33 - .07, GD)
hop6(m, -.05, .05, .86, 1.42, .37, -.37, GT); hop6(m, -.37, .37, 1.1, 1.18, .05, -.05, GT); hop6(m, -.56, .56, 1.42, 1.54, .56, -.56, GD, GS); hop6(m, -.36, .36, 1.54, 1.68, .36, -.36, GD, GS); tien(m, [(.12, 1.68), (.15, 1.78), (0, 1.94)], GS, 8, 40); MH['den_da'] = m
m = M(at); hop6(m, -.62, .62, 0, .3, .62, -.62, GT, GD); hop6(m, -.46, .46, .3, 1.7, .46, -.46, GDK, GD); hop6(m, -.6, .6, 1.7, 1.88, .6, -.6, GS); dun_khoi(m, DENG, .5, 0, 1.88, .25, .62, sau=True); MH['tru_den'] = m      # trụ đèn hai bên bệ lửa, hai bên cửa tây
cot_co('cot_tieu', CTI)
m = M(at); dun_khoi(m, THEP(32), .10, 0, -16 * U * DOC, .05, 1.); m.v = [np.array((p[0], p[1] * .839, p[2])) for p in m.v]; MH['tieu'] = m      # chiếc tiêu bay
khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3)
for k, m in nhom.items(): MH[k] = m
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_xich_viem_giao_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
