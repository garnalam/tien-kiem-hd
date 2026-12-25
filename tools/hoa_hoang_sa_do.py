# Phần đồ 3D của tools/hoa_hoang_sa.py: mặt cát nhấp nhô, núi đá đỏ, cọc vải đỏ, xe gãy, xương lạc đà, hồ dương khô, lau, liễu đỏ, đao gãy, ao nước.
moc('bat dau do')
from PIL import ImageOps
class _A: n = 1.
# ======================== mặt cát: kéo đỉnh lưới về đúng sống cồn cho sống cồn sắc ========================
mb = M(_A()); bu = .75; K4 = 4; gx, gz = np.arange(BX0, BX0 + W0 + .01, bu), np.arange(BZ0, BZ0 + D0 + .01, bu); GZ, GX = np.meshgrid(gz, gx, indexing='ij'); GX, GZ = GX.copy(), GZ.copy(); gan_ = np.full(GX.shape, .52); uv_ = lambda x, z: ((x - BX0) / W0, (z - BZ0) / D0)
CAO_L = CAO_ + LOM; YC = nd.map_coordinates(CAO_L, [np.clip((GZ - BZ0) / BS - .5, 0, bh - 1), np.clip((GX - BX0) / BS - .5, 0, bw - 1)], order=1)
for q, *_ in SC:
    for x, z, h in q:
        i, j = round((z - BZ0) / bu), round((x - BX0) / bu)
        if 0 < i < GX.shape[0] - 1 and 0 < j < GX.shape[1] - 1 and h > .3 and cao_d(x, z) > h - .4:
            d = math.hypot(gx[j] - x, gz[i] - z)
            if d < gan_[i, j]: gan_[i, j] = d; GX[i, j], GZ[i, j] = x, z; YC[i, j] = max(YC[i, j], min(h, cao_d(x, z) + .12))
# ô nào bị kéo méo tới mức gập lưới (không chia được thành hai tam giác thuận) thì trả đỉnh về chỗ cũ
GX0, GZ0 = np.meshgrid(gx, gz); YC0 = nd.map_coordinates(CAO_L, [np.clip((GZ0 - BZ0) / BS - .5, 0, bh - 1), np.clip((GX0 - BX0) / BS - .5, 0, bw - 1)], order=1)
def dien(c, t): (a, b, d) = [c[k] for k in t]; return (GX[b] - GX[a]) * (GZ[d] - GZ[a]) - (GZ[b] - GZ[a]) * (GX[d] - GX[a])
CHEO = ((0, 1, 2, 0, 2, 3), (0, 1, 3, 1, 2, 3)); thuan = lambda c, k: min(-dien(c, k[:3]), -dien(c, k[3:])) > .02
for _l in range(6):
    xau = [c for i in range(len(gz) - 1) for j in range(len(gx) - 1) for c in [[(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]] if (gan_[i:i + 2, j:j + 2] < .52).any() and not (thuan(c, CHEO[0]) or thuan(c, CHEO[1]))]
    if not xau: break
    for c in xau:
        a = max(c, key=lambda k: math.hypot(GX[k] - GX0[k], GZ[k] - GZ0[k])); GX[a], GZ[a], YC[a], gan_[a] = GX0[a], GZ0[a], YC0[a], .52
print('o luoi gap con lai', len(xau))
YC[np.abs(YC) < .012] = 0
def phap(x, z): e = .4; g_ = lambda a, b: tra(CAO_L, a, b); n = np.stack([-(g_(x + e, z) - g_(x - e, z)) / (2 * e), np.ones(x.size), -(g_(x, z + e) - g_(x, z - e)) / (2 * e)], -1); return n / np.linalg.norm(n, axis=1, keepdims=True)
NN_ = phap(GX.ravel(), GZ.ravel()).reshape(*GX.shape, 3)
PH = np.array([[not YC[i:i + 2, j:j + 2].any() for j in range(len(gx) - 1)] for i in range(len(gz) - 1)]); xong_ = np.zeros_like(PH)
def tam(c, guong=None):
    q = [(GX[a], YC[a], GZ[a], NN_[a]) for a in c]; t = [uv_(x, z) for x, _, z, _ in q]
    if guong is not None: q = [(2 * guong - x, y, z, (-n[0], n[1], n[2])) for x, y, z, n in q]; q, t = [q[k] for k in (1, 0, 3, 2)], [t[k] for k in (1, 0, 3, 2)]
    # chia ô theo đường chéo ít gãy hơn
    ch = CHEO if abs(q[0][1] - q[2][1]) <= abs(q[1][1] - q[3][1]) else CHEO[::-1]
    if not thuan(c, ch[0] if guong is None else ch[1]): ch = ch[::-1]                              # soi gương thì hai đường chéo đổi chỗ
    for k in ch[0]: mb.v.append(np.array(q[k][:3])); mb.t.append(t[k]); mb.n.append(tuple(q[k][3]))
for i in range(0, PH.shape[0] - K4 + 1, K4):
    for j in range(0, PH.shape[1] - K4 + 1, K4):
        if PH[i:i + K4, j:j + K4].all(): xong_[i:i + K4, j:j + K4] = True; tam([(i + K4, j), (i + K4, j + K4), (i, j + K4), (i, j)])
for i in range(PH.shape[0]):
    for j in range(PH.shape[1]):
        if not xong_[i, j]: tam([(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)])
for g_, cot in ((gx[0], range(0, 20)), (gx[-1], range(len(gx) - 21, len(gx) - 1))):       # mép đông tây soi gương ra ngoài tầm nhìn
    for i in range(0, len(gz) - 1):
        for j in cot: tam([(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)], g_)
mb.save(OUT + 'mat_cat.obj'); moc(f'mat cat {len(mb.v) // 3} tam giac')

# ======================== núi đá đỏ: nhiều tầng, thấp ở mé bãi, cao dần vào trong ========================
AIP = HOA + 'phuong_hoang_son/ai/'; ap = lambda k: Image.open(AIP + k + '.png').convert('RGBA')
VT = [van_da(ap('vach_2'), (112., 54, 48), (190., 92, 62), (234., 148, 100)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (104., 50, 48), (178., 84, 60), (222., 138, 96))]; DINH = (204., 128, 90); V_ = Vach(VT, DINH, 41); vr = np.random.default_rng(12)
def trong(x, z, q):
    c_ = False
    for (a, b), (c, d) in zip(q, q[1:] + q[:1]):
        if (b > z) != (d > z) and x < (c - a) * (z - b) / (d - b) + a: c_ = not c_
    return c_
NUI_THAY = [[(-84, -30), (-66, -26), (-56, -21), (-49, -21.6), (-41, -24.6), (-31, -26.4), (-26.6, -29.6), (-32, -36), (-36, -52)], [(35, -52), (34, -38), (30.6, -31), (31.4, -27.6), (40.6, -26.4), (47, -22.8), (54, -21.6), (66, -24), (84, -30)]]
nda = 0
for s_, (q, mep) in enumerate(zip(NUI, NUI_THAY)):
    m = M(at); ds = []
    for lop, (sau, r0, r1, h0, h1, cach) in enumerate(((.8, .9, 2.2, 1.2, 3.8, 2.3), (3.2, 2.0, 3.8, 4.2, 6.8, 3.7), (6.6, 3.0, 4.8, 8.4, 10.6, 5.0), (11., 4.0, 5.6, 12.4, 14.6, 6.2), (16., 4.6, 6.0, 13.6, 16.6, 7.0))):
        for _ in range(900):
            x, z = vr.uniform(min(p[0] for p in q), max(p[0] for p in q)), vr.uniform(-50, -20)
            if not trong(x, z, q) or abs(gan(x, z, mep) - sau) > (.7 if lop < 2 else 1.2 if lop < 4 else 3.4) or min([math.hypot(x - a, (z - b) * 1.15) for a, b, l_ in ds if l_ == lop] + [99]) < cach: continue
            nut = .72 + .5 * abs(math.sin(x * .21 + s_ * 2.1)); h = vr.uniform(h0, h1) * nut; V_.cot(m, x, z, vr.uniform(r0, r1), h, -.1, lop in (0, 1)); ds.append((x, z, lop)); nda += 1
    MH[f'nui_{s_}'] = m
for k, r, h, sd in (('da_nho', .52, .5, 3), ('da_nho_b', .38, .34, 4), ('da_vua', .9, 1.05, 5), ('da_to', 1.35, 1.9, 9)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h, -.06, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55, -.05, False); MH[k] = m
moc(f'nui da {nda} khoi')

# ======================== cọc vải đỏ: thân gỗ hơi cong, buộc dây, dải vải bay sang tây theo gió ========================
GKHO = toi(GO_X, (.86, .90, .80)); DAY_ = phang((150, 112, 74)); CO_DO = {}
def ve_vai(W_=54, H_=21):                                                                    # tấm vải đỏ: sợi dệt, đuôi bạc nắng, viền khâu, đuôi rách tua, vài lỗ thủng; nếp gấp do shader canh/khong_khi/co_vai.gdshader lo
    g = np.random.default_rng(6); y, x = np.mgrid[0:H_, 0:W_]; a = np.zeros((H_, W_, 4)); u = x / (W_ - 1)
    k = 1 + .035 * ((x + y) % 2) + .05 * np.sin(y * 1.9 + x * .13) + g.normal(0, .025, (H_, W_)); a[..., :3] = (np.array((190., 34, 28)) * (1 - u ** 1.6)[..., None] + np.array((206., 72, 48)) * (u ** 1.6)[..., None]) * k[..., None]
    a[(y < 1) | (y > H_ - 2), :3] *= .74; a[(x < 2), :3] *= .70; a[(x == 3) & (y % 3 != 0), :3] *= 1.22
    dai = W_ - 1 - (g.integers(0, 5, H_) + np.round(6.5 * np.abs(np.sin(y[:, 0] * .55 + .5)) + 3 * (y[:, 0] % 4 == 0))); a[..., 3] = 255 * (x <= dai[:, None]); a[(x > dai[:, None] - 1.5), :3] *= .80
    for cx, cy, r in ((37, 13, 1.7), (30, 5, 1.1), (44, 6, 1.3)): a[np.hypot(x - cx, (y - cy) * 1.3) < r, 3] = 0; v = np.hypot(x - cx, (y - cy) * 1.3); a[(v >= r) & (v < r + 1.1), :3] *= .78
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
ve_vai().save(OUT + 'vai_do.png')
def coc_vai(k, h, ng, seed):
    m = M(at); ong(m, [(0, -.3, 0), (.02 * ng, h * .35, 0), (.10 * ng, h * .7, .02), (.13 * ng, h, .02)], [.13, .12, .105, .085], GKHO, 7, seed * 9); xt = .125 * ng
    for y in (h - .20, h - .84): tien(m, [(.12, y - .04), (.14, y), (.12, y + .05)], DAY_, 8, 40, xt, .02)
    CO_DO[k] = (xt - .05, h - .50, .03); MH[k] = m                                           # chỗ buộc vải
coc_vai('coc_vai_a', 3.5, 1, 1); coc_vai('coc_vai_b', 3.1, -1, 4); coc_vai('coc_vai_c', 3.8, 1, 7)

# ======================== xe gãy, xương, cây khô, lau, liễu, đao ========================
def bo_vun(im, giu=1):                                                                        # bỏ mấy mẩu vụn vẽ lơ lửng cạnh xe
    a = np.array(im); lb, n = nd.label(a[..., 3] > 127, np.ones((3, 3))); d = nd.sum(a[..., 3] > 127, lb, range(1, n + 1)); a[~np.isin(lb, np.argsort(-d)[:giu] + 1)] = 0; t = Image.fromarray(a); return t.crop(t.getbbox())
XEG = bo_vun(hs('xe_gay')); khoi_do('xe_gay', XEG, .55, 1.12); XUO = hs('xuong'); khoi('xuong', XUO, 9, 3, 1.0); KHO = hs('cay_kho'); khoi('cay_kho', KHO, 11, 3, 1.22)
LAU = hs('lau'); khoi('lau', LAU, 14, 4, 1.12, .34); khoi('lau_b', ImageOps.mirror(LAU), 14, 4, .88, .34); khoi('lau_n', LAU, 12, 4, .62, .30); khoi('lieu_sa', LIEU, 14, 4, .92, .30); khoi('lieu_sa_n', ImageOps.mirror(LIEU), 12, 4, .68, .30); khoi('co_kho', CAYN[1], 10, 4, 1.1, .28); khoi('co_kho_n', CAYN[2], 8, 3, 1.0, .28)
DAOG = hs('dao_gay'); khoi_do('dao_gay_a', DAOG, .07, .86); khoi_do('dao_gay_b', ImageOps.mirror(DAOG), .07, .74)
m = M(at)                                                                                    # ván vỡ, vành bánh xe rơi quanh xe
for x, z, L, go, h in ((-3.4, 1.3, 1.7, 18, .10), (-2.2, 2.0, 1.1, -34, .10), (2.9, 1.6, 1.5, 62, .10), (3.7, .2, .9, -12, .10)): i0 = len(m.v); hop6(m, x - L / 2, x + L / 2, -.02, h, z + .13, z - .13, GKHO, GKHO); xoay_m(m, go, x, z, i0)
for i in range(9): a0, a1 = [(-.2 + (i + k) * .42) for k in (0, 1)]; thanh(m, (4.6 + .95 * math.cos(a0), .10, 1.7 - .95 * math.sin(a0)), (4.6 + .95 * math.cos(a1), .10, 1.7 - .95 * math.sin(a1)), .17, .15, GKHO)
for a in (.3, 1.4, 2.6): thanh(m, (4.6, .09, 1.7), (4.6 + .9 * math.cos(a), .09, 1.7 - .9 * math.sin(a)), .09, .09, GKHO)
MH['van_vo'] = m
# ======================== mặt ao ========================
_w, _h = round(2 * AO[2] / U * 1.06), round(2 * AO[3] / U * 1.06); v, u = np.mgrid[0:_h, 0:_w]; X, Z = (u + .5 - _w / 2) * U, (v + .5 - _h / 2) * U; r_ = np.random.default_rng(3); n_ = nd.gaussian_filter(r_.standard_normal((_h // 4 + 1, _w // 4 + 1)), (1.6, 5)); n_ = np.kron(n_ / n_.std(), np.ones((4, 4)))[:_h, :_w]
q = np.sqrt((X / AO[2]) ** 2 + (Z / AO[3]) ** 2) + .012 * n_; t = np.clip((1.02 - q) / .55, 0, 1)[..., None]; t = np.round(t * 6) / 6; a = np.array((104., 178, 176)) * (1 - t) + np.array((34., 112, 142)) * t; al = np.where(q < 1.02, np.where(q > .93, 120, np.clip(150 + 90 * (1 - q), 0, 235)), 0); Image.fromarray(np.dstack([a, al]).clip(0, 255).astype(np.uint8)).save(OUT + 'ao.png'); AO_CO = (_w * U, _h * U); moc('do')
