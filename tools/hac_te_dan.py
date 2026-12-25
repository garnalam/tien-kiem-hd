"""Bản đồ Hắc Vực 03 - Phế Thành: Tế Đàn (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/te_dan_chot.png,
   bố cục duyệt 22/12/2026: gen_ai/ban_do/hac_vuc/te_dan/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_te_dan.py <thu-muc-project>   ->  canh/hac_vuc/te_dan/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đàn đá tròn cao một bậc, sao năm cánh lát phẳng, năm cột ở năm đầu sao. Bắc: bậc rộng lên cổng Ma Cung (khóa). Nam: Phố Ma.
   Lá chắn vùng nào yếu thì cột vùng ấy nứt: Kim, Hỏa mất đoàn trưởng; Thủy bị máu quỷ làm bẩn trụ trấn."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, hac_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/te_dan/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/te_dan/'; AIT = G + '/gen_ai/ban_do/hac_vuc/te_dan/ai/'
rng = np.random.default_rng(1603); moc_chung.rng = rng; at2 = Atlas(4096); at3 = Atlas(4096)
W0, D0 = 136., 104.; DN = 4.2
CX, CZ, RD, RC, HD_ = 0., 2., 21., 15.4, 1.6                                               # tâm đàn, bán kính đàn, bán kính vòng cột, cao đàn
BN, ZN0, ZN1 = 6., 27.4, 23.4                                                              # bậc nam: nửa rộng, chân, đỉnh
BB_, ZB0, ZB1, HC = 9., -19.4, -32.6, 6.4                                                  # bậc bắc: nửa rộng, chân (trên đàn), đỉnh; cao thềm cổng
XTH = 19.                                                                                  # nửa rộng thềm cổng Ma Cung
COT = [(CX + RC * math.sin(2 * math.pi * i / 5), CZ - RC * math.cos(2 * math.pi * i / 5)) for i in range(5)]      # Kim, Mộc, Thủy, Hỏa, Thổ (theo chiều kim đồng hồ từ bắc)
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
el = lambda X, Z, cx, cz, rx, rz: np.hypot((X - cx) / rx, (Z - cz) / rz)

# ======================== mặt đất ========================
# đống gạch đổ: tâm, bán kính, cao, số viên
DONG = [(-27., -31.6, 7.4, 3.4, 1.7, 120), (-39., -30.6, 6.6, 4.4, 2.3, 130), (27.4, -31.6, 7.4, 3.4, 1.7, 120), (39.4, -30.4, 6.4, 4.6, 2.3, 130), (-43.6, -14., 5.0, 6.6, 2.0, 110), (43.4, -2., 5.0, 7.0, 2.1, 120), (-44.4, 3., 4.6, 6.4, 1.5, 80), (43.8, -17., 4.6, 5.4, 1.6, 80),
        (-43., 31., 8.0, 8.4, 2.9, 220), (-30., 37.6, 8.6, 4.4, 1.7, 130), (-17., 39.2, 5.4, 2.6, 1.0, 50), (43., 32., 8.0, 8.2, 2.9, 220), (30., 37.8, 8.6, 4.4, 1.7, 130), (17., 39.4, 5.4, 2.6, 1.0, 50)]
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 16); l = np.zeros(X.shape); r = np.hypot(X - CX, Z - CZ)
    for ds, w in (([(0, 30.6), (-15, 27.6), (-26, 20), (-30, 6), (-27, -10), (-22, -20), (-21, -25)], 1.5), ([(0, 30.6), (15, 27.6), (26, 20), (30, 6), (27, -10), (22, -20), (21, -25)], 1.5)): l = np.maximum(l, np.clip(1.25 - gan_duong(X, Z, ds) / w + .24 * np.round(n1 * 2) / 2, 0, 1))
    a = tron_(a, np.array((158., 141, 163)), np.round(l * 4) / 4 * .42)
    for cx, cz, rx, rz, h, *_ in DONG: s = np.clip(1.24 - el(X, Z, cx, cz, rx, rz) + .10 * n1, 0, 1); a *= (1 - .34 * np.round(s * 5) / 5)[..., None]
    a = duong_da(a, X, Z, [(-DN, DN, ZN0 - .6, 60.)], 81); k = n0 * .6 + n1 * .5 + .8 * np.exp(-np.abs(np.abs(X) - DN) / .8) * (Z > ZN0); a = tro_phu(a, X, Z, .20 * (k > .85) + .20 * (k > 1.25))
    a *= (1 - .40 * np.exp(-np.clip(r - RD - .3, 0, 9) / .8) * (r > RD) * (r < RD + 5))[..., None]
    for b in [(-BN - 1.3, BN + 1.3, ZN1, ZN0, .26, .5), (-BB_ - 1.3, BB_ + 1.3, ZB1, ZB0, .36, .8), (-XTH, XTH, -46, ZB1, .40, 1.0), (-68, 68, -46, -34.6, .34, 1.2)] + [(x - .8, x + .8, z - .8, z + .8, .30, .5) for x, z in TRU_LUA if z > -30]: a = bong_(a, X, Z, *b)
    a *= (1 - .34 * np.round(np.clip((np.abs(X) - 45 + 1.6 * n1 + 1.2 * n0) / 12, 0, 1) * 6) / 6)[..., None]; q = np.maximum(np.abs(X) - 42.5, Z - 38.5) + .8 * n1; duong_ = np.abs(X) < DN + .1; a *= (1 - .42 * np.round(np.clip(q / 5, 0, 1) * 5) / 5 * ~duong_)[..., None]; a *= (1 - .5 * np.round(np.clip((Z - 39.5) / 4, 0, 1) * 6) / 6)[..., None]
    return tro_phu(a, X, Z, np.round(np.clip((-Z - 38) / 14, 0, 1) * 8) / 8 * .9, XA_S)      # sau tường: chìm dần vào sương
XA_S = np.array((132., 116, 148)); TRN = np.array((.82, .86, .84))
TRU_LUA = [(-8.6, 26.0), (8.6, 26.0), (-11.9, -18.9), (11.9, -18.9), (-18.6, -14.4), (18.6, -14.4), (-10.9, -34.2), (10.9, -34.2)]      # trụ chậu lửa
r0, r1 = 0, round(D0 / U); TRN0, _raw = np.array((.885, .915, .905), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_td_nen.npy')
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    san = np.zeros((round(D0 / U), round(W0 / U), 3), np.uint8); san[:] = np.array(DATV) * .5; yy, xx = np.mgrid[r0:r1, 0:round(W0 / U)]; san[r0:r1] = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san; moc('nen')
class _A1: n = 1.
m = M(_A1); P_ = [(-68, 52), (68, 52), (68, -52), (-68, -52)]; _quad_dinh(m, [(x, 0, z) for x, z in P_], [((x + W0 / 2) / W0, (z + D0 / 2) / D0) for x, z in P_], [(0, 1, 0)] * 4)
for x0, x1, u in ((-110, -68, .002), (68, 110, .998)): _quad_dinh(m, [(x0, 0, 52), (x1, 0, 52), (x1, 0, -52), (x0, 0, -52)], [(u, .999), (u, .999), (u, .001), (u, .001)], [(0, 1, 0)] * 4)      # nối dài nền tối ra hai bên
MH['mat_san'] = m

# ======================== mặt đàn: đá lát, vòng tròn, ngôi sao ========================
def sao_kc(X, Z):                                                                          # khoảng cách tới năm nét sao (nối tâm hai cột cách nhau một cột)
    d = np.full(X.shape, 99., np.float32); doc = np.zeros(X.shape, np.float32)
    for i in range(5):
        (ax, az), (bx, bz) = COT[i], COT[(i + 2) % 5]; L = math.hypot(bx - ax, bz - az); ux, uz = (bx - ax) / L, (bz - az) / L; t = (X - ax) * ux + (Z - az) * uz; k = np.where((t > 0) & (t < L), np.abs((X - ax) * -uz + (Z - az) * ux), 99.); s = k < d; d = np.where(s, k, d); doc = np.where(s, t + i * 40, doc)
    return d, doc
def f_dan(X, Z):
    a, n0, n1 = lat_da(X, Z, 47, (.80, 1.05), (1.1, 1.9), (121., 107, 131), .12); r = np.hypot(X - CX, Z - CZ); q = np.degrees(np.arctan2(X - CX, CZ - Z)) % 360; k = n0 * .6 + n1 * .5; a *= (1 + .06 * np.clip(1 - r / 15, 0, 1))[..., None]
    a = tro_phu(a, X, Z, .16 * (k > 1.0) + .20 * (k > 1.5)); vong = np.abs(r - 17.6) < .13; a[vong] = np.array((146., 131, 153)) * (1 + .05 * np.round(n1[vong] * 2) / 2)[:, None]; a[(np.abs(r - 17.6) >= .13) & (np.abs(r - 17.6) < .19)] *= .78      # vòng mảnh
    v = r > RD - 1.5; o = np.floor(q / 5.0); rr = np.random.default_rng(12).uniform(.93, 1.06, 100)[o.astype(int) % 100]; m_ = np.array((142., 126, 149)) * (rr * (1 + .03 * np.round(n1 * 2) / 2))[..., None]; m_[((q / 5.0 - o) * math.radians(5.0) * r < .06) | (r < RD - 1.44)] *= .72; m_[(r > RD - 1.44) & (r < RD - 1.36)] *= 1.10; a[v] = m_[v]      # hàng đá viền chân lan can
    d, doc = sao_kc(X, Z); s = d < .30; o = np.floor(doc / 1.5); rr = np.random.default_rng(13).uniform(.93, 1.05, 300)[o.astype(int) % 300]; t = np.array((214., 200, 206)) * (rr * (1 + .035 * np.round(n1 * 2) / 2))[..., None]; t[(doc / 1.5 - o) * 1.5 < .06] *= .80; t[d > .24] *= .93; a[(d >= .30) & (d < .38)] *= .66; a[s] = t[s]      # sao đá trắng, từng phiến dài
    for x, z in COT: a *= (1 - .36 * np.exp(-np.clip(np.hypot(X - x, Z - z) - 2.2, 0, 9) / .5))[..., None]
    a = bong_(a, X, Z, -BB_ - 1.3, BB_ + 1.3, -40, ZB0, .30, .6); g_ = np.exp(-np.clip(RD - .7 - r, 0, 9) / .5) * (np.abs(X) > BN + 1); a *= (1 - .26 * g_)[..., None]; return a
def dem(ten, f):
    p = os.path.join(os.environ.get('DEM', ''), ten + '.npy')
    def g_(X, Z):
        if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(p): return np.load(p).astype(np.float32) * TRN.astype(np.float32)
        a = f(X, Z); os.environ.get('DEM') and np.save(p, a.clip(0, 255).astype(np.uint8)); return a * TRN
    return g_
n_ = round(2 * RD / U); xx, zz = np.meshgrid(((np.arange(n_) + .5) * U - RD + CX).astype(np.float32), ((np.arange(n_) + .5) * U - RD + CZ).astype(np.float32)); TD = YS(dem('hac_td_dan', f_dan)(xx, zz)); del xx, zz
mt = M(at2); ax, ay = at2.patch(TD); N_D = 72; vt = lambda i, r: (CX + r * math.sin(2 * math.pi * i / N_D), CZ - r * math.cos(2 * math.pi * i / N_D)); uv_ = lambda x, z: (ax + (x - CX + RD) / U, ay + (z - CZ + RD) / U)
for i in range(N_D):                                                                       # chia vành cho mặt không bị kéo dài
    for ra, rb in ((0, 7), (7, 14), (14, RD - .02)):
        q = [vt(i, ra), vt(i + 1, ra), vt(i + 1, rb), vt(i, rb)]; _quad_dinh(mt, [(x, HD_, z) for x, z in q], [uv_(x, z) for x, z in q], [(0, 1, 0)] * 4)
def f_them(X, Z): a, n0, n1 = lat_da(X, Z, 33, mau=(116., 102, 126)); k = n0 * .6 + n1 * .5; a = tro_phu(a, X, Z, .22 * (k > 1.0) + .24 * (k > 1.5)); return bong_(a, X, Z, -13.6, 13.6, -44, -36.2, .34, .7)
mat_ngang(mt, -XTH, XTH, ZB1, -46., HC, dem('hac_td_them', f_them), 40.)
f_noi = lambda X, Z: lat_da(X, Z, 58, (.80, 1.05), (1.1, 1.9), (121., 107, 131), .08)[0] * TRN
mat_ngang(mt, -BN, BN, ZN1, CZ + math.sqrt(RD ** 2 - BN ** 2) - .5, HD_ - .012, f_noi); mat_ngang(mt, -BB_, BB_, CZ - math.sqrt(RD ** 2 - BB_ ** 2) + .5, ZB0, HD_ - .012, f_noi); MH['mat_dan'] = mt; moc('mat dan')      # hai chỗ nối từ vành tròn ra bậc

# ======================== thành đàn, lan can, bậc ========================
def mat_tuong(m, x0, x1, y0, y1, z0, z1, seed, vo=0, sang=1.):                             # mặt gạch quay ra nam, chân ở z0, đỉnh ở z1
    n = math.ceil((x1 - x0) / 16.); e = np.linspace(x0, x1, n + 1); h = max(4, round((y1 - y0) * .839 / U))
    for i, (a, b) in enumerate(zip(e, e[1:])): _qa(m, tuong(round((b - a) / U), h, seed + i, max(0, round(vo * (b - a) / 16)), sang), (a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), (0, (z0 - z1) / (y1 - y0), 1))
def da_mu(m, x0, x1, y, z0, z1, h, seed, buoc=1.7, khuyet=.06):                            # hàng đá mũ sáng từng phiến một
    g = np.random.default_rng(seed); x = x0
    while x < x1 - .05:
        w = min(x1 - x, buoc * g.uniform(.78, 1.2)); w = x1 - x if x1 - x - w < .5 else w; q = g.random(); hh = h * g.uniform(.88, 1.12); mat = (DTN, DTB, DTN)[int(g.integers(3))]
        hop6(m, x + .02, x + w - .02, y, y + (hh * .35 if q < khuyet else hh), z0 + g.uniform(-.04, .05), z1, DTB, BVUN[1] if q < khuyet else mat); x += w
def cung(m, r_ngoai, r_trong, y0, y1, a0, a1, mat, tren, n):                               # khối cong theo vành đàn: mặt ngoài, mặt trong, mặt trên; góc độ tính từ bắc theo chiều kim đồng hồ
    g = np.linspace(math.radians(a0), math.radians(a1), n + 1); P = lambda q, r, y: (CX + r * math.sin(q), y, CZ - r * math.cos(q)); L = abs(g[1] - g[0]) * r_ngoai; h = max(3, round((y1 - y0) * .839 / U)); W = mat.width; w = max(3, round(L / U))
    for i, (a, b) in enumerate(zip(g, g[1:])):
        c = (a + b) / 2; nx, nz = math.sin(c), -math.cos(c); u0 = (i * w) % max(1, W - w - 1); t = mat.crop((u0, max(0, mat.height - h), u0 + w, mat.height)) if mat.height >= h else lat2(mat, w, h)
        _qa(m, t, P(b, r_ngoai, y0), P(a, r_ngoai, y0), P(a, r_ngoai, y1), P(b, r_ngoai, y1), (nx, 0, nz)); r_trong is not None and _qa(m, t, P(a, r_trong, y0), P(b, r_trong, y0), P(b, r_trong, y1), P(a, r_trong, y1), (-nx, 0, -nz))
        if r_trong is not None: _qa(m, lat2(tren, w, max(3, round((r_ngoai - r_trong) / U))), P(b, r_ngoai, y1), P(a, r_ngoai, y1), P(a, r_trong, y1), P(b, r_trong, y1), (0, 1, 0))
GA_N, GA_B = math.degrees(math.asin((BN + 1.25) / RD)), math.degrees(math.asin((BB_ + 1.25) / RD))      # nửa góc chừa cho bậc nam, bậc bắc
CUNG = [(GA_B, 180 - GA_N), (180 + GA_N, 360 - GA_B)]; THD = tuong(1500, round(HD_ * .839 / U) + 2, 91, 2, 1.06); LC = YS(np.array(tuong(420, 40, 92, 0, 1.34).convert('RGB')).astype(float) * .55 + np.array((132., 117, 142)) * .45)
m = M(at); BUOC = 12.6; TRU = []
for a0, a1 in CUNG:
    n = round((a1 - a0) / BUOC); e = np.linspace(a0, a1, n + 1); cung(m, RD + .30, None, 0, HD_ - .10, a0 - 2, a1 + 2, THD, None, 6 * n); cung(m, RD + .46, RD - .34, HD_ - .22, HD_ + .06, a0, a1, DTB, DTN, 6 * n); cung(m, RD + .44, RD + .28, 0, .34, a0, a1, DTT, DTB, 6 * n)
    for j, (p, q) in enumerate(zip(e, e[1:])):
        gay = (j * 7 + int(a0)) % 9 == 4; cung(m, RD + .20, RD - .14, HD_ + .06, HD_ + .80, p + .9, q - .9, LC, DTB, 4)
        if gay: c = (p + q) / 2; cung(m, RD + .34, RD - .28, HD_ + .80, HD_ + 1.02, p + .9, c - 1.6, DTB, DTN, 2)      # tay vịn sứt một đoạn
        else: cung(m, RD + .34, RD - .28, HD_ + .80, HD_ + 1.02, p + .9, q - .9, DTB, DTN, 4)
    for p in e: TRU.append(p)
for p in TRU:                                                                              # trụ lan can
    a = math.radians(p); i0 = len(m.v); hop6(m, -.44, .44, -HD_, .12, .44, -.44, DTB, DTN); hop6(m, -.36, .36, .12, 1.22, .36, -.36, LC, DTB); hop6(m, -.46, .46, 1.22, 1.42, .46, -.46, DTN); hop6(m, -.26, .26, 1.42, 1.62, .26, -.26, DTB, DTN); xoay3(m, i0, CX + (RD + .03) * math.sin(a), HD_, CZ - (RD + .03) * math.cos(a), -p)
MH['lan_can'] = m; m = M(at); thang(m, BN * 2, HD_, ZN0 - ZN1, 0, ZN0)
for e in (-1, 1):                                                                          # bậc nam: tường bên, trụ
    a, b = sorted((e * BN, e * (BN + 1.2))); xien(m, a, b, ZN0 + .1, 0, ZN1, HD_, .56, GT1, DTN); hop6(m, a, b, 0, HD_ + .56, ZN1, CZ + math.sqrt(RD ** 2 - (BN + 1.2) ** 2) - .3, GT1, DTN); c_ = e * (BN + .6)
    for z, y, h in ((ZN0 + .1, 0, 1.3), (ZN1 + .2, HD_, 1.3)): hop6(m, c_ - .8, c_ + .8, y - (y > 0) * HD_, y + .3, z + .8, z - .8, DTT, DTB); hop6(m, c_ - .64, c_ + .64, y + .3, y + h, z + .64, z - .64, GT1, DTB); hop6(m, c_ - .8, c_ + .8, y + h, y + h + .24, z + .8, z - .8, DTN); hop6(m, c_ - .46, c_ + .46, y + h + .24, y + h + .46, z + .46, z - .46, DTB, DTN)
i0 = len(m.v); thang(m, BB_ * 2, HC - HD_, ZB0 - ZB1, 0, ZB0); m.v[i0:] = [np.asarray(p, float) + (0, HD_, 0) for p in m.v[i0:]]
for e in (-1, 1):                                                                          # bậc bắc
    a, b = sorted((e * BB_, e * (BB_ + 1.3))); xien(m, a, b, ZB0 + .1, HD_, ZB1, HC, .60, GT1, DTN); hop6(m, a, b, 0, HD_ + .4, ZB0 + .1, ZB1, GT1, DTB); c_ = e * (BB_ + .65); hop6(m, *sorted((e * (BB_ + .1), e * (BB_ + 1.24))), 0, HD_ - .03, CZ - math.sqrt(RD ** 2 - (BB_ + 1.2) ** 2) + .3, ZB0, GT1, DTB)
    for z, y, h in ((ZB0 + .1, HD_, 1.5), (ZB1 + .4, HC, 1.3)): hop6(m, c_ - .88, c_ + .88, y - .2, y + .34, z + .88, z - .88, DTT, DTB); hop6(m, c_ - .72, c_ + .72, y + .34, y + h, z + .72, z - .72, GT1, DTB); hop6(m, c_ - .88, c_ + .88, y + h, y + h + .26, z + .88, z - .88, DTN); hop6(m, c_ - .5, c_ + .5, y + h + .26, y + h + .5, z + .5, z - .5, DTB, DTN)
MH['bac_thang'] = m; m = M(at)
for e, sd in ((-1, 40), (1, 60)):                                                          # tường kè thềm cổng, hai bên bậc và hông
    a, b = sorted((e * (BB_ + 1.3), e * XTH)); mat_tuong(m, a, b, 0, HC - .1, ZB1 + .7, ZB1 + .2, sd, 1.2); hop6(m, a, b, 0, .42, ZB1 + 1.1, ZB1 + .6, DTT, DTB); da_mu(m, a, b, HC - .24, ZB1 + .5, ZB1 - .5, .46, sd + 9)
    x = e * XTH; q = (ZB1 + .5, -46.) if e < 0 else (-46., ZB1 + .5); _qa(m, tuong(round((ZB1 + 46.5) / U), round(HC * .839 / U), sd + 5, 1), *((x, 0, -46.), (x, 0, ZB1 + .5), (x, HC, ZB1 + .5), (x, HC, -46.)) if e < 0 else ((x, 0, ZB1 + .5), (x, 0, -46.), (x, HC, -46.), (x, HC, ZB1 + .5)), (e, 0, 0))
MH['tuong_ke'] = m; moc('thanh dan, bac')
chay('hac_te_dan_do.py')
chay('hac_te_dan_dat.py')
