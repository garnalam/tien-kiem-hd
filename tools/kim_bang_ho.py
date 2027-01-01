"""Bản đồ Kim 9 - Băng Hồ, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/kim/y_tuong/bang_ho_chot.png; user 29/12/2026: có ảnh chốt rồi thì dựng luôn).
   python -X utf8 tools/chay_dung.py tools/kim_bang_ho.py   ->  canh/kim/bang_ho/     (GIU_NEN=1: khỏi vẽ lại mặt đất, mặt băng)
   Đông: cổng tây Phố Rèn Kiếm. Tây: Chiến Trường Cổ. Bắc: hang Băng Tinh Động (chưa có, khóa). Đông nam: sàn tập kiếm, chỗ nghỉ.
   Hồ thấp hơn mặt tuyết 0,34, đi lên băng được; hai chỗ băng vỡ là nước sâu, bị chặn. Dựng xong nướng lại bóng soi trên băng:
   Godot --path . --rendering-driver vulkan --script tools/_nuong_phan_chieu.gd -- res://canh/kim/bang_ho/bang_ho.tscn canh/kim/bang_ho/phan_chieu.png -34,-24 68,40 14 -0.34"""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
import moc_chung, time
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
KIM = G + '/gen_ai/ban_do/kim/'; AIC = KIM + 'chien_truong_co/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aK = lambda k: Image.open(KIM + k + '.png').convert('RGBA'); cat_ = lambda t: t.crop(t.getbbox())
OUT = G + '/canh/kim/bang_ho/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/kim/bang_ho/'
rng = np.random.default_rng(909); moc_chung.rng = rng; at = Atlas(4096)
CS = .839; W0, D0 = 136., 96.; ZO = 2.                                                      # nền x -68..68, z -46..50; phần đi được x -43..43, z -26..30
YB = -.34                                                                                   # mặt băng
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
here = os.path.dirname(os.path.abspath(__file__))
def muon(t, a, b): s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); exec(s[i:s.index(b, i)], globals())      # mượn nguyên một đoạn của map khác
muon('kim_kiem_trung_chan.py', 'def dg_f(X, Z, P)', 'def cua_so('); muon('kim_kiem_trung_chan.py', 'def cua_so(', 'def f0('); muon('kim_chien_truong_co.py', 'def _gay(', 'def _khe(')

# ======================== bố cục ========================
HO = [(-31, -6), (-29, -12), (-22, -16.5), (-12, -19.4), (-3, -20.4), (6, -20.2), (15, -18.4), (24, -14.8), (29.6, -9), (30.2, -2), (25.4, 4.6), (18, 9.2), (8, 12.4), (-3, 13.2), (-14, 11.6), (-22.6, 8.2), (-29, 2)]
LO = [((-17.4, -9.6), [(-4.4, .3), (-3.2, -1.7), (-.6, -2.3), (2.2, -1.9), (4.5, -.5), (3.6, 1.3), (1.0, 2.0), (-2.2, 1.7)]), ((17.6, -.6), [(-6.2, .6), (-4.2, -1.6), (-1.4, -3.4), (2.6, -3.2), (5.6, -1.2), (4.4, .6), (5.0, 2.4), (1.6, 3.6), (-1.8, 2.8), (-3.6, 1.8)])]      # chỗ băng vỡ: tâm, viền
SAN_ = (22.4, 35.8, 13.4, 23.4); YD = 1.15; BAC = (23.8, 27.6, 23.4, 26.2)                   # sàn tập: x0 x1 z0 z1, cao, bậc lên phía nam
DUONG_D = [(76, -14.6), (56, -14.2), (44, -13.4), (37.6, -11.4), (35.0, -5), (36.4, 3), (39.6, 11), (39.8, 20), (35.6, 27.4), (25.7, 28.2)]      # đường đá: cổng đông xuống sàn tập
DUONG_T = [(-76, -15), (-56, -14.6), (-44, -14), (-36.4, -12.2), (-32, -8)]                 # lối mòn từ Chiến Trường Cổ xuống hồ
VET = [([(33, -7.4), (26, -7), (15, -8.4), (5, -10), (-6, -8.6), (-22, -4), (-31, -7.4)], 0, 0), ([(25.7, 27.6), (16, 23.4), (6, 17.6), (0, 14.6)], .46, .15), ([(-32, -9), (-36, 1), (-33, 12), (-24, 17), (-10, 18), (0, 15.4)], .42, .13), ([(2, -21.4), (1, -23.4), (0, -26)], .44, .14)]
def rang_cua(X, Z): gx, gz = np.round(X * 8) / 8, np.round(Z * 8) / 8; return .42 * np.sin(gx * .9 + 1.3 * np.sin(gz * .8)) + .24 * np.sin(gz * 2.3 + gx * 1.7) + .11 * np.sin(gx * 6.1 - gz * 4.7)
def ho_f(X, Z): return dg_f(X, Z, HO) + rang_cua(X, Z)                                       # dương = trong hồ
def lo_f(X, Z):                                                                              # dương = trong chỗ băng vỡ
    f = np.full(X.shape, -99., np.float32); gx, gz = np.round(X * 8) / 8, np.round(Z * 8) / 8
    for (x, z), ds in LO: f = np.maximum(f, dg_f(X, Z, [(x + a, z + b) for a, b in ds]))
    return f + .16 * np.sin(gx * 2.9 + 1.7 * np.sin(gz * 2.1)) + .09 * np.sin(gz * 5.3 + gx * 3.1)
def mot(f): return lambda x, z: float(f(np.array([[x]], np.float32), np.array([[z]], np.float32))[0, 0])
ho1, lo1 = mot(ho_f), mot(lo_f)

# ======================== mặt tuyết ========================
def st(X, Z, ds):                                                                           # khoảng cách, toạ độ dọc s, lệch ngang t
    D = np.full(X.shape, 99., np.float32); S_ = np.zeros(X.shape, np.float32); T_ = np.zeros(X.shape, np.float32); s0 = 0.
    for (a, b), (c, e) in zip(ds, ds[1:]):
        vx, vz = c - a, e - b; L = math.hypot(vx, vz); w = cua_so((a + c) / 2, (b + e) / 2, abs(vx) / 2 + 6, abs(vz) / 2 + 6); xx, zz = X[w] - a, Z[w] - b
        if not xx.size: s0 += L; continue
        t = np.clip((xx * vx + zz * vz) / L / L, 0, 1); d = np.hypot(xx - t * vx, zz - t * vz); g = d < D[w]; D[w] = np.where(g, d, D[w]); S_[w] = np.where(g, s0 + t * L, S_[w]); T_[w] = np.where(g, (xx * vz - zz * vx) / L, T_[w]); s0 += L
    return D, S_, T_
def f0(X, Z):
    sh = X.shape; r = np.random.default_rng(9); on_ = lambda sg, c=4: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:sh[0], :sh[1]])(nd.gaussian_filter(r.standard_normal((sh[0] // c + 1, sh[1] // c + 1)), sg)).astype(np.float32); doi2 = lambda f: np.kron(f(X[::2, ::2], Z[::2, ::2]), np.ones((2, 2), np.float32))[:sh[0], :sh[1]]
    hat = np.kron(r.random((sh[0] // 2 + 1, sh[1] // 2 + 1)), np.ones((2, 2)))[:sh[0], :sh[1]].astype(np.float32); n0, n1, n2 = on_((8, 28)), on_((3.0, 10)), on_((1.1, 3.4))
    k = n0 * .66 + n1 * .46 + n2 * .18 + (hat - .5) * .36; TONG = np.array([(178, 184, 220), (194, 198, 229), (209, 209, 234), (221, 218, 237), (231, 227, 240), (241, 236, 244)], np.float32); a = TONG[np.digitize(k, (-1.35, -.75, -.12, .52, 1.36))]; a[hat > .9968] = (252, 250, 253)
    for ds, w, sd, da_mau in ((DUONG_D, 1.9, 5, (190, 172, 184)), (DUONG_T, 1.7, 6, None)):
        D, S_, T_ = st(X, Z, cong_muot(ds, .8)); g = np.random.default_rng(sd); mep = D + .30 * n2 + .22 * n1; tb = (mep - w) / .6
        if da_mau:                                                                          # đường đá lộ dưới lớp tuyết quét
            hg = np.floor(S_ / .92).astype(int); lech = g.random(400)[hg % 400]; q = (T_ + 20) / 1.18 + lech * .8 + (hg % 2) * .5; o_ = np.floor(q).astype(int); u = q - o_; v = S_ / .92 - hg; sac = g.random(1013)[(hg * 37 + o_ * 101) % 1013]
            da_ = np.array(da_mau, np.float32) * (.91 + .16 * np.round(sac * 4) / 4)[..., None]; khe_ = (u < .045) | (v < .06); da_[khe_] = (140, 128, 160); sg = ~khe_ & ((u < .09) | (v < .12)); da_[sg] *= 1.07; phu = nac(.40 + .20 * n1 + .12 * n2 + .6 * np.clip((mep - w + 1.1) / 1.1, 0, 1), 6)[..., None]; duong = da_ * (1 - phu) + np.array((226, 220, 236), np.float32) * phu
        else: t = nac((w + .4 - mep) / 1.2, 5)[..., None]; duong = a * (1 - .7 * t) + np.where((n2 + 1.6 * (hat - .5) > .7)[..., None], np.array((180, 178, 212), np.float32), np.array((206, 202, 226), np.float32)) * .7 * t
        a = np.where((mep < w)[..., None], duong, a)
        if da_mau: bo = (mep >= w) & (mep < w + .6); a[bo] = np.where((tb < .42)[..., None], np.array((180, 186, 224), np.float32), np.array((244, 240, 246), np.float32))[bo]
    xam_ = lambda a, k, c=(134, 140, 190): a * (1 - k[..., None]) + np.array(c, np.float32) * k[..., None]
    a = xam_(a, .55 * nac(np.clip((-23.8 - Z + .4 * n1) / 2.6, 0, 1), 6) * np.clip((np.abs(X) - 2) / 3, 0, 1))   # chân vách bắc khuất nắng
    for x, z, a_, b_, s in BONG: w_ = cua_so(x, z, a_ * 1.7, b_ * 1.9); q = np.hypot((X[w_] - x) / a_, (Z[w_] - z) / b_) + .10 * n2[w_]; a[w_] = xam_(a[w_], s * nac(1.25 - q, 5), (128, 132, 182))
    for x, z, R, s in SANG: w_ = cua_so(x, z, R, R); q = np.hypot(X[w_] - x, (Z[w_] - z) * 1.2) / R; t = (s * nac(1 - q + .05 * n2[w_], 7))[..., None]; a[w_] = a[w_] * (1 - t) + np.array((255, 214, 158), np.float32) * t      # đèn hắt vàng lên tuyết
    w_ = cua_so(0, -25.6, 6, 5); q = np.hypot((X[w_]) / 5.4, (Z[w_] + 26.6) / 4.6); t = (.62 * nac(1.05 - q + .06 * n2[w_], 7))[..., None]; a[w_] = a[w_] * (1 - t) + np.array((120, 186, 238), np.float32) * t      # ánh băng từ hang
    f = doi2(ho_f) + .05 * n2                                                                # bờ hồ: tuyết dày trắng, mép trong ngả xanh
    v = (f > -1.5) & (f <= 0); a[v] = a[v] * .45 + np.array((242, 240, 247), np.float32) * .55; v = (f > -.26) & (f <= 0); a[v] = (198, 212, 238); v = (f > -.42) & (f <= -.26); a[v] = (252, 250, 254)
    for ds, buoc, rg in VET:
        if not buoc: continue
        q = np.array(cong_muot(ds, .3)); L = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))))
        for i, s_ in enumerate(np.arange(.5, L[-1], buoc)):
            x, z = np.interp(s_, L, q[:, 0]), np.interp(s_, L, q[:, 1]); j = min(max(1, np.searchsorted(L, s_)), len(q) - 1); t = (q[j] - q[j - 1]) / np.hypot(*(q[j] - q[j - 1])); e = (1 if i % 2 else -1) * rg; cx, cz = x - t[1] * e, z + t[0] * e; w_ = cua_so(cx, cz, .34, .34); dx, dz = X[w_] - cx, Z[w_] - cz; u, v = dx * t[0] + dz * t[1], -dx * t[1] + dz * t[0]; lun = (u / .18) ** 2 + (v / .11) ** 2 < 1; b = a[w_]; b[lun] = (158, 166, 212); b[np.roll(lun, 1, 0) & ~lun] = (248, 245, 251); a[w_] = b
    x_ = np.clip((np.abs(X) - 45) / 8, 0, 1) * np.clip((np.abs(Z + 14) - 3) / 4, 0, 1) + np.clip((Z - 30) / 6, 0, 1); a = xam_(a, .36 * np.clip(x_ + .06 * n1 * (x_ > 0), 0, 1), (150, 154, 204))
    return np.dstack([a.clip(0, 255), np.where(f > 0, 0, 255)]).astype(np.uint8)

# ======================== mặt băng: hx0..hx1, hz0..hz1; alpha 255 băng trần (soi bóng), 200 tuyết phủ (không soi), 0 chỗ vỡ ========================
hx0, hx1, hz0, hz1 = -34., 34., -24., 16.
def ve_bang():
    h_, w_ = round((hz1 - hz0) / U), round((hx1 - hx0) / U); v, u = np.mgrid[0:h_, 0:w_]; X, Z = (hx0 + (u + .5) * U).astype(np.float32), (hz0 + (v + .5) * U).astype(np.float32); g = np.random.default_rng(77); f, fl = ho_f(X, Z), lo_f(X, Z)
    nn = lambda sg, c=3: (lambda n: np.kron(n / n.std(), np.ones((c, c)))[:h_, :w_])(nd.gaussian_filter(g.standard_normal((h_ // c + 1, w_ // c + 1)), sg)); q0, q1, q2 = nn((7, 22)), nn((2.0, 8)), nn((.8, 2.4), 2)
    sau = np.exp(-(((X - 2) / 15) ** 2 + ((Z + 1) / 6.5) ** 2)); k = q0 * .46 + q1 * .30 + q2 * .14 + 1.5 * sau - .55 + 1.5 * np.clip(1 - f / 2.6, 0, 1) - .5 * np.clip((-10 - Z) / 8, 0, 1)
    M_ = np.array([(34, 68, 98), (42, 84, 118), (52, 102, 138), (64, 122, 160), (82, 146, 184), (110, 172, 206)], float); a = M_[np.digitize(k, (-1.0, -.35, .3, .95, 1.6))]; soi = np.ones((h_, w_))
    ne = Image.new('L', (w_, h_), 0); nd_ = Image.new('L', (w_, h_), 0); D1, D2 = ImageDraw.Draw(ne), ImageDraw.Draw(nd_); px = lambda P: [(float((x - hx0) / U), float((z - hz0) / U)) for x, z in P]
    N_ = [(-22, -2), (-9.6, -4.6), (-3.4, .2), (4.6, -7.4), (9.4, -13.6), (12, -3), (3.6, 4.0), (10.6, 6.8), (-12, 5.8), (-13.6, -14.6), (-1.6, -14), (21, -9.6), (24.6, -4.2), (-25, -9), (19.6, 5.2), (-20.6, 4.6), (-5.4, 9.8), (2, -18)]
    NOI = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (2, 5), (2, 6), (6, 7), (2, 8), (1, 9), (1, 10), (3, 10), (4, 11), (5, 12), (0, 13), (7, 14), (0, 15), (8, 16), (6, 16), (8, 15), (4, 17), (9, 17), (1, 8), (11, 12), (5, 7)]      # đường nứt chính nối các tâm nứt
    for i, (p, q) in enumerate(NOI): P = _gay(N_[p], N_[q], g, .055, 5); D1.line(px(P), fill=255 if i < 5 else 205, width=2 if i < 5 else 1); D2.line([(x, y + 2) for x, y in px(P)], fill=150, width=2)
    for i, (x, z) in enumerate(N_):                                                          # quanh mỗi tâm: tia nứt ngắn toả ra, đẻ nhánh
        so = 11 if i in (2, 6) else 6; b0 = g.uniform(0, 6.28)
        for j in range(so):
            go = b0 + j * 6.283 / so + g.uniform(-.3, .3); L = g.uniform(1.4, 4.6) * (1.25 if i in (2, 6) else 1); P = _gay((x, z), (x + math.cos(go) * L, z + math.sin(go) * L * .8), g, .10, 3); D1.line(px(P), fill=190, width=1); D2.line([(a_, b_ + 2) for a_, b_ in px(P)], fill=90, width=1)
            if g.random() < .6: p = P[len(P) // 2]; go += g.choice((-1, 1)) * g.uniform(.5, .9); D1.line(px(_gay(p, (p[0] + math.cos(go) * L * .4, p[1] + math.sin(go) * L * .32), g, .12, 2)), fill=140, width=1)
        r_ = Image.new('L', (w_, h_), 0) if False else None; cx, cy = px([(x, z)])[0]; D1.ellipse((cx - 3, cy - 2, cx + 3, cy + 2), fill=235)
    for _ in range(170): x, z = g.uniform(hx0, hx1), g.uniform(hz0, hz1); go = g.uniform(-.35, .35) + (0 if g.random() < .7 else 1.2); L = g.uniform(.3, 1.5); D1.line(px([(x, z), (x + math.cos(go) * L, z + math.sin(go) * L)]), fill=int(g.integers(40, 90)), width=1)      # vết xước mờ
    n1_, n2_ = np.array(ne) / 255., np.array(nd_) / 255.; mo = nd.gaussian_filter(n1_, 3.2) * 1.5; a = a * (1 - .34 * n2_[..., None]); a += np.clip(mo, 0, .5)[..., None] * np.array((62, 70, 66)); a = a * (1 - n1_[..., None] * .86) + np.array((226, 242, 252)) * n1_[..., None] * .86
    ph = f - 1.1 - .55 * q1 - .35 * q0; t = (ph < 0) & (f > -1); a[t] = np.where((q2[t] > .5)[:, None], (212, 222, 242), (196, 212, 238)); soi[t] = 0; v = (ph >= 0) & (ph < .16); a[v] = (128, 160, 206)      # ven bờ: phiến băng phủ tuyết, có gờ
    v = (ph < 0) & (np.roll(ph, -4, 0) >= 0); a[v] = (150, 178, 220); v = (ph < 0) & (np.roll(ph, -2, 0) >= 0); a[v] = (246, 249, 254)
    t = (q1 + .8 * q0 + .3 * q2 > 2.15) & (ph > .4) & (fl < -.8); a[t] = (188, 206, 234); soi[t] = .3; v = t & ~np.roll(t, -2, 0); a[v] = (150, 180, 220)      # đụn tuyết mỏng gió thổi trên băng
    v = (fl > -1.5 - .3 * q1) & (fl <= 0); a[v] = a[v] * .52 + np.array((178, 208, 236)) * .48; v = (fl > -.44) & (fl <= 0); a[v] = (214, 230, 246); soi[v] = 0; v = (fl > -.16) & (fl <= 0); a[v] = (248, 251, 255)      # quanh chỗ vỡ băng bạc trắng
    return Image.fromarray(np.dstack([a.clip(0, 255), np.where(fl > 0, 0, np.where(soi > .9, 255, 200))]).astype(np.uint8))
def ve_nuoc(i):                                                                             # mặt nước tối trong chỗ vỡ, cho nuoc_gieng.gdshader
    (cx, cz), ds = LO[i]; rx, rz = max(abs(a) for a, _ in ds) + .8, max(abs(b) for _, b in ds) + .8; h_, w_ = round(2 * rz / U), round(2 * rx / U); v, u = np.mgrid[0:h_, 0:w_]; X, Z = (cx - rx + (u + .5) * U).astype(np.float32), (cz - rz + (v + .5) * U).astype(np.float32); f = lo_f(X, Z)
    nong = nac(1 - f / .9, 5); a = np.array((8., 58, 88)) * (1 - nong[..., None]) + np.array((34., 112, 150)) * nong[..., None]; Image.fromarray(np.dstack([a, np.where(f > -.5, (.42 + .30 * nong) * 255, 0)]).clip(0, 255).astype(np.uint8)).save(OUT + f'nuoc_{i}.png'); return cx, cz, 2 * rx, 2 * rz
DEN_ = [(-38.6, -16.4, 1), (33.0, -14.6, 1), (34.6, 9.4, -1)]                               # cột đèn dưới đất: x, z, phía treo đèn
CHAU = [(-4.6, -23.4), (4.6, -23.4)]
SANG = [(x + e * .9, z + .8, 4.2, .42) for x, z, e in DEN_] + [(x, z + .4, 3.6, .46) for x, z in CHAU] + [(24, 25.0, 3.6, .22), (36.6, 24.6, 3.4, .22)]
BONG = [((SAN_[0] + SAN_[1]) / 2, SAN_[3] - .2, 7.6, 1.5, .5)]
if os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png') and os.path.exists(OUT + 'mat_bang.png'): pass
else:
    yy, xx = np.mgrid[0:round(D0 / U), 0:round(W0 / U)]; Image.fromarray(f0(((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2 + ZO).astype(np.float32))).save(OUT + 'nen.png'); del yy, xx; moc('nen'); ve_bang().save(OUT + 'mat_bang.png')
NUOC_ = [ve_nuoc(i) for i in range(len(LO))]; moc('bang')
_x, _z = np.meshgrid(np.arange(68 * 8) / 8 + hx0 + 1 / 16, np.arange(40 * 8) / 8 + hz0 + 1 / 16); _f = ho_f(_x.astype(np.float32), _z.astype(np.float32)); Image.fromarray((np.clip((_f + .1) / .55, 0, 1) * -YB * 255).round().astype(np.uint8)).save(OUT + 'lom.png')
class _A1: n = 1.
m = M(_A1); uv0 = lambda x, z: ((x + W0 / 2) / W0, (z - ZO + D0 / 2) / D0); X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2; _quad_dinh(m, [(X0, 0, Z1), (X1, 0, Z1), (X1, 0, Z0), (X0, 0, Z0)], [uv0(*p) for p in ((X0, Z1), (X1, Z1), (X1, Z0), (X0, Z0))], [(0, 1, 0)] * 4); MH['mat_san'] = m
chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('kim_bang_ho_do.py'); chay('kim_bang_ho_dat.py')
