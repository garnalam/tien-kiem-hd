"""Bản đồ Hỏa 03 - Xích Thành: Chợ Sa Mạc (ảnh chốt gen_ai/ban_do/hoa/y_tuong/cho_sa_mac_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hoa/cho_sa_mac/ban_phac_bo_cuc.png). Đồ nghề: tools/hoa_chung.py, tools/hoa_do.py.
   py -X utf8 tools/hoa_cho_sa_mac.py <thu-muc-project>   ->  canh/hoa/cho_sa_mac/
   Chợ sát tường thành ngày thường: đường đoàn buôn từ cổng tây sang phố đông, bảy sạp, sân lạc đà.
   22/12/2026 anh bảo bỏ bục đá tròn giữa đường và cả hai tấm thảm trải đất trước sạp thảm."""
from hoa_chung import *
import moc_chung, hoa_do
from ban_do import _qa, _quad_dinh
from hoa_do import *

OUT = G + '/canh/hoa/cho_sa_mac/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/cho_sa_mac/'
AI10 = G + '/gen_ai/ban_do/hoa/cho_sa_mac/ai/'; aa = lambda k: Image.open(AI10 + k + '.png').convert('RGBA')
rng = np.random.default_rng(803); moc_chung.rng = rng
W0, D0 = 136., 124.; CAO = .6
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
CGX, DZ = -9., 4.8                                                                          # cổng bắc; nửa bề rộng đường đoàn buôn
SAP = dict(tham=(1.6, -14.4, 4.0), gia_vi=(12.4, -14.4, 3.5), den=(23.0, -14.4, 3.5), dao=(33.4, -14.4, 3.5), lua=(-5.6, 14.4, 3.6), dua=(9.4, 14.4, 3.6), nuoc=(25.4, 14.4, 4.3))      # tâm x, z, nửa rộng
MANG = [(-36.8, -29.8, -9.6, -7.8), (-25.6, -18.4, 7.2, 9.0)]                                # máng nước: x0, x1, z0, z1

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_))
n0, n1, n2 = N(16, 8), N(6), N(2); AZ = np.abs(ZZ)
k_ = 1 + .030 * np.round(n0 * 1.5) / 1.5 + .024 * np.round(n1 * 1.5) / 1.5 + .016 * np.round(n2); CATV = np.array((228., 188, 124)); KEM = np.array((240., 212, 170))
san = CATV * k_[..., None]
s_ = ZZ < -23; gs = np.sin((ZZ * 1.0 + XX * .22 + n0 * 1.5 + n1 * .5) * 4.2); san[s_] *= (1 + .035 * np.round(gs * 1.5) / 1.5)[..., None][s_]                     # gợn cát ngoài thành
_s = Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/san_do.png').convert('RGB').crop((2, 2, 254, 254)).resize((132, 132), Image.LANCZOS); _q = lum(np.array(_s).astype(float)); L_ = np.block([[_q, _q[:, ::-1]], [_q[::-1].T, _q.T]]); L_ = np.clip(L_ / np.percentile(L_, 60), .56, 1.16); L_ = 1 + (L_ - 1) * .42
da_ = np.array((222., 158, 112)) * (L_[yy % 264, xx % 264] + .034 * np.round(n1 * 1.4) / 1.4 + .030 * np.round(n0 * 1.3) / 1.3 + .014 * np.round(n2))[..., None]                       # nền chợ
_s = aa('san_cho').convert('RGB').resize((180, 180), Image.LANCZOS); _q = lum(np.array(_s).astype(float)); _q = np.concatenate([_q, _q[:, ::-1]], 1); _q = np.concatenate([_q, _q[::-1]], 0); K_ = np.clip(_q / np.percentile(_q, 60), .6, 1.14); K_ = 1 + (K_ - 1) * .40
du_ = np.array((234., 186, 138)) * (K_[yy % 360, xx % 360] + .030 * np.round(n1 * 1.4) / 1.4 + .026 * np.round(n0 * 1.3) / 1.3 + .012 * np.round(n2))[..., None]                       # đường đoàn buôn
trong = (XX > -43) & (ZZ > -22); san[trong] = da_[trong]
duong = (AZ < DZ) | ((np.abs(XX - CGX) < 3.4) & (ZZ < -DZ)); s_ = duong & ((ZZ > -26.5 - .8 * n1) | (AZ < DZ)); mo = np.clip((-43 - XX) / 9 + .35 * n1, 0, 1); mo = np.where(AZ < DZ, mo, np.clip((-22.5 - ZZ) / 5 + .3 * n1, 0, 1)); san[s_] = (du_ * (1 - mo[..., None]) + san * mo[..., None])[s_] if s_.any() else 0
for t_, b_, s_ in ((XX, np.abs(AZ - DZ), (np.abs(AZ - DZ) < .27) & (XX > -43) & ~((ZZ < 0) & (np.abs(XX - CGX) < 3.1))), (ZZ, np.abs(np.abs(XX - CGX) - 3.4), (np.abs(np.abs(XX - CGX) - 3.4) < .27) & (ZZ < -DZ) & (ZZ > -22))):
    san[s_] = (KEM * (1 + .03 * np.round(n2 * 1.2) / 1.2)[..., None])[s_]; s2 = s_ & ((np.abs((t_ % 1.7) - .85) > .80) | (b_ > .235)); san[s2] *= .74
def san_cat(x0, x1, z0, z1):                                                               # sân cát: mép lấn vào đá không đều
    d = np.minimum(np.minimum(XX - x0, x1 - XX), np.minimum(ZZ - z0, z1 - ZZ)) + .55 * n1 + .28 * n2; a = np.clip(d / .9 + .4, 0, 1); a = np.round(a * 3) / 3; return a


yard = np.maximum(san_cat(-39.6, -14.6, -19.4, -5.7), san_cat(-39.6, -14.6, 5.7, 24)) * (~duong); san = san * (1 - yard[..., None]) + (np.array((226., 182, 116)) * (k_ + .02 * n2)[..., None]) * yard[..., None]
cat_ = np.clip((N(7, 2) * .6 + N(1.8, 2) * .3 - 1.05) * 1.7, 0, 1) * trong; cat_ = np.maximum(cat_, np.clip(1 - (XX + 39.5 + .6 * n1) / 4, 0, 1) * (AZ < DZ) * .8); san = san * (1 - cat_[..., None] * .55) + CATV * k_[..., None] * cat_[..., None] * .55
VC = np.zeros((H_, W_), bool)                                                               # bóng sát chân tường, sạp, máng
for a, b, c_, d in [(-43, CGX - 3.6, -22, -19.4), (CGX + 3.6, 43, -22, -19.4), (-43, -40, -22, -5.2), (-43, -40, 5.2, 27), (39.6, 52, -19, -5.6), (39.6, 52, 5.6, 26), (-43, 43, 25.6, 31)] + [(x - w + .2, x + w - .2, z + .6, z + 1.7) for x, z, w in SAP.values()] + MANG: VC |= (XX > a) & (XX < b) & (ZZ > c_) & (ZZ < d)
san *= (1 - .32 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]
for x, z, w in SAP.values(): s_ = (np.abs(XX - x) < w) & (ZZ > z - 2.3) & (ZZ < z + 1.7); san[s_] *= np.array((.80, .78, .80))                                    # nền trong sạp tối
for x0, x1, z0, z1 in MANG: s_ = ((XX - (x0 + x1) / 2) / 4.6) ** 2 + ((ZZ - (z0 + z1) / 2) / 1.9) ** 2 + .3 * n1 + .1 * n2 < 1; san[s_] *= np.array((.84, .82, .80))   # cát ướt quanh máng
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
HAT = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((196, 150, 92), (248, 220, 164), (170, 122, 78)) for w, h in ((2, 1), (3, 2), (2, 2))]; LAV = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((244, 190, 50), (222, 150, 30), (252, 214, 96)) for w, h in ((3, 2), (2, 3), (2, 2))]
ROM = [Image.new('RGBA', (w, h), m_ + (255,)) for m_ in ((226, 190, 92), (200, 158, 70), (246, 220, 134)) for w, h in ((5, 1), (4, 1), (1, 4))]


def rai(n, f, H=HAT):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8: nen.paste(H[rng.integers(9)], (X, Y))


rai(700, lambda: (rng.uniform(-60, 50), rng.uniform(-58, -23))); rai(420, lambda: (rng.uniform(-39, -15), rng.uniform(6, 24))); rai(300, lambda: (rng.uniform(-39, -15), rng.uniform(-19, -6))); rai(320, lambda: (rng.uniform(-39, 39), rng.uniform(-18, 24))); rai(300, lambda: (rng.uniform(-66, -43), rng.uniform(-30, 30)))
rai(170, lambda: (-29 + rng.normal(0, 4.4), 16 + rng.normal(0, 3)), ROM); rai(90, lambda: (-32 + rng.normal(0, 3), -12.6 + rng.normal(0, 1.4)), ROM); rai(60, lambda: (-5.6 + rng.normal(0, 2.4), 17.4 + rng.normal(0, .8)), ROM)
for cx, cz in ((-34, -16.6), (-24.6, -16.6), (37.4, -17)): rai(120, lambda: (cx + rng.normal(0, 2.6), cz + 1.6 + rng.normal(0, 1.4)), LAV)
rai(60, lambda: (rng.uniform(-14, 38), rng.uniform(18, 24)), LAV); nen.save(OUT + 'nen.png')

# ======================== tường, tháp canh, hai cổng mái ngói ========================
HB, HD_ = 4.3, 3.8
m = M(at); tuong_do(m, -38.4, CGX - 5.0, -19.4, -22., HB); tuong_do(m, CGX + 5.0, 43., -19.4, -22., HB); MH['tuong_bac'] = m
m = M(at); tuong_doc(m, -43., -40.4, -5.6, -17.6, HD_); tuong_doc(m, -43., -40.4, 27, 5.6, HD_); MH['tuong_tay'] = m
m = M(at); TX, TZ, TR, TH = -41.2, -20.4, 3.0, 8.2                                            # tháp canh góc tây bắc
hop6(m, TX - TR - .2, TX + TR + .2, 0, .7, TZ + TR + .2, TZ - TR - .2, DKT, DKB)
for a, b, r in ((0, 5.0, TR), (5.0, TH, TR - .22)): hop6(m, TX - r, TX + r, a, b, TZ + r, TZ - r, GACH, DKB)
hop6(m, TX - TR - .1, TX + TR + .1, 4.9, 5.2, TZ + TR + .1, TZ - TR - .1, DKB, DKN); hop6(m, TX - TR - .1, TX + TR + .1, TH - .1, TH + .24, TZ + TR + .1, TZ - TR - .1, DKB, DKN)
for i in range(4):                                                                          # răng thành bốn phía
    i0 = len(m.v)
    for c in (-2.3, -.78, .78, 2.3): hop6(m, c - .44, c + .44, TH + .2, TH + 1.1, TR - .02, TR - .5, GACH.crop((8, 0, 60, 40)), DKB); hop6(m, c - .5, c + .5, TH + 1.08, TH + 1.24, TR + .04, TR - .56, DKB, DKN)
    xoay_m(m, 90 * i, TX, TZ, i0)
hop6(m, TX - .5, TX + .5, 5.9, 7.2, TZ + TR - .2, TZ + TR - .3, DODEN); hop6(m, TX - .66, TX + .66, 5.76, 5.92, TZ + TR - .06, TZ + TR - .3, DKB, DKN); hop6(m, TX - .6, TX + .6, 7.2, 7.36, TZ + TR - .1, TZ + TR - .3, DKB, DKN)
for s in (-1, 1): hop6(m, TX + s * .56 - .08, TX + s * .56 + .08, 5.9, 7.2, TZ + TR - .12, TZ + TR - .3, DKB)
co_lua(m, TX, 4.7, TZ + TR + .08, .44); MH['thap'] = m


def cong_ngoi(k, xc, zc, q, bien=True):
    """cổng thành: hai trụ gạch, xà sơn, mái ngói; dựng ngang (đi theo z) rồi xoay q"""
    m = M(at)
    for e in (-1, 1):
        a, b = sorted((e * 3.6, e * 5.6)); hop6(m, a, b, 0, 4.0, 1.7, -1.7, GACH, DKB); hop6(m, a - .14, b + .14, 0, .6, 1.84, -1.84, DKT, DKB); hop6(m, a - .12, b + .12, 3.92, 4.2, 1.82, -1.82, DKB, DKN)
        for z in (1.95, -1.95): cot_son(m, e * 3.85, z, 0, 4.75, .22); cot_son(m, e * 5.35, z, 0, 4.75, .2)
    for z in (1.95, -1.95): hop6(m, -6.0, 6.0, 4.66, 5.0, z + .2, z - .2, SON_N); hop6(m, -3.5, 3.5, 4.12, 4.32, z + .12, z - .12, SON_N)
    for x in (-5.6, -2.8, 0, 2.8, 5.6): hop6(m, x - .13, x + .13, 4.76, 5.02, 2.4, -2.4, SON_T)
    if bien: bien_lua(m, 0, 3.98, 2.2, 2.3, .92)
    den_treo(m, -2.3, 4.12, 2.05, .34, .06, .05, DENG); den_treo(m, 2.3, 4.12, 2.05, .34, .06, .05, DENG); xoay_m(m, q, xc, zc); MH[k] = m
    m = M(at); YN = mai_lon(m, -7.1, 7.1, 0, 2.7, 5.1, 1.7, (2.2, 2.2), .75, kt=1.3); dau_noc(m, YN + .4, 0); xoay_m(m, q, xc, zc); MH['mai_' + k] = m


cong_ngoi('cong_bac', CGX, -20.7, 0); cong_ngoi('cong_tay', -41.6, 0, 90, False)
CC_ = toi(Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/canh_cua.png').convert('RGBA').crop((0, 30, 96, 114)), (1.04, .96, .9))
for i, (x, z, q, s) in enumerate(((CGX - 3.5, -22.6, 104, 0), (CGX + 3.5, -22.6, 76, 1), (-43.5, -3.5, 14, 0), (-43.5, 3.5, -14, 1))):                               # cánh cổng gỗ mở ra ngoài
    m = M(at); dun_khoi(m, ImageOps.mirror(CC_) if s else CC_, .22, (1.92 if i < 2 else -1.92), .08, .11, .92, sau=True); xoay_m(m, q, x, z); MH[f'canh_cong{i}'] = m

# ======================== vải mái, khung sạp ========================
_v = np.array(Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/vai_kem.png').convert('RGBA').crop((0, 0, 256, 66))).astype(float); _L = lum(_v); _L = np.clip(_L / np.median(_L), .5, 1.6)
def vai_mau(c, g=.20): a = Image.fromarray(np.dstack([(np.array(c, float) * ((1 - g) + g * _L)[..., None]).clip(0, 255), np.full(_L.shape, 255.)]).astype(np.uint8)); return Image.fromarray(np.concatenate([np.array(a), np.array(a)[::-1]], 0)).crop((0, 0, 256, 118))
def diem_vai(nen_, chi, mep):                                                               # diềm răng cưa tròn, một đường chỉ
    d = np.zeros((14, 240, 4), np.uint8); x = np.arange(240); rc = 8 + np.round(4 * np.abs(np.sin(x * math.pi / 20))).astype(int)
    for r in range(14): d[r] = np.where((r < rc)[:, None], np.array((nen_ if r != 3 else chi) + (255,)), 0); d[r][r == rc - 1] = mep + (255,)
    return Image.fromarray(d)


THAM = aa('tham'); T1, T2 = (lambda a: [a.crop((0, 0, 116, 176)), a.crop((128, 0, 256, 176))])(THAM); T1, T2 = T1.crop(T1.getbbox()), T2.crop(T2.getbbox())
_h = T1.crop((round(T1.width * .22), round(T1.height * .30), round(T1.width * .78), round(T1.height * .70))); _a = np.array(_h).astype(int); _gd = (_a[..., 0] > 150) & (_a[..., 1] > 100) & (_a[..., 2] < 130); _a[~_gd] = 0; HOI = Image.fromarray(_a.astype(np.uint8)); HOI = HOI.crop(HOI.getbbox())    # hình thoi vàng của tấm thảm, thêu lên mái vải
def theu(tex, w, mau=None):                                                                 # trải vải đủ rộng rồi thêu hình thoi vàng ở giữa
    o = lat2(tex, round(w / U) + 2, tex.height); h = HOI.resize((58, 40), 0); a = np.array(h)
    if mau: a[..., :3] = np.array(mau)
    o.alpha_composite(Image.fromarray(a), (o.width // 2 - 29, o.height // 2 - 14)); return o


DO_V, KEM_V, CAM_V = vai_mau((186, 50, 46), .26), vai_mau((240, 218, 174)), vai_mau((236, 134, 52), .24)
VAI_ = {'do': (DO_V, diem_vai((166, 38, 38), (240, 190, 80), (120, 26, 30)), None), 'kem': (KEM_V, diem_vai((226, 200, 154), (188, 66, 52), (178, 142, 100)), (190, 62, 50)), 'cam': (CAM_V, diem_vai((220, 112, 38), (250, 214, 110), (170, 76, 24)), None)}
VONG = {'do': .20, 'kem': .26, 'cam': .22}


def khung_sap(k, w, mau, y0=5.05, y1=4.8):
    """khung sạp gỗ, gốc ở tâm: cột sau z = -2.2, cột trước z = 1.5; mái vải để lưới riêng cho dễ mờ khi người đi sau"""
    m = M(at); v, d, t = VAI_[mau]; mai_vai(m, -w - .15, w + .15, -2.35, y0, 1.65, y1, theu(v, 2 * w + .3, t), VONG[mau], 2, d, .72, .10); MH['mai_' + k] = m; m = M(at)
    for x in (-w, w):
        for z, y in ((-2.2, y0 - .1), (1.5, y1 - .1)): hop6(m, x - .13, x + .13, 0, y, z + .13, z - .13, GO_S); hop6(m, x - .22, x + .22, 0, .26, z + .22, z - .22, DKB); tien(m, [(.09, y), (.15, y + .16), (.06, y + .3), (0, y + .52)], VANG, 8, 40, x, z)
        hop6(m, x - .08, x + .08, y1 - .42, y1 - .28, 1.5, -2.2, GO_S)
    for z, y in ((-2.2, y0 - .42), (1.5, y1 - .42)): hop6(m, -w - .3, w + .3, y, y + .14, z + .08, z - .08, GO_X)
    return m


def quay(m, x0, x1, zt, zs, h, vai=None):
    """quầy gỗ, có thể phủ vải mặt trước"""
    hop6(m, x0, x1, h - .14, h, zt, zs, GO_X, VAN_S); hop6(m, x0 + .1, x1 - .1, .12, h - .14, zt - .12, zs + .1, VAN_N)
    for x in np.linspace(x0 + .1, x1 - .1, 4): hop6(m, x - .08, x + .08, 0, h - .12, zt - .05, zt - .2, GO_S)
    if vai: hop6(m, x0 + .5, x1 - .5, h - .74, h + .02, zt + .03, zt - .02, vai[0]); _qa(m, lat2(vai[1], (x1 - x0 - 1) / U, 14), (x0 + .5, h - 1.12, zt + .035), (x1 - .5, h - 1.12, zt + .035), (x1 - .5, h - .72, zt + .035), (x0 + .5, h - .72, zt + .035), (0, 0, 1))


SO_LE = [0]
def bay(m, im, x, y, z, tl, day=.12):                                                      # so le từng món 4 phân cho hai món chạm mép không nhấp nháy
    SO_LE[0] = (SO_LE[0] + 1) % 5; dun_khoi(m, im, day, x, y, z + day / 2 + .04 * SO_LE[0], tl, sau=True)


GV = tach(Image.open(G + '/gen_ai/ban_do/thuy/cho_noi/ai/gia_vi.png').convert('RGBA')); GV = [t for t in GV if t.width > 40]
TC_, DN, DG_, BL_, YN_, KN = (tach(aa(k)) for k in ('tham_cuon', 'dua_nho', 'dao_gam', 'bao_lua', 'yen', 'kien')); DD = tach(aa('do_dong'))
print('gia vi', [t.size for t in GV], 'tham', [t.size for t in TC_], 'dua', [t.size for t in DN], 'dong', [t.size for t in DD], 'dao', [t.size for t in DG_], 'lua', [t.size for t in BL_], 'yen', [t.size for t in YN_], 'kien', [t.size for t in KN])
KDO = (DO_V.crop((0, 0, 200, 40)), VAI_['do'][1])

# ---- sạp thảm: thảm treo vách sau, chồng thảm, cuộn thảm; người bán đứng trong ----
w = SAP['tham'][2]; m = khung_sap('sap_tham', w, 'do', 5.2, 4.95)
for x, t in ((-2.7, T2), (-.7, T1), (1.3, T2)): t_ = t.resize((round(t.width * .52), round(t.height * .52)), Image.LANCZOS); _a = np.array(t_); _a[..., 3] = np.where(_a[..., 3] > 120, 255, 0); dun_khoi(m, Image.fromarray(_a), .06, x, .8, -1.95, .95)
hop6(m, -w + .2, w - .2, 4.28, 4.42, -1.9, -2.02, GO_X); hop6(m, -w + .1, w - .1, 0, .22, 1.4, -2.1, GO_X, VAN_S)
bay(m, TC_[0], -2.9, .22, .7, .74, .18); bay(m, TC_[1], -1.1, .22, .3, .70, .18); bay(m, TC_[2], 2.95, .22, .5, .66, .16); bay(m, TC_[3], .75, .22, .95, .60, .16); MH['sap_tham'] = m
def nua(t, k): t = t.resize((round(t.width * k), round(t.height * k)), Image.LANCZOS); a = np.array(t); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return Image.fromarray(a)

# ---- sạp gia vị: quầy hai bậc phủ vải đỏ, sáu bát, cối đá ----
w = SAP['gia_vi'][2]; m = khung_sap('sap_gia_vi', w, 'kem'); quay(m, -w + .3, w - .3, 1.95, .75, .92, KDO); hop6(m, -w + .4, .9, .92, 1.26, 1.22, .72, GO_X, VAN_S)
for i, t in enumerate(GV[:6]): bac = i % 2; bay(m, t, -2.55 + .94 * (i // 2) * 1.12 + (.12 if bac else 0), 1.26 if bac else .92, 1.0 if bac else 1.62, .46, .16)
i0 = len(m.v); tien(m, [(.16, .92), (.26, .96), (.24, 1.04), (.40, 1.36), (.44, 1.42), (.34, 1.42), (.24, 1.2)], DKT, 14, 60, 1.75, 1.35); dia(m, .32, 1.32, phang((196, 92, 40)), 12, 1.75, 1.35); bay(m, GV[0], 2.75, .92, 1.5, .46, .16); MH['sap_gia_vi'] = m

# ---- sạp đèn đồng ----
w = SAP['den'][2]; m = khung_sap('sap_den', w, 'do'); quay(m, -w + .3, w - .3, 1.95, .75, .92, (vai_mau((36, 84, 96), .24), diem_vai((30, 70, 82), (240, 190, 80), (18, 44, 54))))
for x, z, i, tl in ((-2.6, 1.3, 1, .60), (-1.55, 1.6, 2, .52), (1.35, 1.45, 3, .56), (2.7, 1.45, 5, .60)): bay(m, DD[min(i, len(DD) - 1)], x, .92, z, tl, .14)
for x, t, tl in ((-2.5, DENG, .40), (-1.5, DD[4], .56), (1.5, DENG, .40), (2.5, DD[4], .56)): den_treo(m, x, 4.32, 1.55, tl, .12, .07, t)
dun_khoi(m, DD[1], .3, 3.05, 0, 2.3, .74, sau=True); MH['sap_den'] = m

# ---- sạp dao găm ----
w = SAP['dao'][2]; m = khung_sap('sap_dao', w, 'do'); quay(m, -w + .3, w - .3, 1.95, .75, .92, KDO)
for x, z, i, tl in ((-2.4, 1.35, 1, .60), (-.75, 1.6, 2, .50), (.85, 1.6, 2, .50), (2.4, 1.35, 3, .56)): bay(m, DG_[min(i, len(DG_) - 1)], x, .92, z, tl, .12)
MH['sap_dao'] = m

# ---- sạp lúa gạo: bao mở miệng xếp trước, quầy thấp có cân ----
w = SAP['lua'][2]; m = khung_sap('sap_lua', w, 'cam'); quay(m, -w + .3, w - .3, .95, .1, .80)
for x, z, i, tl in ((-3.0, 1.9, 0, .64), (-1.8, 2.15, 2, .64), (1.3, 2.15, 1, .64), (2.55, 1.9, 2, .64)): bay(m, BL_[min(i, len(BL_) - 1)], x, 0, z, tl, .18)
bay(m, BL_[-1], -2.5, .8, .5, .60, .16); bay(m, BL_[-1], 2.7, 0, -.9, .74, .2)
cx = 1.7; hop6(m, cx - .05, cx + .05, .8, 2.0, .55, .45, VANG); hop6(m, cx - .7, cx + .7, 1.94, 2.02, .54, .46, VANG); hop6(m, cx - .22, cx + .22, .8, .88, .7, .3, VANG)                 # cân đĩa đồng
for e in (-1, 1): hop6(m, cx + e * .62 - .015, cx + e * .62 + .015, 1.34, 1.94, .51, .48, CHI); tien(m, [(.10, 1.26), (.26, 1.30), (.28, 1.36), (0, 1.34)], VANG, 12, 40, cx + e * .62, .5)
MH['sap_lua'] = m

# ---- sạp dưa, nho: quầy, rèm nho ở mép mái ----
NHO = Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/nho.png').convert('RGBA').crop((2, 0, 254, 80)); NHO = toi(NHO, (1.06, 1.02, .96)); w = SAP['dua'][2]; m = khung_sap('sap_dua', w, 'cam', 5.2, 4.95); quay(m, -w + .3, w - .3, 1.95, .75, .86)
for x, z, i, tl in ((-2.5, 1.45, 1, .60), (-.95, 1.6, 0, .56), (.95, 1.6, 2, .56), (2.45, 1.45, 3, .60)): bay(m, DN[min(i, len(DN) - 1)], x, .86, z, tl, .14)
bay(m, DN[min(1, len(DN) - 1)], -3.1, 0, 2.7, .70, .18); MH['sap_dua'] = m; m = M(at)
for x0, x1, c in ((-w + .2, -w + 1.9, 6), (w - 1.9, w - .2, 150)): tl = .46; q_ = round((x1 - x0) / U / tl); t = NHO.crop((c, 0, min(252, c + q_), 80)); hh = 80 * U * DOC * tl; _qa(m, t, (x0, 4.58 - hh, 1.72), (x0 + t.width * U * tl, 4.58 - hh, 1.72), (x0 + t.width * U * tl, 4.58, 1.72), (x0, 4.58, 1.72), (0, 0, 1))
vai_rung(m, 0, lambda p: .08, 0); MH['rem_nho'] = m

# ---- sạp nước: ba vò lớn sau quầy phủ vải đỏ, bát uống nước ----
w = SAP['nuoc'][2]; m = khung_sap('sap_nuoc', w, 'kem', 5.2, 4.95); quay(m, -w + .3, w - .3, 1.95, .75, .92, KDO); hop6(m, -w + .3, w - .3, 0, .42, -.7, -1.9, GO_X, VAN_S)
BAT = tach(Image.open(G + '/gen_ai/ban_do/hoa/pho_da_do/ai/do_mi.png').convert('RGBA'))[-1]; BAT_ = BAT.crop((0, round(BAT.height * .55), BAT.width, BAT.height))
for x in (-2.8, -1.5, 2.9): bay(m, VO_N_[0], x, .42, -1.2, .78, .2)
for x, z in ((-3.1, 1.5), (-2.5, 1.7), (-1.9, 1.5), (2.4, 1.7), (3.0, 1.5)): bay(m, BAT_, x, .92, z, .40, .16)
bay(m, VO_N_[1], .3, .92, 1.4, .46, .2); MH['sap_nuoc'] = m

# ======================== bục đá, máng nước, sân lạc đà ========================
m = M(at)
for x0, x1, z0, z1 in MANG:
    for a in ((x0, x1, z1, z1 - .34), (x0, x1, z0 + .34, z0), (x0, x0 + .34, z1 - .34, z0 + .34), (x1 - .34, x1, z1 - .34, z0 + .34)): hop6(m, a[0], a[1], 0, .26, a[2], a[3], GKEM, DKB); hop6(m, a[0] - (.06 if a[1] - a[0] > 1 else 0), a[1] + (.06 if a[1] - a[0] > 1 else 0), .24, .38 if a[1] - a[0] > 1 else .36, a[2] + (.06 if a[1] - a[0] > 1 else 0), a[3] - (.06 if a[1] - a[0] > 1 else 0), DKN, DKN)
MH['mang'] = m


def anh_mang(tep, w, d):                                                                    # ảnh mặt nước hình chữ nhật cho nuoc_gieng.gdshader
    W, H = round(w / U), round(d / U); u, v = np.meshgrid(np.arange(W) + .5, np.arange(H) + .5); e = np.minimum(np.minimum(u, W - u), np.minimum(v, H - v)) * U; nong = np.clip(1 - e / .4, 0, 1); a = np.zeros((H, W, 4)); a[..., :3] = np.array((56., 138, 164)) * (1 - nong[..., None]) + np.array((112., 194, 198)) * nong[..., None]; a[..., 3] = (.42 + .52 * nong) * 255
    a[..., :3] *= (1 - .12 * np.exp(-e / .10))[..., None]; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + tep); return W * U, H * U


def rao(k, L, h=1.35, cot=4):                                                               # thanh buộc lạc đà
    m = M(at)
    for x in np.linspace(-L / 2 + .2, L / 2 - .2, cot): hop6(m, x - .12, x + .12, 0, h + .16, .12, -.12, GO_S); hop6(m, x - .15, x + .15, h + .16, h + .26, .15, -.15, VANG)
    ong(m, [(x, h, .02 * math.sin(x * 3)) for x in np.linspace(-L / 2 - .2, L / 2 + .2, 8)], [.10] * 8, GO_X, 7)
    for x in np.linspace(-L / 2 + 1.0, L / 2 - 1.0, 3): ong(m, [(x, h + .1, 0), (x + .02, h - .1, .13), (x, h - .5, .14), (x + .05, h - .72, .13)], [.035] * 4, DAY, 5)
    MH[k] = m


rao('rao_dai', 8.0); rao('rao_ngan', 5.6, 1.35, 3)
for k, im, R, tl in (('yen_1', YN_[0], .16, .74), ('yen_2', YN_[1], .16, .74)): khoi_do(k, im, R, tl)
for i, t in enumerate(KN): khoi_do(f'kien_{i}', t, .2, .74)
khoi('vo_to', VO_N_[0], 16, 4, .78); khoi('vo_chong', VO_N_[1], 14, 4, .72); khoi('xo', VO_N_[2], 14, 4, .60); khoi_do('bao_1', BL_[-1], .2, .74)

# ======================== đồ dùng chung, nhà, cồn cát ========================
cot_den('cot_den', 1); cot_den('cot_den_t', -1); cot_co_lua('cot_co', 5.6, .40); m = M(at)
for a in ((-1.1, 1.1, .85, .6), (-1.1, 1.1, -.6, -.85), (-1.1, -.85, .6, -.6), (.85, 1.1, .6, -.6)): hop6(m, a[0], a[1], 0, .52, a[2], a[3], GKEM, DKN)
hop6(m, -.86, .86, .1, .40, .62, -.62, DAT_T); MH['bon_vuong'] = m
khoi('co_kho', CAYN[1], 10, 4, 1.25, .3); khoi('co_kho_n', CAYN[2], 8, 3, 1.15, .3); khoi('da_do', CAYN[5], 10, 4, 1.35); khoi('da_do_n', CAYN[7], 8, 3, 1.3)
nha_dat('nha_a', 10.6, 6, 4.9, 'du', (2.2, 5.2, 4.4, 3.4), gian=True); nha_dat('nha_b', 6.8, 6, 6.0, 'cua', None, (.94, .9, .92)); nha_dat('nha_c', 8.4, 5.6, 5.0, 'du', (-1.6, 4.4, 4.2, 3.6), (1.08, 1.04, .98)); nha_dat('nha_d', 5.4, 5.4, 7.0, 'so', None, (1.0, .86, .8), True)
nha_dat('nha_thap', 11.4, 5, 2.8, 'du'); nha_dat('nha_thap2', 9.0, 4.6, 2.5, 'du', None, (1.08, 1.04, .98)); nha_dat('nha_dong', 12, 6.4, 4.6, 'du', None, (1.02, .98, .94)); nha_dat('nha_dong2', 11, 6, 5.0, 'cua', None, (.96, .92, .92))


def con_cat(k, W, D, h, seed):
    """cồn cát hình lưỡi liềm: sườn gió thoải, sườn khuất dốc, đỉnh uốn lượn; gợn cát song song"""
    r_ = np.random.default_rng(seed); C_, R_ = 25, 13; P_ = np.zeros((R_, C_, 3)); uv = np.zeros((R_, C_, 2)); TW, TH_ = 300, 150; yy_, xx_ = np.mgrid[0:TH_, 0:TW]; f = r_.uniform(0, 6, 4)
    g = np.sin(yy_ * .62 + 3.0 * np.sin(xx_ * .045 + f[0]) + 1.4 * np.sin(xx_ * .11 + f[1])); v = yy_ / TH_; dinh = .46 + .10 * np.sin(xx_ / TW * 5 + f[2]); sang = np.where(v < dinh, 1.05, .90 - .06 * np.clip((v - dinh) * 3, 0, 1)); sang = sang + .025 * np.round(g * 1.3) / 1.3 * (v < dinh) + .10 * (np.abs(v - dinh) < .018)
    a = np.array((240., 202, 138)) * sang[..., None]; a[v >= dinh] *= np.array((.98, .95, .98)); tex = Image.fromarray(np.dstack([a.clip(0, 255), np.full((TH_, TW), 255.)]).astype(np.uint8))
    for i, b in enumerate(np.linspace(0, 1, R_)):
        for j, u in enumerate(np.linspace(0, 1, C_)):
            d_ = .46 + .10 * math.sin(u * 5 + f[2]); s = b / d_ if b < d_ else (1 - b) / (1 - d_); e = math.sin(math.pi * u) ** .8; P_[i, j] = ((u - .5) * W, h * e * (s * s * (3 - 2 * s)) * (.86 + .14 * math.sin(u * 7 + f[3])) - .05, (b - .5) * -D + 1.6 * math.sin(u * 4 + f[1])); uv[i, j] = (.5 + u * (TW - 1), .5 + b * (TH_ - 1))
    P_[..., 2] *= -1; m = M(at); luoi(m, P_[::-1], tex, uv[::-1]); MH[k] = m


con_cat('con_cat_1', 34, 15, 6.4, 1); con_cat('con_cat_2', 26, 12, 4.6, 5); con_cat('con_cat_3', 42, 17, 8.4, 9)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoa_cho_sa_mac_dat.py'), encoding='utf8').read())      # phần đặt vật, người, cổng
