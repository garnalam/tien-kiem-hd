"""Bản đồ Hỏa 04 - Hỏa Vương Cung (ảnh chốt gen_ai/ban_do/hoa/y_tuong/hoa_vuong_cung_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hoa/hoa_vuong_cung/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_do.py, tools/hoa_chung.py.
   py -X utf8 tools/hoa_vuong_cung.py <thu-muc-project>   ->  canh/hoa/hoa_vuong_cung/
   Điện chính trên hai tầng nền đá, hai ghế ngang nhau không có ngai; hai hành lang của hai phái; đường chính, chảo lửa lớn; cổng nam xuống Đấu Trường.
   Buổi sáng ngày tuyển người: hai đoàn trưởng đang ở Đấu Trường nên hai ghế để trống."""
from hoa_do import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung

OUT = G + '/canh/hoa/hoa_vuong_cung/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/hoa_vuong_cung/'
rng = np.random.default_rng(822); moc_chung.rng = rng
AI9 = G + '/gen_ai/ban_do/hoa/hoa_vuong_cung/ai/'; ab = lambda k: Image.open(AI9 + k + '.png').convert('RGBA'); ac_ = lambda k: (lambda t: t.crop(t.getbbox()))(ab(k))
W0, D0 = 112., 104.; T1, T2 = 1.6, 3.2; Z1, Z2 = -12., -18.6; X1_, X2_ = 27., 21.; BW, BS_ = 5., 3.6; HAN = 1.2; ZN = 28.0       # hai tầng nền, bậc thang; phía nam cổng thấp hơn HAN
CZ = 6.4; R1 = 8.4; at2 = Atlas(4096)                                                                   # bảng màu riêng cho mặt sàn lớn
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
YS = lambda t: Image.fromarray(np.dstack([t.clip(0, 255), np.full(t.shape[:2], 255.)]).astype(np.uint8))

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_))
n0, n1, n2 = N(16, 8), N(6), N(2); RR = np.hypot(XX, ZZ - CZ); GG = np.arctan2(ZZ - CZ, XX); AX = np.abs(XX)
L_ = lum(np.array(a6('lat').convert('RGB')).astype(float)); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .42


def lat_vuong(X, Z, mau, o=1.5, seed=5, lech=.045, mach=.80):                              # đá vuông lát thẳng hàng, mỗi viên một sắc
    i, j = np.floor(Z / o).astype(int), np.floor(X / o).astype(int); r_ = np.random.default_rng(seed).uniform(-lech, lech, (211, 197)); h, w = X.shape; fx, fz = X / o - j, Z / o - i; e = .05 / o
    hat = np.kron(np.random.default_rng(seed + 1).standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]; k = 1 + r_[i % 211, j % 197] + .013 * hat; k = np.where((fx < e) | (fz < e), k * mach, k); k = np.where(((fx > e) & (fx < e * 2)) | ((fz > e) & (fz < e * 2)), k * 1.045, k)
    return np.array(mau) * k[..., None]


san = lat_vuong(XX, ZZ, (232., 200, 154)) * (1 + .020 * np.round(n1 * 1.4) / 1.4 + .012 * np.round(n0 * 1.5) / 1.5)[..., None]
KEM_ = lat_vuong(XX, ZZ, (250., 228, 186), 1.15, 9, .03, .86); DO__ = lat_vuong(XX, ZZ, (192., 88, 68), .6, 12, .06, .74); SAM = lat_vuong(XX, ZZ, (196., 136, 100), 1.0, 15, .05, .78)
ra = np.array((204., 134, 96)) * (1 + .05 * np.round(n0 * 1.5) / 1.5 + .035 * np.round(n1 * 1.5) / 1.5 + .02 * np.round(n2))[..., None]                       # đất đá đỏ ngoài tường
trong = (AX < 39) & (ZZ > -32) & (ZZ < ZN); san[~trong] = ra[~trong]
s_ = (AX > 31.4) & trong & (ZZ > -13.6) & (ZZ < 21.4); san[s_] = SAM[s_]                                                                    # nền hai hành lang
s_ = (AX > 31.0) & (AX < 31.4) & (ZZ > -14) & (ZZ < 21.8); san[s_] = KEM_[s_] * .97; s_ = (AX > 31.4) & trong & (((ZZ > 21.4) & (ZZ < 21.8)) | ((ZZ > -14) & (ZZ < -13.6))); san[s_] = KEM_[s_] * .97
khung = (np.abs(AX - 25.9) < .32) & (ZZ > -8.9) & (ZZ < 22.3) | ((np.abs(ZZ + 8.6) < .32) | (np.abs(ZZ - 22) < .32)) & (AX < 26.2); san[khung] = DO__[khung]    # viền đỏ quanh sân
duong = (AX < 4.6) & (ZZ > -8.5) & (ZZ < ZN); vienb = (AX >= 4.6) & (AX < 5.25) & (ZZ > -8.5) & (ZZ < 24.6)
san[vienb] = DO__[vienb]; san[duong] = KEM_[duong]; s_ = (np.abs(AX - 4.6) < .06) & (ZZ > -8.5) & (ZZ < 24.6) | (np.abs(AX - 5.25) < .06) & (ZZ > -8.5) & (ZZ < 24.6); san[s_] *= .74
vong = np.array(san_tron(R1 + .4, 1.4).convert('RGB')).astype(float); q_ = vong.shape[0] // 2; X0_, Y0_ = px(0, CZ); o_ = np.zeros_like(san); o_[Y0_ - q_:Y0_ + q_, X0_ - q_:X0_ + q_] = vong; s_ = RR < R1; san[s_] = (o_ * np.array((1.075, 1.095, 1.09)))[s_]
s_ = (RR > R1 - .62) & (RR < R1); san[s_] = DO__[s_]
for r in (R1, R1 - .62): san[np.abs(RR - r) < .06] *= .74
sg_ = GG / (2 * math.pi) * 16 + .22 * np.sin((RR - 3) * 2.2); sg = sg_ % 1; be = .40 * np.clip((6.1 - RR) / 2.5, 0, 1); tia = (np.abs(sg - .5) < be) & (RR > 3.55) & (RR < np.where(np.floor(sg_) % 2 == 0, 6.1, 5.2)); tia |= (RR > 3.1) & (RR < 3.6)      # tia mặt trời quanh chảo lửa
mep = nd.binary_dilation(tia, iterations=1) & ~tia; san[tia] = DO__[tia] * np.array((1.06, 1.1, 1.05)); san[mep] *= .80
VC = np.zeros((H_, W_), bool)                                                          # bóng sát chân tường, chân nền
for a, b, c_, d in ((-40.2, 40.2, -34, -31), (-X1_, X1_, -31, Z1), (-40.2, -37.8, -33, 27.4), (37.8, 40.2, -33, 27.4), (-40.2, -6, 25, 27.6), (6, 40.2, 25, 27.6)): VC |= (XX > a) & (XX < b) & (ZZ > c_) & (ZZ < d)
san *= (1 - .32 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]; s_ = (AX > 31.4) & trong & (ZZ > -14) & (ZZ < 21.8); san[s_] *= .93
CAY = [(-21., -4.4), (21., -4.4), (-22., 16.8), (22., 16.8)]
for x, z in CAY: san *= (1 - .30 * np.exp(-np.clip(np.maximum(np.abs(XX - x) - 1.7, np.abs(ZZ - z) - 1.5), 0, 9) / .5) * (np.maximum(np.abs(XX - x), np.abs(ZZ - z)) < 5))[..., None]
nen = YS(san)
LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((244, 190, 50), (222, 150, 30), (252, 214, 96)) for w, h in ((3, 2), (2, 3), (2, 2))]


def rai(n, f):
    for _ in range(n):
        x, z = f(); X, Y = px(x, z)
        if abs(x) < 37 and -11 < z < 24 and not (abs(x) < R1 + .5 and abs(z - CZ) < R1): nen.paste(LAV[rng.integers(9)], (X, Y))


for x, z in CAY: rai(85, lambda: (x + rng.normal(.4, 2.2), z + 1.4 + rng.normal(0, 1.2)))
_a = np.array(nen); _a[..., 3] = np.where(ZZ > ZN, 0, 255); Image.fromarray(_a).save(OUT + 'nen.png')

# ---- đất thấp phía nam, vách kè, bậc thang ra Đấu Trường ----
m = M(at2); h_ = round(24 / U); _x, Y0_ = px(0, ZN); nam = san[Y0_:Y0_ + h_, :].copy(); xn = XX[Y0_:Y0_ + h_]; zn = ZZ[Y0_:Y0_ + h_]
dl = np.abs(xn) - 4.4 - .5 * np.round(n1[Y0_:Y0_ + h_] * 1.5) / 1.5; s_ = (dl < 0) & (zn > ZN + BS_ * .8); v_, u_ = np.mgrid[0:h_, 0:W_]; lat_ = np.array((226., 196, 152)) * (L_[v_ % L_.shape[0], u_ % L_.shape[1]])[..., None]; nam[s_] = lat_[s_]; nam *= (1 - .34 * np.exp(-(zn - ZN) / .8))[..., None]; NAM = YS(nam)
for i in range(4): x0, x1 = -56 + 28 * i, -28 + 28 * i; t = NAM.crop((round(28 * i / U), 0, round(28 * (i + 1) / U), h_)); _qa(m, t, (x0, -HAN, ZN + 24), (x1, -HAN, ZN + 24), (x1, -HAN, ZN), (x0, -HAN, ZN), (0, 1, 0))
for a, b in ((-56, -BW), (BW, 56)):
    X = np.linspace(a, b, 5)
    for p, q in zip(X, X[1:]): hop6(m, p, q, -HAN, -.02, ZN + .06, ZN - .3, GKEM, DKB)
    hop6(m, a, b, -.10, .06, ZN + .16, ZN - .34, DKN); hop6(m, a, b, -HAN, -HAN + .3, ZN + .2, ZN, DKT)
MH['dat_nam'] = m


def thang(m, w, cao, sau, y, z):                                                          # bậc thang đá kem
    i0 = len(m.v); BM_, BT_ = gach(300, 14, (242, 218, 176), 14, 40, 3), gach(300, 7, (200, 164, 120), 7, 40, 8); n = max(1, round(cao / .2)); h, d = cao / n, sau / n; x0, x1 = -w / 2, w / 2
    for i in range(n):
        yb, zb = i * h, -i * d; _qa(m, lat2(BT_, w / U, max(2, h * .839 / U)), (x0, yb, zb), (x1, yb, zb), (x1, yb + h, zb), (x0, yb + h, zb), (0, 0, 1)); _qa(m, lat2(BM_, w / U, d * .8 / U + 1), (x0, yb + h, zb), (x1, yb + h, zb), (x1, yb + h, zb - d), (x0, yb + h, zb - d), (0, 1, 0))
    m.v[i0:] = [p + np.array((0, y, z)) for p in m.v[i0:]]


HOA = ab('chan_thang').crop((3, 3, 93, 93)); PAN = ab('lan_can').crop((13, 12, 61, 52)); PAN = toi(PAN, (1.06, 1.02, .98)); HOA = toi(HOA, (1.12, 1.06, 1.0)); HOA = HOA.resize((30, 27), Image.LANCZOS); HOA_N = HOA.resize((18, 13), Image.LANCZOS); DDO = phang((196, 104, 78))      # thu nhỏ trước cho khỏi lấp lánh


def tru_da(m, x, y, z, h=1.25, r=.24): hop6(m, x - r, x + r, y, y + h, z + r, z - r, DKB, DKN); hop6(m, x - r - .07, x + r + .07, y + h, y + h + .13, z + r + .07, z - r - .07, DKN); tien(m, [(r * .72, y + h + .13), (r * .86, y + h + .28), (r * .5, y + h + .44), (0, y + h + .52)], VANG, 8, 40, x, z)


def lan_can_da(m, a, b, y, z, goc=0, xc=0., zc=0., tru=(1, 1)):
    """lan can đá kem: trụ vuông chóp vàng, tấm chạm hoa giữa hai trụ, tay vịn"""
    i0 = len(m.v); L = b - a; n = max(1, round(L / 2.3)); X = np.linspace(a, b, n + 1); [tru_da(m, x, y, z) for x, co_ in zip((a, b), tru) if co_]
    for x in X[1:-1]: hop6(m, x - .17, x + .17, y, y + 1.12, z + .17, z - .17, DKB, DKN)
    for p, q in zip(X, X[1:]):
        p, q = p + .17, q - .17; hop6(m, p, q, y + .14, y + .84, z + .09, z - .09, DKB); hop6(m, p, q, y, y + .14, z + .15, z - .15, DKT, DKB); hop6(m, p, q, y + .84, y + 1.02, z + .15, z - .15, DKN)
        for s in (1, -1): e = z + s * .115; Q = [(p + .1, y + .17, e), (q - .1, y + .17, e), (q - .1, y + .82, e), (p + .1, y + .82, e)]; Q = Q if s > 0 else [Q[1], Q[0], Q[3], Q[2]]; _qa(m, PAN, *Q, (0, 0, s))
    if goc: xoay_m(m, goc, xc, zc, i0)


def nen_cao(k, X, z0, z1, y0, y1, mau, seed):
    """tầng nền đá: mặt lát đá vuông, mặt trước có ô đỏ, gờ trên"""
    m = M(at2); n = 4 if X > 24 else 3; w = 2 * X / n
    for i in range(n):
        a = -X + w * i; hh, ww = round((z0 - z1) / U), round(w / U); v_, u_ = np.mgrid[0:hh, 0:ww]; Xa, Za = (a + (u_ + .5) * U).astype(np.float32), (z1 + (v_ + .5) * U).astype(np.float32); t = lat_vuong(Xa, Za, mau, 1.5, seed)
        s_ = np.abs(np.abs(Xa) - (X - .95)) < .16; s_ |= (np.abs(Za - (z0 - .95)) < .16) & (np.abs(Xa) < X - .79); t[s_] = (lat_vuong(Xa, Za, (192., 88, 68), .6, 12, .06, .74))[s_]
        _qa(m, YS(t), (a, y1, z0), (a + w, y1, z0), (a + w, y1, z1), (a, y1, z1), (0, 1, 0))
    for e in (-1, 1):
        a, c = sorted((e * BW, e * X)); hop6(m, a, c, y0, y1 - .1, z0, z0 - .3, GKEM); hop6(m, a, c, y0, y0 + .24, z0 + .14, z0 - .1, DKT, DKB); hop6(m, a, c, y1 - .16, y1 + .04, z0 + .16, z0 - .4, DKN); k_ = round((c - a) / 2.3); d = (c - a) / k_
        for j in range(k_): x = a + d * (j + .5); hop6(m, x - d * .40, x + d * .40, y0 + .34, y1 - .26, z0 + .07, z0 - .02, DDO, DKN)
        i0 = len(m.v); L = z0 - z1; hop6(m, -L / 2, L / 2, y0, y1 - .1, 0, -.3, GKEM); hop6(m, -L / 2, L / 2, y0, y0 + .24, .14, -.1, DKT, DKB); hop6(m, -L / 2, L / 2, y1 - .16, y1 + .04, .16, -.4, DKN); xoay_m(m, 90 * e, e * X, (z0 + z1) / 2, i0)
    MH[k] = m


nen_cao('nen_1', X1_, Z1, -31., 0, T1, (242., 212, 166), 21); nen_cao('nen_2', X2_, Z2, -31., T1, T2, (248., 222, 180), 23)
m = M(at)
for z, y, h, sau in ((Z1 + BS_, 0, T1, BS_), (Z2 + BS_, T1, T1, BS_), (ZN + BS_ - .3, -HAN, HAN - .04, BS_)): thang(m, 2 * BW, h, sau, y, z)
for zt, y, h in ((Z1, 0, T1), (Z2, T1, T1)):                                               # má bậc: hai bậc vuông, mặt trước chạm hoa
    for e in (-1, 1):
        a, b = sorted((e * BW, e * (BW + .9)))
        for z0, z1, t in ((zt + BS_ + .2, zt + BS_ * .5, y + h * .5 + .55), (zt + BS_ * .5, zt - .3, y + h + .55)): hop6(m, a, b, y, t, z0, z1, GKEM, DKB); hop6(m, a - .08, b + .08, t, t + .16, z0 + .08, z1, DKN)
        z = zt + BS_ + .235; c = (a + b) / 2; _qa(m, HOA, (c - .4, y + .28, z), (c + .4, y + .28, z), (c + .4, y + 1.16, z), (c - .4, y + 1.16, z), (0, 0, 1))
        tien(m, [(.26, y + h * .5 + .71), (.3, y + h * .5 + .9), (.17, y + h * .5 + 1.1), (.24, y + h * .5 + 1.24), (0, y + h * .5 + 1.55)], VANG, 9, 44, c, zt + BS_ - .25)
for e in (-1, 1): a, b = sorted((e * BW, e * (BW + .7))); hop6(m, a, b, -HAN, .3, ZN + BS_ - .1, ZN - .1, GKEM, DKB); hop6(m, a - .06, b + .06, .3, .46, ZN + BS_ - .02, ZN - .12, DKN)
MH['bac_da'] = m
m = M(at)
for X, z, y in ((X1_, Z1, T1), (X2_, Z2, T2)):
    lan_can_da(m, -X + .4, -BW - 1.2, y, z - .4); lan_can_da(m, BW + 1.2, X - .4, y, z - .4)
    L = z - .4 + 30.6; lan_can_da(m, -L / 2, L / 2 - .3, y, 0, 90, -X + .4, (z - .4 - 30.6) / 2, (0, 1)); lan_can_da(m, -L / 2 + .3, L / 2, y, 0, -90, X - .4, (z - .4 - 30.6) / 2, (1, 0))
MH['lan_can'] = m

# ======================== điện chính ========================
XB, ZT, ZS, HC = 16.8, -21.8, -30.4, 7.0; SON_C = phang((204, 62, 48)); YC = T2 + HC; VACH = toi(ab('vach').crop((9, 2, 121, 126)), (1.75, 1.35, 1.2)); REM = ab('rem'); CGI = [-16.4, -11.6, -7., 7., 11.6, 16.4]
m = M(at)
for i in range(3): a = -XB + 2 * XB / 3 * i; b = a + 2 * XB / 3; hh, ww = round((ZT + .6 - ZS) / U), round((b - a) / U); v_, u_ = np.mgrid[0:hh, 0:ww]; t = lat_vuong((a + u_ * U).astype(np.float32), (ZS + v_ * U).astype(np.float32), (186., 116, 84), 1.2, 31, .05, .74); _qa(m, YS(t), (a, T2 + .05, ZT + .6), (b, T2 + .05, ZT + .6), (b, T2 + .05, ZS), (a, T2 + .05, ZS), (0, 1, 0))
w = 2 * XB / 7
for i in range(7): a = -XB + w * i; _qa(m, VACH, (a, T2, ZS), (a + w, T2, ZS), (a + w, YC, ZS), (a, YC, ZS), (0, 0, 1)); hop6(m, a - .16, a + .16, T2, YC, ZS + .2, ZS, SON)
hop6(m, -XB - .2, XB + .2, T2, YC, ZS - .02, ZS - .5, GACH, DKB)
for e in (-1, 1):                                                                         # hai vách bên
    i0 = len(m.v); L = ZT - ZS
    for j in range(2): a = -L / 2 + L / 2 * j; _qa(m, VACH, (a, T2, .16), (a + L / 2, T2, .16), (a + L / 2, YC, .16), (a, YC, .16), (0, 0, 1))
    hop6(m, -L / 2, L / 2, T2, YC, .14, -.24, GACH, DKB); xoay_m(m, -90 * e, e * XB, (ZT + ZS) / 2, i0)


def cot_dien(m, x, z, y0, y1, r=.36):                                                      # cột tròn sơn đỏ, đế đá hai lớp, đai vàng
    hop6(m, x - r - .28, x + r + .28, y0, y0 + .22, z + r + .28, z - r - .28, DKT, DKB); tien(m, [(r + .24, y0 + .22), (r + .26, y0 + .4), (r + .06, y0 + .58)], DKN, 14, 60, x, z); tien(m, [(r, y0 + .56), (r, y1)], SON_C, 14, 60, x, z)
    for y, h in ((y0 + .62, .3), (y1 - .95, .22), (y1 - .5, .12)): tien(m, [(r + .02, y), (r + .07, y + .04), (r + .07, y + h - .04), (r + .02, y + h)], VANG, 14, 46, x, z)


for x in CGI: cot_dien(m, x, ZT, T2, YC)
for x in (-7., 7.): cot_dien(m, x, ZS + .9, T2, YC, .28)
hop6(m, -XB - .5, XB + .5, YC - .62, YC - .1, ZT + .24, ZT - .24, SON_N); hop6(m, -XB - .5, XB + .5, YC - .7, YC - .6, ZT + .28, ZT - .28, VANG); hop6(m, -XB - .7, XB + .7, YC - .1, YC + .42, ZT + .34, ZT - .34, SON_T); hop6(m, -XB - .72, XB + .72, YC + .1, YC + .2, ZT + .38, ZT + .3, VANG)
for x in np.arange(-16.4, 16.5, 1.64): hop6(m, x - .15, x + .15, YC + .02, YC + .36, ZT + 1.2, ZT + .3, SON); hop6(m, x - .17, x + .17, YC, YC + .38, ZT + 1.26, ZT + 1.18, VANG)       # đầu xà
for e in (-1, 1): hop6(m, *sorted((e * XB - .24, e * XB + .24)), YC - .1, YC + .42, ZT - .3, ZS - .4, SON_T)
REM = toi(REM, (1.3, 1.25, 1.2)); RN = REM.crop((151, 9, 217, 63)); RD = REM.crop((66, 9, 103, 87)); i0 = len(m.v); zr = ZT - .30; hh = .95; W_R = 13.2 / 7                            # rèm kem viền đỏ ở gian giữa
for j in range(7): a = -6.6 + W_R * j; _qa(m, RN, (a, YC - .62 - hh, zr), (a + W_R, YC - .62 - hh, zr), (a + W_R, YC - .62, zr), (a, YC - .62, zr), (0, 0, 1)); _qa(m, ImageOps.mirror(RN), (a + W_R, YC - .62 - hh, zr - .04), (a, YC - .62 - hh, zr - .04), (a, YC - .62, zr - .04), (a + W_R, YC - .62, zr - .04), (0, 0, -1))
vai_rung(m, i0, lambda p: .10 * max(0, YC - .62 - p[1]) / hh)
for e in (-1, 1): i0 = len(m.v); h = 78 * U * DOC * .9; dun_khoi(m, RD, .1, e * 6.25, YC - .66 - h, ZT - .2, .9, sau=True); vai_rung(m, i0, lambda p: .10 * max(0, YC - .66 - p[1]) / h)
CPH, CTI = ac_('co_phuong'), ac_('co_canh'); CTI = CTI.crop((0, 16, CTI.width, CTI.height)); CTI = CTI.crop(CTI.getbbox()); print('co', CPH.size, CTI.size)
for e, im in ((-1, CPH), (1, CTI)):
    for x in (9.3, 14.0): co_vai(m, e * x, YC - .74, ZT + .12, .58, .14, True, 7, im); hop6(m, e * x - 1.0, e * x + 1.0, YC - .82, YC - .7, ZT + .2, ZT + .02, VANG)
    den_treo(m, e * 7.9, YC - .7, ZT + .1, .46, .3, .06, DENG)


def tham_dai(w, h):                                                                        # thảm đỏ viền vàng, hình thoi ở giữa
    W, H = round(w / U), round(h / U); v, u = np.mgrid[0:H, 0:W]; d = np.minimum(np.minimum(u, W - 1 - u), np.minimum(v, H - 1 - v)); hat = np.kron(np.random.default_rng(4).standard_normal((H // 2 + 1, W // 2 + 1)), np.ones((2, 2)))[:H, :W]
    a = np.array((170., 36, 42)) * (1 + .035 * hat + .03 * ((v // 3) % 2))[..., None]; a[d < 14] = np.array((112., 22, 34)); a[(d > 3) & (d < 6)] = (232, 182, 84); a[(d > 12) & (d < 15)] = (232, 182, 84); s = (d > 6) & (d < 12) & (((u + v) // 4) % 3 == 0); a[s] = (206, 120, 62)
    q = np.abs((u - W / 2) / (W * .22)) + np.abs((v - H / 2) / (H * .34)); a[(q > .92) & (q < 1.0)] = (232, 182, 84); a[(q > .70) & (q < .74)] = (206, 120, 62); return YS(a)


hop6(m, -6.2, 6.2, T2 + .05, T2 + .11, -22.5, -29.4, phang((112, 22, 34))); _qa(m, tham_dai(12.4, 6.9), (-6.2, T2 + .13, -22.5), (6.2, T2 + .13, -22.5), (6.2, T2 + .13, -29.4), (-6.2, T2 + .13, -29.4), (0, 1, 0)); MH['dien'] = m
GHE = ac_('ghe'); print('ghe', GHE.size)


def ghe_da(k):                                                                             # ghế đá: lưng, bệ ngồi, hai tay tách lớp
    m = M(at); tl = .52; gw, gh = GHE.size; r = lambda y: (gh - y) * U * DOC * tl; X = lambda c: (c - gw / 2) * U * tl
    dun_khoi(m, GHE.crop((0, 0, gw, 100)), .5, 0, r(100), -.5, tl, sau=True); dun_khoi(m, GHE.crop((0, 82, gw, gh)), 1.35, 0, 0, .55, tl)
    for c0, c1 in ((0, 25), (gw - 25, gw)): dun_khoi(m, GHE.crop((c0, 60, c1, 90)), 1.2, X((c0 + c1) / 2), r(90), .62, tl)
    MH[k] = m


ghe_da('ghe_da')
m = M(at); hop6(m, -3.9, 3.9, .78, .96, .72, -.72, SON_N, SON_N); hop6(m, -3.98, 3.98, .72, .80, .8, -.8, VANG); hop6(m, -3.6, 3.6, .44, .72, .56, -.56, SON_T)
for x in (-3.5, -1.2, 1.2, 3.5): hop6(m, x - .13, x + .13, 0, .72, .62, .36, SON); hop6(m, x - .13, x + .13, 0, .72, -.36, -.62, SON); hop6(m, x - .17, x + .17, 0, .12, .66, .32, VANG)
VK = VAI.crop((0, 0, 40, 40)); hop6(m, -.75, .75, .96, .985, .74, -.74, VK); hop6(m, -.75, .75, .46, .985, .84, .80, VK); hop6(m, -.75, .75, .38, .46, .86, .80, VANG)
_b = ab('ban_tra'); MON = [_b.crop(c) for c in ((3, 0, 55, 80), (55, 0, 114, 80), (114, 0, 175, 80), (175, 0, 222, 80), (222, 0, 288, 80))]; MON = [t.crop(t.getbbox()) for t in MON]; print('ban tra', [t.size for t in MON]); I_ = {'am': 0, 'am2': 1, 'chen': 2, 'giay': 3, 'qua': len(MON) - 1}
for k, x, z in (('am', -2.6, -.12), ('chen', -1.55, .28), ('qua', 0, .02), ('chen', 1.55, .32), ('am2', 2.6, -.08)): dun_khoi(m, MON[I_[k]], .16, x, .99 if abs(x) < .8 else .962, z + .1, .42, sau=True)
MH['ban_dai'] = m
# mái: tầng dưới phủ cả điện, tầng trên ở giữa
m = M(at); ZM = (ZT + ZS) / 2 + .1; ye = YC + .72; mai_lon(m, -20.0, 20.0, ZM, 6.2, ye, 5.0, (4.4, 4.4), 1.35, cat_=.52, kt=1.4); fy = ye + 5.0 * (.58 * .52 + .42 * .52 ** 2)
hop6(m, -12.4, 12.4, fy - .5, fy + 1.5, ZM + 2.9, ZM - 2.9, SON_T); hop6(m, -12.7, 12.7, fy + 1.2, fy + 1.62, ZM + 3.05, ZM - 3.05, SON_N)
for x in np.arange(-12, 12.1, 2.0): hop6(m, x - .13, x + .13, fy - .2, fy + 1.3, ZM + 3.02, ZM + 2.88, VANG)
for x in np.arange(-11, 11.1, 2.0):
    hop6(m, x - .62, x + .62, fy + .22, fy + 1.05, ZM + 2.96, ZM + 2.86, phang((84, 34, 38)))
    for d in (-.36, 0, .36): hop6(m, x + d - .035, x + d + .035, fy + .22, fy + 1.05, ZM + 3.0, ZM + 2.9, SON)
Y2 = mai_lon(m, -14.6, 14.6, ZM, 4.7, fy + 1.9, 3.2, (3.6, 3.6), 1.25, kt=1.4)
NOCV = ac_('dau_noc'); print('dau noc', NOCV.size); dun_khoi(m, NOCV, .34, 0, Y2 + .36, ZM + .17, .92, sau=True)
for e in (-1, 1): dau_noc(m, Y2 + .4, ZM, e * 6.4)
dun_khoi(m, NOCV.crop((0, 0, 83, 70)), .3, 0, ye + .02, ZM + 6.2, .62, sau=True); MH['mai_dien'] = m

# ======================== hai hành lang ========================
HL = 34.6; YH = 4.7
for e, ten in ((-1, 't'), (1, 'd')):
    m = M(at); Cx = np.linspace(-16.6, 16.6, 7)                                             # dựng ngang: +z nhìn ra sân, rồi xoay
    for x in Cx: cot_son(m, x, 2.8, 0, YH, .24); cot_son(m, x, -2.7, 0, YH, .18); hop6(m, x - .12, x + .12, YH - .3, YH - .04, 2.7, -2.7, SON_N)
    hop6(m, -17.2, 17.2, YH - .3, YH + .14, 3.04, 2.56, SON_N); hop6(m, -17.2, 17.2, YH - .38, YH - .3, 3.08, 2.52, VANG); hop6(m, -17.2, 17.2, YH - .3, YH + .14, -2.5, -2.9, SON_N)
    for a, b in zip(Cx, Cx[1:]):
        hop6(m, a + .3, b - .3, YH - .86, YH - .76, 2.86, 2.74, SON); c = (a + b) / 2
        for x in np.linspace(a + .5, b - .5, 9): hop6(m, x - .045, x + .045, YH - .78, YH - .36, 2.84, 2.76, SON)
        den_treo(m, c, YH - .8, 2.8, .36, .1, .06, DENG)
    xoay_m(m, -90 * e, e * HL, 4.); MH['hanh_lang_' + ten] = m
    m = M(at); YN = mai_lon(m, -18.6, 18.6, 0, 4.0, YH + .42, 2.3, (2.6, 2.6), .8, kt=1.35); dau_noc(m, YN + .4, 0); xoay_m(m, -90 * e, e * HL, 4.); MH['mai_hl_' + ten] = m
m = M(at); hop6(m, -1.5, 1.5, .5, .64, .42, -.42, GO_X, VAN_S)                              # ghế dài trong hành lang
for s in (-1, 1): hop6(m, s * 1.15 - .12, s * 1.15 + .12, 0, .5, .34, -.34, GO_S)
MH['ghe_dai'] = m

# ======================== tường, cổng nam ========================
HB, HD_, HN = 6.6, 5.2, 2.0
m = M(at); tuong_do(m, -40.2, 40.2, -31., -33.4, HB); MH['tuong_bac'] = m
m = M(at); tuong_doc(m, -40.2, -37.8, 27.4, -33.2, HD_); tuong_doc(m, 37.8, 40.2, 27.4, -33.2, HD_); MH['tuong_ben'] = m
m = M(at); tuong_do(m, -40.2, -5.8, 27.4, 25.2, HN, 1.7, .55); tuong_do(m, 5.8, 40.2, 27.4, 25.2, HN, 1.7, .55); MH['tuong_nam'] = m
m = M(at); ZG = 26.3
for e in (-1, 1):
    a, b = sorted((e * 3.6, e * 6.1)); hop6(m, a, b, 0, 4.3, ZG + 1.35, ZG - 1.35, GACH, DKB); hop6(m, a - .14, b + .14, 0, .6, ZG + 1.5, ZG - 1.5, DKT, DKB); hop6(m, a - .12, b + .12, 4.22, 4.52, ZG + 1.48, ZG - 1.48, DKB, DKN)
    for z in (ZG + 1.55, ZG - 1.55): cot_son(m, e * 3.85, z, 0, 5.1, .26); cot_son(m, e * 5.9, z, 0, 5.1, .22)
    co_vai(m, e * 4.88, 4.0, ZG + 1.42, .34, .12, False, 6, CPH if e < 0 else CTI); den_treo(m, e * 2.6, 4.46, ZG + 1.6, .36, .06, .05, DENG); den_treo(m, e * 2.6, 4.46, ZG - 1.6, .36, .06, .05, DENG)
for z in (ZG + 1.55, ZG - 1.55):
    hop6(m, -6.5, 6.5, 5.0, 5.42, z + .24, z - .24, SON_N); hop6(m, -3.8, 3.8, 4.44, 4.66, z + .14, z - .14, SON_N)
    for x in (-2.6, 2.6): hop6(m, x - .1, x + .1, 4.66, 5.0, z + .1, z - .1, VANG)
for x in (-6.2, -3.2, 0, 3.2, 6.2): hop6(m, x - .14, x + .14, 5.1, 5.4, ZG + 1.95, ZG - 1.95, SON_T)
bien_lua(m, 0, 4.42, ZG + 1.74, 2.5, 1.0); i0 = len(m.v); bien_lua(m, 0, 4.42, 1.74, 2.5, 1.0); xoay_m(m, 180, 0, ZG, i0); MH['cong_nam'] = m
m = M(at); YN = mai_lon(m, -8.0, 8.0, ZG, 2.8, 5.5, 1.75, (2.4, 2.4), .8, kt=1.3); dun_khoi(m, NOCV, .26, 0, YN + .36, ZG + .13, .42, sau=True); MH['mai_cong_nam'] = m

# ======================== chảo lửa lớn, đồ sân ========================
m = M(at); tien(m, [(2.5, 0), (2.5, .30), (2.42, .34), (2.12, .35)], gach(260, 40, (232, 206, 166), 13, 32, 3), 8, 230); dia(m, 2.46, .34, DKB, 8); tien(m, [(2.0, .34), (2.0, .72), (2.08, .74), (2.08, .84), (1.6, .86)], gach(260, 40, (240, 216, 178), 13, 32, 5), 8, 200); dia(m, 2.04, .85, DKN, 8)
for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); ong(m, [(c * 1.02, .84, s * 1.02), (c * 1.16, 1.0, s * 1.16), (c * 1.0, 1.3, s * 1.0), (c * 1.08, 1.6, s * 1.08)], [.24, .17, .15, .24], VANG, 8)
tien(m, [(.3, 1.24), (.95, 1.32), (1.34, 1.6), (1.52, 1.98), (1.5, 2.24), (1.44, 2.36), (1.62, 2.44), (1.66, 2.56), (1.62, 2.62), (1.42, 2.64), (1.36, 2.42)], VANG, 26, 180); tien(m, [(1.54, 1.86), (1.60, 1.90), (1.60, 2.02), (1.54, 2.06)], phang((236, 176, 70)), 26, 120); tien(m, [(1.38, 2.42), (.7, 2.5), (0, 2.54)], DODEN, 20, 110)
r_ = np.random.default_rng(3)
for i in range(22): a, q = i * .77, r_.uniform(.1, 1.15); hop6(m, q * math.cos(a) - .16, q * math.cos(a) + .16, 2.4, 2.54 + r_.uniform(.04, .16), q * math.sin(a) + .13, q * math.sin(a) - .13, CHI if i % 3 else DODEN)
for e in (-1, 1): ong(m, [(e * 1.52, 1.86, .34), (e * 1.96, 1.88, .32), (e * 2.06, 2.12, .3), (e * 2.06, 2.12, -.3), (e * 1.96, 1.88, -.32), (e * 1.52, 1.86, -.34)], [.09] * 6, VANG, 7)
for a in range(8): t = math.radians(22.5 + 45 * a); hop6(m, math.sin(t) * 1.55 - .1, math.sin(t) * 1.55 + .1, 2.08, 2.26, math.cos(t) * 1.5 + .1, math.cos(t) * 1.5 - .1, VANG)
MH['chao_lon'] = m
chau_lua('chau_nho', .7)


def cot_co(k, im, h=5.6, tl=.46):
    m = M(at); hop6(m, -.52, .52, 0, .3, .52, -.52, DKT, DKB); hop6(m, -.38, .38, .3, .56, .38, -.38, DKB, DKN); hop6(m, -.12, .12, .56, h, .12, -.12, SON); w = im.width * U * tl / 2 + .14
    hop6(m, -w, w, h - .42, h - .26, .26, .08, SON_N); hop6(m, -.17, .17, h, h + .14, .17, -.17, VANG); tien(m, [(.05, h + .14), (.15, h + .3), (.12, h + .46), (0, h + .8)], VANG, 8, 40)
    for e in (-1, 1): hop6(m, e * w - .07, e * w + .07, h - .48, h - .2, .3, .04, VANG)
    co_vai(m, 0, h - .42, .19, tl, .34, True, 7, im); MH[k] = m


cot_co('cot_phuong', CPH); cot_co('cot_tieu', CTI)
m = M(at); hop6(m, -1.7, 1.7, 0, .22, 1.45, -1.45, DKT, DKB); hop6(m, -1.58, 1.58, .22, .78, 1.33, -1.33, DKB)                                        # bồn đá vuông mặt chạm hoa
for a in ((-1.7, 1.7, 1.45, 1.13), (-1.7, 1.7, -1.13, -1.45), (-1.7, -1.38, 1.13, -1.13), (1.38, 1.7, 1.13, -1.13)): hop6(m, a[0], a[1], .74, .94, a[2], a[3], DKN)
hop6(m, -1.4, 1.4, .70, .80, 1.15, -1.15, DAT_T)
for x in (-1.0, 0, 1.0): _qa(m, HOA_N, (x - .3, .24, 1.35), (x + .3, .24, 1.35), (x + .3, .74, 1.35), (x - .3, .74, 1.35), (0, 0, 1))
MH['bon_da'] = m
DAO_ = tach(a8_('dai_dao'), 40); BIA = tach(a8_('bia_tieu'), 40)
m = M(at)                                                                                  # giá đại đao
for e in (-1, 1): hop6(m, e * 1.75 - .11, e * 1.75 + .11, 0, 2.3, .11, -.11, SON); hop6(m, e * 1.75 - .14, e * 1.75 + .14, 0, .14, .66, -.66, SON_T); hop6(m, e * 1.75 - .15, e * 1.75 + .15, 2.3, 2.44, .15, -.15, VANG)
for y in (.62, 1.86): hop6(m, -1.85, 1.85, y, y + .15, .07, -.07, SON_N)
hop6(m, -1.7, 1.7, .10, .22, .5, .1, GO_X, VAN_S)
for i, t in enumerate(DAO_): i0 = len(m.v); dun_khoi(m, t, .07, 0, 0, 0, .56); x = -1.2 + .8 * i; m.v[i0:] = [np.array((p[0] + x, .24 + p[1], .42 - .10 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_dao'] = m
m = M(at)                                                                                  # bia rơm tập phi tiêu
for e in (-1, 1): thanh(m, (e * .75, 0, .06), (e * .42, 2.9, -.2), .12, .12, GO_S)
thanh(m, (0, 0, -1.0), (0, 2.6, -.26), .11, .11, GO_S); hop6(m, -.72, .72, .62, .74, .06, -.08, GO_X); dun_khoi(m, BIA[1], .24, 0, .82, .22, .62, sau=True); MH['bia'] = m
khoi('da_do', CAYN[5], 10, 4, 1.35); khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3)


# ======================== vách đá sa mạc ngoài tường ========================
def da_vach(seed):                                                                         # vân đá xếp lớp ngang, có khe đứng
    r_ = np.random.default_rng(seed); h, w = 260, 240; lop = np.repeat(r_.uniform(.84, 1.12, 60), r_.integers(3, 11, 60))[:h]; g = nd.gaussian_filter1d(r_.standard_normal((h // 3 + 1, w // 3 + 1)), 3, axis=0); g = np.kron(g / g.std(), np.ones((3, 3)))[:h, :w]; khe = np.zeros(w)
    for c in r_.integers(0, w - 4, 9): khe[c:c + 2] = 1; khe[c + 2] = -.5
    k = lop[:, None] * (1 + .06 * np.round(g * 1.5) / 1.5) * (1 - .26 * np.clip(khe, 0, 1)[None, :] * (np.roll(lop, 4)[:, None] > .92)) + .05 * (khe < 0)[None, :]; return YS(np.array((192., 104, 76)) * k[..., None])


DV = [da_vach(1), da_vach(2)]


def nui(k, R, h, seed, bet=1.0):
    m = M(at); r_ = np.random.default_rng(seed); n = 11; th = np.linspace(0, 2 * math.pi, n + 1); rk = r_.uniform(.82, 1.14, n); rk = np.append(rk, rk[0]); ys = [0, h * .30, h * .34, h * .70, h * .74, h]; rs = [1.10, 1.0, .90, .86, .77, .72]
    P = np.array([[(R * q * rk[j] * math.sin(t), y, R * bet * q * rk[j] * math.cos(t)) for j, t in enumerate(th)] for y, q in zip(ys, rs)]); T = DV[seed % 2]
    for i in range(5):
        for j in range(n):
            a, b, c, d = P[i, j], P[i, j + 1], P[i + 1, j + 1], P[i + 1, j]; e = np.cross(b - a, d - a); e /= np.linalg.norm(e); w = max(4, min(236, round(np.linalg.norm(b - a) / U / 1.6))); hh = max(2, min(250, round(np.linalg.norm(d - a) * .839 / U / 1.6))); u0, v0 = int(r_.integers(0, 240 - w)), int(r_.integers(0, 260 - hh)); _qa(m, T.crop((u0, v0, u0 + w, v0 + hh)), a, b, c, d, tuple(e))
    ax, ay = at.patch(lat2(phang((224, 146, 104)), 90, 60))
    for j in range(0, n - 2, 2): t = [P[-1, 0], P[-1, j + 1], P[-1, j + 2], P[-1, min(j + 3, n)]]; _quad_dinh(m, t, [(ax + 45 + p[0] / R * 40, ay + 30 + p[2] / R / bet * 26) for p in t], [(0, 1, 0)] * 4)
    MH[k] = m


nui('nui_a', 6.4, 9.5, 11, .7); nui('nui_b', 4.6, 12.5, 12, .8); nui('nui_c', 7.8, 6.8, 13, .6); nui('nui_thap', 3.0, 1.9, 14, .7); nui('nui_thap_b', 2.0, 1.3, 15, .8)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_vuong_cung_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
