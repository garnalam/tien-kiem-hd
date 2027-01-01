"""Bản đồ Mộc 12 - Vách Dây Leo, MAP CÓ QUÁI (anh chọn Bản 2: gen_ai/ban_do/moc/y_tuong/vach_day_leo_chot.png,
   mặt bằng duyệt 29/12/2026: gen_ai/ban_do/moc/vach_day_leo/ban_phac_bo_cuc.png).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/moc_vach.py   ->  canh/moc/vach_day_leo/     (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Thềm rừng hẹp giữa hai vách: bắc là vách cao phủ dây leo, nhà Thanh Nha trên gờ đá; nam là vực sương, Mộc Tích leo từ dưới lên.
   Nước phun từ khe đá trên vách, đổ xuống vũng, băng qua đường rồi rơi xuống vực. Đông: Thiên Niên Lâm. Tây: Linh Mộc Cấm Địa (chưa có, khóa).
   20 quái: Mộc Tích hai bãi nam, Hầu Yêu bãi đông bắc. Mốc truyện: ít lâu sau trận cháy rừng, trước khi Thanh Nha cắt dây leo."""
from moc_mai import *
import moc_mai, moc_chung, time
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
MOC = G + '/gen_ai/ban_do/moc/'; AIV = MOC + 'vach_day_leo/ai/'; av = lambda k: anh(k, AIV); a4 = lambda k: anh(k, MOC + 'cho_thao_duoc/ai/')
OUT = G + '/canh/moc/vach_day_leo/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/vach_day_leo/'
rng = np.random.default_rng(1212); moc_chung.rng = rng
W0, D0, ZO = 136., 40., 0.; X0, X1, Z0, Z1 = -W0 / 2, W0 / 2, ZO - D0 / 2, ZO + D0 / 2          # nền x -68..68, z -20..20; phần đi được x -45..45, z -11..14
nac = lambda v, n=5: np.round(np.clip(v, 0, 1) * n) / n
# ======================== bố cục ========================
HB, HN, HG = 15., 15., 2.6                                                                    # cao vách bắc, sâu vực nam, cao gờ đá nhà Thanh Nha
mep_b = lambda x: -11.6 + .7 * math.sin(x / 5) + .5 * math.sin(x / 2.3) - 1.0 * math.exp(-((x - 10) / 3.4) ** 2)          # chân vách bắc
mep_n = lambda x: 14.4 + .8 * math.sin(x / 6 + 1) + .45 * math.sin(x / 2.1) - .5 * math.exp(-((x - 10) / 2.6) ** 2)        # mép vực
GO_NHA = [(-21.6, -13.6), (-21.4, -9.9), (-20.4, -8.7), (-15.6, -8.3), (-10.6, -8.5), (-9.9, -9.2), (-9.9, -13.6)]            # gờ đá: đi từ tây sang đông theo mép nam
THANG = (-9.9, -5.1, -9.35, 1.7)                                                              # bậc gỗ: x đỉnh, x chân, z, rộng
DUONG = [(-70, 1.6), (-48, 1.4), (-38, 1), (-26, -.4), (-12, -1), (2, -.4), (10, 0), (20, -.6), (32, -1), (48, -1.4), (70, -1.6)]; RD = 3.
BAI = [(-6, 1.4, 8.4, 4.4), (28, 5.0, 10, 5.4), (-28, 5.4, 10, 5.2), (31, -5.4, 8, 3.2)]; LOI = [([(-4.2, -9.2), (-4.2, -6), (-5, -2)], 1.5)]
SUOI = [tuple(p) for p in cong_muot([(10, -11.8), (10, -9.6), (9.4, -6.8), (10.3, -3), (9.7, 1), (10.7, 5.6), (9.5, 10), (10, 13.0), (10, 15.4)], .7)]
def nua(z): return float(np.interp(z, [-12, -10.4, -8.6, -6.4, -3, 4, 9, 13, 16], [3.0, 3.9, 3.7, 2.3, 1.9, 1.9, 1.8, 1.6, 1.5]))      # nửa rộng dòng suối theo z
DA_KE = [(x, z + .25 * (i % 2)) for z in (-1.9, 0., 1.9) for i, x in enumerate((8.3, 9.45, 10.6, 11.7))]                             # đá kê ngang mặt đường
CO_THU = [(-37.4, -10.2, .92, True, -1), (-26.8, -12.9, .78, False, -1), (.4, -12.7, .74, False, -1), (22.6, -13.2, .80, False, 1), (39.4, -10.2, .96, False, 1)]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 99., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / max(vx * vx + vz * vz, 1e-6), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
def nuoc_f(X, Z): Z = np.asarray(Z, np.float32); return (np.interp(Z, [-12, -10.4, -8.6, -6.4, -3, 4, 9, 13, 16], [3.0, 3.9, 3.7, 2.3, 1.9, 1.9, 1.8, 1.6, 1.5]) - gan_d(np.asarray(X, np.float32), Z, SUOI)).astype(np.float32)
nu1 = lambda x, z: float(nuoc_f(np.array([x]), np.array([z]))[0])
trong_go = lambda x, z: -21.5 < x < -9.9 and z < -8.6
def cao(x, z):
    if trong_go(x, z): return HG
    if THANG[0] <= x <= THANG[1] and abs(z - THANG[2]) < THANG[3] / 2: return HG * (THANG[1] - x) / (THANG[1] - THANG[0])
    return 0.
Vmep_b = np.vectorize(mep_b); Vmep_n = np.vectorize(mep_n)

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + X0, (yy + .5) * U + Z0; r = np.random.default_rng(12)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((8, 12)), nh((2.6, 4)), nh((.9, 1.6)), nh((.7, 1.1), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32)
    thua = lambda f, k=4: nd.zoom(f(X[::k, ::k], Z[::k, ::k]).astype(np.float32), k, order=1)[:H_, :W_]
    g = lat_so(1 + (c0 - 1) * .8, H_, W_).astype(np.float32); TONG = np.array([(56, 84, 36), (72, 106, 42), (90, 126, 48), (110, 146, 56), (134, 168, 66), (160, 190, 82)], np.float32)
    cot = X[0]; mb, mn = Vmep_b(cot)[None].astype(np.float32), Vmep_n(cot)[None].astype(np.float32); db, dn = Z - mb, mn - Z                      # cách chân vách, cách mép vực
    k = n0 * .55 + n1 * .5 + n2 * .28 + n3 * .22 + (hat - .5) * .4; a = TONG[np.digitize(k, (-1.4, -.7, 0., .8, 1.6))] * g[..., None]; moc('nen: co')
    # ---- đất mùn dưới chân vách, quanh gốc cổ thụ ----
    xs, zs_ = X[::4, ::4], Z[::4, ::4]; kc = np.clip(1.3 - (zs_ - Vmep_b(xs[0])[None]) / 2.0, 0, 1) * .8
    for x, z, tl, *_ in CO_THU: kc = np.maximum(kc, np.exp(-(np.hypot(xs - x, (zs_ - z) * 1.1) / (5.6 * tl)) ** 2))
    v = nd.zoom(kc.astype(np.float32), 4, order=1)[:H_, :W_] + .16 * n1 + .12 * n2 + .1 * (hat - .5); TD = np.array([(72, 60, 36), (92, 76, 44), (112, 94, 54)], np.float32); s = v > .62; a[s] = TD[np.digitize(n2 * .6 + n3 * .5, (-.6, .6))][s] * g[s][:, None]; s = (v > .5) & (v <= .62) & (hat > .45); a[s] = a[s] * .5 + np.array((88, 82, 42), np.float32) * .5
    # ---- đường đất, bãi đất trống ----
    tim = [tuple(p) for p in cong_muot(DUONG, .8)]; bien = thua(lambda x, z: gan_d(x, z, tim) - RD)
    for cx, cz, A, B in BAI: bien = np.minimum(bien, (np.hypot((X - cx) / A, (Z - cz) / B) - 1) * min(A, B) * .8 + .3)
    for ds, w in LOI: bien = np.minimum(bien, thua(lambda x, z: gan_d(x, z, ds) - w))
    q = bien + .42 * n1 + .24 * n2 + .16 * (hat - .5); TP = np.array([(146, 110, 66), (172, 132, 80), (194, 154, 96), (212, 176, 116)], np.float32); kd = n0 * .3 + n1 * .5 + n2 * .4 + (hat - .5) * .5 - np.clip(q + 1.3, 0, 1.3) * .7 + .3
    s = q < -.05; a[s] = TP[np.digitize(kd, (-1.1, -.2, .9))][s]; s = (q >= -.05) & (q < .14); a[s] = np.array((100, 82, 46), np.float32); s = (q >= .14) & (q < .6); a[s] *= .86; s = (q < -.3) & (n0 * .5 + n1 * .6 > 1.25); a[s] = TONG[3] * g[s][:, None]; moc('nen: duong')
    # ---- mép vực: đất đá lộ, cỏ thưa ----
    v = dn + .5 * n1 + .25 * n2; s = (v < .75) & (dn > -1.5); a[s] = np.array([(92, 84, 60), (118, 108, 78), (146, 136, 102)], np.float32)[np.digitize(n2 * .6 + n3 * .6, (-.5, .6))][s]; s = (v >= .75) & (v < .95) & (dn > 0); a[s] *= .74
    # ---- bờ suối ----
    nu = thua(nuoc_f, 2) + .16 * n1 + .08 * n2; b = -nu; s = (b > 0) & (b < .8 + .25 * n1); a[s] = np.array([(100, 94, 62), (124, 116, 78), (84, 88, 52)], np.float32)[np.digitize(n3 + n2 * .4, (-.4, .7))][s]; s = (b > 0) & (b < .16); a[s] = (62, 68, 46); s = (b > .16) & (b < .32) & (n3 > -.3); a[s] = (176, 178, 144)
    # ---- bóng: chân vách, dưới tán, dưới gờ nhà; góc tây ngả xanh lạnh về phía Cấm Địa ----
    s = np.clip(1 - (zs_ - Vmep_b(xs[0])[None]) / 3.4, 0, 1) * .9
    for x, z, tl, *_ in CO_THU: s = np.maximum(s, np.exp(-(np.hypot(xs - x - .6, (zs_ - z) * 1.0) / (7.0 * tl)) ** 4) * .5)
    s = np.maximum(s, np.clip(1 - gan_d(xs, zs_, GO_NHA) / 1.6, 0, 1) * .9); s = nd.zoom(s.astype(np.float32), 4, order=1)[:H_, :W_] + .06 * n1; a *= (1 - .46 * nac(s, 6))[..., None]
    ria = np.clip((np.abs(X) - 47 + .8 * n1) / 12, 0, 1); a *= (1 - .55 * nac(ria, 7))[..., None]; t = nac(np.clip((-X - 36 + 1.2 * n1) / 12, 0, 1), 6)[..., None]; a = a * (1 - t * np.array((.34, .16, .06), np.float32)) + t * np.array((0, 6, 12), np.float32)
    # ---- nắng xuyên tán ----
    g_ = np.random.default_rng(4); s = np.zeros(xs.shape, np.float32)
    for i in range(95): x, z, p, w = g_.uniform(-36, 46), g_.uniform(-9, 14), g_.uniform(1.0, 3.6), g_.uniform(.35, .8); dx, dz = xs - x, zs_ - z; s = np.maximum(s, g_.uniform(.5, 1) * np.exp(-((dx * .86 + dz * .5) / p) ** 2 - ((-dx * .5 + dz * .86) / w) ** 2))
    s = nac(nd.zoom(s, 4, order=1)[:H_, :W_] * .95 + .08 * n2 - .1, 4); a = a * (1 + s[..., None] * np.array((.24, .20, .06), np.float32)) + s[..., None] * np.array((16, 13, 0), np.float32)
    nen = Image.fromarray(a.clip(0, 255).astype(np.uint8)); D = ImageDraw.Draw(nen); moc('nen: mau'); BT, NT_ = bien[::4, ::4], nu[::4, ::4]; tra = lambda A, x, z: A[int((z - Z0) / U / 4), int((x - X0) / U / 4)]
    ngoai = lambda x, z: z < mep_b(x) or z > mep_n(x) - .3
    for i in range(5200):                                                                    # lá mục
        x, z = g_.uniform(-60, 60), g_.uniform(-12, 15); o = math.sin(x * .41 + 1.3) * math.cos(z * .37 + .7) + .5 * math.sin(x * 1.1 + z * .8)
        if o + g_.uniform(-1, 1) < .1 or tra(NT_, x, z) > -.2 or ngoai(x, z) or (tra(BT, x, z) < 0 and g_.random() < .6): continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U; go = g_.uniform(0, 6.28); l = g_.uniform(2, 5); c_ = ((150, 104, 48), (176, 128, 56), (118, 82, 44), (112, 138, 46), (186, 156, 70), (84, 112, 44))[int(g_.integers(6))]; p = (X_ + l * math.cos(go), Y_ + l * .7 * math.sin(go)); D.line([X_, Y_ + 1, p[0], p[1] + 1], fill=(56, 60, 30), width=1); D.line([X_, Y_, *p], fill=c_, width=2 if l > 3.4 else 1)
    for i in range(4200):                                                                    # túm cỏ
        x, z = g_.uniform(-58, 58), g_.uniform(-11, 14.6)
        if tra(BT, x, z) < .45 or tra(NT_, x, z) > -.4 or ngoai(x, z) or math.sin(x * .5 + 2) * math.sin(z * .6 + x * .1) < -.3: continue
        X_, Y_ = (x - X0) / U, (z - Z0) / U
        for j in range(int(g_.integers(3, 6))): u = X_ + j * 2 - 4; D.line([u, Y_, u + g_.uniform(-2, 2), Y_ - g_.uniform(3, 7)], fill=((62, 92, 38), (146, 180, 72), (112, 148, 56))[j % 3], width=1)
    for i in range(700):                                                                     # hoa nhỏ trắng, hồng, tím
        x, z = g_.uniform(-44, 46), g_.uniform(-10, 14)
        if tra(BT, x, z) < .5 or tra(NT_, x, z) > -.4 or ngoai(x, z) or math.sin(x * .3) * math.cos(z * .35) < .1: continue
        X_, Y_ = int((x - X0) / U), int((z - Z0) / U); c_ = ((190, 168, 232), (244, 244, 228), (238, 160, 196))[int(abs(math.sin(round(x / 5) * 3.1)) * 2.99)]; [D.rectangle([X_ + p, Y_ + q, X_ + p + 1, Y_ + q + 1], fill=c_) for p, q in ((0, -2), (-2, 0), (2, 0), (0, 2))]; D.rectangle([X_, Y_, X_ + 1, Y_ + 1], fill=(240, 200, 80))
    for cx in (-33, -29.4, -25, -21.4, 21, 25.4, 30, 34.4, -11.6, -14.4):                     # vết vuốt cào từ mép vực vào
        z = mep_n(cx) - .7
        for j in range(3): X_ = (cx + j * .22 - X0) / U; Y_ = (z - Z0) / U; l = g_.uniform(15, 26); D.line([X_, Y_, X_ + 4, Y_ - l], fill=(70, 54, 34), width=2); D.line([X_ + 2, Y_, X_ + 6, Y_ - l], fill=(196, 168, 116), width=1)
    for i in range(7): x, z = -14.6 + i * .62, 11.6 - i * .95; X_, Y_ = (x - X0) / U + (4 if i % 2 else -3), (z - Z0) / U; D.ellipse([X_ - 3, Y_ - 5, X_ + 3, Y_ + 3], fill=(84, 64, 40)); D.ellipse([X_ - 2, Y_ + 4, X_ + 2, Y_ + 7], fill=(84, 64, 40))          # dấu giày người lẫn trong vết vuốt
    nen.putalpha(Image.fromarray(np.where(nu > 0, 0, 255).astype(np.uint8))); nen.save(OUT + 'nen.png')
    # ---- đáy suối, độ sâu ----
    h2, w2 = H_ // 2, W_ // 2; r2_ = np.random.default_rng(8); v1 = nd.gaussian_filter(r2_.standard_normal((h2, w2)), 1.5); v1 /= v1.std(); v2 = nd.gaussian_filter(r2_.standard_normal((h2, w2)), .8); v2 /= v2.std(); B = np.array([(80, 88, 66), (110, 112, 82), (142, 138, 102), (176, 170, 130)], np.float32); day = B[np.digitize(v1 + .4 * v2, (-.8, .2, 1.2))]; day[np.abs(v1) < .1] *= .72; Image.fromarray(day.clip(0, 255).astype(np.uint8)).save(OUT + 'day_nuoc.png')
    x, z = xs, zs_; sau = np.clip(nuoc_f(x, z) / 1.9, 0, 1) * .5 + np.clip(1 - np.hypot((x - 10) / 3.4, (z + 9.2) / 2.2), 0, 1) * .5; bot = np.clip(1.5 - np.hypot((x - 10) / 1.6, (z + 10.3) / .8), 0, 1); bot = np.maximum(bot, np.clip((z - Vmep_n(x[0])[None] + 1.1) / 1.0, 0, 1) * .8)
    for a_, b_ in DA_KE: bot = np.maximum(bot, np.clip(1.2 - np.abs(np.hypot(x - a_, (z - b_)) - .55) / .22, 0, 1) * .6)
    Image.fromarray(np.dstack([np.clip(sau, 0, 1) * 255, bot * 255, sau * 0]).clip(0, 255).astype(np.uint8)).save(OUT + 'do_sau.png'); moc('nen')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()
la_rung(OUT + 'la_rung.png'); here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('moc_vach_do.py'); chay('moc_vach_dat.py')
