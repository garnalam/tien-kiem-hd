"""Đồ nghề dùng chung vùng Hắc Vực (đất chết, thành đổ): đất tro tím, đá xám tím, gạch đen tím, ngói xám than, gỗ nâu tối, xương ngà.
   Tường gạch có chỗ vỡ, đống gạch vụn, cây chết trụi lá, cỏ khô, xương quỷ, cờ Ma Cung, giỏ lửa tím.
   Dùng: from hac_chung import *  (sys.argv[1] = thư mục project). Tông: buồn và đẹp, không máu me."""
import hoa_chung, hoa_do, hoa_dien, moc_mai, tho_chung
from tho_chung import *
from tho_chung import _g as _bo
from ban_do import _qa, _quad_dinh, Atlas

AIH = G + '/gen_ai/ban_do/hac_vuc/cong_do/ai/'; aH = lambda k, d=AIH: Image.open(d + k + '.png').convert('RGBA'); aH_ = lambda k, d=AIH: (lambda t: t.crop(t.getbbox()))(aH(k, d)); cat_ = lambda t: t.crop(t.getbbox())
# ======================== chất liệu ========================
DTB, DTN, DTT = phang((116, 102, 126)), phang((158, 141, 164)), phang((74, 62, 86))           # đá xám tím: thân, mặt sáng, chân tối
GNN = mau_lai(VAN_S, (112, 84, 86), 112.); GN = GNN.rotate(90, expand=True); GNT = mau_lai(VAN_S, (84, 62, 70), 112.); GNS = mau_lai(VAN_S, (134, 103, 102), 112.)
SAT, SATN = phang((58, 52, 66)), phang((92, 82, 98)); XUONG = phang((214, 205, 196)); XUONG_T = phang((168, 152, 156))
NGT = moc_mai.NGT = mau_lai(moc_mai.NGT, (92, 82, 106), 176.); NOC = moc_mai.NOC = mau_lai(moc_mai.NOC, (70, 60, 82), 134.); NOC_N = moc_mai.NOC_N = NOC.rotate(90, expand=True); moc_mai.DONG = phang((78, 68, 88)); moc_mai.GO_T, moc_mai.GO_X = GNT, GNN; moc_mai.GO_S = GN


# ======================== gạch thành đen tím: xếp lại từng hàng gạch của ảnh PixelLab ========================
def _hang_gach():                                                                          # 8 hàng gạch sạch (hàng lẫn viên trắng thì lấy hàng cùng nhịp so le)
    a = van_da(aH('gach_den'), (45, 36, 56), (74, 63, 87), (101, 88, 113), .86); return [a.crop((0, y, 176, y + 12)) for y in (4, 16, 28, 16, 28, 64, 28, 88)]
HGACH = _hang_gach()
def tuong(w, h, seed=1, vo=0, sang=1.):
    """mảng tường gạch w x h điểm ảnh: mỗi hàng một dải khác, mỗi viên một sắc; vo = số chỗ mất gạch (hốc tối); chân tường ám khói"""
    g = np.random.default_rng(seed); n = h // 12 + 1; o = np.zeros((n * 12, w, 3)); k = np.ones((n * 12, w)); hoc = np.zeros((n, w // 35 + 3), bool)
    for _ in range(vo):
        i, j = int(g.integers(1, max(2, n - 1))), int(g.integers(1, max(2, w // 35)))
        for _ in range(int(g.integers(2, 6))): hoc[min(n - 1, max(0, i + int(g.integers(-1, 2)))), min(hoc.shape[1] - 1, max(0, j + int(g.integers(-1, 2))))] = True
    for i in range(n):
        le = i % 2; t = np.array(HGACH[(2, 4, 6)[int(g.integers(3))] if le else (0, 1, 5, 7)[int(g.integers(4))]].convert('RGB')).astype(float); lech = int(g.integers(0, 5)) * 35 + (0 if le else 17); t = np.tile(t, (1, w // 176 + 3, 1))[:, lech:lech + w]; y = (n - 1 - i) * 12; o[y:y + 12] = t
        bien = np.arange(w) + (0 if le else 17); vien_ = bien // 35; r_ = g.uniform(-.09, .09, vien_.max() + 2); k[y:y + 12] *= 1 + r_[vien_]; s = hoc[i][np.minimum(vien_, hoc.shape[1] - 1)]; e = bien % 35
        if s.any(): m = s & (e > 1); k[y:y + 12, m] *= .60; k[y:y + 3, m] *= .72; k[y + 10:y + 12, m] *= 1.6
    o = o[-h:]; k = k[-h:]; v = np.arange(h)[::-1] * U; k = k * (1 - .20 * np.exp(-v / .5))[:, None] * sang; return YS(o * k[..., None])
GDEN = [tuong(176, 108, s, 0) for s in (11, 12, 13)]; GTOI = toi(GDEN[0], (.55, .54, .60)); GVUN = [cat_(HGACH[i].crop((x, 1, x + 34, 12))) for i, x in ((1, 18), (0, 54), (2, 36), (7, 90))]
GT1 = GDEN[1]; GT = GDEN; BVUN = [phang(c) for c in ((84, 72, 97), (101, 88, 113), (70, 59, 83), (122, 108, 131), (58, 48, 70))]                      # gạch vụn
for _m in (hoa_chung, hoa_do, hoa_dien, tho_chung):
    for _k, _v in dict(DKB=DTB, DKN=DTN, DKT=DTT, GKEM=GT1, SON=GN, SON_N=GNN, SON_T=GNT, VANG=SATN, DTB=DTB, DTN=DTN, DTT=DTT, GN=GN, GNN=GNN, GNT=GNT, GNS=GNS, GT1=GT1, GT=GT).items():
        if hasattr(_m, _k): setattr(_m, _k, _v)
hoa_dien.gach = lambda w, h, mau, *a: _bo_gach(w, h, tuple(np.array((168., 150, 174)) * (mau[1] / 218.)), *a); _bo_gach = gach
VTD = [van_da(Image.open(G + '/gen_ai/ban_do/hoa/phuong_hoang_son/ai/vach_2.png').convert('RGBA'), (30, 24, 40), (62, 52, 76), (104, 90, 118), .9)]; DINHD = (88., 76, 100)
DATV, DAV = (148., 130, 153), (119., 105, 129)                                             # đất tro, đá lát


# ======================== vân đất, đá lát ========================
def dat_tro(X, Z, seed, mau=DATV, nut=.5):                                                   # đất tro: loang tím sẫm, vệt tro nhạt, nứt chân chim
    a, n0, n1 = dat_vang(X, Z, mau, seed); q = n0 * .6 + n1 * .5; r = np.kron(np.random.default_rng(seed + 5).random((X.shape[0] // 2 + 1, X.shape[1] // 2 + 1)), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]
    for nguong, k in ((.62, .945), (1.05, .90)): a[q + (r - .5) * .3 > nguong] *= k / (1 if nguong < 1 else .945)
    a[-q + (r - .5) * .3 > .95] *= 1.05; h = moc_chung.rng.standard_normal((X.shape[0] // 8 + 1, X.shape[1] // 8 + 1)); v = nd.gaussian_filter(h, 2.2); v = np.kron(v / v.std(), np.ones((8, 8)))[:X.shape[0], :X.shape[1]]
    v2 = nd.zoom(nd.gaussian_filter(moc_chung.rng.standard_normal((X.shape[0] // 4 + 2, X.shape[1] // 4 + 2)), 3.2), 2, order=1); v2 = np.kron(v2 / v2.std(), np.ones((2, 2)))[:X.shape[0], :X.shape[1]]; ke = (np.abs(v2) < .028) & (v > nut); a[ke] *= .80; s = np.roll(ke, 2, 0) & ~ke; s[:2] = False; a[s] *= 1.05; return a, n0, n1


def _xam(T, mau, mu=.95, goc=176.): L = (T @ np.array([.3, .59, .11]) / goc) ** mu; return L[..., None] * np.array(mau, float)
def lat_da(X, Z, seed, cao=(.86, 1.16), rong=(1.0, 1.75), mau=(112., 98, 122), nut=.15, khe=.03):      # sân lát đá xám tím kín mặt, viên to nhỏ so le, có viên nứt
    moc_chung.rng = np.random.default_rng(seed); n0, n1 = on(10, 4, X.shape), on(3, 4, X.shape); P = phien(X[0], Z[:, 0], seed, cao, rong, (.04, .10), khe); S = np.empty(X.shape + (3,)); S[:] = (150., 132, 108); to_da(S, np.ones(X.shape, bool), P, n0, n1, seed, 9., 1., nut_=nut)
    a = _xam(S, mau); l = on(18, 4, X.shape); return a * (1 + .035 * np.round(l * 1.5) / 1.5)[..., None], n0, n1
def duong_da(S, X, Z, hcn, seed=77, VIA=.5, mau=(116., 102, 126)):
    """đường lát liền một mạch có bó vỉa sáng (cùng cách với tho_chung.lat_duong), đổi sang đá xám tím; ngoài đường chỉ giữ bóng mép"""
    LAT = np.zeros(X.shape, bool); g0 = np.array((216., 166, 106)); T = np.empty(X.shape + (3,)); T[:] = g0
    for x0, x1, z0, z1 in hcn: LAT |= (X > x0) & (X < x1) & (Z > z0) & (Z < z1)
    if not LAT.any(): return S
    T = lat_duong(T, X, Z, hcn, seed, VIA); L_ = T @ np.array([.3, .59, .11]); a = _xam(T, mau, 1.05, 170.); a *= np.where(L_ > 182, 1.14, 1.)[..., None]; S = S * np.where(LAT, 1., np.clip(T[..., 0] / g0[0], .72, 1.))[..., None]; S[LAT] = a[LAT].clip(0, 190); return S
def tro_phu(a, X, Z, k, mau=(152., 135, 157)): return a * (1 - k[..., None]) + np.array(mau) * k[..., None]


# ======================== gạch vụn ========================
def xoay3(m, i0, x, y, z, yaw=0., ngua=0., nghieng=0.):                                     # xoay cả đỉnh lẫn pháp tuyến quanh gốc (nghiêng theo z, ngửa theo x, rồi quay theo y), xong dời tới (x, y, z)
    a, b, c = np.radians((yaw, ngua, nghieng)); Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); R = Ry @ Rx @ Rz; d = np.array((x, y, z))
    m.v[i0:] = [R @ np.asarray(p, float) + d for p in m.v[i0:]]; m.n[i0:] = [tuple(R @ np.asarray(n, float)) for n in m.n[i0:]]
def vien_gach(m, x, y, z, w, h, d, yaw, ngua, nghieng, g):
    i0 = len(m.v); c = int(g.integers(5)); mat = BVUN[c]
    if w > .95 and g.random() < .55: mat = GVUN[int(g.integers(4))]
    hop6(m, -w / 2, w / 2, 0, h, d / 2, -d / 2, mat, BVUN[(1, 3, 0, 3, 1)[c]]); xoay3(m, i0, x, y, z, yaw, ngua, nghieng)
_v, _u = np.mgrid[0:200, 0:200]; _r = np.random.default_rng(31); _n = np.kron(_r.random((100, 100)), np.ones((2, 2))); _n2 = np.kron(nd.gaussian_filter(_r.standard_normal((50, 50)), 1.2), np.ones((4, 4))); VUN = YS(np.array((92., 79, 102)) * (1 + .16 * np.round(_n2 / _n2.std()) / 2 + .10 * (_n > .86) - .20 * (_n < .10))[..., None])      # nền sỏi gạch dưới đống đổ
def dong_gach(m, cx, cz, y0, H, rx, rz, n, seed, to=(.45, 1.35), luoi_=1.0, chua=lambda x, z: False, nam=None):
    """đống gạch đổ: H(x, z) là độ cao mặt đống; nền sỏi vụn uốn theo H, gạch to nhỏ nằm lộn xộn trên mặt, càng ra rìa càng thưa"""
    g = np.random.default_rng(seed); nx, nz = max(4, round(2 * rx / luoi_)), max(4, round(2 * rz / luoi_)); xs, zs = np.linspace(cx - rx, cx + rx, nx + 1), np.linspace(cz + rz, cz - rz, nz + 1); P = np.zeros((nz + 1, nx + 1, 3)); uv = np.zeros((nz + 1, nx + 1, 2))
    for i, z in enumerate(zs):
        for j, x in enumerate(xs): h = H(x, z); P[i, j] = (x, y0 + h - (.10 if h < .05 else 0) + (g.uniform(-.09, .09) if h > .1 else 0), z); uv[i, j] = ((x - xs[0]) / U % 199 if 2 * rx / U < 199 else (x - xs[0]) / (2 * rx) * 199, (zs[0] - z) / (2 * rz) * 199 if 2 * rz / U >= 199 else (zs[0] - z) / U)
    luoi(m, P, VUN, uv); k = 0; t = 0
    while k < n and t < n * 30:
        t += 1; x, z = cx + g.uniform(-rx, rx) * 1.04, cz + g.uniform(-rz, rz) * 1.04; h = H(x, z); r = math.hypot((x - cx) / rx, (z - cz) / rz)
        if r > 1.04 or chua(x, z) or (h < .06 and g.random() < .55 + .4 * (r > .9)): continue
        w = g.uniform(*to) * (.62 if h < .06 else 1.); d = w * g.uniform(.45, .75); q = min(.5, w * g.uniform(.30, .5)); ng = 0 if h < .06 else 24; vien_gach(m, x, y0 + max(0, h - q * .35 if h > .06 else 0), z, w, q, d, g.uniform(-70, 70), g.uniform(-ng, ng), g.uniform(-ng, ng), g); k += 1
    return k


# ======================== gỗ gãy, xương, cây, cỏ ========================
def xa_go(m, A, B, r=.17, mat=None): thanh(m, A, B, r * 2, r * 2.1, mat or GNN)
def suon_quy(m, x, z, h, ra, y=0., nghieng=0., r=.34):                                       # một xương sườn quỷ: chôn chân dưới đất, vồng lên rồi vươn đầu nhọn về phía đông
    ds = [(.10, -.4), (-.10, .10), (-.19, .34), (-.16, .58), (.04, .79), (.36, .93), (.72, 1.0), (1.02, 1.01)]; P = cong3([(x + a * ra, y + b * h, z + nghieng * max(0, b)) for a, b in ds], 4); t = np.linspace(0, 1, len(P)); ong(m, P, list(r * (.80 + .34 * np.sin(np.clip(t / .62, 0, 1) * math.pi) ** 1 * (t < .62) - .72 * np.clip((t - .45) / .55, 0, 1) ** 1.25).clip(.05)), XUONG_V, 8)
_x = np.array(Image.new('RGBA', (512, 256), (0, 0, 0, 255))).astype(float); _q = np.kron(nd.gaussian_filter(np.random.default_rng(9).standard_normal((128, 128)), (1.0, 6), mode='wrap'), np.ones((2, 4))); _x[..., :3] = np.array((210., 199, 192)) * (1 + .09 * np.round(_q / _q.std()) / 1.5)[..., None]; XUONG_V = Image.fromarray(_x.clip(0, 255).astype(np.uint8))      # thớ xương chạy dọc


def _cay_so():                                                                             # cắt bỏ tấm đất dưới gốc trong ảnh cây chết, giữ rễ
    t = aH('cay_so'); a = np.array(t).astype(int); v, u = np.mgrid[0:a.shape[0], 0:a.shape[1]]; vang = (np.minimum(a[..., 0], a[..., 1]) - a[..., 2] > 26) & (v > 112); dt = np.abs(u - 88) / 58. + np.abs(v - 134) / 28.5; s = (a[..., 3] > 0) & ~vang & ~((v > 112) & (dt > 1)); lb, n = nd.label(s, np.ones((3, 3))); s = lb == 1 + int(np.argmax(nd.sum(s, lb, range(1, n + 1)))); a[..., 3] = np.where(s, 255, 0)
    b = np.array(mau_lai(Image.fromarray(a.astype(np.uint8)), (98, 78, 98), 92.)).astype(float); b[..., :3] = b[..., :3] * .80 + np.array((44., 34, 48)); return cat_(Image.fromarray(b.clip(0, 255).astype(np.uint8)))      # nâng viền đen thành nâu tím cho cành khỏi thành mảng đen khi nhìn từ trên
CAYSO = _cay_so()
def cay_chet(k, tl=1., lat=False, day=.16):                                                  # cây chết: lớp thân cành trước và lớp cành sau (lật, nhỏ hơn) cho có bề sâu
    im = ImageOps.mirror(CAYSO) if lat else CAYSO; m = M(at); dun_khoi(m, im, day * tl, 0, -.22 * tl, .3 * tl, tl); s = ImageOps.mirror(im).crop((0, 0, im.width, round(im.height * .70))); s = toi(s, (.80, .78, .86)); dun_khoi(m, s, .07 * tl, .1, im.height * .30 * U * DOC * tl * 1.02, -.85 * tl, tl * .72)
    for q in np.linspace(0, 2 * math.pi, 7)[:-1]: r = np.random.default_rng(int(q * 100)); L = r.uniform(.9, 1.5) * tl; ong(m, [(0, .5 * tl, -.1), (math.sin(q) * L * .5, .22 * tl, -.1 + math.cos(q) * L * .4), (math.sin(q) * L, -.08, -.1 + math.cos(q) * L * .8)], [.26 * tl, .16 * tl, .05], VO_CHET, 6)
    vai_rung(m, 0, lambda p: .10 * max(0, min(1, (p[1] - 2.2 * tl) / (4 * tl))), 0); MH[k] = m
VO_CHET = mau_lai(VO_, (96, 77, 96), 92.)
COK = [mau_lai(CAYN[i], c, 214., 9.) for i, c in ((1, (158, 141, 158)), (2, (140, 124, 144)))]; LAU = mau_lai(aT_('co_lau'), (146, 129, 146), 200., 9.)


# ======================== cờ Ma Cung, giỏ lửa tím ========================
def co_ma_cung(w=60, h=108, seed=4):                                                        # vải đen viền đỏ sẫm, không huy hiệu, gấu rách, thủng vài lỗ
    g = np.random.default_rng(seed); v, u = np.mgrid[0:h, 0:w]; k = 1 + .09 * np.round(np.sin(u / w * 2 * math.pi * 2.1 + v * .03) * 2) / 2 + .03 * np.kron(g.standard_normal((h // 2, w // 2)), np.ones((2, 2))); rach = h - 1 - np.abs(np.repeat(nd.gaussian_filter1d(g.standard_normal(w // 3 + 1), .8), 3)[:w]) * 26 - 2; d = np.minimum(np.minimum(u, w - 1 - u), v); a = np.array((40., 33, 46)) * k[..., None]; s = d < 5; a[s] = (np.array((150., 34, 46)) * k[..., None])[s]; a[d < 1] *= .7; a[(d >= 5) & (d < 6)] *= .6
    al = v < rach
    for _ in range(5): x, y, r = g.uniform(10, w - 10), g.uniform(h * .45, h * .88), g.uniform(1.5, 4.5); al &= (np.hypot((u - x) / 1.0, (v - y) / 1.8) > r)
    return Image.fromarray(np.dstack([a.clip(0, 255), np.where(al, 255., 0)]).astype(np.uint8))
def gio_lua(k, h=1.5):                                                                      # giỏ sắt ba chân, nan đứng loe miệng, than tím; trả về cao độ miệng giỏ
    m = M(at); hop6(m, -.8, .8, 0, .22, .8, -.8, DTT, DTB)
    for q in (0, 120, 240): c, s = math.sin(math.radians(q)), math.cos(math.radians(q)); thanh(m, (c * .70, .2, s * .70), (c * .34, h, s * .34), .13, .13, SAT)
    tien(m, [(.30, h - .1), (.52, h), (.60, h + .16), (.50, h + .2)], SAT, 12, 40)
    for q in range(0, 360, 36): c, s = math.sin(math.radians(q)), math.cos(math.radians(q)); thanh(m, (c * .54, h + .12, s * .54), (c * .78, h + 1.0, s * .78), .08, .08, SATN if q % 72 else SAT)
    for y, r in ((h + .5, .70), (h + .98, .80)): tien(m, [(r - .04, y), (r + .05, y + .03), (r + .05, y + .11), (r - .04, y + .14)], SATN, 12, 40)
    g = np.random.default_rng(7)
    for _ in range(13): q, r = g.uniform(0, 6.28), g.uniform(0, .5); vien_th = phang(((116, 70, 150), (70, 48, 92), (168, 112, 206))[int(g.integers(3))]); i0 = len(m.v); s = g.uniform(.2, .34); hop6(m, -s / 2, s / 2, 0, s * .8, s / 2, -s / 2, vien_th); xoay3(m, i0, math.sin(q) * r, h + .3 + g.uniform(0, .3), math.cos(q) * r, g.uniform(0, 90), g.uniform(-25, 25), g.uniform(-25, 25))
    MH[k] = m; return h + .72
