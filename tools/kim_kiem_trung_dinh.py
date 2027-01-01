"""Bản đồ Kim 14 - Kiếm Trủng: Đảo Đá Cao Nhất, BÍ CẢNH CÓ TRÙM (user chốt Bản 3 ngày 31/12/2026, ảnh gen_ai/ban_do/kim/y_tuong/kiem_trung_dinh_chot.png,
   bố cục duyệt cùng ngày: gen_ai/ban_do/kim/kiem_trung_dinh/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/kim_kiem_trung_dinh.py   ->  canh/kim/kiem_trung_dinh/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Đêm tuyết trên biển mây. Sân tròn và bốn đảo ở mức 0; chiếu nghỉ dưới chân bậc đá thấp hơn 6; bậc nam xuống Chân Núi.
   Chỗ không có đảo thì mặt đất khoét hẳn, dưới là ba lớp mây trôi. Bốn đảo là bốn người thầy cũ, đánh xong cả bốn thì cái bóng mới bước xuống sân."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time, random
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox()); aC = lambda k: aK('kiem_trung_dinh/ai/' + k)
OUT = G + '/canh/kim/kiem_trung_dinh/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/kiem_trung_dinh/'; CN = 'res://canh/kim/kiem_trung_chan_nui/'      # CN: đèn, kiếm, cỏ dùng chung với Chân Núi
rng = np.random.default_rng(1414); moc_chung.rng = rng; at = Atlas(4096)
CS = .839; W0, D0 = 104., 76.; ZO = 0.                                                              # nền x -52..52, z -38..38
HL = -6.; ZB, SB = 28.4, 11.                                                                        # chiếu nghỉ thấp hơn sân 6; chân bậc, bề sâu bậc
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
def mep(cx, cz, a, b, seed, k=.05, n=48): g = random.Random(seed); f = [g.uniform(0, 6.28) for _ in range(3)]; return [(cx + a * math.cos(t) * r_, cz + b * math.sin(t) * r_) for t in [i / n * 2 * math.pi for i in range(n)] for r_ in [1 + k * (math.sin(3 * t + f[0]) + .6 * math.sin(5 * t + f[1]) + .4 * math.sin(9 * t + f[2]))]]
LON = mep(0, 0, 26, 19.6, 4, .022); DAOT = {'TB': (-35.4, -19.4, 8.8, 6.8), 'DB': (35.4, -19.4, 8.8, 6.8), 'TN': (-35.4, 14.6, 8.8, 6.8), 'DN': (35.4, 14.6, 8.8, 6.8)}
DAO = {k: mep(x, z, a, b, 30 + i, .03) for i, (k, (x, z, a, b)) in enumerate(DAOT.items())}; SAN = mep(0, .4, 22.4, 16.6, 8, .02)
CHIEU = [(-13, 30), (-9, 26.6), (9, 26.6), (13, 30), (13.6, 36), (10, 40.6), (-10, 40.6), (-13.6, 36)]
CAU = {'TB': ((-29.6, -15.2), (-19.2, -9.9)), 'DB': ((29.6, -15.2), (19.2, -9.9)), 'TN': ((-29.6, 11.8), (-20.6, 8.2)), 'DN': ((29.6, 11.8), (20.6, 8.2))}
RANH_MAU = (180, 0, 218, 322, 142, 38)                                                              # sáu rãnh máu quỷ (độ)

# ======================== mặt đất ========================
def dg_f(X, Z, P):                                                                           # khoảng cách tới mép đa giác, dương ở trong
    d = np.full(X.shape, 99., np.float32); tr = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        vx, vz = c - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz)); q = (b > Z) != (e > Z)
        if abs(vz) > 1e-6: tr ^= q & (X < a + (Z - b) * vx / vz)
    return np.where(tr, d, -d).astype(np.float32)
doi2 = lambda f, X, Z: np.kron(f(X[::2, ::2], Z[::2, ::2]), np.ones((2, 2), np.float32))[:X.shape[0], :X.shape[1]]
class Nhieu:
    def __init__(s, sh, seed): s.sh, s.r = sh, np.random.default_rng(seed); s.hat = np.kron(s.r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); s.n0, s.n1, s.n2, s.n3 = s.on((8, 26)), s.on((3.0, 9)), s.on((1.1, 3)), s.on((5, 9))
    def on(s, sg, c=4): n = nd.gaussian_filter(s.r.standard_normal((s.sh[0] // c + 1, s.sh[1] // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:s.sh[0], :s.sh[1]].astype(np.float32)
TONG = np.array([(150, 152, 186), (166, 168, 198), (182, 183, 209), (197, 197, 218), (210, 209, 226), (224, 222, 236)], np.float32); KHE = np.array((78, 76, 104), np.float32); DAT = np.array((132., 130, 156), np.float32)
def tuyet_(N): k = N.n0 * .62 + N.n1 * .46 + N.n2 * .20 + (N.hat - .5) * .42; a = TONG[np.digitize(k, (-1.35, -.75, -.1, .55, 1.4))]; a[N.hat > .997] = (242, 242, 252); return a
def lat_tron(X, Z, cx, cz, ti, rong, dai, N, seed):                                            # đá lát theo vòng tròn đồng tâm: mỗi vòng rộng `rong`, viên dài chừng `dai`
    r = np.random.default_rng(seed); x, z = X - cx, (Z - cz) / ti; ro = np.hypot(x, z) + .02 * N.n1; th = np.arctan2(z, x) / (2 * math.pi) + .5; i = np.floor(ro / rong).astype(int); so = np.maximum(4, np.round(2 * math.pi * (i + .5) * rong / dai)); lech = r.random(200)[i % 200]; u = (th * so + lech) % so; j = np.floor(u).astype(int); h = r.random((200, 400))[i % 200, j % 400]; q = r.random((200, 400))[i % 200, j % 400]
    ke = np.minimum(ro - i * rong, (u - j) / so * 2 * math.pi * np.maximum(ro, .3)) < .085; sang = ~ke & (np.minimum(ro - i * rong, (u - j) / so * 2 * math.pi * np.maximum(ro, .3)) < .13); return h, q, ke, sang
def lat_vuong(X, Z, T, N, seed): r = np.random.default_rng(seed); px, pz = np.floor(X / U).astype(int) + 4000 + np.round(N.n1).astype(int), np.floor(Z / U).astype(int) + 4000; ix, iz = px // T, pz // T; mx, mz = px % T, pz % T; return r.random((260, 260))[iz % 260, ix % 260], r.random((260, 260))[iz % 260, ix % 260], (mx < 2) | (mz < 2), (mx == 2) | (mz == 2)
def to_da(h, q, ke, sang, N, mau=DAT):
    a = mau * (1 + .26 * (h - .5) + .05 * N.n2.clip(-2, 2) + .08 * (N.hat - .5))[..., None]; a[..., 2] *= 1 + .05 * (q - .5); a[sang] *= 1.13; nut = (q > .90) & (np.abs(N.n1 * .7 + N.n2 * .3) < .05); a[nut] *= .68; a[ke] = np.where((N.n1 + N.n3 * .6 + .8 * (N.hat - .5))[ke][:, None] > 1.0, np.array((168, 168, 194), np.float32), KHE); return a.astype(np.float32)
MAU_ = np.array([(48, 8, 24), (80, 10, 26), (116, 14, 30), (154, 24, 36)], np.float32)
def mau_quy(a, d, N, hat):                                                                     # d: khoảng cách tới mép máu (dương ở trong)
    f = d + .10 * N.n2 + .10 * N.n1; v = (f > -.12) & (f <= 0); a[v] = a[v] * .45 + np.array((44, 14, 34), np.float32) * .55; m = f > 0; a[m] = MAU_[np.digitize(f + .16 * N.n2 + .1 * N.n1, (.06, .20, .42))][m]; s = m & (N.n2 > 1.5) & (f > .16); a[s] = (222, 84, 76); return a
def f0(X, Z):
    N = Nhieu(X.shape, 14); a = tuyet_(N); fl = doi2(lambda x, z: dg_f(x, z, LON), X, Z); fs = doi2(lambda x, z: dg_f(x, z, SAN), X, Z); R_ = np.hypot(X, Z / .81)
    fd = np.full(X.shape, -99, np.float32); fdl = fd.copy()
    for k, (x, z, p, q) in DAOT.items(): w = (np.abs(X - x) < 11) & (np.abs(Z - z) < 9); w = np.ix_(w.any(1), w.any(0)); fd[w] = np.maximum(fd[w], dg_f(X[w], Z[w], DAO[k])); fdl[w] = np.maximum(fdl[w], (1 - np.hypot((X[w] - x) / 4.9, (Z[w] - z) / 3.9)) * 4.2)
    # ---- sân tròn: đá lát vòng đồng tâm; vòng khắc sáng, sáu dải đá thẳng ôm rãnh máu ----
    da = to_da(*lat_tron(X, Z, 0, 0, .81, 1.45, 2.1, N, 3), N); goc_ = np.full(X.shape, 99., np.float32); doc_ = np.zeros(X.shape, np.float32)
    for t in RANH_MAU: c, s = math.cos(math.radians(t)) , math.sin(math.radians(t)) * .81; L = math.hypot(c, s); c, s = c / L, s / L; u = X * c + Z * s; v = np.abs(-X * s + Z * c); w = (u > 0) & (v < goc_); goc_[w] = v[w]; doc_[w] = u[w]
    dai_ = (goc_ < 1.25) & (R_ < 17) & (R_ > 4); vk = np.abs(R_ - 17.2) < .82; vk2 = np.abs(R_ - 10.3) < .34; b = to_da(*lat_vuong(X, Z, 30, N, 5), N, DAT * 1.10); a_v = to_da(*lat_tron(X, Z, 0, 0, .81, 17.2 / 10.5, 1.5, N, 7), N, DAT * 1.17); da = np.where(vk[..., None], a_v, np.where(dai_[..., None], b, da)); da[vk2] = da[vk2] * .84
    for m_ in (np.abs(np.abs(R_ - 17.2) - .82) < .06, np.abs(np.abs(R_ - 10.3) - .34) < .05, (np.abs(goc_ - 1.25) < .06) & (R_ < 16.4) & (R_ > 4)): da[m_] = KHE * .92
    cham = vk & (np.abs(((np.degrees(np.arctan2(Z / .81, X)) % 7.5) - 3.75) * R_ / 57.3) < .20 + .3 * (.34 - np.abs(R_ - 17.2)).clip(0, 1)) & (np.abs(R_ - 17.2) < .34); da[cham] = np.array((86, 82, 108), np.float32)        # hoa văn khắc
    x_ = (np.abs(X) < 4.2) & (Z > 13.6); dv = to_da(*lat_vuong(X, Z, 34, N, 9), N); da = np.where((x_ & (R_ > 18.02))[..., None], dv, da)
    phu = np.maximum(fs, np.where(np.abs(X) < 4.2, np.minimum(4.2 - np.abs(X), 1.6) * (Z > 12), -9)) + .75 * N.n0 + .55 * N.n1 + .18 * N.n2; vun = (N.n3 * .8 + N.n1 * .5 + .2 * N.n2) > 1.75 + .13 * fs.clip(0, 9); la = (phu > .35) & ~vun; vien = ~la & np.roll(la, 3, 0) & (fl > .4); mong = la & ((phu < .8) | ((N.n3 * .8 + N.n1 * .5 + .2 * N.n2) > 1.50 + .13 * fs.clip(0, 9))) & (N.hat > .5)
    a = np.where(la[..., None], da, a); a[vien] = (232, 230, 243); a[mong] = a[mong] * .45 + np.array((200, 200, 220), np.float32) * .55
    # ---- đảo nhỏ: sân lát tròn giữa tuyết ----
    for k, (x, z, p, q) in DAOT.items():
        w = (np.abs(X - x) < 6.6) & (np.abs(Z - z) < 5.6); w = np.ix_(w.any(1), w.any(0)); N_ = type('N', (), {t: getattr(N, t)[w] for t in ('hat', 'n0', 'n1', 'n2', 'n3')}); d = to_da(*lat_tron(X[w], Z[w], x, z, .80, 1.22, 1.7, N_, 11 + int(abs(x + z))), N_); ro = np.hypot(X[w] - x, (Z[w] - z) / .8); v = np.abs(ro - 3.7) < .05; d[v] = KHE; v = np.abs(np.abs(ro - 3.2) - .5) < .04; d[v] = KHE
        l2 = fdl[w] + .5 * N_.n1 + .16 * N_.n2 > .15; b_ = a[w]; vi = ~l2 & np.roll(l2, 3, 0); b_ = np.where(l2[..., None], d, b_); b_[vi] = (232, 230, 243); a[w] = b_
        (x0, z0), (x1, z1) = CAU[k]                                                          # lối tuyết giẫm từ đầu cầu vào sân đảo
    # ---- máu quỷ chảy trong rãnh, loang ở đầu rãnh ----
    rong = .30 + .13 * np.sin(doc_ * 1.7 + 1) + .20 * np.clip((R_ - 14) / 4, 0, 1); d = np.where((doc_ > 3.5) & (R_ < 18.4), rong - goc_, -9.).astype(np.float32)
    for i, t in enumerate(RANH_MAU):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t)) * .81
        for (r_, l_, p, q) in ((18.3, 0, 1.5, .9), (12.2 + i % 3, .5, .7, .42), (8.4 + i % 2 * 1.4, -.5, .62, .38), (6.0, 0, 1.0, .6)): x, z = c * r_ - s * l_, s * r_ + c * l_; d = np.maximum(d, (1 - np.hypot((X - x) / p, (Z - z) / q)) * q)
    d = np.maximum(d, np.where(N.n1 > -.2, (1 - np.abs(np.hypot(X, Z / .82) - 5.5) / .55) * .4, -9.)); w = d > -.8; a = np.where(w[..., None], mau_quy(a.copy(), d, N, N.hat), a)
    # ---- mép đảo: tuyết sáng rồi khoét hẳn ----
    f = np.maximum(fl, fd) + (.16 * np.sin(X * 1.9 + 2 * np.sin(Z * .8)) + .10 * np.sin(Z * 4.3 + X * 3.1)) * (np.maximum(fl, fd) < 1); a[(f < .30) & (f > 0)] = (226, 226, 242); toi_ = nac((R_ - 20) / 8, 5) * (fl > 0) * .16; a = a * (1 - toi_[..., None]) + np.array((104, 108, 158), np.float32) * toi_[..., None]
    for x, z, p, q, s in BONG: t = (s * nac(1.25 - np.hypot((X - x) / p, (Z - z) / q) - .1 * N.n2, 5))[..., None]; a = a * (1 - t) + np.array((74, 74, 118), np.float32) * t
    al = np.where((f > 0) & ~((np.abs(X) < 4.9) & (Z > 17.4)), 255, 0); return np.dstack([a.clip(0, 255), al]).astype(np.uint8)
BONG = [(0, -1, 7.2, 4.6, .42)] + [(e * 11.6, -17.2, 5.0, 1.6, .5) for e in (-1, 1)] + [(e * 17, -16.8, 2.6, 1.4, .5) for e in (-1, 1)]
def f1(X, Z):                                                                                # chiếu nghỉ
    N = Nhieu(X.shape, 15); a = tuyet_(N); f = dg_f(X, Z, CHIEU); d = to_da(*lat_vuong(X, Z, 34, N, 19), N); p = 4.3 - np.abs(X) + .6 * N.n1 + .16 * N.n2 + .5 * N.n0; la = (p > .2) & ~((N.n3 * .8 + N.n1 * .5) > 1.7); vien = ~la & np.roll(la, 3, 0); a = np.where(la[..., None], d, a); a[vien] = (232, 230, 243); a[(f < .3)] = (226, 226, 242)
    return np.dstack([a.clip(0, 255), np.where((f > 0) & ~((np.abs(X) < 3.3) & (Z > 40.0)), 255, 0)]).astype(np.uint8)
def ve(f, x0, z0, w, d, t): yy, xx = np.mgrid[0:round(d / U), 0:round(w / U)]; Image.fromarray(f(((xx + .5) * U + x0).astype(np.float32), ((yy + .5) * U + z0).astype(np.float32))).save(OUT + t)
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve(f0, -W0 / 2, ZO - D0 / 2, W0, D0, 'nen.png'); ve(f1, -14, 26, 28, 15, 'nen_chieu.png')
moc('nen')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
CU = open(os.path.join(here, 'kim_chien_truong_co_do.py'), encoding='utf8').read(); CU2 = open(os.path.join(here, 'kim_kiem_trung_chan_do.py'), encoding='utf8').read()
def khuc(a, b, s=None): s = s or CU; i = s.index(a); exec(s[i:s.index(b, i)], globals())      # dùng lại từng khúc của Chiến Trường Cổ và Chân Núi: đá phủ tuyết, bậc, đảo nổi
if os.environ.get('CHI_NEN'): sys.exit()
chay('kim_kiem_trung_dinh_do.py'); chay('kim_kiem_trung_dinh_dat.py')
