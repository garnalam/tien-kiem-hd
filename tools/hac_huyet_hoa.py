"""Bản đồ Hắc Vực 05 - Cánh Đồng Huyết Hoa (ảnh chốt gen_ai/ban_do/hac_vuc/y_tuong/huyet_hoa_chot.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/hac_vuc/huyet_hoa/ban_phac_bo_cuc.png). Đồ nghề: tools/hac_chung.py.
   py -X utf8 tools/hac_huyet_hoa.py <thu-muc-project>   ->  canh/hac_vuc/huyet_hoa/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đường đất uốn vòng qua biển hoa, gò cột xích ở giữa cao 1,4. Đông: tạm sang Cổng Đổ (sau này là Trại Bệnh). Nam: lối kín Vô Đáy Uyên (khóa)."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import tho_chung, moc_chung, moc_mai, hac_chung, time, sys
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/hac_vuc/huyet_hoa/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hac_vuc/huyet_hoa/'; AIM = G + '/gen_ai/ban_do/hac_vuc/tien_dien/ai/'; aM = lambda k: Image.open(AIM + k + '.png').convert('RGBA'); AIN = G + '/gen_ai/ban_do/hac_vuc/huyet_hoa/ai/'; aN = lambda k: Image.open(AIN + k + '.png').convert('RGBA')
rng = np.random.default_rng(1705); moc_chung.rng = rng; at2 = Atlas(1024); at3 = Atlas(4096)
W0, D0 = 136., 104.; HG = 1.4                                                              # cao gò
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
_src = open(os.path.join(here, 'hac_tien_dien.py'), encoding='utf8').read(); khuc = lambda a, b: exec(_src[_src.index(a):_src.index(b)], globals())      # mượn hàm của Tiền Điện
XA_S = np.array((132., 116, 148)); nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n

# ======================== hình dạng lối đi ========================
VONG = [(0, 25), (-12, 21.5), (-20.6, 15), (-22.6, 6), (-19.8, -4), (-15, -13), (-6, -17.4), (7, -17.4), (18, -14.5), (25, -8), (26.5, 2), (23, 12), (13, 20.5)]
def khep(ds, n=8):                                                                         # đường cong khép kín đi qua mọi điểm
    P = np.array(ds, float); o = []
    for i in range(len(P)):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % len(P)], P[(i + 2) % len(P)]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [o[0]])
VC = khep(VONG); DONG_ = np.array([(25.5, 4.6), (30, 6.6), (34, 8.1), (38, 8.6), (52, 8.6)]); BAI = [(0, -19.3, 15., 5.0), (-28, 5.4, 9.4, 6.4), (26, -10.6, 9., 5.6)]; GX, GZ, GA, GB = 0., 2., 13.4, 9.6; BG, ZB0, ZB1 = 3.0, 15.0, 11.3      # gò; bậc gò: nửa rộng, chân, đỉnh
def cach(X, Z, ds):                                                                        # khoảng cách tới đường gấp khúc
    o = np.full(np.shape(X), 1e9)
    for a, b in zip(ds, ds[1:]): e = b - a; t = np.clip(((X - a[0]) * e[0] + (Z - a[1]) * e[1]) / (e @ e), 0, 1); o = np.minimum(o, np.hypot(X - a[0] - t * e[0], Z - a[1] - t * e[1]))
    return o
bdc = lambda X, Z, a, b, p, q: (1 - np.sqrt(((X - a) / p) ** 2 + ((Z - b) / q) ** 2)) * min(p, q)
def di(X, Z):                                                                              # dương = trong lối đi, đơn vị gần bằng khoảng cách tới mép
    s = np.maximum(3.3 - cach(X, Z, VC), 2.8 - cach(X, Z, DONG_))
    for b in BAI: s = np.maximum(s, bdc(X, Z, *b))
    for a, b, n in NHA.values(): s = np.maximum(s, np.minimum(np.minimum(X - a + 2.6, a + 2.6 - X), np.minimum(Z - b - 3.4, b + 7.4 - Z)))      # lối từ bậc nhà ra bãi
    return np.maximum(s, np.maximum(np.minimum(2.4 - np.abs(X), Z - 23), np.minimum(np.minimum(2.7 - np.abs(X), Z - 13.2), 26 - Z)))
go_ = lambda X, Z: bdc(X, Z, GX, GZ, GA, GB)
DOI = [[(-44, -40), (44, -40), (44, -27), (38, -29), (33, -31.6), (20, -33.6), (12, -35), (-12, -35), (-20, -33), (-30, -31), (-37, -26), (-40, -18), (-44, -14)], [(44, -27), (40, -22), (39, -12), (41, -4), (40, 2), (44, 4.4)], [(44, 12.6), (39, 15), (37.6, 24), (31, 30), (20, 32.4), (10, 34), (3.6, 30.6), (2.9, 35), (3.2, 40), (44, 40)], [(-44, -14), (-41, -4), (-42, 8), (-39, 18), (-36, 26), (-27, 31), (-14, 33.4), (-5.4, 31), (-2.9, 32.6), (-3.2, 40), (-44, 40)]]
def trong_dg(x, z, ps): return sum(((b > z) != (f > z)) and x < (e - a) * (z - b) / (f - b) + a for (a, b), (e, f) in zip(ps, ps[1:] + ps[:1])) % 2 == 1
def vao_doi(x, z): return min([float(cach(np.array(x), np.array(z), np.array(q + q[:1], float))) for q in DOI if trong_dg(x, z, q)] or [-1.])
NHA = dict(chung=(0., -28.6, 5), thuoc=(-31.6, -6.4, 3), nghi=(28., -19.4, 3)); RONG = 3.5      # tâm x, tâm z, số gian
def trong_nha(x, z, le=.5): return any(abs(x - a) < n * RONG / 2 + .9 + le and b - 3.4 - le < z < b + 4.3 + le for a, b, n in NHA.values())
CAY = [('cay_so', -36.6, -15.4), ('cay_so_n', -34.6, 21.6), ('cay_so', 34.4, 21.4), ('cay_so_n', 15.6, -30.4), ('cay_so', -15.8, -30.0)]
BAN = (-33.1, 6.2); NOI = (-8.4, -20.6); CHUM = [(9.0, -22.9), (11.2, -22.7)]; COT = [(GX + 9.7 * math.cos(math.radians(k)), GZ + 6.2 * math.sin(math.radians(k))) for k in (222, 180, 138, 42, 0, 318)]; CO_ = [(-13.4, -23.6), (13.6, -23.6)]

# ======================== mặt đất ========================
def f0(X, Z):
    a, n0, n1 = dat_tro(X, Z, 41); k = 4; Xc, Zc = X[::k, ::k], Z[::k, ::k]; no = lambda c: np.kron(c, np.ones((2, 2))); lon = lambda c: nd.zoom(c, k, order=1)[:X.shape[0], :X.shape[1]]
    s, g_ = lon(di(Xc, Zc)).astype(np.float32), lon(go_(Xc, Zc)).astype(np.float32); r = np.kron(np.random.default_rng(5).random((X.shape[0] // 2, X.shape[1] // 2)), np.ones((2, 2)))
    L = lum(a); L = (L / L.mean())[..., None]; hoa = L ** .8 * np.array((97., 77, 98)); hoa *= (1 - .10 * (n0 > .5) + .08 * (n1 > 1.0))[..., None]      # đất dưới hoa: tím mận sẫm
    q = (r > .965) & (n1 > -.4); hoa[q] = (146., 34, 48); q = (r < .02); hoa[q] = (74., 70, 66)                               # cánh hoa rụng lấm tấm
    dg = L ** .75 * np.array((188., 170, 180)); dg = dg * .8 + np.median(dg.reshape(-1, 3)[::97], 0) * .2; vet = nac(np.exp(-((s - 2.6) / 1.1) ** 2), 4); dg *= (1 + .07 * vet)[..., None]; e = s + .34 * np.round(n1 * 2) / 2 + .18 * n0      # lòng đường nhẵn sáng, mép tua
    m1, m2 = nac((e + .75) / .75, 4), nac((e + .05) / .5, 4); giua = L * np.array((142., 122, 142)); a = hoa * (1 - m1[..., None]) + giua * m1[..., None]; a = a * (1 - m2[..., None]) + dg * m2[..., None]
    gt = L ** .8 * np.array((182., 154, 142)); gt *= (1 - .10 * (n1 > .9))[..., None]; m3 = nac((g_ + .10) / .2, 2); a = a * (1 - m3[..., None]) + gt * m3[..., None]; vien = nac(1 - np.abs(g_ - .35) / .4, 4) * (g_ > 0); a *= (1 + .10 * vien)[..., None]
    a *= (1 - .42 * nac(1 + g_ / 1.6, 5) * (g_ < 0) * (s < 0))[..., None]                                                  # bóng chân gò
    for x, z, n in NHA.values(): w = n * RONG / 2 + 1.1; a = bong_(a, X, Z, x - w, x + w, z - 3.4, z + 4.2, .40, .9)
    for x, z in COT: a = bong_(a, X, Z, x - .5, x + .5, z - .5, z + .5, .34, .45)
    for x0, x1, z0, z1 in ((BAN[0] - 2.2, BAN[0] + 2.2, BAN[1] - 1.1, BAN[1] + 1.1), (NOI[0] - .9, NOI[0] + .9, NOI[1] - .7, NOI[1] + .7)): a = bong_(a, X, Z, x0, x1, z0, z1, .34, .5)
    for x, z in CHUM: a = bong_(a, X, Z, x - .6, x + .6, z - .5, z + .5, .36, .4)
    b = duong_da(a.copy(), X, Z, [(31., 90., 5.8, 11.4)], 77); k5 = nac((X - 35.2 + .55 * n1 + .8 * n0) / 2.4, 6)[..., None]; a = a * (1 - k5) + b * k5      # đường lát từ Cổng Đổ sang, đất phủ dần rồi hết
    ro = np.hypot(X - NOI[0], Z - NOI[1]); a[(ro < 1.25 + .2 * n1)] *= .74                                                # chân bếp ám than
    a *= (1 - .52 * nac((np.maximum(np.abs(X) - 47, 0) + np.maximum(-Z - 36, 0)) / 12, 24))[..., None]; a *= (1 - .60 * nac((Z - 40.) / 8, 20))[..., None]; return a
TRN0, _raw = np.array((.90, .885, .92), np.float32), os.path.join(os.environ.get('DEM', ''), 'hac_hh_nen.npy')      # ngả bạc: ánh trăng
if os.environ.get('GIU_NEN') and os.environ.get('DEM') and os.path.exists(_raw): san = np.load(_raw)
else:
    yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; san = f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)).clip(0, 255).astype(np.uint8); del yy, xx; os.environ.get('DEM') and np.save(_raw, san)
for i_ in range(0, san.shape[0], 256): san[i_:i_ + 256] = san[i_:i_ + 256] * TRN0
Image.fromarray(san).save(OUT + 'nen.png'); del san; moc('nen')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z + D0 / 2) / D0); P_ = [(-68, 52), (68, 52), (68, -52), (-68, -52)]; _quad_dinh(m, [(x, 0, z) for x, z in P_], [uv0(*p) for p in P_], [(0, 1, 0)] * 4)
for x0, x1, u in ((-110, -68, .002), (68, 110, .998)): _quad_dinh(m, [(x0, 0, 52), (x1, 0, 52), (x1, 0, -52), (x0, 0, -52)], [(u, v) for v in (1, 1, 0, 0)], [(0, 1, 0)] * 4)
NG = 72; vg = lambda i, k=1.: (GX + GA * k * math.cos(2 * math.pi * i / NG), min(ZB1 + .02 + (k - 1) * 9, GZ + GB * k * math.sin(2 * math.pi * i / NG))); gon = [1 + .012 * math.sin(i * 1.7) + .010 * math.sin(i * .9 + 1) for i in range(NG)]; gon.append(gon[0])
for i in range(NG): a, b = vg(i, gon[i]), vg(i + 1, gon[i + 1]); _quad_dinh(m, [(GX, HG, GZ), (b[0], HG, b[1]), (a[0], HG, a[1]), (GX, HG, GZ)], [uv0(GX, GZ), uv0(*b), uv0(*a), uv0(GX, GZ)], [(0, 1, 0)] * 4)
MH['mat_san'] = m

# ======================== sườn gò, bậc đá, đồi đá ========================
khuc("def mat_tuong(m,", "PD = tham(aM('phu_dieu')"); khuc('VN = van_da(aM(', "g = np.random.default_rng(88); m = M(at3)")
TD_ = VN.crop((92, 6, 224, 170)); TANG = [toi(TD_, (k * 1.02, k, k * 1.03)) for k in (.80, .96, 1.08, 1.20)]
def tang(m, x, z, r, h, g):                                                                # tảng đá vát: vai gãy khúc, đỉnh lệch, mặt ngửa lên sáng hơn mặt đứng
    n = int(g.integers(6, 9)); th = np.sort(np.linspace(0, 2 * math.pi, n, endpoint=False) + g.uniform(-.26, .26, n)); bk = r * g.uniform(.84, 1.16, n); lx, lz = g.uniform(-.24, .24, 2) * r; dx, dz = g.uniform(-.20, .20, 2) * h; V = []
    for t, k, le in ((0, 1.10, 0), (.52, 1.0, .3), (.84, .74, .7), (1.0, .36, 1.)): V.append([np.array((x + bk[i] * k * math.cos(th[i]) + lx * le, -.1 if t == 0 else max(.05, h * t + (dx * math.cos(th[i]) + dz * math.sin(th[i])) * min(t, .8)), z + bk[i] * k * .86 * math.sin(th[i]) + lz * le)) for i in range(n)])
    V.append([sum(V[3]) / n + np.array((0, .04 * h, 0))] * n); u0, v0 = g.uniform(0, 60), g.uniform(0, 70)
    for a, b in zip(V, V[1:]):
        for i in range(n):
            j = (i + 1) % n; p = [a[j], a[i], b[i], b[j]]; no = np.cross(p[1] - p[0], p[3] - p[0]) + np.cross(p[3] - p[2], p[1] - p[2]); L_ = np.linalg.norm(no)
            if L_ < 1e-6: continue
            no = no / L_; ti_ = TANG[3 if no[1] > .86 else 2 if no[1] > .52 else 1 if no[2] > .1 else 0]; ax, ay = m.at.patch(ti_); w = np.linalg.norm(p[1] - p[0]) / U; hh = max(np.linalg.norm(p[3] - p[0]), np.linalg.norm(p[2] - p[1])) / U * .84; k = min(1., 124 / max(w, 1)); q = min(1., 156 / max(hh, 1)); w, hh = w * k, hh * q; u = ax + (u0 + i * 17) % max(1, 130 - w); v = ay + (v0 + i * 11) % max(1, 162 - hh); c = np.linalg.norm(p[2] - p[3]) / U * k; _quad_dinh(m, p, [(u, v + hh), (u + w, v + hh), (u + w / 2 + c / 2, v), (u + w / 2 - c / 2, v)], [tuple(no)] * 4)
g = np.random.default_rng(89); m = M(at3); SG = VN.crop((92, 6, 224, 60)).resize((132, 40), Image.BOX); SG = toi(SG, (1.28, 1.24, 1.26))
for i in range(NG):                                                                        # sườn gò: đất đá dốc, chân loe ra
    a, b = vg(i, gon[i]), vg(i + 1, gon[i + 1]); c, d = vg(i, gon[i] + .035), vg(i + 1, gon[i + 1] + .035); th = 2 * math.pi * (i + .5) / NG; u_ = (i * 11) % 120; _qa(m, SG.crop((u_, 0, u_ + 12, 40)), (d[0], -.05, d[1]), (c[0], -.05, c[1]), (a[0], HG, a[1]), (b[0], HG, b[1]), (math.cos(th), .3, math.sin(th)))
for i in range(0, NG):                                                                     # đá kè lộ quanh sườn, to nhỏ
    if g.random() < .62: x, z = vg(i + g.uniform(-.4, .4), 1.03); (abs(x) < BG + 1.5 and z > 5) or lang(m, x, z, g.uniform(.30, .62), -.1, g.uniform(.5, 1.28), int(g.integers(7)), int(g.integers(5)))
MH['go'] = m; m = M(at); thang(m, BG * 2, HG - .035, ZB0 - ZB1 + .05, 0, ZB0)
for e in (-1, 1): a, b = sorted((e * BG, e * (BG + .8))); xien(m, a, b, ZB0 + .1, 0, ZB1, HG, .34, GT1, DTN); hop6(m, *sorted((e * (BG - .1), e * (BG + .95))), 0, .95, ZB0 + .55, ZB0 - .45, DTT, DTB, None) if False else (hop6(m, a - .1, b + .1, 0, .78, ZB0 + .5, ZB0 - .4, DTB, DTN), hop6(m, a - .1, b + .1, HG - .3, HG + .62, ZB1 + .1, ZB1 - .8, DTB, DTN))
MH['bac_go'] = m; moc('go')
g = np.random.default_rng(90); m = M(at3); CHAN_ = []
for z in np.arange(-39.4, 40, 1.75):                                                       # đồi đá bao quanh: mép thấp, vào trong cao dần; phía nam giữ thấp để không che người
    for x in np.arange(-44, 44.1, 2.0):
        x_, z_ = x + g.uniform(-.6, .6), z + g.uniform(-.5, .5); d = vao_doi(x_, z_)
        if d < .5 or di(np.array(x_), np.array(z_)) > -1.2: continue
        bac, nam = max(0, (-z_ - 22) / 14), max(0, (z_ - 14) / 16); cao = max(.5, min((1.0 + d * (.62 + .75 * bac)) * (1 - .55 * min(1, nam)) * g.uniform(.66, 1.3), 12.5 if z_ < 14 else 2.6)); lang(m, x_, z_, g.uniform(1.0, 1.65), -.1, cao, int(g.integers(7)), int(g.integers(5))) if cao > 4.2 else tang(m, x_, z_, g.uniform(.9, 1.9), cao, g)
for x in np.arange(-92, 93, 2.3):
    for z, h, mo in ((-41.8, 10, 0.), (-44.6, 13.5, .06), (-48., 18, .22), (-52., 25, .46)): lang(m, x + g.uniform(-.8, .8), z + g.uniform(-.6, .6), g.uniform(1.4, 2.1) * (1 + mo), -.1, round(h * (g.uniform(.72, 1.12) + .12 * math.sin(x * .21 + z))), int(g.integers(7)), int(g.integers(5)), mo)
for e in (-1, 1):
    for z in np.arange(-40, 44, 2.1):
        for j, x in enumerate((46.4, 49.2, 52.6, 56.8, 61.8)):
            if e > 0 and 3.4 - .2 * j < z < 13.4 + .2 * j: continue                          # cửa đường đông
            r_, h_ = (1.5, 1.7, 2.0, 2.4, 2.9)[j] * g.uniform(.85, 1.2), max(1., (3.2 + 1.7 * j) * (1.2 if z < 0 else .8 if z < 16 else .52) * g.uniform(.7, 1.25)); x_, z_ = e * (x + g.uniform(-.7, .7)), z + g.uniform(-.5, .5); lang(m, x_, z_, r_, -.1, h_, int(g.integers(7)), int(g.integers(5))) if h_ > 5.4 else tang(m, x_, z_, r_ * 1.2, h_, g)
for x, z in [(x, z) for z in (41.2, 43.4, 45.8, 48.4) for x in np.arange(-46, 47, 2.0)]:
    if abs(x + (z % 2)) > 4.8: tang(m, x + (z % 2), z + g.uniform(-.4, .4), g.uniform(1.3, 1.9), g.uniform(1.0, 2.0), g)
for x, z, r, h in ((-4.2, 31.8, 1.35, 2.3), (4.3, 31.2, 1.25, 2.0), (-4.5, 34.6, 1.3, 1.9), (4.6, 34.2, 1.4, 2.2), (-4.4, 37.4, 1.3, 1.7), (4.5, 37.2, 1.3, 1.6), (41.8, 3.3, 1.3, 3.2), (42.4, 14.0, 1.3, 2.4), (46, 3.1, 1.5, 3.4), (46, 13.9, 1.4, 2.4)): tang(m, x, z, r * 1.1, h, g)
MH['doi_da'] = m; moc('doi da')
chay('hac_huyet_hoa_do.py')
chay('hac_huyet_hoa_dat.py')
