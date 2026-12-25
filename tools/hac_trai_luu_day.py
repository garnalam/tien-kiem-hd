"""Bản đồ Hắc Vực 06 - Trại Lưu Đày (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/trai_luu_day_chot.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/hac_vuc/trai_luu_day/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_trai_luu_day.py <thu-muc-project>   ->  canh/hac_vuc/trai_luu_day/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Ngã ba đường trong rào cọc, năm nhà theo kiểu năm vùng, bếp lửa chung tựa mép vách. Bắc: Hắc Lâm, tây: Đầm Độc, đông: Núi Tro (cả ba chưa có, khóa)."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, moc_mai, hac_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/trai_luu_day/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/trai_luu_day/'; AIM = G + '/gen_ai/ban_do/hac_vuc/tien_dien/ai/'; aM = lambda k: Image.open(AIM + k + '.png').convert('RGBA'); AIN = G + '/gen_ai/ban_do/hac_vuc/trai_luu_day/ai/'; aN = lambda k: Image.open(AIN + k + '.png').convert('RGBA')
rng = np.random.default_rng(1706); moc_chung.rng = rng; at2 = Atlas(1024); at3 = Atlas(4096)
W0, D0 = 144., 112.
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
_src = open(os.path.join(here, 'hac_tien_dien.py'), encoding='utf8').read(); khuc = lambda a, b: exec(_src[_src.index(a):_src.index(b)], globals())      # mượn hàm của Tiền Điện
_hh = open(os.path.join(here, 'hac_huyet_hoa.py'), encoding='utf8').read(); khuc_hh = lambda a, b: exec(_hh[_hh.index(a):_hh.index(b)], globals())         # đá tảng vát của Huyết Hoa
XA_S = np.array((132., 116, 148)); nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n

# ======================== bố cục ========================
MEP = [(-80, 24.6), (-46, 24.6), (-40, 25.4), (-33, 26.4), (-22, 26.0), (-15, 28), (-7, 29.8), (7, 29.8), (15, 28), (23, 26.2), (34, 26.6), (40, 25.4), (46, 24.6), (80, 24.6)]
zmep = lambda x: np.interp(x, [p[0] for p in MEP], [p[1] for p in MEP])                      # mép vách nam
RX, RZ = 42., -29.                                                                         # rào cọc: x = +-RX, z = RZ
NHA = dict(go=(-32.6, -20.0, 30.), la=(-14.8, -20.6, 0.), san=(15.2, -20.8, 0.), dat=(32.8, -20.0, -26.), vai=(-29.6, 15.2, 16.))      # tâm x, tâm z, góc xoay
BEP = (0., 17.2); GHE = [(0, 12.2, 0.), (0, 23.0, 0.), (-6.6, 17.4, 90.), (6.6, 17.4, 90.)]; CHUM = (18.4, 11.4); BON = [('bon_hoa', -8.4, -10.0), ('bon_trong', 8.4, -10.0)]; BANG = (33.2, 9.0); PHOI = (26.2, 20.6); XE = (36.4, 18.6)
LUA = [(-7.4, -26.4), (7.4, -26.4), (-38.4, -6.6), (-38.4, 6.6), (38.4, -6.6), (38.4, 6.6)]
bdc = lambda X, Z, a, b, p, q: (1 - np.sqrt(((X - a) / p) ** 2 + ((Z - b) / q) ** 2)) * min(p, q)
def hop_(X, Z, x0, x1, z0, z1): return np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Z - z0, z1 - Z))
LOI = [(1.7, [(-29.2, -15.2), (-29.0, -12.4), (-30.2, -8.6), (-30.4, -3)]), (1.6, [(-14.8, -15.2), (-15.4, -11), (-14.6, -3)]), (1.7, [(15.2, -14.8), (15.8, -10.6), (15.0, -3)]), (1.7, [(30.7, -14.8), (30.4, -11.6), (31.6, -7.4), (31.4, -3)]),
       (2.0, [(-19.4, 3), (-19.8, 9.6), (-21.6, 17.6), (-24.6, 21.6), (-28.4, 21.8)]), (2.0, [(26.4, 3), (25.8, 9.6), (24.6, 14.6), (19, 14.6), (12, 15.4)]), (1.7, [(24.6, 14.6), (26.6, 18.2), (32.6, 17.8)]), (1.5, [(33.2, 3), (33.0, 10.4)])]      # lối mòn tới từng cửa, tới chum nước, dây phơi, bảng tin
def loi(X, Z):                                                                             # dương = trên đường nện
    s = np.maximum(4. - np.abs(Z), np.minimum(3.6 - np.abs(X), 1. - Z)); s = np.maximum(s, np.minimum(np.minimum(8.6 - np.abs(X) - np.abs(Z + 4) * 1.1, -Z - 2), 4.))      # góc ngã ba vát tròn
    s = np.maximum(s, np.maximum(hop_(X, Z, -4.4, 4.4, 0, 12), bdc(X, Z, 0, 17.4, 15.2, 10.6)))
    for w, ps in LOI:
        for (xa, za), (xb, zb) in zip(ps, ps[1:]): dx, dz = xb - xa, zb - za; t = np.clip(((X - xa) * dx + (Z - za) * dz) / (dx * dx + dz * dz), 0, 1); s = np.maximum(s, w - np.hypot(X - xa - t * dx, Z - za - t * dz))
    return s + .34 * np.sin(X * .43 + 1.3 * np.sin(Z * .31)) * np.sin(Z * .52 + X * .11) + .16 * np.sin(X * 1.1 - Z * .7)      # mép đường đi lâu ngày, không thẳng tắp

# ======================== mặt đất ========================
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 46); k = 4; Xc, Zc = X[::k, ::k], Z[::k, ::k]; lon = lambda c: nd.zoom(c, k, order=1)[:X.shape[0], :X.shape[1]]; r = np.kron(np.random.default_rng(6).random((X.shape[0] // 2, X.shape[1] // 2)), np.ones((2, 2)))
    s = lon(loi(Xc, Zc)).astype(np.float32); L = lum(a); L = (L / L.mean())[..., None]; trong_ = np.minimum(RX - np.abs(X), Z - RZ)
    dat = L ** .85 * np.array((148., 127, 140)); dat *= (1 - .08 * (n0 > .6) + .06 * (n1 > .9))[..., None]                     # đất trong trại: nâu tím ấm
    q = (r > .982) & (s < -.4); dat[q] *= 1.17; q2 = np.roll(q, 2, 0); dat[q2] *= .86                                       # gốc cỏ khô lấm tấm
    e = s + .40 * np.round(n1 * 2) / 2 + .20 * n0; dg = L ** .7 * np.array((196., 174, 172)); vet = nac(np.exp(-((np.abs(np.abs(Z) - 1.35) + .22 * n1) / .30) ** 2), 4) * (np.abs(Z) < 3) * np.clip((np.abs(X) - 4) / 7, 0, 1); dg *= (1 - .11 * vet)[..., None]      # vệt bánh xe kéo trên đường đông tây
    m1, m2 = nac((e + .8) / .8, 4), nac((e + .05) / .5, 4); giua = L * np.array((170., 148, 154)); a = dat * (1 - m1[..., None]) + giua * m1[..., None]; a = a * (1 - m2[..., None]) + dg * m2[..., None]
    ng = nac((-trong_ + .3 * n1) / 1.2, 4) * (s < -.2); bac = L * np.array((112., 98, 124)); tro = L * np.array((150., 144, 152)); lay = L * np.array((92., 92, 118)); to_ = np.where((X > RX)[..., None], tro, np.where((X < -RX)[..., None], lay, bac)); a = a * (1 - ng[..., None]) + to_ * ng[..., None]      # ngoài rào: bắc đất rừng, tây đất lầy, đông tro xám
    for x, z, p, q_ in ((-50, -12.5, 4.4, 5.), (-53, 11.8, 5.6, 4.2), (-60, -7.6, 4., 2.6), (-47.4, 19.4, 2.6, 2.), (-62, -22, 7, 5.)):      # vũng nước đọng phía Đầm Độc
        v = bdc(X, Z, x, z, p, q_) + .5 * n1; w = nac(v / .5, 3) * (v > 0); nuoc = np.array((62., 72, 108)) * (1 + .10 * (n0 > .4))[..., None]; a = a * (1 - w[..., None]) + nuoc * w[..., None]; a[(v > -.32) & (v < 0)] *= .80; a[(v > .1) & (v < .26)] *= 1.22
    for k_, (x, z, g_) in NHA.items():
        c, t = math.cos(math.radians(g_)), math.sin(math.radians(g_)); U_, V_ = (X - x) * c - (Z - z) * t, (X - x) * t + (Z - z) * c; w, h = dict(go=(4.4, 4.9), la=(5.0, 4.6), san=(5.6, 3.6), dat=(4.6, 4.9), vai=(5.0, 4.6))[k_]
        qv = np.hypot(np.maximum(np.abs(U_) - w, 0), np.maximum(np.abs(V_) - h, 0)); a = a * (1 - .40 * np.exp(-qv / .9))[..., None]
    for x0, x1, z0, z1 in [(x - 3.8, x + 3.8, z - 1.2, z + 1.2) for _, x, z in BON] + [(CHUM[0] - 2.4, CHUM[0] + 2.4, CHUM[1] - 1, CHUM[1] + 1), (XE[0] - 1.6, XE[0] + 1.6, XE[1] - 1, XE[1] + 1)] + [(x - .8, x + .8, z - .8, z + .8) for x, z in LUA]: a = bong_(a, X, Z, x0, x1, z0, z1, .30, .5)
    for x, z, g_ in GHE: w, h = (2.6, .5) if g_ == 0 else (.5, 2.6); a = bong_(a, X, Z, x - w, x + w, z - h, z + h, .30, .4)
    a = bong_(a, X, Z, -RX - .3, RX + .3, RZ - .3, RZ + .3, .34, .8) if False else a * (1 - .34 * np.exp(-np.abs(Z - RZ) / .7) * (np.abs(X) < RX) * (np.abs(X) > 5) - .30 * np.exp(-np.abs(np.abs(X) - RX) / .6) * (Z > RZ) * (np.abs(Z) > 5))[..., None]
    ro = np.hypot(X - BEP[0], (Z - BEP[1]) * 1.1) + .3 * n1; a[ro < 2.0] *= .72; a = a * (1 - .16 * nac(1 - np.abs(ro - 2.6) / 1.2, 4))[..., None]                                       # quanh bếp ám than
    a *= (1 - .55 * nac((np.maximum(np.abs(X) - 50, 0) + np.maximum(-Z - 40, 0)) / 14, 24))[..., None]; a *= (1 - .85 * nac((Z - 32.) / 5, 20))[..., None]; return a
TRN0, _raw = np.array((.94, .89, .90), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_tl_nen.npy')
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; san = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255).astype(np.uint8); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san; moc('nen')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z + D0 / 2) / D0); XS = list(np.arange(-72, 73, 3.))
for xa, xb in zip(XS, XS[1:]): _quad_dinh(m, [(xa, 0, zmep(xa) + .4), (xb, 0, zmep(xb) + .4), (xb, 0, -56), (xa, 0, -56)], [uv0(*p) for p in ((xa, zmep(xa) + .4), (xb, zmep(xb) + .4), (xb, -56), (xa, -56))], [(0, 1, 0)] * 4)
for x0, x1, u in ((-120, -72, .002), (72, 120, .998)): _quad_dinh(m, [(x0, 0, 25.5), (x1, 0, 25.5), (x1, 0, -56), (x0, 0, -56)], [(u, v) for v in (uv0(0, 25.5)[1],) * 2 + (0, 0)], [(0, 1, 0)] * 4)
_quad_dinh(m, [(-120, -24, 100), (120, -24, 100), (120, -24, 20), (-120, -24, 20)], [(.5, .999)] * 4, [(0, 1, 0)] * 4)      # đáy vách tối
for xa, xb in zip(XS, XS[1:]): _quad_dinh(m, [(xa, -24, zmep(xa) + .5), (xb, -24, zmep(xb) + .5), (xb, .0, zmep(xb) + .4), (xa, .0, zmep(xa) + .4)], [(.5, .999)] * 4, [(0, 0, 1)] * 4)      # vách tối phía sau hàng trụ, che khe hở
MH['mat_san'] = m

# ======================== vách nam: hàng trụ đá đen tụt dần xuống ========================
khuc("def mat_tuong(m,", "PD = tham(aM('phu_dieu')"); khuc('VN = van_da(aM(', "g = np.random.default_rng(88); m = M(at3)"); khuc_hh('TD_ = VN.crop(', "g = np.random.default_rng(89); m = M(at3)")
g = np.random.default_rng(91); m = M(at3); XA_S = np.array((40., 32, 58))      # càng xuống sâu càng tối
for j, (dz, y1, cao) in enumerate(((.8, .62, .45), (2.7, -2.4, .9), (4.7, -6.0, 1.3), (6.9, -10.2, 1.5), (9.4, -14.6, 1.6), (12., -18.6, 1.6))):
    for x in np.arange(-78 + (j % 2) * .9, 79, 1.75 + .1 * j):
        x_ = x + g.uniform(-.35, .35); r_ = g.uniform(.95, 1.35) * (1 + .06 * j); y_ = y1 + g.uniform(-cao, cao) * .7; lang(m, x_, zmep(x_) + dz + g.uniform(-.3, .3), r_, max(-24, y_ - 9.), y_, int(g.integers(7)), int(g.integers(5)), (0, .20, .38, .54, .68, .78)[j])
for x in np.arange(-44, 45, 1.5):                                                          # đá tảng thấp kê dọc mép, ngồi được mà không che người
    if g.random() < .75: tang(m, x + g.uniform(-.4, .4), zmep(x) + g.uniform(-.1, .5), g.uniform(.6, 1.1), g.uniform(.45, 1.05), g)
MH['vach_nam'] = m; XA_S = np.array((132., 116, 148)); moc('vach')
m = M(at3)                                                                                 # ngoài rào: đá rải thưa, gò tro phía đông, vách xa phía bắc
for e in (-1, 1):
    for _ in range(46):
        x, z = e * g.uniform(44, 70), g.uniform(-44, 22)
        if abs(z) < 6.4 or e < 0 and max(float(bdc(np.array(x), np.array(z), *q)) for q in ((-50, -12.5, 4.4, 5.), (-53, 11.8, 5.6, 4.2), (-47.4, 19.4, 2.6, 2.))) > -.6: continue
        tang(m, x, z, g.uniform(.8, 2.0), g.uniform(.5, 1.5) + max(0, abs(x) - 52) * .10, g)
for x in np.arange(-86, 87, 2.4):
    for z, h, mo in ((-50.5, 7, .10), (-53.5, 11, .22), (-57, 17, .40)): lang(m, x + g.uniform(-.8, .8), z + g.uniform(-.6, .6), g.uniform(1.4, 2.1) * (1 + mo), -.1, h * g.uniform(.7, 1.2), int(g.integers(7)), int(g.integers(5)), mo)
for e in (-1, 1):
    for z in np.arange(-48, 24, 2.3):
        for j, x in enumerate((66, 69.5, 74)):
            if abs(z) > 7 + j: lang(m, e * (x + g.uniform(-.7, .7)), z, g.uniform(1.5, 2.3), -.1, (3 + 3 * j) * g.uniform(.7, 1.3), int(g.integers(7)), int(g.integers(5)), .1 + .1 * j)
MH['da_ngoai'] = m; moc('da ngoai')
chay('hac_trai_luu_day_do.py')
chay('hac_trai_luu_day_dat.py')
