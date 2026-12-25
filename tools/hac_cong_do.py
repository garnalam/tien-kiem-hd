"""Bản đồ Hắc Vực 01 - Phế Thành: Cổng Đổ (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/cong_do_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hac_vuc/cong_do/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_cong_do.py <thu-muc-project>   ->  canh/hac_vuc/cong_do/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Hai tầng: nền lát đá trước cổng cao 4,6 (có lửa tím, quỷ nhỏ không dám lên); dưới là sân đất tro, đường nam xuống Vô Đáy Uyên, đường tây sang Trại Bệnh.
   Cánh cửa nằm NGOÀI tường: trận cuối, quỷ kẹt lại nhân gian húc cổng từ trong ra mà chạy xuống nam."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/cong_do/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/cong_do/'
rng = np.random.default_rng(1601); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT = 4.6; ZV, ZK = -9.6, -8.7                                          # tầng trên cao 4,6; mép trên và chân tường kè
ZB0, ZB1, BX = .2, -10.2, 6.2                                                              # bậc thang: chân, đỉnh, nửa rộng
ZT0, ZT1, HW = -25.6, -30.0, 6.8                                                           # tường thành: mặt trước, mặt sau, cao trên nền trên
ZC, HC, XC = -24.6, 7.0, 9.4                                                               # khối cổng: mặt trước, cao, nửa rộng
DN = 4.2; DTAY = (6., 12.)                                                                  # nửa rộng đường nam; đường tây
XVO, RVO = 28., 6.6                                                                        # hai chỗ tường vỡ
THAP = (22., 9.4)                                                                          # đống tháp gác đổ
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
el = lambda X, Z, cx, cz, rx, rz: np.hypot((X - cx) / rx, (Z - cz) / rz)

# ======================== mặt đất tầng dưới ========================
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 5); l = np.zeros(X.shape)
    for ds, r in (([(-9, 1.4), (0, 2.2), (9, 1.4)], 2.2), ([(DN, 21), (14, 21), (30, 18.6), (35, 13), (35, 3), (24, -3.6), (8, 2)], 1.5), ([(-DN, 24), (-14, 23.4), (-36, 25)], 1.3)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .24 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, np.array((158., 141, 163)), np.round(l * 4) / 4 * .42)                       # lối người hay đi: đất sáng, nện chặt
    for cx, cz, rx, rz, k in ((THAP[0], THAP[1], 10.4, 8.2, .34), (-28, 21.6, 8.6, 3.6, .22)): q = el(X, Z, cx, cz, rx, rz); s = np.clip(1.15 - q + .10 * n1, 0, 1); a *= (1 - k * np.round(s * 5) / 5)[..., None]
    a = duong_da(a, X, Z, [(-DN, DN, ZB0 - .4, 60.), (-80., DN - .6, *DTAY)], 77)
    d = np.minimum(np.abs(np.abs(X) - DN), np.where(X < 0, np.minimum(np.abs(Z - DTAY[0]), np.abs(Z - DTAY[1])), 9)); k = n0 * .6 + n1 * .5 + .8 * np.exp(-d / .8); a = tro_phu(a, X, Z, .22 * (k > .75) + .22 * (k > 1.15))      # tro bay phủ mép đường
    for b in [(-68, -BX - 1.2, -12, ZK + .2, .40, .8), (BX + 1.2, 68, -12, ZK + .2, .40, .8), (-BX - 1.5, BX + 1.5, ZB1, ZB0, .22, .5)]: a = bong_(a, X, Z, *b)
    q = np.maximum(np.abs(X) - 42.5, Z - 34.5 + .20 * np.clip(np.abs(X) - 6, 0, 99) * (np.abs(X) > 6)) + .8 * n1; a *= (1 - .40 * np.round(np.clip(q / 5, 0, 1) * 5) / 5 * (np.abs(X) > DN + .1) * ((X > 0) | (Z < DTAY[0]) | (Z > DTAY[1])))[..., None]; return a
r0, r1 = round((-12 + D0 / 2) / U), round((45 + D0 / 2) / U)
TRN0, _raw = np.array((.885, .915, .905), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_cd_nen.npy')      # hạ nền dưới cho đúng tông ảnh chốt
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    san = np.zeros((round(D0 / U), round(W0 / U), 3), np.uint8); san[:] = np.array(DATV) * .6; yy, xx = np.mgrid[r0:r1, 0:round(W0 / U)]; san[r0:r1] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san
moc('nen')
class _A1: n = 1.
m = M(_A1); _quad_dinh(m, [(x, 0, z) for x, z in ((-68, 45), (68, 45), (68, -9.4), (-68, -9.4))], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in ((-68, 45), (68, 45), (68, -9.4), (-68, -9.4))], [(0, 1, 0)] * 4); MH['mat_san'] = m

# ======================== mặt lát tầng trên, đất sau tường ========================
XTG, ZTG = (-25.4, -17.4), (-18.4, -13.6)                                                  # trạm gác
def f_tren(X, Z):
    a, n0, n1 = lat_da(X, Z, 31); a = duong_da(a, X, Z, [(-DN, DN, -50., 0.)], 78); l = np.zeros(X.shape)
    for ds, r in (([(0, -12), (-6, -17), (-14, -21), (-30, -19.4)], 1.7), ([(0, -12), (7, -16.6), (22, -17.6), (38, -15.4)], 1.7), ([(-40, -12.4), (-8, -12.4)], 1.0)): l = np.maximum(l, np.clip(1.2 - gan_duong(X, Z, ds) / r + .2 * np.round(n1 * 2) / 2, 0, 1))
    a *= (1 + .06 * np.round(l * 3) / 3 * (np.abs(X) > DN))[..., None]; k = n0 * .6 + n1 * .5 + 1.1 * np.exp(-np.clip(Z - ZT0 - .4, 0, 9) / 1.1) + .5 * np.exp(-np.clip(ZV - .8 - Z, 0, 9) / .8); a = tro_phu(a, X, Z, .24 * (k > 1.0) + .26 * (k > 1.5))      # tro dồn chân tường, mép kè
    for e in (-1, 1): q = el(X, Z, e * XVO, -25.6, 8.4, 6.2); s = np.clip(1.12 - q + .10 * n1, 0, 1); a *= (1 - .36 * np.round(s * 5) / 5)[..., None]
    for b in [(-68, -XC, -40, ZT0 + .3, .40, .8), (XC, 68, -40, ZT0 + .3, .40, .8), (-XC, -DN, -40, ZC + .2, .36, .7), (DN, XC, -40, ZC + .2, .36, .7), (*XTG, *ZTG, .26, .6)]: a = bong_(a, X, Z, *b)
    a *= (1 - .34 * np.clip((ZC + .6 - Z) / 1.2, 0, 1) * (np.abs(X) < DN))[..., None]; return a      # trong vòm cổng tối hơn
XA_S = np.array((132., 116, 148))                                                          # màu sương xa
def f_sau(X, Z):
    a, n0, n1 = dat_tro(X, Z, 35, (118., 102, 126), .2); a = duong_da(a, X, Z, [(-DN, DN, -99., 0.)], 79, mau=(100., 87, 110)); return tro_phu(a, X, Z, np.round(np.clip((-Z - 33) / 26, 0, 1) * 8) / 8 * .86, XA_S)
TRN = np.array((.82, .86, .84))                                                              # hạ nền trên cho đúng tông ảnh chốt
def dem(ten, f):                                                                             # GIU_NEN=1 và có DEM (thư mục tạm): lấy lại mặt đã vẽ, khỏi tính lại
    p = os.path.join(os.environ.get('DEM', ''), ten + '.npy')
    def g_(X, Z):
        if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(p): return np.load(p).astype(np.float32) * TRN.astype(np.float32)
        a = f(X, Z); os.environ.get('DEM') and np.save(p, a.clip(0, 255).astype(np.uint8)); return a * TRN
    return g_
mt = M(at2); mat_ngang(mt, -68, 68, ZB1, ZT1 - 1., HT, dem('hac_cd_tren', f_tren), 34.); mat_ngang(mt, -68, 68, ZT1 - 1., -62., HT, dem('hac_cd_sau', f_sau), 34.); MH['mat_tren'] = mt; moc('tang tren')

# ======================== tường kè, bậc thang ========================
def mat_tuong(m, x0, x1, y0, y1, z0, z1, seed, vo=0, sang=1.):                             # mặt gạch quay ra nam, chân ở z0, đỉnh ở z1
    n = math.ceil((x1 - x0) / 16.); e = np.linspace(x0, x1, n + 1); h = round((y1 - y0) * .839 / U)
    for i, (a, b) in enumerate(zip(e, e[1:])): _qa(m, tuong(round((b - a) / U), h, seed + i, max(0, round(vo * (b - a) / 16)), sang), (a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), (0, (z0 - z1) / (y1 - y0), 1))
def da_mu(m, x0, x1, y, z0, z1, h, seed, buoc=1.7, khuyet=.06):                            # hàng đá mũ sáng từng phiến một, phiến lệch phiến mẻ
    g = np.random.default_rng(seed); x = x0
    while x < x1 - .05:
        w = min(x1 - x, buoc * g.uniform(.78, 1.2)); w = x1 - x if x1 - x - w < .5 else w; q = g.random(); hh = h * g.uniform(.88, 1.12); mat = (DTN, DTB, DTN)[int(g.integers(3))]
        hop6(m, x + .02, x + w - .02, y, y + (hh * .35 if q < khuyet else hh), z0 + g.uniform(-.04, .05), z1, DTB, BVUN[1] if q < khuyet else mat); x += w
m = M(at)
for e, sd in ((-1, 40), (1, 60)):
    a, b = sorted((e * (BX + 1.2), e * 68.)); mat_tuong(m, a, b, 0, HT - .1, ZK, ZV + .34, sd, 1.6); hop6(m, a, b, 0, .42, ZK + .42, ZK - .1, DTT, DTB); da_mu(m, a, b, HT - .24, ZV + .62, ZB1 - .16, .46, sd + 9)
MH['tuong_ke'] = m
m = M(at); thang(m, BX * 2, HT, ZB0 - ZB1, 0, ZB0)
for e in (-1, 1):
    a, b = sorted((e * BX, e * (BX + 1.2))); xien(m, a, b, ZB0 + .1, 0, ZB1, HT, .56, GT1, DTN); c_ = e * (BX + .6)
    for z, y, h in ((ZB0 + .1, 0, 1.7), (ZB1 + .4, HT, 1.5)): hop6(m, c_ - .84, c_ + .84, y, y + .34, z + .84, z - .84, DTT, DTB); hop6(m, c_ - .68, c_ + .68, y + .34, y + h, z + .68, z - .68, GT1, DTB); hop6(m, c_ - .84, c_ + .84, y + h, y + h + .26, z + .84, z - .84, DTN); hop6(m, c_ - .5, c_ + .5, y + h + .26, y + h + .5, z + .5, z - .5, DTB, DTN)
MH['bac_thang'] = m; moc('ke, bac')

# ======================== tường thành ========================
MTT = YS(lat_da(*np.meshgrid((np.arange(480) + .5) * U, (np.arange(108) + .5) * U), 44, mau=(104., 91, 114))[0]); gt = np.random.default_rng(77)
def rang(m, x0, x1, y):                                                                    # răng thành: cái còn, cái mẻ, cái mất
    n = max(1, round((x1 - x0) / 2.1)); d = (x1 - x0) / n
    for j in range(n):
        c = x0 + d * (j + .5); q = gt.random(); h = 0 if q < .14 else gt.uniform(.35, .7) if q < .34 else 1.15
        if h: im = GDEN[int(gt.integers(3))]; u = int(gt.integers(0, 100)); hop6(m, c - .68, c + .68, y, y + h, ZT0 + .06, ZT0 - .62, im.crop((u, 0, u + 33, 24)), BVUN[1]); h > 1 and hop6(m, c - .76, c + .76, y + h, y + h + .16, ZT0 + .14, ZT0 - .70, DTB, DTN)
def doan(m, x0, x1, seed, vo=1.):
    mat_tuong(m, x0, x1, 0, HW, ZT0 + .34, ZT0, seed, vo); hop6(m, x0, x1, 0, .5, ZT0 + .62, ZT0, DTT, DTB); hop6(m, x0, x1, HW - 1.0, HW - .78, ZT0 + .20, ZT0 - .1, DTB, DTN); _qa(m, lat2(MTT, min(480, (x1 - x0) / U), (ZT0 - ZT1) / U), (x0, HW, ZT0), (x1, HW, ZT0), (x1, HW, ZT1), (x0, HW, ZT1), (0, 1, 0)); rang(m, x0, x1, HW)
def tru(m, x, seed, h=HW + .7, w=1.0):                                                       # trụ tường
    mat_tuong(m, x - w, x + w, 0, h, ZT0 + 1.3, ZT0 + 1.05, seed)
    for s in (-1, 1): im = GDEN[seed % 3]; q = (ZT0 + 1.2, ZT0 - .6) if s > 0 else (ZT0 - .6, ZT0 + 1.2); _qa(m, lat2(im, 1.8 / U, h * .839 / U), (x + s * w, 0, q[0]), (x + s * w, 0, q[1]), (x + s * w, h, q[1]), (x + s * w, h, q[0]), (s, 0, 0))
    hop6(m, x - w - .2, x + w + .2, 0, .6, ZT0 + 1.6, ZT0, DTT, DTB); hop6(m, x - w - .16, x + w + .16, h, h + .3, ZT0 + 1.3, ZT0 - .8, DTB, DTN); hop6(m, x - w + .1, x + w - .1, h + .3, h + .55, ZT0 + 1.0, ZT0 - .5, DTB, DTN)
def cho_vo(m, xc, seed):                                                                   # tường vỡ chữ V: từng cột gạch đứt ở độ cao khác nhau
    g = np.random.default_rng(seed); w = .52; n = round(2 * RVO / w); w = 2 * RVO / n; nh = nd.gaussian_filter1d(g.standard_normal(n), .8) * 1.5 + .7 * np.sin(np.arange(n) * 1.1 + seed); im = tuong(round(2 * RVO / U), round(HW * .839 / U), seed, 2); H_ = im.height; hs = []
    for i in range(n): x = -RVO + (i + .5) * w; q = min(1, max(0, (abs(x) - .7) / (RVO - .9))); hs.append(min(HW, max(1.7, round((1.5 + (HW - 1.4) * q ** 1.5 + nh[i] * min(1, 4 * (1 - q))) / .596) * .596)))
    for i, h in enumerate(hs):
        x0, x1 = xc - RVO + i * w, xc - RVO + (i + 1) * w; u0, u1 = round(i * w / U), round((i + 1) * w / U); hp = max(4, round(h / HW * H_)); lui = .34 * (1 - h / HW); _qa(m, im.crop((u0, H_ - hp, u1, H_)), (x0, 0, ZT0 + .34), (x1, 0, ZT0 + .34), (x1, h, ZT0 + lui), (x0, h, ZT0 + lui), (0, .05, 1)); _qa(m, lat2(BVUN[i % 3], w / U, 4.4 / U), (x0, h, ZT0 + lui), (x1, h, ZT0 + lui), (x1, h, ZT1), (x0, h, ZT1), (0, 1, 0))
        for s, k, x in ((1, i + 1, x1), (-1, i - 1, x0)):                                   # lõi gạch lộ ra ở chỗ cột bên thấp hơn
            hk = hs[k] if 0 <= k < n else HW
            if hk < h - .05: t = lat2(GTOI, 4.4 / U, (h - hk) * .839 / U); q = (ZT0 + lui, ZT1) if s > 0 else (ZT1, ZT0 + lui); _qa(m, t, (x, hk, q[0]), (x, hk, q[1]), (x, h, q[1]), (x, h, q[0]), (s, 0, 0))
        if g.random() < .8: vien_gach(m, (x0 + x1) / 2, h - .04, ZT0 - .4, g.uniform(.5, .9), .26, .5, g.uniform(-50, 50), 0, g.uniform(-9, 9), g)
    return hs
m = M(at)
for e in (-1, 1):
    for i, (a, b, v) in enumerate(((XC, XVO - RVO, 1.2), (XVO + RVO, 68., 1.4))): doan(m, *sorted((e * a, e * b)), 100 + 20 * i + (e > 0) * 50, v)
    cho_vo(m, e * XVO, 201 + (e > 0))
    for i, x in enumerate((13., 20., 36., 47., 58.)): tru(m, e * x, 220 + i)
MH['tuong_thanh'] = m; moc('tuong thanh')
def h_vo(e, s):                                                                           # sườn đống gạch đổ ra trước chỗ vỡ
    def H(x, z): d = (x - e * XVO - s * .8) / (6.6 + .5 * math.sin(z * 1.3)); t = (z + 30.) / 9.6; return max(0., (3.5 * (1 - abs(d) ** 1.7)) * min(1, max(0, 1.02 - t)) ** .92 + (.25 * math.sin(x * 2.1 + z * 1.7) if abs(d) < .8 and t < .85 else 0)) if abs(d) < 1 else 0.
    return H
HVO = {-1: h_vo(-1, 1), 1: h_vo(1, -1)}
for e, k in ((-1, 'tay'), (1, 'dong')): m = M(at); n = dong_gach(m, e * XVO, -25.4, 0, HVO[e], 7.8, 5.2, 190, 300 + e, (.5, 1.5), .9); MH['gach_' + k] = m
moc('gach vo')

# ======================== khối cổng ========================
AR, AY0, AH_ = 4.2, 1.5, 3.95; cung_y = lambda x: AY0 + AH_ * math.sqrt(max(0, 1 - (x / AR) ** 2)); YV = cung_y(0)
m = M(at); im = tuong(round(2 * XC / U), round(HC * .839 / U), 500, 0, 1.04); ax, ay = m.at.patch(im); uvm = lambda x, y: (ax + min(im.width - .1, max(.1, (x + XC) / U)), ay + min(im.height - .1, max(.1, im.height - y * .839 / U)))
def o_tuong(x0, x1, ya, yb): P_ = [(x0, ya), (x1, yb), (x1, HC), (x0, HC)]; _quad_dinh(m, [(x, y, ZC) for x, y in P_], [uvm(*p) for p in P_], [(0, 0, 1)] * 4)
o_tuong(-XC, -AR, 0, 0); o_tuong(AR, XC, 0, 0); XS = -AR * np.cos(np.linspace(0, math.pi, 27))
for a, b in zip(XS, XS[1:]):
    o_tuong(a, b, cung_y(a), cung_y(b)); n_ = np.array((-(cung_y(b) - cung_y(a)), b - a)) * -1; n_ = n_ / np.linalg.norm(n_); _qa(m, lat2(GTOI, 6.4 / U, max(2, math.hypot(b - a, cung_y(b) - cung_y(a)) / U)), (a, cung_y(a), ZT1 - 1), (a, cung_y(a), ZC), (b, cung_y(b), ZC), (b, cung_y(b), ZT1 - 1), (n_[0], n_[1], 0))
for s in (-1, 1): q = (ZT1 - 1, ZC) if s < 0 else (ZC, ZT1 - 1); _qa(m, toi(tuong(154, 31, 503 + s), (.74, .72, .78)), (s * AR, 0, q[1]), (s * AR, 0, q[0]), (s * AR, AY0, q[0]), (s * AR, AY0, q[1]), (-s, 0, 0)); q = (ZC, ZT1) if s > 0 else (ZT1, ZC); _qa(m, lat2(GDEN[0], 5.4 / U, HC * .839 / U), (s * XC, 0, q[0]), (s * XC, 0, q[1]), (s * XC, HC, q[1]), (s * XC, HC, q[0]), (s, 0, 0))
G_ = np.linspace(0, math.pi, 16)
for i, (a, b) in enumerate(zip(G_, G_[1:])):                                               # vòng đá xây vòm, phiến khóa ở giữa to và sáng hơn
    r_ = .92 if i == 7 else .62; P_ = [(-(AR) * math.cos(t), AY0 + AH_ * math.sin(t)) for t in (a + .012, b - .012)]; O = [(-(AR + r_) * math.cos(t), AY0 + (AH_ + r_) * math.sin(t)) for t in (a + .012, b - .012)]; mat = DTN if i == 7 or i % 3 == 1 else DTB; zt = ZC + (.20 if i == 7 else .12)
    _qa(m, mat.crop((0, 0, 24, 20)), (*P_[0], zt), (*P_[1], zt), (*O[1], zt), (*O[0], zt), (0, 0, 1)); _qa(m, DTN.crop((0, 0, 24, 4)), (*O[0], zt), (*O[1], zt), (*O[1], ZC), (*O[0], ZC), (0, 1, 0))
for s in (-1, 1):
    for j, y in enumerate((0, .75)): w = .8 if j else .62; hop6(m, *sorted((s * (AR - .04), s * (AR + w))), y, y + .73, ZC + .12, ZC - .2, DTB, DTN)
hop6(m, -XC - .1, -AR - .7, 0, .5, ZC + .3, ZC, DTT, DTB); hop6(m, AR + .7, XC + .1, 0, .5, ZC + .3, ZC, DTT, DTB); hop6(m, -XC - .16, XC + .16, HC - .3, HC, ZC + .18, ZT1 - .2, DTB, DTN); MH['khoi_cong'] = m
# khung gỗ đỡ mái: nửa tây còn, nửa đông gãy
m = M(at); ZG = ZC + .9; g = np.random.default_rng(61)
def cot_go_(x, z, h, r=.36): hop6(m, x - .62, x + .62, 0, .5, z + .62, z - .62, DTT, DTB); hop6(m, x - .5, x + .5, .5, .66, z + .5, z - .5, DTB, DTN); tien(m, [(r, .64), (r, h)], GN, 12, 60, x, z); [tien(m, [(r + .01, y), (r + .06, y + .03), (r + .06, y + .2), (r + .01, y + .23)], SAT, 12, 40, x, z) for y in (1.1, h - .7)]
for x, h in ((-8.7, 7.7), (-5.1, 7.7), (5.1, 7.0), (8.7, 3.3)): cot_go_(x, ZG, h)
for q in range(5): a = q * 1.25; thanh(m, (8.7 + .2 * math.sin(a), 3.2, ZG + .2 * math.cos(a)), (8.7 + .24 * math.sin(a), 3.6 + .16 * (q % 3), ZG + .22 * math.cos(a)), .13, .13, GNN)      # đầu cột gãy tua
hop6(m, -9.7, 5.7, 5.95, 6.45, ZG + .24, ZG - .24, GNN); thanh(m, (5.5, 6.2, ZG), (10.3, 4.1, ZG + .6), .46, .5, GNN); hop6(m, -10.2, 3.9, 7.25, 7.72, ZG + .26, ZG - .26, GNN); thanh(m, (3.7, 7.5, ZG), (7.6, 6.75, ZG + .3), .46, .46, GNN)
for x in np.arange(-9.0, 4.0, 1.45): hop6(m, x - .16, x + .16, 6.45, 6.75, ZG + .18, ZG - .18, GNT); hop6(m, x - .42, x + .42, 6.75, 6.95, ZG + .26, ZG - .2, GNN); hop6(m, x - .56, x + .56, 6.95, 7.25, ZG + .34, ZG - .2, GNN, GNN)
hop6(m, -9.2, .5, HC, 8.3, ZC - .2, ZT1 - .2, GNS); [hop6(m, x - .13, x + .13, HC, 8.3, ZC - .06, ZC - .3, GNT) for x in np.arange(-9.0, .6, 1.6)]
for x in np.arange(-10.4, 3.0, 1.1): thanh(m, (x, 7.86, ZG + .2), (x, 8.0, ZC - 2.6), .2, .22, GNT)
MH['khung_go'] = m
m = M(at); ZN, HZ, YE, RH_ = -27.5, 5.0, 8.0, 2.8; YN_ = mai_lon(m, -11.4, 4.6, ZN, HZ, YE, RH_, (2.8, 0), 1.0, kt=1.25); print('noc cong', round(YN_ + HT, 2))
bo = lambda z, y: .9 + .75 * math.sin(z * 1.9) + .5 * math.sin(z * 4.3 + 1) + .35 * math.sin(y * 5); v_ = np.array(m.v).reshape(-1, 3, 3); c_ = v_.mean(1); giu = [i for i, p in enumerate(c_) if p[0] < bo(p[2], p[1])]; ix = [3 * i + j for i in giu for j in range(3)]; m.v, m.t, m.n = [m.v[i] for i in ix], [m.t[i] for i in ix], [m.n[i] for i in ix]; dau_noc(m, YN_ + .3, ZN, -7.9)
ym = lambda t: YE + RH_ * (.58 * t + .42 * t * t)                                           # cao mái theo độ dốc t (0 mép, 1 nóc)
for i, x in enumerate(np.arange(.1, 5.4, .62)):                                             # rui mái trơ ra ở chỗ gãy, càng ra đông càng cụt và võng
    for s in (1, -1):
        if g.random() < .16 + .05 * i: continue
        t0, t1 = (0 if g.random() < .6 - .05 * i else g.uniform(.2, .5)), 1 - (0 if i < 5 else g.uniform(0, .4)); sut = .10 * max(0, i - 3) ** 1.3 * g.uniform(.6, 1.2); xien_ = g.uniform(-.10, .16) * i; p = [(x + xien_ * (1 - t), ym(t) - .16 - sut * (1.2 - t), ZN + s * HZ * (1 - t) * .96) for t in (t0, (t0 + t1) / 2, t1)]
        for A, B in zip(p, p[1:]): thanh(m, A, B, .19, .22, GNN if i % 2 else GNT)
thanh(m, (-1, YN_ + .02, ZN), (4.4, YN_ - .1, ZN), .34, .36, GNN); thanh(m, (4.3, YN_ - .1, ZN), (7.6, YN_ - 1.9, ZN + .7), .32, .34, GNN)
MH['mai_cong'] = m
m = M(at)                                                                                 # đống rui kèo sập đè trên nóc khối cổng phía đông
for i in range(30):
    x = g.uniform(2.6, 9.4); z = g.uniform(ZT1 + .6, ZC + .5); y = HC + .15 + g.uniform(0, 1) ** 1.2 * 2.7 * max(.12, (10.2 - x) / 7.6); L = g.uniform(2.2, 4.8); q = g.uniform(-1.0, 1.0); d = g.uniform(-.34, .34); r = g.uniform(.10, .19); dx, dz = math.cos(q) * L / 2, math.sin(q) * L / 2 * .7; thanh(m, (x - dx, y + d * L / 2 + .1, z + dz), (x + dx, max(HC + .1, y - d * L / 2 - .1), z - dz), r * 2, r * 2.1, (GNN, GNT, GNS)[i % 3])
for i in range(46): x = g.uniform(1.4, 9.2); vien_gach(m, x, HC + g.uniform(0, .5) * (10 - x) / 5, g.uniform(ZT1 + .3, ZC + .1), g.uniform(.4, .8), .10, .5, g.uniform(-70, 70), g.uniform(-25, 25), g.uniform(-25, 25), g)
for A, B in (((6.4, 8.3, ZC - .6), (11.0, 5.2, ZC + 1.0)), ((9.6, 7.5, ZC - 1.8), (11.9, 4.6, ZC - .2)), ((7.6, 7.3, ZC + .1), (9.9, 8.8, ZC - 2.0))): xa_go(m, A, B, .15)
MH['dong_keo'] = m; moc('cong')
chay('hac_cong_do_do.py')                                                                 # đồ trong map
chay('hac_cong_do_dat.py')                                                                # đặt vật, người, quỷ, cổng
