"""Bản đồ Kim 15 - Tháp Thiết Vệ, THÁP BA TẦNG CÓ QUÁI (ảnh user gửi gen_ai/ban_do/kim/thap_thiet_ve/anh_goc.png; user chọn Bản 2;
   bố cục duyệt 31/12/2026: gen_ai/ban_do/kim/thap_thiet_ve/ban_phac_bo_cuc.png).
   py -X utf8 tools/chay_dung.py tools/kim_thap.py   ->  canh/kim/thap_thiet_ve/  thap_thiet_ve.tscn (tầng 1), thap_thiet_ve_2.tscn, thap_thiet_ve_3.tscn     (GIU_NEN=1: khỏi vẽ lại sàn)
   Mỗi tầng một phòng 54 x 36, chung khối tường. Cửa nam ở z 14.4, thang lên ở x 8 góc bắc (tầng 3 không có thang).
   Tường nam chỉ cao hơn sàn 1, mặt ngoài thả sâu xuống dưới cho khỏi che sàn. Vùng quái khai trong tools/vung_quai.py."""
from hac_chung import *
from ban_do import _qa, _quad_dinh, _nm, _tri, Atlas, M, bo_o, lat2, cau_thang, xoay_m
from khoi_nha import hop6, dun_khoi
from khoi_go import thanh, luoi
import time, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
KIM = G + '/gen_ai/ban_do/kim/'; AI = KIM + 'lang_tho_mo/ai/'; CH_ = KIM + 'cho_tuyet/ai/'; PR = KIM + 'pho_ren_kiem/ai/'; KD = KIM + 'kim_dien/ai/'
OUT = G + '/canh/kim/thap_thiet_ve/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/thap_thiet_ve/'; NL = '\n'; rng = np.random.default_rng(1515)
XH, XR = 22.6, 24.6                                                                  # nửa rộng: hai đầu phòng, giữa phòng
ZB, Z0, Z1, ZN = -12.6, -9., 10.4, 14.4                                              # mặt tường bắc, hai chỗ giật cấp, mép tường nam
HB, HH, HN, SAU = 7.0, 5.4, 1.0, -8.0                                                # cao tường bắc, tường hông, tường nam (trên sàn); mặt ngoài thả xuống
XS, RS, ZS0, ZS1, HS = 8., 3., -9.6, -17., 5.                                        # thang: tâm, nửa rộng, chân, đỉnh, cao
SX, SZ0, SZ1 = 11., -5.6, 8.4                                                        # sàn gỗ
W0, ZT, ZD = 64., -20., 14.5                                                         # tấm nền
HANG = [(s * x, z) for s in (-1, 1) for x in (16.1, 19.5) for z in (-5.2, -1.8, 1.6, 5.0, 8.4)]       # chỗ đứng hàng của tầng 2 (tầng 1 dùng 4 hàng trên)
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
TUY = np.full((64, 64, 3), 210, np.float32)
def luoi_xz(): yy, xx = np.mgrid[0:round((ZD - ZT) / U), 0:round(W0 / U)]; return ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U + ZT).astype(np.float32)
def am(a, X, Z, x, z, r, k=.5): q = np.hypot(X - x, (Z - z) * 1.15) / r; s = np.round(np.clip(1 - q, 0, 1) ** 1.4 * 7) / 7 * k; return a * (1 + s[..., None] * np.array((.62, .36, .06), np.float32))
def van_go(h, w, mau, seed, ngang=True):                                             # ván sàn: tấm dài so le, vân chạy dọc tấm, khe tối, đinh ở đầu tấm
    g = np.random.default_rng(seed); a = np.zeros((h, w, 3), np.float32); r = 13
    for j in range(0, h, r):
        x = -int(g.integers(0, 90))
        while x < w:
            L = int(g.integers(84, 150)); x0, x1 = max(0, x), min(w, x + L); y1 = min(h, j + r); x += L
            if x1 <= x0: continue
            k = g.uniform(.90, 1.08); t = nd.gaussian_filter(g.standard_normal((y1 - j, x1 - x0)), (.6, 9)); t = np.round(t / (t.std() + 1e-6)) * .035; b = np.array(mau) * (k + t)[..., None]; b[:1] *= 1.10; b[-1:] *= .58; b[:, -1:] *= .62
            for ex in (3, x1 - x0 - 5): (x1 - x0 > 30) and b[5:7, ex:ex + 2].__imul__(.60)
            a[j:y1, x0:x1] = b
    return a
def ve(t):
    X, Z = luoi_xz(); mau = {1: (150., 144, 148), 2: (134., 136, 150), 3: (142., 131, 138)}[t]; a, m0, m1 = lat_da(X, Z, 150 + t, (1.15, 1.35), (1.2, 1.9), mau, .14, .035); a = a.astype(np.float32); d = np.abs(X)
    trong = ((d < XR) & (Z > Z0) & (Z < Z1)) | ((d < XH) & (Z > ZB) & (Z < ZN + .4)); q = nd.distance_transform_edt(trong) * U                                                 # tối dần sát chân tường
    a *= (1 - .36 * nac(np.exp(-q / 1.1), 6))[..., None]; via = trong & (q < .34); a[via] *= .80
    for s in (-1, 1): a = bong_(a, X, Z, *sorted((s * XR, s * 30)), -9, 10, .16, 2.2)
    a = bong_(a, X, Z, -30, 30, -20, ZB, .20, 2.0)
    s = (d < SX) & (Z > SZ0) & (Z < SZ1); b = van_go(int(s.any(1).sum()), int(s.any(0).sum()), {1: (134., 90, 66), 2: (118., 84, 68), 3: (128., 70, 58)}[t], 40 + t); qs = nd.distance_transform_edt(s) * U; ngoai = nd.distance_transform_edt(~s) * U
    a[~s & (ngoai < .7)] *= .80; a[~s & (ngoai < .3)] *= .78; a[s] = b.reshape(-1, 3)
    g = np.random.default_rng(70 + t); a[s] *= (1 - .10 * nac(np.hypot(X / SX, (Z - 1.4) / 7)[s] ** 2, 4))[:, None]                                                          # mòn sáng ở giữa
    im = Image.new('L', (X.shape[1], X.shape[0])); dr = ImageDraw.Draw(im); px = lambda x, z: ((x + W0 / 2) / U, (z - ZT) / U)                                              # vết thương quệt, mỗi tầng một nhiều hơn
    for _ in range(26 + 22 * t): x, z, h_, L = g.uniform(-9.6, 9.6), g.uniform(-4.4, 7.2), g.uniform(-.7, .7), g.uniform(.4, 1.5); dr.line([px(x, z), px(x + L * math.cos(h_), z + L * math.sin(h_))], fill=255, width=int(g.integers(1, 3)))
    v = (np.array(im) > 0) & s; a[v] *= .70; a[np.roll(v, 2, 0) & s & ~v] *= 1.10
    vang = lambda k: np.array((206., 152, 66)) * k
    for lo, hi, k in ((.0, .10, .52), (.10, .20, 1.22), (.20, .42, 1.0), (.42, .50, .50)): r_ = s & (qs >= lo) & (qs < hi); a[r_] = vang(k)
    goc = s & (np.minimum(SX - d, 9) + np.minimum(np.minimum(Z - SZ0, SZ1 - Z), 9) < 1.9) & (qs >= .10); vg = nd.binary_dilation(goc, iterations=2) & s & ~goc; a[goc] = vang(1.04); a[vg] = vang(.46); a[goc & (qs > .30) & (qs < .38)] = vang(.62)
    for x in np.arange(-9.2, 9.3, 2.3):
        for z in (SZ0 + .31, SZ1 - .31): r = np.hypot(X - x, Z - z); a[r < .11] = vang(1.4); a[(r >= .11) & (r < .15)] = vang(.5)
    for z in np.arange(SZ0 + 2.2, SZ1 - 1, 2.3):
        for x in (-SX + .31, SX - .31): r = np.hypot(X - x, Z - z); a[r < .11] = vang(1.4); a[(r >= .11) & (r < .15)] = vang(.5)
    if t < 3:                                                                          # dấu chân đứng hàng sơn trắng đã mòn
        for x, z in [p for p in HANG if t == 2 or p[1] < 8]:
            r = np.maximum(np.abs(X - x) / .92, np.abs(Z - z) / .72); o = (r < 1) & (r > .86) & (m1 > -.7); a[o] = a[o] * .45 + np.array((206., 204, 212)) * .55
    if t == 3:                                                                          # vòng đấu quanh chỗ trùm đứng: vòng sơn son mòn, vết nứt ván toả ra
        r = np.hypot(X, (Z - 1.4) * 1.12); o = (np.abs(r - 3.6) < .11) & (m1 > -.9); a[o] = a[o] * .4 + np.array((226., 178, 92)) * .6
        im = Image.new('L', (X.shape[1], X.shape[0])); dr = ImageDraw.Draw(im)
        for i in range(9):
            h_ = i * .7 + g.uniform(-.2, .2); p = (math.cos(h_) * .5, 1.4 + math.sin(h_) * .4); w = 5
            for _ in range(4): e = (p[0] + math.cos(h_) * g.uniform(.4, .8), p[1] + math.sin(h_) * g.uniform(.3, .6)); dr.line([px(*p), px(*e)], fill=255, width=w); p = e; h_ += g.uniform(-.5, .5); w = max(1, w - 1)
        v = np.array(im) > 0; a[v] = a[v] * .28; a[np.roll(v, 2, 0) & ~v] *= 1.12
    for x, z, r, k in [(s_ * 23.8, z_, 5.0, .62) for s_ in (-1, 1) for z_ in (-3, 6)] + [(s_ * 4.2, 13.4, 4.2, .6) for s_ in (-1, 1)] + ([(4.3, -8.4, 4.4, .62), (11.7, -8.4, 4.4, .62)] if t < 3 else []) + {1: [(-14.4, -8.4, 4.2, .5), (-7.6, -8.4, 4.2, .5)], 2: [(-14.2, -10.6, 3.6, .5), (-7.8, -10.6, 3.6, .5)], 3: [(s_ * 14.6, z_, 5.6, .8) for s_ in (-1, 1) for z_ in (-5, 8)] + [(0, -8, 6, .5)]}[t]: a = am(a, X, Z, x, z, r, k)
    a[~trong] = (13, 12, 18); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + f'nen_{t}.png'); moc(f'san {t}')

for t_ in (1, 2, 3):
    if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + f'nen_{t_}.png')): ve(t_)
if os.environ.get('CHI_NEN'): sys.exit()
chay('kim_thap_do.py'); chay('kim_thap_dat.py')
