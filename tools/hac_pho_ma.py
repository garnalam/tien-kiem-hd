"""Bản đồ Hắc Vực 02 - Phế Thành: Phố Ma (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/pho_ma_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hac_vuc/pho_ma/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_pho_ma.py <thu-muc-project>   ->  canh/hac_vuc/pho_ma/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Ngã tư có sân giếng tám cạnh. Bắc: bậc lên Tế Đàn. Tây: cổng sắt, bậc đi XUỐNG Hầm Ngục Ma. Đông: Luyện Huyết Đường. Nam: Cổng Đổ.
   Giếng đậy nắp vì nước ngấm máu quỷ, nên nhà nào cũng có chum hứng nước mưa."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, hac_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/pho_ma/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/pho_ma/'; AIP = G + '/gen_ai/ban_do/hac_vuc/pho_ma/ai/'
rng = np.random.default_rng(1602); moc_chung.rng = rng; at2 = Atlas(4096)
W0, D0 = 136., 104.; HT = 4.0; ZV, ZK = -31.0, -30.1                                       # nền bắc cao 4; mép trên và chân tường kè
ZB0, ZB1, BX = -24.0, -31.6, 6.2                                                           # bậc lên Tế Đàn: chân, đỉnh, nửa rộng
DN = 4.2; DN0, DN1 = -4., 2.; GX, GZ = 0., -1.                                              # đường chính, đường ngang, tâm giếng
SA, SB, SC = 15., 10.4, 6.; TA, TB, TC = 7.4, 5.4, 3.4                                      # sân tám cạnh: nửa rộng, nửa sâu, vát góc; vòng trong
HX0, HX1, HS = -41., -31.6, 4.4                                                             # hầm: đáy bậc, đầu bậc, sâu
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
el = lambda X, Z, cx, cz, rx, rz: np.hypot((X - cx) / rx, (Z - cz) / rz)
NHA = dict(hoang=(-27., -15., 11.), thuoc=(26., -15., 12.), mai=(-26., 19., 12.4), bua=(26., 19., 10.6))      # tâm x, tâm z, rộng thân

# ======================== mặt đất ========================
def tam_canh(X, Z, a, b, c): x, z = np.abs(X - GX), np.abs(Z - GZ); return np.maximum(np.maximum(x - a, z - b), (x + z - (a + b - c)) / math.sqrt(2))      # âm = trong hình tám cạnh
def vien_da(a, X, Z, d, day, mau):                                                          # hàng đá viền chạy theo cạnh, có khe ngang chia phiến
    x, z = np.abs(X - GX), np.abs(Z - GZ); xeo = np.abs((X - GX) * np.sign(Z - GZ) - (Z - GZ) * np.sign(X - GX)) / math.sqrt(2); s = (d <= 0) & (d > -day); return s, x, z
def lat_san(a, X, Z, n1):
    d = tam_canh(X, Z, SA, SB, SC); D_ = tam_canh(X, Z, TA, TB, TC); P, m0, m1 = lat_da(X, Z, 47, (.80, 1.05), (1.1, 1.9), (111., 97, 121), .10); trong_ = d < 0
    a *= (1 - .30 * np.exp(-np.clip(d, 0, 9) / .35) * (d > 0) * (d < 2))[..., None]; a[trong_] = P[trong_]; giua = D_ < 0; a[giua] = (P * np.array((1.09, 1.08, 1.08)))[giua]
    for q, day, sang in ((d, .56, (150., 134, 156)), (D_, .46, (146., 130, 152))):
        s = (q <= 0) & (q > -day); A, B, C = (SA, SB, SC) if day > .5 else (TA, TB, TC); x, z = X - GX, Z - GZ; canh = np.argmax(np.stack([np.abs(x) - A, np.abs(z) - B, (np.abs(x) + np.abs(z) - (A + B - C)) / math.sqrt(2)]), 0)
        doc = np.where(canh == 0, z, np.where(canh == 1, x, (np.abs(x) - np.abs(z)) / math.sqrt(2) + 40)); o = np.floor(doc / 1.32); r = np.random.default_rng(12).uniform(.93, 1.06, 200)[(o.astype(int) + 60) % 200]; khe = (doc / 1.32 - o) * 1.32 < .05
        if day > .5: s &= ~((np.abs(X) < DN - .5) | ((Z > DN0 + .5) & (Z < DN1 - .5)))      # chỗ đường vào sân: để hở, đường và sân liền nhau
        m_ = np.array(sang) * (r * (1 + .03 * np.round(n1 * 2) / 2))[..., None]; m_[q > -.07] *= 1.07; m_[q < -day + .06] *= .70; m_[khe] *= .72; a[s] = m_[s]
    return a
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 6); l = np.zeros(X.shape)
    for ds, r in (([(26, 2), (26, -10.6)], 1.7), ([(20.4, -8), (30, -9.4)], 1.4), ([(-27, -4), (-26.6, -11)], 1.2), ([(-4, 22.9), (-26, 24.2), (-34.6, 22.4), (-35.6, 10), (-28, 7), (-26, 2)], 1.4), ([(4, 22.9), (26, 24.0), (34.6, 21), (35.4, 8), (30, 5), (28, 1)], 1.4), ([(10, -20), (3, -20)], 1.0)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / r + .24 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, np.array((158., 141, 163)), np.round(l * 4) / 4 * .42)
    for cx, cz, rx, rz, h, *_ in DONG: s = np.clip(1.24 - el(X, Z, cx, cz, rx, rz) + .10 * n1, 0, 1); a *= (1 - .34 * np.round(s * 5) / 5)[..., None]
    a = duong_da(a, X, Z, [(-DN, DN, ZB0 - .4, 60.), (HX1 - .1, 80., DN0, DN1)], 81); a = lat_san(a, X, Z, n1)
    d = np.minimum(np.abs(np.abs(X) - DN) + 9 * (tam_canh(X, Z, SA, SB, SC) < 1), np.where(np.abs(X) > SA, np.minimum(np.abs(Z - DN0), np.abs(Z - DN1)), 9)); k = n0 * .6 + n1 * .5 + .8 * np.exp(-d / .8); a = tro_phu(a, X, Z, .20 * (k > .85) + .20 * (k > 1.25))
    for b in [(-68, -BX - 1.2, -34, ZK + .2, .40, .8), (BX + 1.2, 68, -34, ZK + .2, .40, .8), (-BX - 1.5, BX + 1.5, ZB1, ZB0, .22, .5), (-50, HX1 + .4, DN0 - .9, DN1 + .9, .3, .5), (GX - 2.0, GX + 2.0, GZ - 1.9, GZ + 1.9, .34, .5), (-13.2, -9.6, 19.8, 23.4, .3, .45)] + [(x - w / 2 - .5, x + w / 2 + .5, z - 5.2, z + (3.7 if k_ != 'hoang' else 2.5), .32, .7) for k_, (x, z, w) in NHA.items()]: a = bong_(a, X, Z, *b)
    a *= (1 - .34 * np.round(np.clip((np.abs(X) - 45 + 1.6 * n1 + 1.2 * n0) / 12, 0, 1) * 6) / 6)[..., None]; q = np.maximum(np.abs(X) - 42.5, Z - 35.5) + .8 * n1; duong_ = (np.abs(X) < DN + .1) | ((X > 0) & (Z > DN0) & (Z < DN1)); a *= (1 - .42 * np.round(np.clip(q / 5, 0, 1) * 5) / 5 * ~duong_)[..., None]; a *= (1 - .5 * np.round(np.clip((Z - 36.5) / 4, 0, 1) * 6) / 6)[..., None]; return a
# đống gạch đổ quanh mép: tâm, bán kính, cao, số viên
DONG = [(-43.4, -21., 6.6, 8.6, 2.7, 190), (-43., -11., 4.6, 3.6, 1.5, 70), (43.4, -20., 6.4, 9.2, 2.7, 190), (43.2, -9.4, 4.4, 3.8, 1.4, 70), (-44., 13., 4.8, 7.4, 2.0, 120), (-43.6, 26., 6.6, 7.2, 2.4, 160), (-29., 34.4, 9.6, 4.0, 1.5, 130), (-16.6, 35.4, 5.4, 2.8, 1.1, 60),
        (44., 12., 4.8, 7.2, 1.9, 120), (43.8, 26., 6.4, 7.2, 2.3, 160), (29.6, 34.6, 9.6, 4.0, 1.5, 130), (17., 35.6, 5.6, 2.8, 1.1, 60)]
r0, r1 = round((-32 + D0 / 2) / U), round((46 + D0 / 2) / U); TRN0, _raw = np.array((.885, .915, .905), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_pm_nen.npy')
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    san = np.zeros((round(D0 / U), round(W0 / U), 3), np.uint8); san[:] = np.array(DATV) * .6; yy, xx = np.mgrid[r0:r1, 0:round(W0 / U)]; san[r0:r1] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san; moc('nen')
class _A1: n = 1.
m = M(_A1)
for x0, x1, z0, z1 in ((-68, HX1, -30.6, DN0), (-68, HX1, DN1, 46), (-68, -46, DN0, DN1), (HX1, 68, -30.6, 46)): P_ = [(x0, z1), (x1, z1), (x1, z0), (x0, z0)]; _quad_dinh(m, [(x, 0, z) for x, z in P_], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in P_], [(0, 1, 0)] * 4)
MH['mat_san'] = m

# ======================== nền bắc, tường kè, bậc lên Tế Đàn ========================
XA_S = np.array((132., 116, 148)); TRN = np.array((.82, .86, .84))
def f_tren(X, Z):
    a, n0, n1 = dat_tro(X, Z, 33); a = duong_da(a, X, Z, [(-DN, DN, -90., -20.)], 83); k = n0 * .6 + n1 * .5 + .5 * np.exp(-np.clip(ZV - .8 - Z, 0, 9) / .8); a = tro_phu(a, X, Z, .24 * (k > 1.0) + .26 * (k > 1.5)); return tro_phu(a, X, Z, np.round(np.clip((-Z - 37) / 24, 0, 1) * 8) / 8 * .88, XA_S)
def dem(ten, f):
    p = os.path.join(os.environ.get('DEM', ''), ten + '.npy')
    def g_(X, Z):
        if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(p): return np.load(p).astype(np.float32) * TRN.astype(np.float32)
        a = f(X, Z); os.environ.get('DEM') and np.save(p, a.clip(0, 255).astype(np.uint8)); return a * TRN
    return g_
mt = M(at2); mat_ngang(mt, -68, 68, ZB1, -64., HT, dem('hac_pm_tren', f_tren), 34.); MH['mat_tren'] = mt; moc('nen bac')
def mat_tuong(m, x0, x1, y0, y1, z0, z1, seed, vo=0, sang=1.):                             # mặt gạch quay ra nam, chân ở z0, đỉnh ở z1
    n = math.ceil((x1 - x0) / 16.); e = np.linspace(x0, x1, n + 1); h = max(4, round((y1 - y0) * .839 / U))
    for i, (a, b) in enumerate(zip(e, e[1:])): _qa(m, tuong(round((b - a) / U), h, seed + i, max(0, round(vo * (b - a) / 16)), sang), (a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), (0, (z0 - z1) / (y1 - y0), 1))
def da_mu(m, x0, x1, y, z0, z1, h, seed, buoc=1.7, khuyet=.06):                            # hàng đá mũ sáng từng phiến một
    g = np.random.default_rng(seed); x = x0
    while x < x1 - .05:
        w = min(x1 - x, buoc * g.uniform(.78, 1.2)); w = x1 - x if x1 - x - w < .5 else w; q = g.random(); hh = h * g.uniform(.88, 1.12); mat = (DTN, DTB, DTN)[int(g.integers(3))]
        hop6(m, x + .02, x + w - .02, y, y + (hh * .35 if q < khuyet else hh), z0 + g.uniform(-.04, .05), z1, DTB, BVUN[1] if q < khuyet else mat); x += w
m = M(at)
for e, sd in ((-1, 40), (1, 60)): a, b = sorted((e * (BX + 1.2), e * 68.)); mat_tuong(m, a, b, 0, HT - .1, ZK, ZV + .34, sd, 1.6); hop6(m, a, b, 0, .42, ZK + .42, ZK - .1, DTT, DTB); da_mu(m, a, b, HT - .24, ZV + .62, ZB1 - .16, .46, sd + 9)
MH['tuong_ke'] = m; m = M(at); thang(m, BX * 2, HT, ZB0 - ZB1, 0, ZB0)
for e in (-1, 1):
    a, b = sorted((e * BX, e * (BX + 1.2))); xien(m, a, b, ZB0 + .1, 0, ZB1, HT, .56, GT1, DTN); c_ = e * (BX + .6)
    for z, y, h in ((ZB0 + .1, 0, 1.6), (ZB1 + .4, HT, 1.3)): hop6(m, c_ - .84, c_ + .84, y, y + .34, z + .84, z - .84, DTT, DTB); hop6(m, c_ - .68, c_ + .68, y + .34, y + h, z + .68, z - .68, GT1, DTB); hop6(m, c_ - .84, c_ + .84, y + h, y + h + .26, z + .84, z - .84, DTN); hop6(m, c_ - .5, c_ + .5, y + h + .26, y + h + .5, z + .5, z - .5, DTB, DTN)
MH['bac_thang'] = m; moc('ke, bac')

# ======================== cổng sắt, bậc xuống Hầm Ngục Ma ========================
m = M(at); n = 13; bw = (HX1 - HX0) / n; bh = HS / n
for i in range(n):                                                                         # mỗi bậc một mặt đá, càng xuống sâu càng tối
    x1 = HX1 - i * bw; y = -(i + 1) * bh; k = max(.16, 1 - .070 * (i + 1)); t = (k, k * .97, k * 1.06); hop6(m, x1 - bw - .02, x1, y - .3, y, DN1, DN0, toi(DTB, t), toi(lat2(DTB, 30, 150), t)); hop6(m, x1 - bw - .02, x1 - bw + .10, y - .02, y + .015, DN1, DN0, toi(DTN, t))
hop6(m, HX1 - .02, HX1 + .30, -.3, .03, DN1, DN0, DTN)                                      # phiến ngưỡng đầu bậc
den_ = phang((16, 12, 22)); _qa(m, den_, (-50, -HS, DN1), (HX0, -HS, DN1), (HX0, -HS, DN0), (-50, -HS, DN0), (0, 1, 0))
for a, b, k in [(HX1 - 3.2, HX1, .92), (HX1 - 6.2, HX1 - 3.2, .62), (HX0, HX1 - 6.2, .36), (-50, HX0, .16)]: im = toi(tuong(round((b - a) / U), round(HS * .839 / U), 71, 1), (k, k * .97, k * 1.06)); _qa(m, im, (a, -HS, DN0), (b, -HS, DN0), (b, 0, DN0), (a, 0, DN0), (0, 0, 1)); _qa(m, im, (b, -HS, DN1), (a, -HS, DN1), (a, 0, DN1), (b, 0, DN1), (0, 0, -1))
HL = 1.5                                                                                   # lan can gạch hai bên hầm
for z0, z1, h in ((DN0, DN0 - 1.1, HL), (DN1 + 1.1, DN1, .9)): mat_tuong(m, -44, HX1 + .2, 0, h, z0, z0 - .06, 73, 0); _qa(m, lat2(GDEN[1], 1.1 / U, h * .839 / U), (HX1 + .2, 0, z0), (HX1 + .2, 0, z1), (HX1 + .2, h, z1), (HX1 + .2, h, z0), (1, 0, 0)); _qa(m, lat2(GDEN[0], 300, h * .839 / U), (HX1 + .2, 0, z1), (-44, 0, z1), (-44, h, z1), (HX1 + .2, h, z1), (0, 0, -1)); da_mu(m, -44, HX1 + .3, h - .04, z0 + .12, z1 - .12, .32, 75 + int(z0), 1.5)
XH = -40.2; mat_tuong(m, -52, XH, 0, 2.7, DN1 + 1.9, DN1 + 1.8, 77, 1.2); _qa(m, lat2(MTT_ := YS(lat_da(*np.meshgrid((np.arange(290) + .5) * U, (np.arange(230) + .5) * U), 44, mau=(100., 87, 110))[0]), 11.8 / U, 9.4 / U), (-52, 2.7, DN1 + 1.8), (XH, 2.7, DN1 + 1.8), (XH, 2.7, DN0 - 1.8), (-52, 2.7, DN0 - 1.8), (0, 1, 0))      # khối gạch trùm cửa hầm
for a, b in ((DN1 + 1.8, DN1), (DN0, DN0 - 1.8)): _qa(m, lat2(GDEN[0], abs(a - b) / U, 2.7 * .839 / U), (XH, 0, a), (XH, 0, b), (XH, 2.7, b), (XH, 2.7, a), (1, 0, 0))
_qa(m, den_, (XH - .3, -HS, DN1), (XH - .3, -HS, DN0), (XH - .3, 1.9, DN0), (XH - .3, 1.9, DN1), (1, 0, 0)); hop6(m, XH - .4, XH + .24, 1.8, 2.72, DN1 + 1.9, DN0 - 1.9, DTB, DTN); g = np.random.default_rng(5)
for i in range(22): vien_gach(m, g.uniform(-51, XH - .6), 2.66, g.uniform(DN0 - 1.5, DN1 + 1.4), g.uniform(.5, 1.0), g.uniform(.2, .4), .5, g.uniform(-60, 60), g.uniform(-9, 9), g.uniform(-9, 9), g)
XT, ZT = -31.0, (DN0 - .9, DN1 + 1.0)                                                      # hai trụ gạch
for z in ZT: hop6(m, XT - .95, XT + .95, 0, .44, z + .95, z - .95, DTT, DTB); hop6(m, XT - .76, XT + .76, .44, 3.3, z + .76, z - .76, GDEN[2], DTB); hop6(m, XT - .92, XT + .92, 3.3, 3.62, z + .92, z - .92, DTB, DTN); hop6(m, XT - .55, XT + .55, 3.62, 3.84, z + .55, z - .55, DTB, DTN); tien(m, [(.30, 1.55), (.40, 1.62), (.40, 1.72), (.30, 1.79)], SATN, 14, 40, XT, z + .82)
MH['ham'] = m
aP = lambda k: Image.open(AIP + k + '.png').convert('RGBA'); cs = aP('cua_sat'); DTR = cs.crop((24, 46, 54, 76)); a = np.array(DTR); v, u = np.mgrid[0:30, 0:30]; a[np.hypot(u - 14.6, v - 14.8) > 12.6, 3] = 0; DTR = cat_(Image.fromarray(a))      # mặt đồng chạm rồng lấy từ ảnh cổng
def canh_sat(k, L=4.3, h=3.5, dao=1):                                                       # cánh cổng: song sắt thật, bản lề ở x = 0
    m = M(at); r = .09; X = lambda x: sorted((dao * x[0], dao * x[1])); hop6(m, *X((0, .2)), .12, h, r * 1.2, -r * 1.2, SAT); hop6(m, *X((L - .2, L)), .12, h - .1, r * 1.2, -r * 1.2, SAT)
    for y in (.24, 1.05, h - .55): hop6(m, *X((.1, L - .1)), y, y + .16, r, -r, SATN if y > 1 else SAT)
    for i in range(1, 10): x = L * i / 10; c = dao * x; t = h - .15 + .30 * math.sin(math.pi * i / 10); hop6(m, c - .05, c + .05, .2, t, .05, -.05, SAT if i % 2 else SATN); tien(m, [(.05, t), (.10, t + .06), (.0, t + .34)], SATN, 6, 20, c, 0)
    dun_khoi(m, DTR, .06, dao * L / 2, 1.30, .14, 1.02, sau=True); MH[k] = m
canh_sat('canh_bac', dao=1); canh_sat('canh_nam', dao=1); moc('ham')
chay('hac_pho_ma_do.py')
chay('hac_pho_ma_dat.py')
