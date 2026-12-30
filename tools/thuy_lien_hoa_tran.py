"""Bản đồ Thủy 07 - Liên Hoa trấn (user chọn Bản 1 và duyệt bản phác 30/12/2026: gen_ai/ban_do/thuy/lien_hoa_tran/ban_phac_bo_cuc.png).
   py -X utf8 tools/thuy_lien_hoa_tran.py <thư-mục-project>   ->  canh/thuy/lien_hoa_tran/
   Trấn nhà sàn sống bằng sen và đóng thuyền, không có quái. Đồ nghề: tools/thuy_chung.py; mặt nước, sen theo tools/thuy_cho_noi.py và thuy_lien_hoa_do.py.
   File này: sàn, mép sàn, vách đá, thác. Nhà, thuyền, đồ đạc: thuy_lien_hoa_tran_do.py. Người, cổng, cảnh: thuy_lien_hoa_tran_dat.py.
   Dựng xong nướng lại bóng soi nước: tools/_nuong_phan_chieu.gd."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw
from scipy.spatial import cKDTree
TH_ = G + '/gen_ai/ban_do/thuy/'; AI9 = TH_ + 'cho_noi/ai/'; AI8 = TH_ + 'pho_kenh/ai/'; AIL = TH_ + 'lien_hoa_trach/ai/'; a9, a8 = (lambda k: anh(k, AI9)), (lambda k: anh(k, AI8))
OUT = G + '/canh/thuy/lien_hoa_tran/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/lien_hoa_tran/'; NL = '\n'
rng = np.random.default_rng(707); moc_chung.rng = rng
W0, D0 = 128., 104.; NUOC = -1.5; px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== các sàn đi được ========================
cn4 = lambda x0, z0, x1, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
MIEU = (35.2, -20.6, 6.2, 5.0); vanh = lambda cx, cz, a, b, n=36: [(cx + a * math.cos(t), cz + b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
def V_(ten, o, loai='z', day=False): return dict(ten=ten, q=cn4(*o), loai=loai, day=day)      # loai z: ván nằm ngang màn hình; x: ván dọc (cầu đông tây); day: cọc chăng dây thay cho lan can
VUNG = [V_('quang_truong', (-14, -10, 14, 12)), V_('loi_bac', (-3.2, -30, 3.2, -9.9)), V_('san_tro', (-29, -19, -7, -9)), V_('san_thuyen', (6.4, -20, 25, -9)), V_('san_phoi', (-37, -4, -13.9, 4.4)), V_('san_dong', (13.9, -4, 33.1, 4.8)), V_('cau_dong', (33, -3, 66, 2.4), 'x'),
        V_('loi_nam', (-3.6, 11.9, 3.6, 21)), V_('ben', (-7.6, 20, 7.6, 25), 'z', True), V_('san_sen', (-38, 9.4, -13.6, 19.4)), V_('san_lao', (19.6, 11, 37.6, 19), 'z', True), V_('cau_lao', (3.5, 14, 19.7, 17.4), 'x'), V_('cau_mieu', (33.6, -16.4, 36.8, -2.9)), V_('cau_sen', (-13.7, 14, -3.5, 17.4), 'x'), V_('cau_phoi', (-36, 4.3, -32.6, 9.5)),
        dict(ten='mieu', q=vanh(*MIEU), loai='da', day=False)]
def canh_cua(q): return zip(q, q[1:] + q[:1])
def trong(v, x, z, t=0.):
    o = np.ones_like(np.asarray(x, float), bool)
    for (a, b), (c_, d) in canh_cua(v['q']): L = math.hypot(c_ - a, d - b); o = o & (((c_ - a) * (z - b) - (d - b) * (x - a)) / L > -t)
    return o
def o_vung(x, z, bo=None, t=0.): return any(bool(trong(v, x, z, t)) for v in VUNG if v is not bo)
bac_z = lambda x: -32.2 + .9 * np.sin(np.asarray(x) * .19 + 1.) + .5 * np.sin(np.asarray(x) * .47) + 1.5 * np.exp(-((np.asarray(x) + .2) / 4.4) ** 4) - 1.2 * np.exp(-((np.asarray(x) - 7.6) / 3.4) ** 4)      # mép bờ bắc: nhô ra đón lối bắc, lõm vào chỗ thác
THAC = [(7.6, 3.3), (-8.4, .9)]                                                               # tâm x, nửa bề rộng

# ======================== mặt sàn ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_)); n1, n2 = N(6), N(2); n1_, n2__ = n1, n2
SG_ = np.array(Image.open(AI9 + 'san_go.png').convert('RGB').resize((128, 128), Image.LANCZOS)).astype(float); SG_ = lum(SG_); SG_ = np.clip(SG_ / np.median(SG_), .3, 1.3); HV_ = 128 / 7
def van_go(o_, doc, mau, k=.70, seed=5):                                                       # o_: khung cắt quanh sàn cho nhanh; doc: ván dọc
    n1, n2 = n1_[o_], n2__[o_]; u, v = (ZZ[o_] / U, XX[o_] / U) if doc else (XX[o_] / U, ZZ[o_] / U); hg = np.floor(v / HV_).astype(int); r_ = np.random.default_rng(seed); tr = r_.uniform(-.06, .06, 211)[hg % 211]; dl = r_.integers(0, 128, 211)[hg % 211]; s = SG_[np.floor(v).astype(int) % 128, (np.floor(u).astype(int) + dl) % 128]
    noi = (np.floor(u).astype(int) + r_.integers(0, 96, 211)[hg % 211] * 3) % 118 < 1             # chỗ hai đầu ván giáp nhau
    return np.array(mau) * ((1 + (s - 1) * k + tr + .03 * np.round(n1 * 1.4) / 1.4 + .012 * np.round(n2)) * np.where(noi, .66, 1))[..., None]
san = np.zeros((H_, W_, 3), np.float32); m_go = np.zeros((H_, W_), bool); M_V = {v['ten']: trong(v, XX, ZZ) for v in VUNG}
GO_SAN = (208., 158, 126); GO_CU = (184., 142, 116)
for v in VUNG:
    s_ = M_V[v['ten']]
    if v['loai'] == 'da': m_da = s_; continue
    o_ = nd.find_objects(s_.astype(int))[0]; san[o_] = np.where(s_[o_][..., None], van_go(o_, v['loai'] == 'x', GO_CU if v['ten'] == 'san_lao' else GO_SAN, seed=len(v['ten']) + 3), san[o_]); m_go |= s_
trong_ = nd.distance_transform_edt(m_go | m_da) * U; san[m_go & (np.abs(trong_ - .52) < .035)] *= .62; san[m_go & (trong_ < .46)] *= 1.05      # nẹp gỗ chạy quanh mép
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.7
for nguong, he in ((0, .92), (.5, .93)): san[(q > nguong) & m_go] *= he
L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); DA2 = np.array((196., 190, 176)) * (1 + (L_[yy % L_.shape[0], xx % L_.shape[1]] - 1) * .5 + .04 * np.round(n1 * 1.4))[..., None]; CO_ = co(H_, W_) * np.array([1.02, 1.08, .86])
s_ = m_da & ~m_go; san[s_] = CO_[s_]; r_da = np.hypot((XX - MIEU[0]) / 4.7, (ZZ - MIEU[1] - .5) / 3.6) + .05 * n1; t = s_ & ((r_da < 1) | ((np.abs(XX - MIEU[0]) < 1.9) & (ZZ > MIEU[1]))); san[t] = DA2[t]; san[s_ & (np.abs(r_da - 1) < .03)] *= .7; TCO = Image.fromarray(np.dstack([CO_[300:812, 300:812].clip(0, 255), np.full((512, 512), 255.)]).astype(np.uint8)); del CO_, DA2
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); m_di = m_go | m_da
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214)) for h, w in ((2, 2), (2, 3), (3, 2))]
for n_, f in ((260, lambda: (rng.normal(0, 13), rng.uniform(-28, 24))), (150, lambda: (rng.uniform(-29, -8), rng.uniform(-19, -9)))):
    for _ in range(n_):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and m_di[Y, X]: nen.paste(CANH_[rng.integers(6)], (X, Y))
_a = np.array(nen); _a[..., 3] = np.where(m_di, 255, 0); Image.fromarray(_a).save(OUT + 'nen.png'); del san, _a, trong_, q

# ======================== mép sàn: đầu ván, dầm, cọc, lan can gỗ, va chạm ========================
def nhuom(im, dich, k=.8):                                                                    # kéo màu gỗ về tông nâu của ảnh chốt, giữ vân sáng tối
    a = np.array(im.convert('RGBA')).astype(float); L = lum(a); L = L / np.median(L); a[..., :3] = a[..., :3] * (1 - k) + np.array(dich)[None, None] * (1 + (L - 1) * .85)[..., None] * k; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
GO_S, GO_X, GO_T, GO_D = nhuom(GO_S, (122., 86, 62)), nhuom(GO_X, (134., 96, 68)), nhuom(GO_T, (88., 62, 48)), nhuom(GO_D, (118., 84, 62)); THAN_T = nhuom(THAN_T, (132., 92, 64))
RANH, TRU = [], []; mg, ml = M(at), M(at); GV = [toi(VG1, (1.0, .94, .88)), toi(VG2, (.96, .88, .82)), toi(VG3, (.94, .88, .84))]; GL = nhuom(VG3, (222., 186, 146)); GLD = nhuom(VG2, (186., 146, 108)); GC = toi(GO_S, (1.12, 1.08, 1.04)); GCU = toi(GO_S, (1.1, 1.08, 1.06), .35)
def ranh(a_, b_, day=.9): d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, day, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))
HO = [(0, 25, 2.6), (7.6, 23.4, 2.0), (-29, 19.4, 2.2)]                                        # chỗ lên thuyền: không chăng dây, không lan can
def mep(v):
    o = []
    for p, r in canh_cua(v['q']):
        p, r = np.array(p, float), np.array(r, float); L = np.hypot(*(r - p)); u = (r - p) / L; n = np.array((u[1], -u[0])); t = np.arange(.05, L, .1); ok = [not o_vung(*(p + u * s + n * .15), bo=v) and abs((p + u * s)[0]) < 60 for s in t]; f = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0]))))
        for a_, b_ in zip(f[::2], f[1::2]):
            if (b_ - a_) * .1 > .3: o.append((p + u * a_ * .1, p + u * min(L, b_ * .1), n))
    return o
def tru_lc(m, x, z, y1=1.12, r=.17): hop6(m, x - r, x + r, -.1, y1, z + r, z - r, GL); hop6(m, x - r - .06, x + r + .06, y1, y1 + .13, z + r + .06, z - r - .06, GL); hop6(m, x - r - .04, x + r + .04, y1 - .34, y1 - .25, z + r + .04, z - r - .04, GLD)
for v in VUNG:
    for a_, b_, n in mep(v):
        L = np.hypot(*(b_ - a_)); goc = math.degrees(math.atan2(n[0], n[1])); c_ = (a_ + b_) / 2; cg, sg = math.cos(math.radians(goc)), math.sin(math.radians(goc)); at_ = lambda x, z: (c_[0] + x * cg + z * sg, c_[1] - x * sg + z * cg)
        if v['loai'] == 'da': ranh(at_(-L / 2, -.45), at_(L / 2, -.45), .9); continue
        i0, i1 = len(mg.v), len(ml.v); x = -L / 2; j = 0
        while (abs(n[1]) > .5) == (v['loai'] == 'x') and x < L / 2 - .05:                                  # đầu ván thò thụt
            w = min(L / 2, x + .76); ra = rng.uniform(.04, .14); t = GV[rng.integers(3)]; hop6(mg, x + .02, w - .02, -.10, .045 + rng.uniform(0, .02), ra, -.20, t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 6)), t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 12)), GO_D); x = w; j += 1
        if j == 0: hop6(mg, -L / 2, L / 2, -.12, .07, .10, -.24, GV[0], GV[2])
        hop6(mg, -L / 2, L / 2, -.48, -.10, .0, -.30, GO_T); hop6(mg, -L / 2, L / 2, -1.02, -.84, -.06, -.24, GO_T)
        k = max(1, round(L / 2.5)); X = np.linspace(-L / 2 + .12, L / 2 - .12, k + 1); ho = [any(math.hypot(at_(x, 0)[0] - hx, at_(x, 0)[1] - hz) < hr for hx, hz, hr in HO) for x in X]
        for i, (x, h) in enumerate(zip(X, ho)):
            if any(math.hypot(at_(x, -.05)[0] - a, at_(x, -.05)[1] - b) < .42 for a, b in TRU) or abs(at_(x, 0)[0]) < 1.7 and at_(x, 0)[1] > 24.5: continue      # chừa bậc xuống nước
            hop6(mg, x - .2, x + .2, -3., -.1, .18, -.22, GCU if v['ten'] == 'san_lao' else GO_S)             # cọc nhà sàn cắm xuống nước
            if v['day']: hop6(ml, x - .2, x + .2, -.1, .5 if h else 1.0, .18, -.22, GCU); hop6(ml, x - .25, x + .25, .5 if h else 1.0, .62 if h else 1.12, .23, -.27, GLD); v['ten'] == 'ben' and hop6(ml, x - .24, x + .24, .2, .36, .22, -.26, DAY)
            else: tru_lc(ml, x, -.02, .55 if h else 1.12)
            TRU.append(at_(x, -.05))
        for a1, b1, h1, h2 in zip(X, X[1:], ho, ho[1:]):
            if not (h1 or h2):
                if v['day']: day_vong(ml, (a1, .84, 0), (b1, .84, 0), .22)
                else:
                    for y, d in ((.80, .13), (.38, .11)): hop6(ml, a1, b1, y, y + d, .05, -.09, GL)
                    xm = (a1 + b1) / 2; hop6(ml, xm - .07, xm + .07, .0, .82, .04, -.08, GL)
            if n[1] > .3 and b1 - a1 > 1.6: thanh(mg, (a1 + .1, -.5, -.1), (b1 - .1, -1.5, -.1), .1, .12, GO_T); thanh(mg, (b1 - .1, -.5, -.16), (a1 + .1, -1.5, -.16), .1, .12, GO_T)
        xoay_m(mg, goc, *c_, i0); xoay_m(ml, goc, *c_, i1); ranh(at_(-L / 2, -.3), at_(L / 2, -.3))
i0 = len(mg.v); [hop6(mg, -1.9, 1.9, -.34 * (i + 1), -.34 * i - .02 - .06, .44 * (i + 1), .44 * i - .02, GV[i % 3], GV[(i + 1) % 3]) for i in range(4)]; [hop6(mg, e * 1.9 - .1, e * 1.9 + .1, -1.7, -.1, 1.9, 0, GO_T) for e in (-1, 1)]; mg.v[i0:] = [np.asarray(p) + (0, 0, 25.02) for p in mg.v[i0:]]      # bậc xuống nước ở bến
MH['mep_go'], MH['lan_can_go'] = mg, ml

# ======================== vách đá, đảo đá: đá tròn chồng nhau, rêu phủ lưng ========================
def ve_vach(w=1536, h=150, seed=21, bw=64, bh=46):
    g = np.random.default_rng(seed); pts = [((i + .5 + .5 * (j % 2) + g.uniform(-.34, .34)) * bw, (j + .5 + g.uniform(-.3, .3)) * bh) for j in range(-1, h // bh + 2) for i in range(w // bw)]
    P0 = np.array(pts); n = len(P0); P_ = np.vstack([P0, P0 + (w, 0), P0 - (w, 0)]) * (1, 1.1); y_, x_ = np.mgrid[0:h, 0:w].astype(float); nz = lambda s, k: (lambda a: a / a.std())(nd.gaussian_filter(np.random.default_rng(seed + k).standard_normal((h, w)), s, mode='wrap'))
    qx, qy = x_ + 4.5 * nz(7, 1) + 1.4 * nz(1.6, 2), y_ + 3.4 * nz(7, 3) + 1.2 * nz(1.6, 4); d, ix = cKDTree(P_).query(np.stack([qx, qy * 1.1], -1), k=2); vien = d[..., 1] - d[..., 0]; c_ = P_[ix[..., 0]]; ix = ix[..., 0] % n; rx, ry = (qx - c_[..., 0]) / (bw * .55), (qy * 1.1 - c_[..., 1]) / (bh * .62)
    sang = -.36 * rx - .74 * ry + .14 * nz(1.4, 5) + .22 * nz(5, 12) + g.uniform(-.22, .22, n)[ix]; B = np.array([(58, 62, 72), (86, 90, 98), (116, 118, 120), (146, 146, 142), (174, 172, 162), (200, 196, 182)], float); a = B[np.digitize(sang, (-.72, -.34, .04, .42, .82))] * g.uniform(.92, 1.08, (n, 1))[ix]
    a[vien < 3] = (40, 46, 52); s = (vien >= 3) & (vien < 5) & (ry > 0); a[s] *= .74; nut = (np.abs(nz(3.6, 6)) < .04) & (vien > 6); a[nut] *= .70
    RE = np.array([(48, 78, 34), (74, 108, 42), (106, 142, 52), (142, 174, 66), (176, 200, 88)], float); ph = g.uniform(-.4, .7, n)[ix] + .30 * nz(2.2, 7) + .75 * (1 - y_ / h); reu = (ry < -.28 + .55 * (ph - .2)) & (ph > .32) & (vien > 1.6); a[reu] = RE[np.digitize(sang + .24 * nz(.8, 8), (-.1, .22, .52, .84))][reu]
    bong = np.zeros_like(reu); bong[2:] = reu[:-2] & ~reu[2:]; a[bong & (vien > 2.6)] *= .62; a *= (.78 + .26 * (1 - y_ / h))[..., None]; uot = y_ > h - 14 - 4 * nz(5, 9); a[uot] *= (.62, .74, .78)
    lom = np.clip(1 - (rx ** 2 + ry ** 2) * .55, 0, 1) * np.clip(vien / 11, 0, 1) + g.uniform(-.15, .35, n)[ix]; return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA'), nd.gaussian_filter(lom, 2, mode='wrap')
VACH, LOMV = ve_vach(); HV2, WV = VACH.height, VACH.width; V2X = lat2(VACH, WV * 2, HV2)
def chia_(q, buoc): q = np.array(q, float); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); n = max(6, round(s[-1] / buoc)); t = np.linspace(0, s[-1], n + 1); return np.stack([np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], -1)
def hang(m, ds, yt, yd, seed=0, chan=1.0, buoc=.3, lom=.55):
    """vách đá theo đường ds; mặt vách quay về bên phải hướng đi nhìn từ trên (đi sang đông thì quay ra nam). yt: cao độ mép trên theo x, z."""
    q = chia_(ds, buoc); t = np.gradient(q, axis=0); t = np.stack([nd.gaussian_filter1d(t[:, i], 2, mode='nearest') for i in (0, 1)], -1); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], -1); C = len(q); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T)))); Y = np.array([yt(*p) for p in q]) if callable(yt) else np.full(C, float(yt)); R = 13; r0 = seed * 377 % 1024; u = (r0 + s / U).astype(int) % WV; P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2))
    for i, w in enumerate(np.linspace(0, 1, R)): hh = np.minimum(HV2 - 1, (Y - yd) / U * .839); v = HV2 - 1 - hh * (1 - w); o = chan * w ** 1.25 + lom * LOMV[v.astype(int).clip(0, HV2 - 1), u] * min(1, w * 4); P[i] = np.stack([q[:, 0] + n[:, 0] * o, Y + (yd - Y) * w, q[:, 1] + n[:, 1] * o], -1); uv[i] = np.stack([r0 + s / U, v], -1)
    a = 0
    while a < C - 1: k0 = uv[0, a, 0] // WV * WV; b = max(a + 1, min(C - 1, int(np.searchsorted(uv[0, :, 0], k0 + WV * 1.98)) - 1)); T = uv[:, a:b + 1].copy(); T[..., 0] -= k0; luoi(m, P[:, a:b + 1][::-1], V2X, T[::-1]); a = b
    return q, Y
def dao(m, cx, cz, a, b, yt, seed, meo=.10):
    """đảo đá phủ cỏ: vách vòng quanh, mặt trên cỏ hơi gồ"""
    f = lambda t: 1 + meo * math.sin(3 * t + seed) + meo * .6 * math.sin(5 * t + 2 * seed); ds = [(cx + a * f(t) * math.cos(t), cz + b * f(t) * math.sin(t)) for t in np.linspace(2 * math.pi, 0, 60)]; hang(m, ds, yt, NUOC - .6, seed, .7); q = np.array(ds[::-1]); R = 5; P = np.zeros((R, len(q), 3)); uv = np.zeros((R, len(q), 2))
    for i, r in enumerate(np.linspace(1.02, 0, R)): P[i] = np.stack([cx + (q[:, 0] - cx) * r, np.full(len(q), yt + .5 * (1 - r * r)), cz + (q[:, 1] - cz) * r], -1); uv[i] = np.stack([256 + (P[i][:, 0] - cx) / U, 256 + (P[i][:, 2] - cz) / U], -1)
    uv = uv.clip(1, 510); luoi(m, P[:, ::-1], TCO, uv[:, ::-1])
khe_ = lambda x: math.exp(-(x / 3.4) ** 6)                                                      # khe núi giữa bờ bắc: đất hạ xuống cho bậc đá đi lên
ybac = lambda x, z: -.05 * khe_(x) + (1 - khe_(x)) * (5.2 + .9 * math.sin(x * .23) + .7 * math.sin(x * .61 + 2) - (.5 if any(abs(x - t) < w + .6 for t, w in THAC) else 0))
m = M(at); QB, YB_ = hang(m, [(x, float(bac_z(x))) for x in np.arange(-66, 66.1, .5)], ybac, NUOC - .6, 1, 1.5, .28, .85)
for a in range(0, len(QB) - 1, 40):                                                             # mặt trên vách
    b = min(len(QB) - 1, a + 40); P = np.zeros((3, b - a + 1, 3)); uv = np.zeros((3, b - a + 1, 2))
    for i, (dz, dy) in enumerate(((0.06, 0), (-3, .6), (-18, 3.5))): P[i] = np.stack([QB[a:b + 1, 0], np.maximum(YB_[a:b + 1], 0) + dy, QB[a:b + 1, 1] + dz], -1); uv[i] = np.stack([(QB[a:b + 1, 0] - QB[a, 0]) / U, np.full(b - a + 1, -dz * 24 + 2)], -1)
    luoi(m, P, TCO, uv.clip(1, 510))
MH['vach_bac'] = m
m = M(at); DAO_H = (-35., -25.4, 7.4, 4.6); dao(m, *DAO_H, -.1, 3); dao(m, 21.5, -28.6, 4.6, 1.7, -.4, 5); dao(m, -22.4, -28.4, 3.0, 1.5, -.5, 7); MH['dao_da'] = m
m = M(at); hang(m, vanh(*MIEU)[::-1] + [vanh(*MIEU)[-1]], .0, NUOC - .6, 4, .8, .22, .5); MH['bo_mieu'] = m
class _A1: n = 1.
def thac(m, x0, z0, ds, n=14):                                                                  # màn nước: ds = [(y, ra trước, nửa rộng)]
    m.c = getattr(m, 'c', None) or []; L = np.concatenate(([0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ds, ds[1:])])))
    for i in range(len(ds) - 1):
        for j in range(n):
            q = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; f = lambda b: 2 * b / n - 1; X = [(x0 + f(b) * ds[a][2], ds[a][0], z0 + ds[a][1] + .25 * (1 - f(b) ** 2)) for a, b in q]
            for a in (0, 1, 2, 0, 2, 3): r, b = q[a]; m.v.append(np.array(X[a])); m.t.append((f(b) * ds[0][2], L[r])); m.n.append((0, .5, .86)); m.c.append((abs(f(b)), 0))
m = M(_A1())
for x, w in THAC: z = float(bac_z(x)); y = ybac(x, z); thac(m, x, z, [(y + .06, -1.6, w * .92), (y + .02, .1, w * .95), (y - .4, 1.1, w), (y - 1.4, 1.9, w * 1.03), (y - 3., 2.4, w * 1.06), (NUOC - .1, 2.75, w * 1.1)])
MH['thac'] = m
exec(compile(open(G + '/tools/thuy_lien_hoa_tran_do.py', encoding='utf8').read(), 'thuy_lien_hoa_tran_do.py', 'exec'))
exec(compile(open(G + '/tools/thuy_lien_hoa_tran_dat.py', encoding='utf8').read(), 'thuy_lien_hoa_tran_dat.py', 'exec'))
