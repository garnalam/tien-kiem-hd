"""Bản đồ Kim 18 - Thành Lũy Hắc Biên, MAP CÓ QUÁI (ảnh user gửi gen_ai/ban_do/kim/thanh_luy_hac_bien/anh_goc.png; user chọn Bản 2;
   bố cục duyệt 31/12/2026: gen_ai/ban_do/kim/thanh_luy_hac_bien/ban_phac_bo_cuc.png).
   py -X utf8 tools/chay_dung.py tools/kim_thanh_luy.py   ->  canh/kim/thanh_luy_hac_bien/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Từ nam lên bắc: trại dưới chân tường (thấp hơn 6), bậc đá lớn, sân tường, cổng lớn mở sẵn, đường đá đi giữa bãi chiến trường ra Hắc Vực.
   Sân tường và chiến trường ở độ cao 0; trại ở -6 (canh/mat_cao.gd nhận số âm). Quái chỉ ở ngoài cổng, vùng quái khai trong tools/vung_quai.py.
   Đồ có sẵn của Doanh Trại, Làng Thợ Mỏ, Chiến Trường Cổ, Băng Hồ, Cổng Đổ dùng thẳng tệp .obj của map đó (bảng MUON trong _dat.py)."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, _nm, _tri, Atlas, M, bo_o, lat2, cau_thang, xoay_m
from khoi_nha import hop6, dun_khoi
from khoi_go import thanh, luoi, duong_ray
import time, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'lang_tho_mo/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'
OUT = G + '/canh/kim/thanh_luy_hac_bien/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/thanh_luy_hac_bien/'; NL = '\n'; rng = np.random.default_rng(1818)
HT = 6.0                                                                             # trại thấp hơn sân tường
ZW0, ZW1, HW = 4.4, -1.0, 5.2                                                        # tường ngoài: mặt nam, mặt bắc, cao
ZK0, ZK1 = 21.4, 20.0                                                                # tường kè nam của sân tường
BX, ZB0, ZB1 = 4.6, 31.6, 20.0                                                       # bậc lớn: nửa rộng, chân, đỉnh
XT, RT_ = 9.6, 4.4                                                                   # tâm tháp cổng, nửa rộng chân tháp
BAC_ = [(0, 6), (0, -8), (.6, -20), (-1, -34), (0, -51), (0, -95)]                   # đường đá ra Hắc Vực
NUT = [[(-66, -25), (-48, -27), (-36, -28.7), (-25.5, -23.3), (-16, -24.2), (-9.7, -23.8), (-5, -21)], [(6, -23), (15.3, -21.5), (24.5, -24.4), (37.8, -27.7), (47.8, -26), (66, -28)]]
DSAU = [(40.8, 6.4), (41.2, 10.2), (44.6, 13.6), (49, 14.8), (66, 15.2)]             # lối ra Hẻm Băng Lăng
RAY = [(-9.4, 26.4), (-11.4, 30.6), (-14, 33.0), (-18.4, 36.6), (-22.6, 39.8), (-27.4, 42.0), (-34, 44.6), (-46, 47.6)]
W0, ZN0, ZN1, ZD1 = 132., -90., 20., 76.                                             # nền trên z ZN0..ZN1, nền dưới z ZN1..ZD1
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
TUY = np.array(Image.open(G + '/canh/kim/doanh_trai/tuyet_ngoai.png').convert('RGB')).astype(np.float32)

def luoi_xz(z0, z1): yy, xx = np.mgrid[0:round((z1 - z0) / U), 0:round(W0 / U)]; return ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U + z0).astype(np.float32)
def tuyet_anh(X, Z): return np.tile(TUY, (X.shape[0] // TUY.shape[0] + 1, X.shape[1] // TUY.shape[1] + 1, 1))[:X.shape[0], :X.shape[1]] * np.array((.84, .83, .93), np.float32)
def tuyet_len(a, X, Z, k, n1):                                                        # tuyết đọng: mép gồ ghề, viền xanh sẫm
    t = tuyet_anh(X, Z); s = k > 0; vien = nd.binary_dilation(s, iterations=3) & ~s; a[vien] *= .80; a[s] = t[s]; m_ = s & ~nd.binary_erosion(s, iterations=3); a[m_] = a[m_] * np.array((.86, .88, .97)); return a
def am(a, X, Z, x, z, r, k=.5):                                                      # vệt sáng ấm quanh chỗ có lửa
    q = np.hypot(X - x, (Z - z) * 1.15) / r; s = np.round(np.clip(1 - q, 0, 1) ** 1.4 * 7) / 7 * k; return a * (1 + s[..., None] * np.array((.62, .34, .02), np.float32))
def duong_vo(a, X, Z, ds, r, seed, n1, thua=.0):                                      # đường lát đá cũ theo nét cong: viên vỡ mất dần ở hai mép
    d = gan_duong(X, Z, ds); l, p0, p1 = lat_da(X, Z, seed, (.95, 1.3), (1.1, 1.9), (128., 116, 138), .3, .04); k = 1.12 - d / r + .20 * np.round(n1 * 2) / 2 - thua * np.clip((-Z - 30) / 20, 0, 1)
    v = np.kron(np.random.default_rng(seed).random((X.shape[0] // 22 + 1, X.shape[1] // 30 + 1)), np.ones((22, 30)))[:X.shape[0], :X.shape[1]]; s = (k > .08 + .30 * v); vien = nd.binary_dilation(s, iterations=2) & ~s; a[vien] *= .74; a[s] = l[s]; return a

def ve_tren():
    X, Z = luoi_xz(ZN0, ZN1); a, n0, n1 = dat_tro(X, Z, 18, (136., 118, 146), .45); a = a.astype(np.float32); moc('dat tro')
    for i, ds in enumerate((BAC_,)): l = nac(1.3 - gan_duong(X, Z, ds) / 5.4 + .22 * np.round(n1 * 2) / 2, 4); a = tron_(a, np.array((152., 135, 157)), l * .5)
    for cx, cz, rx, rz, k in ((-30, -15.6, 13, 5.4, .16), (30, -15.6, 13, 5.4, .16), (-18.4, -31.6, 9, 4.6, .20), (19, -32.4, 9, 4.6, .20), (-35, -42, 10, 5, .24), (34.4, -42.6, 10, 5, .24)):      # chỗ quái ở đất sẫm hơn, bị cào nát
        q = np.hypot((X - cx) / rx, (Z - cz) / rz); a *= (1 - k * nac(1.25 - q + .16 * n1))[..., None]
    a = duong_vo(a, X, Z, BAC_, 4.0, 41, n1, .25); moc('duong')
    for ds in NUT:                                                                     # vết nứt tím: lõi đen tím, viền sáng, nhánh chân chim
        g = np.random.default_rng(int(abs(ds[0][1]) * 7)); P = []; gay = []
        for (x0, z0), (x1, z1) in zip(ds, ds[1:]):
            n = max(2, int(math.hypot(x1 - x0, z1 - z0) / 1.1)); P += [(x0 + (x1 - x0) * i / n + g.uniform(-.25, .25), z0 + (z1 - z0) * i / n + g.uniform(-.55, .55)) for i in range(n)]
        P.append(ds[-1]); im = Image.new('L', (X.shape[1], X.shape[0])); d = ImageDraw.Draw(im); q_ = lambda p: ((p[0] + W0 / 2) / U, (p[1] - ZN0) / U)
        for i in range(len(P) - 1): u = min(i, len(P) - 2 - i) / 6; d.line([q_(P[i]), q_(P[i + 1])], fill=255, width=int(5 + 13 * min(1, u) * g.uniform(.6, 1)))
        for i in range(2, len(P) - 2, 2):
            p = P[i]; h = g.uniform(-1, 1) * .9 + (math.pi / 2) * g.choice((-1, 1)); w = 7
            for _ in range(int(g.integers(2, 5))): e = (p[0] + math.cos(h) * g.uniform(.6, 1.2), p[1] + math.sin(h) * g.uniform(.5, 1.0)); d.line([q_(p), q_(e)], fill=255, width=w); p = e; h += g.uniform(-.7, .7); w = max(2, w - 2)
        s = np.array(im) > 0; dd = nd.distance_transform_edt(~s); a *= (1 - .30 * np.exp(-dd / 26))[..., None]; a += (np.round(np.exp(-dd / 13) * 5) / 5)[..., None] * np.array((52., 14, 92), np.float32); v = nd.distance_transform_edt(s)
        a[s] = np.array((132., 66, 196)); a[v > 2] = np.array((74., 34, 122)); a[v > 4] = np.array((38., 18, 66)); t = (dd > 0) & (dd <= 2); a[t] = a[t] * .5 + np.array((110., 70, 140))
    moc('khe nut'); s = (Z > -8.2 + .22 * np.round(n1 * 2) / 2) & (Z < ZW1 + .4) & (np.abs(X) > 5.5 + .15 * n1)                                      # hào cọc nhọn
    dd = nd.distance_transform_edt(s) * U; k = np.where(s, .46 - .20 * nac(dd / 1.6, 4), 1); vien = ~s & (nd.distance_transform_edt(~s) * U < .5); a *= k[..., None]; a[vien & (Z < -7.5)] *= 1.14
    T, m0, m1 = lat_da(X, Z, 23, (.86, 1.16), (1.0, 1.75), (122., 116, 134), .16, .03); T = T.astype(np.float32); T = duong_da(T, X, Z, [(-BX + .3, BX - .3, ZW1 - 1, ZN1 + 1)], 77, .5, (136., 126, 140)); s = (Z > ZW1 - .6) & ((np.abs(X) < 5.4) | (Z > ZW0 - .6)); a[s] = T[s]; moc('san tuong')
    q = m0 * .6 + m1 * .5 + .9 * np.exp(-np.clip(20 - Z, 0, 9) / 1.2) + .7 * np.exp(-np.clip(Z - ZW0 - 1.6, 0, 9) / 1.0) - 1.1 * (np.abs(X) < 5.6) - 1.65; q = np.where(Z > ZW0 - .5, q, -1); q = np.where((Z < ZW0) & (Z > -8.6), -1, q); a = tuyet_len(a, X, Z, q, m1)
    d = gan_duong(X, Z, DSAU); s = (d < 2.5 + .25 * np.round(n1 * 2) / 2) & (X > 42.5); a[s] = (T * 1.10)[s]
    a = bong_(a, X, Z, -66, -5.2, -2, ZW0 + 1.7, .34, .8); a = bong_(a, X, Z, 5.2, 66, -2, ZW0 + 1.7, .34, .8)
    for x, z, r, k in [(e * 8, 13.2, 5.2, .62) for e in (-1, 1)] + [(x, 6.6, 3.2, .5) for x in DUOC_N] + [(x, 19.0, 2.8, .4) for x in DUOC_K] + [(e * 5.4, 6.6, 3.4, .5) for e in (-1, 1)] + [(38.2, 7.6, 2.6, .4), (43.2, 7.6, 2.6, .4)]: a = am(a, X, Z, x, z, r, k)
    e = np.maximum(np.maximum(np.abs(X) - 45, 0) / 9, np.clip((-49 - Z) / 14, 0, 1.4) * np.clip((np.abs(X) - 3.4) / 9, 0, 1)); a *= (1 - .38 * nac(e + .1 * n1, 6) * (Z < ZW1))[..., None]; f = nac((-Z - 56) / 30, 8) * .8; a = a * (1 - f[..., None]) + np.array((74., 62, 90)) * f[..., None]
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen.png'); moc('nen tren')

def ve_duoi():
    X, Z = luoi_xz(ZN1, ZD1); moc_chung.rng = np.random.default_rng(6); n0, n1 = on(12, 4, X.shape), on(4, 4, X.shape); a = tuyet_anh(X, Z); a *= (1 + .035 * np.round(n0 * 2) / 2)[..., None]
    b, _, _ = dat_tro(X, Z, 61, (132., 116, 118), .4); k = np.full(X.shape, -9.)                                                                  # đất nện quanh lò rèn, bếp lửa, lều
    for cx, cz, rx, rz in ((-31, 33.4, 9.6, 5.6), (17.4, 35.6, 8.4, 5.4), (30, 37.6, 7, 3.4), (10, 27.6, 5, 2.8), (-14, 33, 4.6, 3), (22, 45.4, 8, 3)): k = np.maximum(k, 1 - np.hypot((X - cx) / rx, (Z - cz) / rz))
    k = np.maximum(k, .42 - gan_duong(X, Z, RAY) / 4.2); k = k * 2.2 + .34 * n1 + .22 * n0 - .18; s = k > 0; t = nd.binary_dilation(s, iterations=3) & ~s; a[t] = a[t] * np.array((.80, .82, .93)); a[s] = b[s]; e = s & ~nd.binary_erosion(s, iterations=4); a[e] *= .84
    d = np.abs(X); T, m0, m1 = lat_da(X, Z, 29, (.86, 1.16), (1.0, 1.75), (138., 126, 138), .2, .03); q = 4.7 - d + .34 * np.round(n1 * 2) / 2; s = (q > 0) & (Z > ZB0 - 1.2); t = nd.binary_dilation(s, iterations=4) & ~s; a[t] *= .82; a[s] = T[s]
    q = n0 * .6 + n1 * .55 - 1.25 + .7 * np.exp(-np.clip(4.7 - d, 0, 9) / .7); a = np.where(((q > 0) & s)[..., None], tuyet_anh(X, Z), a)
    a = bong_(a, X, Z, -66, 66, 18, ZK0 + .3, .40, .9); a = bong_(a, X, Z, -BX - 1.1, BX + 1.1, 18, ZB0 - .4, .34, .7)
    for x, z, r, k_ in ((-31, 31.4, 6.4, .8), (17, 37.0, 5.6, .8), (-6.4, 32.6, 3.2, .45), (6.4, 32.6, 3.2, .45), (18, 29.4, 3.4, .35), (32.6, 34.0, 3.4, .35), (26, 45.6, 3.4, .35), (12.6, 40, 3.2, .4)): a = am(a, X, Z, x, z, r, k_)
    e = np.maximum(np.abs(X) - 43, 0) / 12 + np.clip((Z - 51) / 12, 0, 1) * (d > 5); a *= (1 - .26 * nac(e + .08 * n1, 5))[..., None]; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen_trai.png'); moc('nen trai')

DUOC_N = (-44, -36, -28, -20, 20, 28, 36); DUOC_K = (-40, -30, -20, -11, 11, 20, 30, 40)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_tren()
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_trai.png')): ve_duoi()
if os.environ.get('CHI_NEN'): sys.exit()
chay('kim_thanh_luy_do.py'); chay('kim_thanh_luy_dat.py')
