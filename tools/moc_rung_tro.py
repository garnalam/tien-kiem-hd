"""Bản đồ Mộc 10 - Rừng Tro, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/moc/y_tuong/rung_tro_chot.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/moc/rung_tro/ban_phac_bo_cuc.png).   py -X utf8 tools/moc_rung_tro.py <thu-muc-project>   ->  canh/moc/rung_tro/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đông: đường đất sang Thụ Ốc. Bắc: Thiên Niên Lâm. Tây: Mẫu Thụ (chưa có, khóa). Bãi yêu mộc phía đông bắc, hố khói độc phía tây nam, vườn cây non phía đông nam."""
from moc_mai import *
import moc_chung, time
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
MOC = G + '/gen_ai/ban_do/moc/'; AIR = MOC + 'rung_tro/ai/'; ar = lambda k: anh(k, AIR); a4 = lambda k: anh(k, MOC + 'cho_thao_duoc/ai/'); a5 = lambda k: anh(k, MOC + 'thu_oc/ai/')
OUT = G + '/canh/moc/rung_tro/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/rung_tro/'
rng = np.random.default_rng(1010); moc_chung.rng = rng
W0, D0 = 140., 108.
# ======================== bố cục ========================
VUNG = [(-54, -17), (-47, -19), (-44, -27), (-36, -33), (-20, -35), (-4, -36), (-4, -43), (4.4, -43), (4.4, -36), (18, -35), (34, -34), (44, -28), (47, -14), (46.4, -7), (66, -7.6), (66, 11.4), (47, 12), (46, 26), (41, 34), (20, 36), (-10, 36.6), (-34, 35), (-45, 30), (-48, 14), (-46, -3), (-54, -5)]
BAC = [(0, -56), (0, -43), (.4, -30), (-.6, -16), (0, -4), (-.6, 2)]; TAY = [(-.6, 2), (-12, 1.4), (-24, -3), (-38, -9.6), (-54, -11), (-74, -11)]; DONG = [(-.6, 2), (10, 4.6), (24, 5), (38, 3), (54, 2.7), (74, 2.7)]
KHOI = [(-27, 19, 13, 8.6, 1.), (-33, 24, 8, 5, .9), (-21, 15, 8, 4.6, .9), (35, -26, 5, 2.6, .7), (-18, -21, 6, 3, .7), (15, 12, 4, 2, .6), (-6, 31, 5, 2.4, .6), (24, -18, 6, 4, .5)]
CO_THU = [(-29, -25, 4.4), (42.4, -26, 3.2), (-43, 9.5, 2.8)]
GOC = [(10.6, -20.6, 1.5), (13, -9.4, 1.3), (22, -6.4, 1.2), (31.6, -7.6, 1.5), (38.6, -14.6, 1.6), (16, -28.4, 1.5), (26, -29.6, 1.3), (-15, -13, 1.9), (8.6, 21, 1.9), (-8.6, 12.6, 1.3), (-13.4, 27.4, 1.4), (-6, 24, 1.2)]
KHO = [(-10, -26, 0), (-38, -18, 1), (-20, -11, 2), (8.6, -31, 1), (3, 28, 2), (-36.6, 8.8, 1), (-17.6, 8.4, 2), (44, -9, 1), (9, 32, 0)]
DO = [((-43, 29), (-20, 35), 1.7), ((-4, 36), (12, 33.4), 1.25), ((-46, 17), (-43, 27), 1.15)]
SONG = [(-50, -21.6, -1, .84), (-56.4, 29.6, -1, .6), (51.6, -7.6, 1, .84), (58.4, 32.6, 1, .6)]          # cây còn sống: x, z, phía vươn, cỡ
VR = (16.8, 14.4, 40.6, 29.4); VD = (18.6, 16.4, 38.8, 27.4); CON = [(20.8 + 3.2 * i, 18.6 + 3.4 * j) for j in range(3) for i in range(6)]
YEU = [(24, -18.4)]; YEUN = [(36.4, -18.6), (13.4, -23.4 + 1.6), (28.4, -9.2 - 1.2)] + [(-11, -21), (-26, -15.5), (1, 24)]; QUY = [(-33, 15), (-25, 13), (-36, 21), (-27, 23), (-19, 20)] + [(-19.5, -22.5), (-17.5, -19.5), (-7.5, 30), (-3.5, 31.5), (-30.5, 18.5)]   # thêm 28/12/2026 (user: quái các map hơi ít)
CT, BT, HT_ = (42, 8), (6.6, -5.6), (25, 15.4)
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 99.)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])
def _trong_vung(x, z):
    r = False; n = len(VUNG)
    for i in range(n):
        (a, b), (c_, d) = VUNG[i], VUNG[i - 1]
        if (b > z) != (d > z) and x < (c_ - a) * (z - b) / (d - b) + a: r = not r
    return r
sau_vung = lambda x, z: gan(x, z, VUNG + VUNG[:1]) * (1 if _trong_vung(x, z) else -1)                       # > 0: trong vùng tro
BACC, TAYC, DONGC = [[tuple(p) for p in cong_muot(d, .8)] for d in (BAC, TAY, DONG)]
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2; r = np.random.default_rng(5)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((8, 16)), nh((2.6, 7)), nh((.8, 2.2)), nh((.7, 2.4), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32)
    g0 = r.standard_normal((H_ // 2 + 1, W_ // 6 + 2)); n4 = np.kron(g0, np.ones((2, 6)))[:, :W_ + 6]; n4 = np.stack([np.roll(n4[i], int(j)) for i, j in zip(range(H_), np.repeat(r.integers(0, 6, H_ // 2 + 1), 2)[:H_])])[:H_, :W_].astype(np.float32)          # vệt gạch ngang 2x6 px: nét tro như ảnh chốt
    TONG = np.array([(105, 93, 97), (128, 114, 115), (149, 133, 134), (168, 148, 149), (186, 166, 162), (207, 187, 181), (220, 203, 196)], np.float32)
    k = n0 * .34 + n1 * .40 + n2 * .52 + n4 * .62 + (hat - .5) * .3 - .10; a = TONG[np.digitize(k, (-1.75, -1.2, -.5, .30, 1.05, 1.75))]
    # --- đường: đất nện hồng nhạt, hai mép lẫn tro ---
    dg = np.minimum.reduce([cv_ga(X, Z, BACC) - 3.0, cv_ga(X, Z, TAYC) - 2.8, cv_ga(X, Z, DONGC) - 2.8]); mep = dg + .15 + .62 * n1 + .42 * n2
    TD = np.array([(150, 131, 128), (172, 148, 141), (185, 160, 150), (197, 172, 160), (214, 190, 174)], np.float32); kd = n0 * .25 + n1 * .34 + n2 * .50 + n4 * .5 + (hat - .5) * .3 - np.clip(mep + 1.4, 0, 1.2) * .8; d_ = TD[np.digitize(kd, (-1.5, -.75, .15, 1.05))]
    lun = np.minimum.reduce([np.abs(cv_ga(X, Z, ds) - 1.05) for ds in (TAYC, DONGC)]) + .05 * n2; d_[(lun < .13) & (n2 > -.2) & (np.abs(X) > 7)] *= .93                    # vết bánh xe
    t = np.clip((-mep + .7) / 1.4, 0, 1); v = t > (.5 + np.clip(n4 * .22, -.45, .45)); a[v] = d_[v]; v = (mep > .3) & (mep < 1.0) & (n2 > .5); a[v] *= .88
    # --- hố khói: đất ngấm tím nhạt ---
    kh = np.maximum.reduce([w * np.exp(-(((X - x) / p) ** 2 + ((Z - z) / q) ** 2) * .9) for x, z, p, q, w in KHOI]); q_ = nac(kh * 1.05 - .16 + .10 * n1 + .06 * n4, 5) * .46; a = a * (1 - q_[..., None]) + np.array((132, 108, 138), np.float32) * q_[..., None]
    # --- rừng ngoài mép ---
    im = Image.new('L', (W_ // 4, H_ // 4)); ImageDraw.Draw(im).polygon([((x + W0 / 2) / U / 4, (z + D0 / 2) / U / 4) for x, z in VUNG], fill=255); ms = np.array(im) > 0; ds = (nd.distance_transform_edt(ms) - nd.distance_transform_edt(~ms)) * U * 4; ds = np.kron(ds, np.ones((4, 4)))[:H_, :W_].astype(np.float32) if ds.shape[0] * 4 >= H_ else ds
    ra = -ds + .55 * n1 + .35 * n2; duong_ra = np.clip((-dg + .4) / .8, 0, 1); C = co(H_, W_).astype(np.float32) * np.array((.68, .70, .72), np.float32); TOI = np.array((62, 58, 48), np.float32)
    kg = np.clip((ra + 1.6) / 3.4, 0, 1); v = (kg > .30 + hat * .5) & (duong_ra < .5); a[v] = C[v]; v2 = v & (n1 * .5 + n2 * .5 > .5); a[v2] = a[v2] * .45 + np.array((104, 88, 66), np.float32) * .55
    a *= (1 - .46 * nac(np.clip((ra - 1.6) / 8, 0, 1), 6))[..., None]
    # --- vườn cây non: viền rêu, luống đất ---
    def hop(b, e=0.): return np.maximum(np.maximum(b[0] - X, X - b[2]), np.maximum(b[1] - Z, Z - b[3])) + .30 * n1 + .22 * n2 + e
    h = hop(VR); v = h < 0; a[v] = (co(H_, W_) * np.array((.74, .74, .72))).astype(np.float32)[v]; v = (h >= 0) & (h < .5) & (n3 > -.2); a[v] = a[v] * .55 + np.array((96, 106, 50), np.float32) * .45
    TV = np.array([(66, 49, 41), (82, 61, 49), (97, 73, 57), (114, 87, 68)], np.float32); v = hop(VD) < 0; kv = n1 * .4 + n2 * .5 + n3 * .3 + 1.0 * np.cos((Z - 18.6) / 3.4 * 2 * math.pi); a[v] = TV[np.digitize(kv, (-.8, .15, 1.1))][v]; b_ = hop(VD); v = (b_ >= 0) & (b_ < .16); a[v] *= .72
    # --- nắng xiên: vệt sáng ấm trên đường tây ---
    s = np.maximum.reduce([w * np.exp(-(((X - x) * .94 + (Z - z) * .34) / p) ** 2 - ((-(X - x) * .34 + (Z - z) * .94) / q) ** 2) for x, z, p, q, w in ((-45, -11, 7, 2.6, 1.), (-34, -8, 7, 2.0, .9), (-24, -3.6, 6, 1.6, .7), (-13, .6, 5, 1.5, .55), (-1, 3, 4, 1.6, .5), (0, -10, 3, 4, .45), (-40, -16, 5, 1.6, .5))]); s = nac(s * .9 + .10 * n1 * (s > .05) + .07 * n4 * (s > .05), 5); a = a * (1 + s[..., None] * np.array((.17, .12, .03), np.float32)) + s[..., None] * np.array((12, 7, 0), np.float32)
    # --- bóng loang dưới cây, vệt tối chân vật ---
    VC = np.zeros((H_, W_), bool)
    for x, z, R, *_ in CO_THU: VC |= ((X - x) / (R * 1.35)) ** 2 + ((Z - z) / (R * 1.15)) ** 2 < 1
    for x, z, R in GOC: VC |= ((X - x) / (R * 1.05)) ** 2 + ((Z - z) / R) ** 2 < 1
    for A, B, R in DO: VC |= gan_d(X, Z, [A, B]) < R * .95
    for x, z, s_, tl in SONG: VC |= ((X - x) / (6 * tl)) ** 2 + ((Z - z) / (5 * tl)) ** 2 < 1
    for x, z, _ in KHO: VC |= np.hypot(X - x, Z - z) < .8
    e = np.exp(-nd.distance_transform_edt(~VC[::2, ::2]) * U * 2 / .8); e = np.kron(e, np.ones((2, 2)))[:H_, :W_]; a *= (1 - .42 * nac(e + .07 * n4 * (e > .08), 6))[..., None]
    nen = Image.fromarray(np.dstack([a.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); D = ImageDraw.Draw(nen); moc('nen: mau')
    # --- cành vụn, lá khô, sỏi, than ---
    px_ = lambda x, z: ((x + W0 / 2) / U, (z + D0 / 2) / U); g = np.random.default_rng(8)
    def cho(): return g.uniform(-53, 53), g.uniform(-42, 37)
    DGT, TRV = dg[::4, ::4], ds[::4, ::4]; tra = lambda A, x, z: A[int((z + D0 / 2) / U / 4), int((x + W0 / 2) / U / 4)]
    dem = 0
    while dem < 7600:
        x, z = cho(); o = math.sin(x * .43 + 1.3) * math.cos(z * .39 + .7) + .5 * math.sin(x * 1.1 + z * .8); dd = tra(DGT, x, z)
        if o + g.uniform(-.8, .8) < .15 or (dd < .2 and g.random() < .9) or (VR[0] - .3 < x < VR[2] + .3 and VR[1] - .3 < z < VR[3] + .3) or tra(TRV, x, z) < .3: continue
        dem += 1; X_, Y_ = px_(x, z); k_ = g.random()
        if k_ < .52: go = g.uniform(0, 6.28); L = g.uniform(3, 10); q = (X_ + L * math.cos(go), Y_ + L * .7 * math.sin(go)); c_ = ((62, 51, 52), (78, 64, 62), (92, 76, 72))[int(g.integers(3))]; D.line([X_, Y_ + 1, q[0], q[1] + 1], fill=(122, 106, 106), width=1); D.line([X_, Y_, *q], fill=c_, width=1); L > 7 and D.line([(X_ + q[0]) / 2, (Y_ + q[1]) / 2, (X_ + q[0]) / 2 + 3 * math.cos(go + .9), (Y_ + q[1]) / 2 + 2 * math.sin(go + .9)], fill=c_, width=1)
        elif k_ < .88: c_ = ((140, 100, 66), (118, 82, 60), (160, 118, 74), (104, 76, 64), (150, 92, 58))[int(g.integers(5))]; D.rectangle([X_, Y_, X_ + int(g.integers(1, 4)), Y_ + int(g.integers(1, 3))], fill=c_); D.point([X_ + 1, Y_ + 3], fill=(112, 98, 98))
        elif k_ < .985: w = int(g.integers(3, 8)); D.ellipse([X_, Y_, X_ + w, Y_ + w * .7], fill=(98, 86, 90)); D.ellipse([X_, Y_ - 1, X_ + w - 1, Y_ + w * .5], fill=(150, 137, 138)); D.line([X_ + 1, Y_ - 1, X_ + w * .5, Y_ - 1], fill=(192, 178, 174))
        else: D.rectangle([X_, Y_, X_ + 2, Y_ + 1], fill=(222, 112, 54)); D.point([X_ + 1, Y_], fill=(250, 176, 90))
    nen.save(OUT + 'nen.png'); Image.fromarray((co(384, 384) * .52).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); moc('nen')
def cv_ga(X, Z, ds):                                                                        # khoảng cách tới đường, tính ở lưới thưa rồi phóng
    k = 6; x, z = X[::k, ::k], Z[::k, ::k]; d = gan_d(x, z, ds); return nd.zoom(d, (X.shape[0] / d.shape[0], X.shape[1] / d.shape[1]), order=1)[:X.shape[0], :X.shape[1]].astype(np.float32)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()
la_rung(OUT + 'la_rung.png'); toi(Image.open(OUT + 'la_rung.png'), (1.25, .72, .50), .35).save(OUT + 'la_kho.png')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('moc_rung_tro_do.py'); chay('moc_rung_tro_dat.py')
