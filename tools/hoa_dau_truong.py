"""Bản đồ Hỏa 01 - Xích Thành: Đấu Trường (ảnh chốt gen_ai/ban_do/hoa/y_tuong/dau_truong_chot.png,
   bố cục duyệt 21/12/2026: gen_ai/ban_do/hoa/dau_truong/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_chung.py.
   py -X utf8 tools/hoa_dau_truong.py <thu-muc-project>   ->  canh/hoa/dau_truong/
   Võ đài tám cạnh khắc mặt trời, bậc đá bước lên được từ mọi phía; hai khán đài mái vải; lầu chào bắc, cổng lớn nam; hầm cửa sắt; gốc hồ dương.
   Buổi sáng ngày tuyển người: tám chậu lửa quanh đài chưa đốt, giữa đài để trống cho sự kiện."""
from hoa_chung import *
import moc_chung
from ban_do import _qa, _quad_dinh

OUT = G + '/canh/hoa/dau_truong/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/dau_truong/'
rng = np.random.default_rng(801); moc_chung.rng = rng
W0, D0 = 128., 112.; CZ = 3.; CAO = 1.2; NB, BAC_ = 4, .55; AP = 11.4                     # đài: tâm z, cao, số bậc, bề rộng bậc, trung đoạn mặt đài
K8 = 1 / math.cos(math.pi / 8); DOC_RA = BAC_ * NB
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
dinh8 = lambda ap: [(ap * K8 * math.cos(math.radians(22.5 + 45 * i)), CZ + ap * K8 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_))
n0, n1, n2 = N(16, 8), N(6), N(2); A8 = np.max([(XX * math.cos(math.radians(45 * i)) + (ZZ - CZ) * math.sin(math.radians(45 * i))) for i in range(8)], 0)
RR = np.hypot(XX, ZZ - CZ); GG = np.arctan2(ZZ - CZ, XX)
k_ = 1 + .030 * np.round(n0 * 1.5) / 1.5 + .024 * np.round(n1 * 1.5) / 1.5 + .016 * np.round(n2)
xoay_ = np.sin((RR + .5 * n0 + 1.1 * GG) * 3.1); k_ = k_ - .045 * ((xoay_ > .74) & (A8 > 14) & (A8 < 23) & (n1 > -.7)) + .022 * ((xoay_ < -.86) & (A8 > 14) & (A8 < 23))      # vệt gió xoáy quanh đài
san = np.array((224., 183, 118)) * k_[..., None]
L_ = lum(np.array(a6('lat').convert('RGB')).astype(float)); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .5


def lat_so2(u, v, mau, k=1.):
    i, j = np.floor(v).astype(int), np.floor(u).astype(int); r_ = np.random.default_rng(5).uniform(-.05, .05, (211, 197))
    return np.array(mau) * (1 + (L_[i % L_.shape[0], j % L_.shape[1]] - 1) * k + r_[(i // 21) % 211, (j // 36) % 197] + .03 * np.round(n1 * 1.4) / 1.4 + .016 * np.round(n2))[..., None]


def day(P_, r):                                                                        # khoảng cách tới đường gấp khúc
    d = np.full((H_, W_), 1e9, np.float32)
    for a, b in zip(P_, P_[1:]):
        vx, vz = b[0] - a[0], b[1] - a[1]; t = np.clip(((XX - a[0]) * vx + (ZZ - a[1]) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(XX - a[0] - vx * t, ZZ - a[1] - vz * t))
    return d - r


LT = [(-12., CZ), (-18.6, CZ), (-22.0, 6.4), (-22.0, 14.6), (-24.8, 17.6), (-32.4, 17.6)]; LD = [(12., CZ), (20.4, CZ), (28.4, 6.6), (28.4, 10)]
d_lat = np.minimum(np.minimum(np.where((ZZ < 26.6) & (ZZ > -40), np.abs(XX) - 3.3, 9.), 26.5 - ZZ), np.minimum(day(LT, 2.0), day(LD, 2.0))); m_lat = d_lat + .14 * n2 * (np.abs(d_lat) < .5) < 0
da_ = lat_so2(xx, yy, (222., 200, 166)); san[m_lat] = da_[m_lat]; s_ = m_lat & (d_lat > -.55); san[s_] = np.array((236., 216, 182)) * (1 + .03 * np.round(n2[s_]))[:, None]
s_ = m_lat & (d_lat > -.64) & (d_lat < -.55); san[s_] *= .78; s_ = m_lat & (d_lat > -.07); san[s_] *= .84
cat_ = np.clip((N(5, 2) * .6 + N(1.5, 2) * .3 - .95) * 2, 0, 1) * m_lat; san = san * (1 - cat_[..., None] * .72) + np.array((224., 183, 118)) * k_[..., None] * cat_[..., None] * .72            # cát phủ lên đá
s_ = ~m_lat & (d_lat < .5); san[s_] *= (.86 + .14 * np.clip(d_lat[s_] / .5, 0, 1))[:, None]
VC = np.zeros((H_, W_), bool)                                                          # bóng sát chân tường, chân đài
for a, b, c_, d in ((-41, -6.4, -22.4, -19.6), (6.4, 41, -22.4, -19.6), (-40.6, -38, -22, 26), (38, 40.6, -22, 26), (-41, -5.8, 24, 26.4), (5.8, 41, 24, 26.4), (-34, -25, 10.6, 15.0)): VC |= (XX > a) & (XX < b) & (ZZ > c_) & (ZZ < d)
VC |= A8 < AP + DOC_RA; san *= (1 - .34 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]


def go_doc(x, z, xc, zc, g): c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); return (x - xc) * c_ - (z - zc) * s_, (x - xc) * s_ + (z - zc) * c_


KD = [(-27., -10.4, 27), (27., -10.4, -27)]
for xc, zc, g in KD: u, w = go_doc(XX, ZZ, xc, zc, g); d_ = np.maximum(np.abs(u) - 8.8, np.abs(w) - 4.6); san *= (1 - .36 * np.exp(-np.clip(d_, 0, 9) / .7))[..., None]
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
HAT = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((196, 150, 92), (248, 220, 164), (170, 122, 78)) for w, h in ((2, 1), (3, 2), (2, 2))]; LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((244, 190, 50), (222, 150, 30), (252, 214, 96)) for w, h in ((3, 2), (2, 3), (2, 2))]
CAY = (28.4, 11.4); BK = 2.5


def rai(n, f, H=HAT):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8: nen.paste(H[rng.integers(9)], (X, Y))


rai(2600, lambda: (rng.uniform(-60, 60), rng.uniform(-50, 50))); rai(260, lambda: (CAY[0] - 1.5 + rng.normal(0, 4), CAY[1] + 2 + rng.normal(0, 2.6)), LAV); rai(90, lambda: (rng.uniform(-36, 36), rng.uniform(16, 32)), LAV)
nen.save(OUT + 'nen.png')

# ======================== võ đài ========================
q_ = round(AP * K8 / U) + 2; Sz = 2 * q_; u_, v_ = np.meshgrid(np.arange(Sz) - q_ + .5, np.arange(Sz) - q_ + .5); a8n = np.max([u_ * math.cos(math.radians(45 * i)) + v_ * math.sin(math.radians(45 * i)) for i in range(8)], 0) * U; r8 = np.hypot(u_, v_) * U; g8 = np.arctan2(v_, u_)
r_ = np.random.default_rng(6); nz = np.kron(r_.standard_normal((Sz // 2 + 1, Sz // 2 + 1)), np.ones((2, 2)))[:Sz, :Sz]; nz2 = np.kron(nd.gaussian_filter(r_.standard_normal((Sz // 4 + 1, Sz // 4 + 1)), 5), np.ones((4, 4)))[:Sz, :Sz]; nz2 /= nz2.std()
cung_ = np.floor((g8 % (2 * math.pi)) / (math.pi / 4) + .5).astype(int) % 8; vong_ = np.floor(a8n / 1.9).astype(int)                                       # phiến đá xếp theo tám cạnh
ngang_ = -u_ * U * np.sin(cung_ * math.pi / 4) + v_ * U * np.cos(cung_ * math.pi / 4); o_ = np.floor(ngang_ / 2.1 + .5 * (vong_ % 2)).astype(int); ph = r_.uniform(-.045, .045, (8, 12, 40))[cung_, np.clip(vong_, 0, 11), o_ % 40]
mach = (np.abs((a8n % 1.9) - .95) > .915) | (np.abs(((ngang_ / 2.1 + .5 * (vong_ % 2)) % 1) - .5) > .483); mat8 = np.array((228., 204, 164)) * (1 + ph + .013 * nz + .022 * np.round(nz2 * 1.4) / 1.4)[..., None]; mat8[mach] *= .84
_m = np.array(a8_('mat_troi').convert('RGB')).astype(float); cx_, cy_ = 300, 260; T_ = 1.02                                                              # khảm mặt trời: chỉ lấy tia, phủ lên phiến đá
ix, iy = np.round(cx_ + u_ / T_).astype(int), np.round(cy_ + v_ / T_).astype(int); ok = (ix >= 0) & (ix < 512) & (iy >= 0) & (iy < 512); mt = np.zeros((Sz, Sz, 3)); mt[ok] = _m[iy[ok], ix[ok]]
tia = ((mt[..., 0] - mt[..., 2]) > 64) & ok & (r8 < 9.2); tia = nd.binary_closing(tia, iterations=2) & (r8 < 9.2); lb, _q = nd.label(tia); tia = np.isin(lb, np.where(np.bincount(lb.ravel()) > 260)[0][1:]); Lt = lum(mt)
nhan = np.clip((mt[..., 0] - 150) / 60, 0, 1) * np.clip((mt[..., 1] - 110) / 50, 0, 1); mau_t = np.array((212., 92, 56)) * (.72 + .42 * np.clip(Lt / 105, .3, 1.3))[..., None]; mau_t = mau_t * (1 - nhan[..., None]) + np.array((240., 180, 84)) * nhan[..., None]
mat8[tia] = (mau_t * .86 + mat8 * .14)[tia]; mat8[tia & mach] *= .94
R0 = 73 * T_ * U; s_ = r8 < R0 + .1; mat8[s_] = (np.array((240., 190, 88)) * (1 + .5 * ph + .014 * nz + .03 * np.round(nz2 * 1.4) / 1.4)[..., None])[s_]                           # đĩa giữa: vàng phẳng, vành khắc
for a, b, c_ in ((R0 - .12, R0 + .14, (176, 72, 44)), (R0 - .62, R0 - .5, (206, 132, 56)), (1.5, 1.62, (206, 132, 56))): mat8[(r8 > a) & (r8 < b)] = c_
s_ = (r8 > 1.62) & (r8 < R0 - .62) & (np.abs(((g8 * 8 / math.pi) % 1) - .5) > .5 - .16 * (R0 - r8) / R0); mat8[s_] = (222, 150, 62)
for a, b, k in ((AP - .55, AP, 1.06), (AP - .64, AP - .55, .74), (AP - 1.12, AP - 1.04, .82)): s_ = (a8n > a) & (a8n <= b); mat8[s_] *= k
s_ = (a8n > AP - 1.04) & (a8n < AP - .64); mat8[s_] = (np.array((206., 104, 66)) * (1 + .02 * nz)[..., None])[s_]; mat8[s_ & (np.abs((ngang_ % 1.0) - .5) < .2)] = (236, 178, 88)      # viền khảm đỏ vàng
MAT8 = Image.fromarray(np.dstack([mat8.clip(0, 255), np.full((Sz, Sz), 255.)]).astype(np.uint8))


def vo_dai():
    m = M(at); ax, ay = at.patch(MAT8); D8 = dinh8(AP)[::-1]; uv = lambda p: (ax + q_ + p[0] / U, ay + q_ + (p[1] - CZ) / U)
    for i in (0, 2, 4): q = [D8[0], D8[i + 1], D8[i + 2], D8[i + 3]]; _quad_dinh(m, [(p[0], CAO, p[1]) for p in q], [uv(p) for p in q], [(0, 1, 0)] * 4)
    h = CAO / NB; BM_, BT_ = gach(300, 14, (228, 204, 162), 14, 40, 3), gach(300, 7, (190, 156, 114), 7, 40, 8)
    for i in range(8):                                                                  # mặt thứ i nhìn theo hướng 45*i
        for j in range(NB):
            a1, a0 = AP + BAC_ * (NB - j), AP + BAC_ * (NB - j - 1); y0, y1 = h * j, h * (j + 1); s1, s0 = a1 * math.tan(math.pi / 8), a0 * math.tan(math.pi / 8); i0 = len(m.v); w = 2 * s1 / U
            _qa(m, lat2(BT_, w, 7), (-s1, y0, a1), (s1, y0, a1), (s1, y1, a1), (-s1, y1, a1), (0, 0, 1))
            tx, ty = at.patch(lat2(BM_, w, 14)); T = lambda s, d: (tx + min(w - .1, max(.1, (s + s1) / U)), ty + 1 + d * 12)
            _quad_dinh(m, [(-s1, y1, a1), (s1, y1, a1), (s0, y1, a0), (-s0, y1, a0)], [T(-s1, 1), T(s1, 1), T(s0, 0), T(-s0, 0)], [(0, 1, 0)] * 4)
            xoay_m(m, 90 - 45 * i, 0, CZ, i0)
    MH['vo_dai'] = m


vo_dai()

# ======================== tường thành ========================
HB, HD_, HN = 6.2, 4.6, 2.1
m = M(at); tuong_do(m, -41.6, -6.4, -19.6, -22.2, HB); tuong_do(m, 6.4, 41.6, -19.6, -22.2, HB); MH['tuong_bac'] = m
m = M(at); tuong_doc(m, -40.6, -38., 26.4, -22., HD_); tuong_doc(m, 38., 40.6, 26.4, -22., HD_); MH['tuong_ben'] = m
m = M(at); tuong_do(m, -41.6, -5.8, 26.4, 24.2, HN, 1.7, .55); tuong_do(m, 5.8, 41.6, 26.4, 24.2, HN, 1.7, .55); MH['tuong_nam'] = m


def cot_son(m, x, z, y0, y1, r=.24):
    hop6(m, x - r, x + r, y0 + .34, y1, z + r, z - r, SON); hop6(m, x - r - .14, x + r + .14, y0, y0 + .34, z + r + .14, z - r - .14, DKB, DKN)
    for y in (y0 + .8, y1 - .8): hop6(m, x - r - .05, x + r + .05, y, y + .16, z + r + .05, z - r - .05, VANG)


LUA_ = CO.crop((round(CO.width * .5) - 15, 76, round(CO.width * .5) + 15, 112)); _a = np.array(LUA_).astype(int); _a[~((_a[..., 0] > 190) & (_a[..., 1] > 110)), 3] = 0; LUA_ = Image.fromarray(_a.astype(np.uint8)); LUA_ = LUA_.crop(LUA_.getbbox())      # ngọn lửa vàng lấy từ cờ


def bien_lua(m, x, y, z, w=2.0, h=1.15):
    hop6(m, x - w / 2, x + w / 2, y, y + h, z + .12, z - .04, SON_T)
    for a in ((x - w / 2 - .08, x + w / 2 + .08, y - .08, y + .06), (x - w / 2 - .08, x + w / 2 + .08, y + h - .06, y + h + .08), (x - w / 2 - .08, x - w / 2 + .06, y, y + h), (x + w / 2 - .06, x + w / 2 + .08, y, y + h)): hop6(m, *a, z + (.18 if a[1] - a[0] > .5 else .165), z - .04, VANG)
    dun_khoi(m, LUA_, .08, x, y + .1, z + .2, (h - .2) / (LUA_.height * U * DOC))


def dau_noc(m, y, zc, x=0.): tien(m, [(.32, y), (.38, y + .22), (.2, y + .36), (.3, y + .62), (.34, y + .8), (.12, y + 1.1), (0, y + 1.5)], VANG, 10, 46, x, zc)


# ---- cổng lớn phía nam ----
m = M(at)
for e in (-1, 1):
    a, b = sorted((e * 3.0, e * 5.9)); hop6(m, a, b, 0, 4.3, 26.7, 23.9, GACH, DKB); hop6(m, a - .14, b + .14, 0, .6, 26.86, 23.74, DKT, DKB); hop6(m, a - .12, b + .12, 4.22, 4.52, 26.84, 23.76, DKB, DKN)
    for z in (26.95, 23.65): cot_son(m, e * 3.25, z, 0, 5.1, .26); cot_son(m, e * 5.65, z, 0, 5.1, .22)
    co_lua(m, e * 4.45, 4.0, 26.78, .33, .16, False)
for z in (26.95, 23.65):
    hop6(m, -6.3, 6.3, 5.0, 5.42, z + .24, z - .24, SON_N); hop6(m, -3.2, 3.2, 4.44, 4.66, z + .14, z - .14, SON_N)
    for x in (-2.2, 2.2): hop6(m, x - .1, x + .1, 4.66, 5.0, z + .1, z - .1, VANG)
    for e in (-1, 1): thanh(m, (e * 3.1, 3.9, z), (e * 2.0, 4.5, z), .16, .18, SON)
for x in (-6.0, -3.2, 0, 3.2, 6.0): hop6(m, x - .14, x + .14, 5.1, 5.4, 27.3, 23.3, SON_T)
bien_lua(m, 0, 4.5, 27.12, 2.5, .98); MH['cong_nam'] = m
m = M(at); YN = mai_lon(m, -7.9, 7.9, 25.3, 2.7, 5.5, 1.7, (2.4, 2.4), .8, kt=1.3); dau_noc(m, YN + .4, 25.3); MH['mai_cong_nam'] = m

# ---- lầu chào phía bắc: dưới là lối vòm, trên hai ghế ngang nhau ----
ZT, ZS, YL = -18.4, -23.8, 5.5; m = M(at)
for e in (-1, 1):
    a, b = sorted((e * 2.5, e * 6.6)); hop6(m, a, b, 0, YL - .2, ZT, ZS, GACH, DKB); a, b = sorted((e * 2.48, e * 6.74)); hop6(m, a, b, 0, .6, ZT + .16, ZS - .1, DKT, DKB)
    for dx, y in ((.95, 4.35), (.55, 3.95), (.25, 3.45)): x0, x1 = sorted((e * 2.5, e * (2.5 - dx))); hop6(m, x0, x1, y, 4.75, ZT, ZS, DKB, None, DKT)      # góc vòm
    for x in (2.75, 6.35): cot_son(m, e * x, ZT + .22, 0, YL - .1, .26)
    co_lua(m, e * 4.55, 4.9, ZT + .16, .40, .2, False)
hop6(m, -2.52, 2.52, 4.72, YL - .2, ZT + .02, ZS, GACH, DKB); hop6(m, -2.3, 2.3, 4.6, 4.78, ZT + .10, ZT - .1, VANG)
hop6(m, -7.0, 7.0, YL - .22, YL + .06, ZT + .75, ZS - .3, SON_N, VAN_S); hop6(m, -7.06, 7.06, YL - .3, YL - .2, ZT + .8, ZS - .3, VANG)
for x in np.arange(-6.4, 6.5, 1.6): hop6(m, x - .13, x + .13, YL - .56, YL - .28, ZT + .66, ZT, SON_T)
bien_lua(m, 0, YL - .98, ZT + .30, 1.7, .74); Y2 = YL + 3.7
for x in (-6.4, -2.7, 2.7, 6.4):
    for z in (ZT + .35, ZS + .3): cot_son(m, x, z, YL, Y2, .2)
for z in (ZT + .35, ZS + .3): hop6(m, -6.8, 6.8, Y2 - .1, Y2 + .3, z + .2, z - .2, SON_N); hop6(m, -6.5, 6.5, Y2 - .5, Y2 - .36, z + .1, z - .1, SON_T)
hop6(m, -6.4, 6.4, YL, Y2, ZS + .4, ZS + .2, SON_T)
for x in np.arange(-6, 6.1, 1.5): hop6(m, x - .06, x + .06, YL, Y2, ZS + .46, ZS + .38, VANG)
for a, b in ((-6.3, -2.8), (-2.6, 2.6), (2.8, 6.3)):                                                      # lan can trước
    z = ZT + .46; hop6(m, a, b, YL + .86, YL + .98, z + .1, z - .1, SON_N); hop6(m, a, b, YL + .16, YL + .26, z + .08, z - .08, SON_N)
    for x in np.arange(a + .2, b, .42): hop6(m, x - .05, x + .05, YL, YL + .88, z + .05, z - .05, SON)
for e in (-1, 1):
    z0, z1 = ZT + .4, ZS + .4; x = e * 6.55; hop6(m, x - .08, x + .08, YL + .86, YL + .98, z0, z1, SON_N)
    for z in np.arange(z1 + .2, z0, .5): hop6(m, x - .05, x + .05, YL, YL + .88, z + .05, z - .05, SON)
hop6(m, -2.3, 2.3, YL + .04, YL + .1, ZT - .5, ZS + 1.0, toi(VAI, (.9, .9, .9)).rotate(90, expand=True))                                                                  # thảm
for x in (-1.25, 1.25):                                                                                    # hai ghế y hệt nhau
    z = -21.0; hop6(m, x - .6, x + .6, YL + .06, YL + .66, z + .5, z - .5, SON_T); hop6(m, x - .66, x + .66, YL + .66, YL + .8, z + .58, z - .56, VANG, SON); hop6(m, x - .6, x + .6, YL + .8, YL + 2.1, z - .4, z - .58, SON_T); hop6(m, x - .68, x + .68, YL + 2.06, YL + 2.24, z - .36, z - .62, VANG); dun_khoi(m, LUA_, .06, x, YL + 1.05, z - .34, .5)
    for e in (-1, 1): hop6(m, x + e * .6 - .08, x + e * .6 + .08, YL + .8, YL + 1.24, z + .5, z - .4, SON); hop6(m, x + e * .6 - .11, x + e * .6 + .11, YL + 1.24, YL + 1.34, z + .56, z - .4, VANG)
for a, b in ((-6.2, -2.9), (-2.5, 2.5), (2.9, 6.2)):                                                      # diềm vải dưới xà
    i0 = len(m.v); w = b - a; t = lat2(DIEM, w / U / .8, DIEM.height); hh = DIEM.height * U * DOC * .62; _qa(m, t, (a, Y2 - .45 - hh, ZT + .42), (b, Y2 - .45 - hh, ZT + .42), (b, Y2 - .45, ZT + .42), (a, Y2 - .45, ZT + .42), (0, 0, 1)); vai_rung(m, i0, lambda p: .10 * max(0, Y2 - .45 - p[1]) / hh)
MH['lau'] = m; m = M(at); YN = mai_lon(m, -8.6, 8.6, (ZT + ZS) / 2, 4.1, Y2 + .5, 3.0, (3.0, 3.0), 1.05, kt=1.35); dau_noc(m, YN + .4, (ZT + ZS) / 2); MH['mai_lau'] = m

# ======================== khán đài ========================
BKD = gach(420, 30, (204., 172, 128), 15, 42, 4); TKD = gach(420, 40, (228., 204, 162), 20, 46, 6); KW = 8.4


def bac_kd(i): return .5 + .5 * i                                                                          # cao độ bậc thứ i


m = M(at)
for i, (z0, z1) in enumerate(((4.4, 3.05), (3.05, 1.7), (1.7, .35), (.35, -4.4))): hop6(m, -KW, KW, 0, bac_kd(i) - .12, z0 - .04, z1 - .2, BKD, TKD); hop6(m, -KW - .04, KW + .04, bac_kd(i) - .12, bac_kd(i), z0 + .04, z1 - .02, DKN, TKD)
for e in (-1, 1):
    x0, x1 = sorted((e * KW, e * (KW + .7)))
    for i, (z0, z1) in enumerate(((4.7, 2.4), (2.4, .2), (.2, -4.7))): hop6(m, x0, x1, 0, .95 + 1.0 * i, z0, z1, GACH, DKB); hop6(m, x0 - .06, x1 + .06, .95 + i, 1.1 + i, z0 + .06, z1 - .06, DKB, DKN)
hop6(m, -KW - .7, KW + .7, 0, 3.3, -4.4, -4.9, GACH, DKB); YB = bac_kd(3)
hop6(m, -KW + .3, KW - .3, YB + .42, YB + .54, -3.0, -3.7, GO_X, VAN_S)
for x in np.arange(-7.6, 7.7, 1.9): hop6(m, x - .1, x + .1, YB, YB + .42, -3.1, -3.6, GO_S)               # ghế dài trong cùng
PX = np.linspace(-KW + .25, KW - .25, 6); YF, YK = 4.9, 6.1
for x in PX: cot_son(m, x, .1, YB, YF, .15); cot_son(m, x, -4.2, YB, YK, .15); thanh(m, (x, YF + .02, .15), (x, YK + .02, -4.25), .12, .14, SON)
hop6(m, -KW - .1, KW + .1, YF - .1, YF + .08, .2, 0, SON_N); hop6(m, -KW - .1, KW + .1, YK - .1, YK + .08, -4.1, -4.3, SON_N)
for x in PX: tien(m, [(.14, YF + .1), (.19, YF + .24), (.08, YF + .4), (.13, YF + .56), (0, YF + .86)], VANG, 7, 40, x, .28)
MH['khan_dai'] = m; m = M(at)
C_, R_ = 41, 7; xs = np.linspace(-KW - .5, KW + .5, C_); P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); tex = lat2(VAI, (2 * KW + 1) / U, 42); tex = Image.fromarray(np.concatenate([np.array(ImageOps.flip(tex)), np.array(tex)], 0)); DV = (PX[1] - PX[0])
for r in range(R_):                                                                                          # mái vải võng giữa hai cột
    t = r / (R_ - 1); vo = np.abs(np.sin(math.pi * (xs - PX[0]) / DV)); P_[r, :, 0] = xs; P_[r, :, 1] = YF + .16 + (YK - YF) * t - (.10 + .30 * math.sin(math.pi * t)) * vo + .14 * (1 - vo); P_[r, :, 2] = .5 - 5.0 * t; uv[r, :, 0] = (xs - xs[0]) / U; uv[r, :, 1] = 83 - 82 * t
i0 = len(m.v); luoi(m, P_, tex, uv); e_ = P_[0]; hh = DIEM.height * U * DOC * .55
for j, (a, b) in enumerate(zip(e_, e_[1:])): _qa(m, DIEM.crop((27 * (j % 2), 0, 27 * (j % 2) + 27, DIEM.height)), a - (0, hh, -.02), b - (0, hh, -.02), b + (0, .04, .02), a + (0, .04, .02), (0, 0, 1))
for s_, c0 in ((-1, 0), (1, -1)):
    a, b = P_[0, c0], P_[-1, c0]; q = (a, b) if s_ > 0 else (b, a); _qa(m, lat2(DIEM, 5.2 / U, DIEM.height), q[0] - (0, hh, 0), q[1] - (0, hh, 0), q[1] + (0, .04, 0), q[0] + (0, .04, 0), (s_, 0, 0))
vai_rung(m, i0, lambda p: .06 + .10 * max(0, min(1, (p[2] + 4.5) / 5))); MH['mai_khan_dai'] = m

# ======================== hầm cửa sắt ========================
m = M(at); XH0, XH1, ZH0, ZH1, HH_ = -34.2, -25.0, 10.6, 15.0, 3.7
hop6(m, XH0, XH1, 0, HH_, ZH1, ZH0, GACH, DAT_S); hop6(m, XH0 - .12, XH1 + .12, 0, .5, ZH1 + .14, ZH0 - .1, DKT, DKB); hop6(m, XH0 - .14, XH1 + .14, HH_ - .3, HH_ - .04, ZH1 + .16, ZH0 - .14, DKB)
for a in ((XH0 - .14, XH1 + .14, ZH1 + .16, ZH1 - .4), (XH0 - .14, XH1 + .14, ZH0 + .4, ZH0 - .14), (XH0 - .14, XH0 + .4, ZH1 - .4, ZH0 + .4), (XH1 - .4, XH1 + .14, ZH1 - .4, ZH0 + .4)): hop6(m, a[0], a[1], HH_, HH_ + .42, a[2], a[3], DKB, DKN)
CS7 = a8_('cua_sat').crop((9, 0, 87, 92)); _a = np.array(CS7).astype(float); _b = (np.ptp(_a[..., :3], axis=2) < 40) & (lum(_a) > 60); _L = lum(_a)[..., None] / 150
_a[..., :3] = np.where((_b & ((np.abs(np.arange(78) - 39) > 25)[None, :] | (np.arange(92)[:, None] < 26)))[..., None], np.array((228., 196, 150)) * _L, _a[..., :3]); CS7 = Image.fromarray(_a.clip(0, 255).astype(np.uint8))      # viền vòm đổi sang đá kem
tl = .76; w, h = 78 * U * tl / 2, 92 * U * DOC * tl; x = -31.6; _qa(m, CS7, (x - w, .04, ZH1 + .2), (x + w, .04, ZH1 + .2), (x + w, .04 + h, ZH1 + .2), (x - w, .04 + h, ZH1 + .2), (0, 0, 1)); hop6(m, x - w - .1, x + w + .1, 0, .12, ZH1 + .7, ZH1 + .1, DKB, DKN)
for e in (-1, 1): hop6(m, x + e * w - .1, x + e * w + .1, 0, h, ZH1 + .24, ZH1, DKB)
KV = a8_('khac_vach').crop((8, 6, 152, 90)); tl = .60; w, h = 144 * U * tl / 2, 84 * U * DOC * tl; x = -27.4; _qa(m, KV, (x - w, .66, ZH1 + .16), (x + w, .66, ZH1 + .16), (x + w, .66 + h, ZH1 + .16), (x - w, .66 + h, ZH1 + .16), (0, 0, 1))      # vách khắc vạch từng trận
for a in ((x - w - .14, x + w + .14, .54, .68), (x - w - .14, x + w + .14, .64 + h, .8 + h), (x - w - .14, x - w + .02, .54, .8 + h), (x + w - .02, x + w + .14, .54, .8 + h)): hop6(m, *a, ZH1 + .24, ZH1, DKB, DKN)
MH['ham'] = m; m = M(at)                                                                                      # đoạn xích bỏ dưới đất
D = cong_muot([(-29.6, 15.9), (-29.0, 16.4), (-28.2, 16.2), (-27.4, 16.7), (-26.6, 16.3), (-26.2, 15.8)], .21)
for i, (p, q) in enumerate(zip(D, D[1:])):
    i0 = len(m.v); w_, h_ = (.13, .035) if i % 2 else (.05, .10); hop6(m, -.13, .13, .01, .02 + h_, w_ / 2 + .02, -w_ / 2 - .02, CHI_S if i % 2 else CHI); xoay_m(m, -math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, i0)
MH['xich'] = m

# ======================== đồ đạc ========================
def dia(m, r, y, tex, n=16):                                                             # mặt tròn phẳng, vân trải thẳng nên không có đường nối
    w = round(2 * r / U) + 2; ax, ay = at.patch(lat2(tex, w, w)); q = [(r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n)) for i in range(n)]; uv = lambda p: (ax + w / 2 + p[0] / U, ay + w / 2 + p[1] / U)
    for i in range(0, n - 2, 2): t = [q[0], q[i + 1], q[i + 2], q[(i + 3) % n]]; _quad_dinh(m, [(p[0], y, p[1]) for p in t], [uv(p) for p in t], [(0, 1, 0)] * 4)


chau_lua('chau_dai', .62); chau_lua('chau_cong', 1.0); cot_co_lua('cot_co', 5.8, .42)
m = M(at); tien(m, [(BK + .3, 0), (BK + .3, .5), (BK + .36, .54), (BK + .36, .7), (BK - .12, .72), (BK - .16, .5)], gach(160, 40, (232, 206, 166), 13, 32, 3), 24, 158); dia(m, BK - .1, .54, DAT_T); MH['bon_cay'] = m
m = M(at); _d = np.array(phang((176, 48, 42))).astype(float)                                                 # trống trận trên giá
for r0, r1 in ((6, 12), (50, 56)): _d[r0:r1, ::8] = (232, 190, 96, 255); _d[r0:r1, 1::8] = (232, 190, 96, 255)
DO_T = Image.fromarray(_d.astype(np.uint8)); tien(m, [(.86, -.72), (1.0, -.4), (1.05, 0), (1.0, .4), (.86, .72)], DO_T, 22, 127); tien(m, [(.90, .60), (.92, .74), (.84, .76)], VANG, 22, 46); tien(m, [(.86, .75), (.5, .78), (0, .785)], phang((240, 220, 180)), 22, 127); tien(m, [(.84, -.76), (.92, -.74), (.90, -.60)], VANG, 22, 46)
m.v = [np.array((p[1] * 1.15, 1.98 - p[0] * 1.15, p[2] * 1.15)) for p in m.v]; m.n = [(n[1], -n[0], n[2]) for n in m.n]
for x in (-.7, .7):
    for z in (-1, 1): thanh(m, (x, 0, z * 1.08), (x, 2.8, z * 1.24), .17, .17, SON); hop6(m, x - .11, x + .11, 2.78, 2.94, z * 1.24 + .11, z * 1.24 - .11, VANG)
    hop6(m, x - .08, x + .08, .66, .82, 1.1, -1.1, SON_N)
for z in (-1.1, 1.1): hop6(m, -.95, .95, .2, .34, z + .08, z - .08, SON_N)
xoay_m(m, -28); MH['trong'] = m


def tach(k):                                                                              # tách từng món trong một ảnh, trái sang phải
    d = a8_(k); lb, _ = nd.label(nd.binary_dilation(np.array(d)[..., 3] > 0, iterations=1)); o = sorted((o for o in nd.find_objects(lb) if o[0].stop - o[0].start > 40), key=lambda o: o[1].start)
    return [(lambda t: t.crop(t.getbbox()))(d.crop((q[1].start, q[0].start, q[1].stop, q[0].stop))) for q in o]


DAO_, BIA = tach('dai_dao'), tach('bia_tieu'); print('dao', [t.size for t in DAO_], 'bia', [t.size for t in BIA])
m = M(at)                                                                                                       # giá đại đao
for e in (-1, 1): hop6(m, e * 1.75 - .11, e * 1.75 + .11, 0, 2.3, .11, -.11, SON); hop6(m, e * 1.75 - .14, e * 1.75 + .14, 0, .14, .66, -.66, SON_T); hop6(m, e * 1.75 - .15, e * 1.75 + .15, 2.3, 2.44, .15, -.15, VANG)
for y in (.62, 1.86): hop6(m, -1.85, 1.85, y, y + .15, .07, -.07, SON_N)
hop6(m, -1.7, 1.7, .10, .22, .5, .1, GO_X, VAN_S)
for i, t in enumerate(DAO_): i0 = len(m.v); dun_khoi(m, t, .07, 0, 0, 0, .56); x = -1.2 + .8 * i; m.v[i0:] = [np.array((p[0] + x, .24 + p[1], .42 - .10 * p[1] + p[2])) for p in m.v[i0:]]
MH['gia_dao'] = m
for k, i in (('bia_a', 1), ('bia_b', 2), ('bia_c', 0)):                                                            # bia rơm tập phi tiêu
    m = M(at)
    for e in (-1, 1): thanh(m, (e * .75, 0, .06), (e * .42, 2.9, -.2), .12, .12, GO_S)
    thanh(m, (0, 0, -1.0), (0, 2.6, -.26), .11, .11, GO_S); hop6(m, -.72, .72, .62, .74, .06, -.08, GO_X); dun_khoi(m, BIA[i], .24, 0, .82, .22, .62, sau=True); MH[k] = m
m = M(at)                                                                                                       # cọc gỗ tập chém
tien(m, [(.24, 0), (.26, 1.2), (.30, 2.2), (.26, 2.6), (.12, 2.72), (0, 2.74)], VAN_D, 10, 60); tien(m, [(.62, 0), (.56, .16), (.26, .2)], DAT_T, 12, 90)
for y in (1.0, 1.7): tien(m, [(.33, y), (.34, y + .22)], DAY, 10, 100)
for a, y in ((-.9, 1.5), (.75, 1.9), (0, 1.15)): thanh(m, (0, y, 0), (math.sin(a) * .95, y + .08, math.cos(a) * .95), .12, .12, GO_X)
MH['coc_tap'] = m
m = M(at); hop6(m, -1.3, 1.3, .62, .78, .4, -.4, GO_X, VAN_S)
for s in (-1, 1): hop6(m, s * 1.0 - .11, s * 1.0 + .11, 0, .62, .32, -.32, GO_S)
MH['ghe'] = m
khoi('vo_to', VO_N_[0], 16, 4, .78); khoi('vo_chong', VO_N_[1], 14, 4, .72); khoi('xo', VO_N_[2], 14, 4, .60)
khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3); khoi('da_do', CAYN[5], 10, 4, 1.35); khoi('da_do_n', CAYN[7], 8, 3, 1.3)
nha_dat('nha_a', 10.6, 6, 4.9, 'du', (2.2, 5.2, 4.4, 3.4), gian=True); nha_dat('nha_b', 6.8, 6, 6.4, 'cua', None, (.94, .9, .92)); nha_dat('nha_c', 8.4, 5.6, 5.2, 'du', (-1.6, 4.4, 4.2, 3.8), (1.08, 1.04, .98)); nha_dat('nha_d', 5.4, 5.4, 7.6, 'so', None, (1.0, .86, .8), True)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_dau_truong_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
