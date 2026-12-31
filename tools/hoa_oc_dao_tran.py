"""Bản đồ Hỏa 07 - Ốc Đảo trấn (user chọn Bản 1; bố cục duyệt 31/12/2026, số đo lấy từ gen_ai/ban_do/hoa/oc_dao_tran/ve_ban_phac.py).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/hoa_oc_dao_tran.py   ->  canh/hoa/oc_dao_tran/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Trấn trồng nho và dưa nhờ nước ngầm từ Lục Châu, không có quái. Vẽ ngày thường, nước còn trong. Không xương rồng, không cọ dừa, lạc đà hai bướu.
   Lối bắc là đầu kia của lối nam Lục Châu (user bắt sửa 31/12/2026: hai map phải liền nhau): cùng tường thấp, trụ, cờ phượng, mương chạy bên đông đường cách tim đường 4.6; bỏ hồ cảnh nền của bản phác.
   File này: mặt đất, mặt nước, bể, mương, vách đá. Nhà, giàn nho, ruộng dưa, đồ đạc: hoa_oc_dao_tran_do.py. Đặt vật, người, cổng: hoa_oc_dao_tran_dat.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hoa_dien import *
from ban_do import _qa, _quad_dinh
from PIL import ImageDraw

here = os.path.dirname(os.path.abspath(__file__)); NL = '\n'
HOA = G + '/gen_ai/ban_do/hoa/'; OUT = G + '/canh/hoa/oc_dao_tran/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/hoa/oc_dao_tran/'
ap = lambda k: Image.open(HOA + 'phuong_hoang_son/ai/' + k + '.png').convert('RGBA'); a9_ = lambda k: Image.open(HOA + 'pho_da_do/ai/' + k + '.png').convert('RGBA'); ac = lambda k: Image.open(HOA + 'cho_sa_mac/ai/' + k + '.png').convert('RGBA')
rng = np.random.default_rng(707); moc_chung.rng = rng
def muon(t, a, b, doi=()):                                                                  # mượn nguyên một đoạn của map khác
    s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); s = s[i:s.index(b, i)]
    for x, y in doi: assert x in s, x; s = s.replace(x, y)
    exec(s, globals())

# ======================== bố cục (chép nguyên từ bản phác) ========================
W0, D0 = 136., 124.; RX, ZT = -4.6, -22.6                                                    # tim đường lên Lục Châu (mương ở x = 0), chỗ hai trụ đầu tường
LAT = [(-5, 3, 5, 30), (-9, -13, 9, 6), (-13, -9.6, 13, 5), (-7.8, -23.6, 4.8, -13)]            # nền đá: đường nam, quảng trường, hai lối dọc mương
MUONG = (-1.4, 1.4, -21.6, -8.4); BE = (-5., 5., -8.8, 1.6); LONG = (-3.6, 3.6, -7.4, .2); CAU = -18.4   # mương nước, bể nước, lòng bể, phiến đá bắc qua
HB, YN = .95, .10                                                                            # thành bể cao, mặt nước
NHA = dict(tay_bac=(-23.4, -21, -11.4, -14.4), phoi=(17.6, -21.6, 31, -14), tay=(-34, -8.4, -23.8, -1), dong=(24, -9.4, 36.6, -2), dong_nam=(21, 7, 33, 13.6)); HIEN = 1.2      # khoảng hiên chừa trước mặt nhà
GIAN = [(-33.6, -20.4, -23.6, -13.6), (11.6, -20, 17.4, -14), (-40.6, -8, -34.2, 0), (19, -8, 23.8, -1.4), (15.4, 7.4, 20.8, 14)]
RUONG = (-39.6, 4, -25.6, 11.4); BO_BAC = -24.6
GO_NAM = [(-37, 28.6, 7, 3.4), (-27, 30, 7, 3), (-40, 24.6, 3.4, 2.4), (38, 27, 6, 4.4), (28, 29.6, 7, 2.8), (18.6, 30.2, 5, 1.6)]
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== mặt đất ========================
def ve_nen():
    H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_)).astype(np.float32)
    n0, n1, n2 = N(16, 8), N(6), N(2); B3 = lambda t: np.round(np.clip(t, 0, 1) * 3) / 3
    cn = lambda x0, z0, x1, z1: np.minimum(np.minimum(XX - x0, x1 - XX), np.minimum(ZZ - z0, z1 - ZZ))      # khoảng cách tới mép, dương ở trong
    k_ = 1 + .030 * np.round(n0 * 1.5) / 1.5 + .024 * np.round(n1 * 1.5) / 1.5 + .016 * np.round(n2); san = np.array((240., 187, 117), np.float32) * k_[..., None]
    gs = np.sin((ZZ * 1.0 + XX * .22 + n0 * 1.5 + n1 * .5) * 4.2); ngoai = np.clip(np.maximum(np.maximum(np.abs(XX) - 38, -24 - ZZ), ZZ - 25) / 4 + .3 * n1, .25, 1); san *= (1 + .035 * np.round(gs * 1.5) / 1.5 * ngoai)[..., None]      # gợn cát
    def phu(mau, a):
        nonlocal san
        a = a[..., None]; san = san * (1 - a) + np.array(mau, np.float32) * k_[..., None] * a
    for (x0, z0, x1, z1) in NHA.values(): phu((214, 164, 108), B3((cn(x0 - 1.6, z0 - .6, x1 + 1.6, z1 + 2.6) + .5 * n1 + .25 * n2) / 1.0) * .75)      # đất nện quanh nhà
    dd = np.full((H_, W_), 99., np.float32)                                                      # lối mòn từ quảng trường tới các nhà
    for ps in ([(-12, 0), (-20, 1.4), (-22, 2), (-38, 1.9)], [(-22, 2), (-22.6, 13.4), (-33, 13.2)], [(-11, -9), (-13, -11.2), (-29, -11.6), (-28.6, -17)], [(11, -9), (13, -11.2), (30, -11.4)], [(12, 0), (17, 1.6), (37, 1)], [(4, 16), (18, 16), (31, 16.4)]):
        for a, b in zip(ps, ps[1:]): a, b = np.array(a, float), np.array(b, float); v = b - a; t = np.clip(((XX - a[0]) * v[0] + (ZZ - a[1]) * v[1]) / (v @ v), 0, 1); dd = np.minimum(dd, np.hypot(XX - a[0] - v[0] * t, ZZ - a[1] - v[1] * t))
    phu((226, 170, 106), B3((1.75 - dd + .45 * n1 + .25 * n2) / .9) * .7)
    # ---- đá lát ----
    dl = np.max([cn(*q) for q in LAT], 0); cu = np.clip((ZZ - 24) / 9 + .3 * n1, 0, 1); lat = (dl > 0) & (ZZ < 40); da = lat_vuong(XX, ZZ, (226., 194, 162), 1.6, 5, .055, .82).astype(np.float32)
    _s = ac('san_cho').convert('RGB').resize((180, 180), Image.LANCZOS); _q = lum(np.array(_s).astype(float)); _q = np.concatenate([_q, _q[:, ::-1]], 1); _q = np.concatenate([_q, _q[::-1]], 0); K_ = np.clip(_q / np.percentile(_q, 60), .6, 1.14); da *= (1 + (K_ - 1) * .16)[yy % 360, xx % 360][..., None] * (1 + .022 * np.round(n0 * 1.3) / 1.3)[..., None]
    vien = lat & (dl < .55); da[vien] = (np.array((244., 218, 178)) * (1 + .03 * np.round(n2 * 1.2) / 1.2)[..., None])[vien]; s2 = vien & ((dl > .47) | (np.abs(((XX + ZZ) % 1.7) - .85) > .80)); da[s2] *= .78
    phai = np.clip(N(7, 2) * .6 + N(1.8, 2) * .3 - 1.0, 0, 1) * 1.5 + np.clip(1 - dl / .9 + .5 * n1, 0, 1) * .45 + cu * 1.4; a = (1 - B3(phai) * .72) * lat; a = np.where(cu >= .98, 0, a); san = san * (1 - a[..., None]) + da * a[..., None]          # cát phủ lên đá
    # ---- đường lên Lục Châu: chép cách vẽ đường nam của Lục Châu, tính theo tim đường ----
    X_ = XX - RX; LA = np.asarray(lat_vuong(X_, ZZ, (226., 192, 150), 1.05, 6, .06, .76), np.float32); v = (np.abs(X_ + .02) < 2.75 + .10 * n2) & (ZZ < -22.8 + .5 * n1); san[v] = LA[v]; v3 = v & (n1 + .6 * n2 > .95); san[v3] = san[v3] * .35 + np.array((243, 196, 124), np.float32) * .65; v = (np.abs(np.abs(X_ + .02) - 2.86) < .11) & (ZZ < ZT); san[v] = np.array((176, 134, 98), np.float32)
    # ---- đất ruộng dưa, luống chạy ngang ----
    a = B3((cn(*RUONG) + .25 * n1 + .1 * n2) / .5 + .2); lg = np.cos((ZZ - 5.65) / 2.05 * 2 * math.pi); lg = np.round(lg * 2) / 2; san = san * (1 - a[..., None]) + np.array((148., 98, 66), np.float32) * (k_ * (1 + .13 * lg))[..., None] * a[..., None]
    # ---- cát ướt, cỏ non sát nước ----
    d_uot = np.where(ZZ < -21, np.where(XX > 0, XX, np.maximum(-XX, 0) * 3) - 1.0, 99.)            # chỉ bên đông mương, bên tây là chân tường
    a = B3((1.1 - d_uot + .3 * n1) / 1.0) * .6; san *= 1 - a[..., None] * np.array((.22, .22, .20), np.float32)
    co = (d_uot > .1) & (d_uot < .8 + .5 * n1) & (n2 + .4 * n1 > .55); san[co] = (np.array((150., 158, 70)) * (1 + .10 * np.round(n2 * 1.5) / 1.5)[..., None])[co]
    a = B3((-23.4 - ZZ + .4 * n1) / 1.2) * ((XX > 2.6 + .4 * n1) | (XX < -9.6 - .4 * n1)) * (ZZ > -31); san = san * (1 - a[..., None] * .7) + np.array((206., 132, 90), np.float32) * k_[..., None] * a[..., None] * .7                     # bụi đá đỏ chân vách
    for x, z, p, q in GO_NAM: a = B3((1.32 - np.hypot((XX - x) / p, (ZZ - z) / q) + .06 * n1) / .3); san = san * (1 - a[..., None] * .7) + np.array((206., 132, 90), np.float32) * k_[..., None] * a[..., None] * .7
    # ---- bóng ----
    VC = np.zeros((H_, W_), bool)
    for x0, z0, x1, z1 in NHA.values(): VC |= cn(x0, z0, x1, z1 - HIEN) > 0
    VC |= cn(BE[0], BE[2], BE[1], BE[3]) > 0; VC |= (cn(MUONG[0], MUONG[2], MUONG[1], MUONG[3]) > 0); VC |= (ZZ > -30) & (ZZ < BO_BAC - .2) & ((XX > 3) | (XX < -10)) & (np.abs(XX) < 43); VC |= (np.abs(np.abs(XX - RX - .1) - 3.3) < .42) & (ZZ < ZT); VC |= (np.abs(XX) < 1.) & (ZZ < -21)
    san *= (1 - .32 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]
    for x0, z0, x1, z1 in GIAN:                                                                 # bóng lá lốm đốm dưới giàn
        a = np.clip((cn(x0 - .5, z0 + .2, x1 + .5, z1 + .9) + .2 * n1) / .4, 0, 1); a = a * np.where(n2 + .5 * n1 > .75, .25, 1); san *= 1 - a[..., None] * np.array((.27, .20, .22), np.float32)
    san[cn(LONG[0], LONG[2], LONG[1], LONG[3]) > -.2] = (84, 104, 104)
    nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
    hat = lambda ms, cs: [Image.new('RGBA', c, m_ + (255,)) for m_ in ms for c in cs]; HAT = hat(((196, 150, 92), (248, 220, 164), (170, 122, 78)), ((2, 1), (3, 2), (2, 2))); LAV = hat(((244, 190, 50), (222, 150, 30), (252, 214, 96)), ((3, 2), (2, 3), (2, 2))); HOA_ = hat(((222, 92, 116), (240, 140, 150)), ((2, 2), (3, 2)))
    def rai(n, f, H=HAT):
        for _ in range(n):
            X, Y = px(*f())
            if 4 < X < W_ - 8 and 4 < Y < H_ - 8: nen.paste(H[rng.integers(len(H))], (X, Y))
    rai(1100, lambda: (rng.uniform(-42, 42), rng.uniform(-24, 29))); rai(900, lambda: (rng.uniform(-66, 66), rng.uniform(-60, -30))); rai(500, lambda: (rng.choice((-1, 1)) * rng.uniform(42, 66), rng.uniform(-30, 58)))
    rai(620, lambda: (rng.choice((-1, 1)) * rng.uniform(6, 41), -24 + abs(rng.normal(0, 1.8))), LAV); rai(110, lambda: (rng.uniform(-9, 9), rng.uniform(-24, 4)), LAV)
    for x, z in ((-40, 19), (39.6, 20), (30, 24.6), (39.8, 5.4)): rai(60, lambda: (x + rng.normal(0, 1.5), z + 1 + rng.normal(0, .8)), HOA_)
    q = np.array(nen.convert('RGB')).astype(np.float32) * np.array((1.07, 1.045, 1.03), np.float32); nen = Image.fromarray(q.clip(0, 255).astype(np.uint8))      # nền phẳng lên hình tối hơn mặt cát của Lục Châu: bù cho hai map cùng sắc
    nen.convert('RGB').save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen.png')): ve_nen()

# ======================== mặt nước (nuoc_gieng.gdshader) ========================
muon('hoa_cho_sa_mac.py', 'def anh_mang', 'def rao(')
def anh_hep(tep, w, d):                                                                     # khúc mương hẹp phía bắc: nước nông lòng đá, ngả xanh xám như rãnh Lục Châu
    q = anh_mang(tep, w, d); a = np.array(Image.open(OUT + tep)).astype(float); a[..., :3] = a[..., :3] * .55 + np.array((132., 164, 146)) * .45; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + tep); return q

# ======================== bể nước, mương ========================
DB1, DB2 = gach(360, 48, (224., 196, 158), 16, 38, 11), gach(360, 60, (238., 212, 174), 60, 44, 12); m = M(at); x0, x1, z0, z1 = BE; a0, a1, b0, b1 = LONG
for q in ((x0, x1, z1, b1), (x0, a0, b1, b0), (a1, x1, b1, b0), (x0, -.95, b0, z0), (.95, x1, b0, z0)): hop6(m, q[0], q[1], 0, HB - .16, q[2], q[3], DB1, DB2)
for q in ((x0 - .12, x1 + .12, z1 + .12, b1 - .1), (x0 - .12, a0 + .1, b1 - .1, b0 + .1), (a1 - .1, x1 + .12, b1 - .1, b0 + .1), (x0 - .12, -.95, b0 + .1, z0 - .12), (.95, x1 + .12, b0 + .1, z0 - .12)): hop6(m, q[0], q[1], HB - .16, HB, q[2], q[3], DKB, DB2)
hop6(m, -.95, .95, .62, HB, b0 + .1, z0 - .12, DKB, DB2); [hop6(m, *q, DKT, DB2) for q in ((x0 - .3, x1 + .3, 0, .16, z1 + .3, z1 - .1), (x0 - .3, x0 + .1, 0, .16, z1 - .1, z0 - .3), (x1 - .1, x1 + .3, 0, .16, z1 - .1, z0 - .3))]                                         # đá kê trên miệng mương, bệ chân
for x in (x0 + .42, x1 - .42):
    for z in (z1 - .42, z0 + .42): tru_da(m, x, HB, z, .62, .30)
thang(m, 3.2, HB, 1.6, 0, 3.2)
for e in (-1, 1): hop6(m, *sorted((e * 1.6, e * 1.92)), 0, HB + .12, 3.2, 1.5, DB1, DKN); hop6(m, *sorted((e * 1.54, e * 1.98)), HB + .12, HB + .24, 3.26, 1.5, DKN)
MH['be_nuoc'] = m; m = M(at); KG = .26
for e in (-1, 1):
    hop6(m, *sorted((e * 1.05, e * 1.4)), 0, KG, -8.7, -21.9, DB1, DB2)
    for i, z in enumerate(np.arange(-21.0, -9, 1.7)): hop6(m, *sorted((e * 1.02, e * 1.46)), KG - .05, KG + .05 + .02 * (i % 3), z + .70, z - .70, DKB, DB2)
for a, b in ((-2.2, -.72), (-.70, .74), (.76, 2.2)): hop6(m, a, b, .20, .42, CAU + 1.0, CAU - 1.0, DKB, DB2)
for e in (-1, 1): hop6(m, *sorted((e * 2.2, e * 2.62)), 0, .20, CAU + .9, CAU - .9, DKT, DB2)
for e in (-1, 1): hop6(m, *sorted((e * .46, e * 1.62)), 0, .62, -21.5, -22.4, DB1, DB2); hop6(m, *sorted((e * .40, e * 1.70)), .62, .76, -21.42, -22.48, DKB, DB2); hop6(m, *sorted((e * .46, e * .70)), .76, 2.0, -21.82, -22.08, GO_S)
hop6(m, -.98, .98, 2.0, 2.24, -21.78, -22.12, GO_S); hop6(m, -.46, .46, .74, 1.62, -21.9, -22.0, GO_X); hop6(m, -.09, .09, 1.62, 2.5, -21.88, -22.02, GO_S)      # đập đá, cửa cống gỗ kéo lên: khúc mương hẹp từ Lục Châu đổ vào mương trấn
MH['muong'] = m
DAX, DAX_S = phang((186, 164, 142)), phang((208, 186, 160)); m = M(at); g = np.random.default_rng(3); DR3 = [toi(DAX, (k, k, k)) for k in (.90, 1., 1.08)]; DS3 = [toi(DAX_S, (k, k, k)) for k in (.92, 1., 1.05)]      # rãnh đá Lục Châu kéo dài xuống, cùng cỡ đá
for z in np.arange(-22.95, -61.5, -1.04):
    for e in (-1, 1): k = int(g.integers(3)); a, b = sorted((e * .42, e * (.98 + g.uniform(-.06, .08)))); hop6(m, a, b, 0, .13 + g.uniform(0, .05), z + .50, z - .50, DR3[k], DS3[k])
MH['ranh_bac'] = m

# ======================== vách đá đỏ: dải bắc, gò nam ========================
VT = [van_da(ap('vach_2'), (112., 54, 48), (190., 92, 62), (234., 148, 100)), van_da(ap('vach_2').transpose(Image.FLIP_LEFT_RIGHT).crop((40, 0, 256, 160)), (104., 50, 48), (178., 84, 60), (222., 138, 96)), van_da(ap('vach_1').crop((0, 0, 256, 160)), (98., 46, 46), (172., 80, 58), (216., 130, 90), .5)]; DINH = (204., 128, 90); V_ = Vach(VT, DINH, 41); g = np.random.default_rng(5)
YT = 1.15; MD = mat_dinh((212., 142, 98), 8, 192)
for k, e, dx0 in (('bac_tay', -1, 4.4), ('bac_dong', 1, -2.9)):
    m = M(at); hop6(m, *sorted((e * (6.6 + dx0), e * 46)), 0, YT, BO_BAC - 1.1, -30.2, VT[0].crop((0, 0, 200, 40)), MD)
    for x in np.arange(6.5 + dx0, 46, 1.35): V_.cot(m, e * (x + g.uniform(-.2, .2)), BO_BAC - .95 + g.uniform(-.15, .15), g.uniform(.78, 1.05), YT + .3 + g.uniform(-.25, .35) + .3 * abs(math.sin(x * .5)), -.2, False)
    for x in np.arange(7.5 + dx0, 46, 4.1): V_.cot(m, e * (x + g.uniform(-1, 1)), -28.9 + g.uniform(-.4, .4), g.uniform(.9, 1.4), YT + g.uniform(.6, 1.7), -.2, False)
    for z in (-26.6, -27.8, -29.0): V_.cot(m, e * (6.55 + dx0), z, .85, YT + g.uniform(.1, .5), -.2, False)
    MH['vach_' + k] = m
for i, (x, z, p, q) in enumerate(GO_NAM):
    m = M(at)
    for _ in range(260):
        u, v = g.uniform(-1, 1, 2); r = math.hypot(u, v); ds = globals().setdefault('_CH%d' % i, []); X, Z = u * p * .92, v * q * .9; R = .75 + .55 * (1 - r)
        if r > .95 or any(math.hypot(X - a, Z - b) < (R + c) * .72 for a, b, c in ds): continue
        ds.append((X, Z, R)); V_.cot(m, X, Z, R, .55 + (1 - r) * 1.0 + g.uniform(-.1, .2) + .2, -.2, False)
    MH[f'go_{i}'] = m
for k, r, h, sd in (('da_nho', .52, .5, 3), ('da_nho_b', .38, .34, 4), ('da_vua', .82, .95, 5), ('da_to', 1.12, 1.45, 9)): m = M(at); V2 = Vach(VT, DINH, sd); V2.cot(m, 0, 0, r, h + .2, -.2, False); V2.cot(m, r * .95, r * .3, r * .55, h * .55 + .2, -.2, False); MH[k] = m

for t_ in ('hoa_oc_dao_tran_do.py', 'hoa_oc_dao_tran_dat.py'): exec(compile(open(os.path.join(here, t_), encoding='utf8').read(), t_, 'exec'))
