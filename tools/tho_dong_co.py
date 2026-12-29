"""Bản đồ Thổ 10 - Đồng Cỏ Chăn Thả, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/tho/y_tuong/dong_co_chot.png,
   bố cục duyệt 24/12/2026: gen_ai/ban_do/tho/dong_co/ban_phac_bo_cuc.png).   py -X utf8 tools/tho_dong_co.py <thu-muc-project>   ->  canh/tho/dong_co/   (GIU_NEN=1: khỏi vẽ lại mặt đất)
   Suối từ khe đá phía bắc chảy qua dưới cầu đá rồi đổ thành thác xuống hẻm. Bờ tây: nhà người chăn, chuồng, đàn bò, hai bò mộng húc nhau. Bờ đông: cỏ hoang, sói, bò hoang.
   Một con đường lát đá liền từ Cao Nguyên Gió (đông) qua cầu rồi rẽ xuống nam; nhánh tây và lối vào nhà là đường đất. Gió thổi từ đông sang tây như Cao Nguyên Gió.
   Đông: Cao Nguyên Gió. Tây: Đồi Bậc Thang, nam: Thác Đá (chưa có, khóa)."""
from tho_chung import *
from ban_do import _qa, _quad_dinh, Atlas
from khoi_go import cong_muot
import moc_chung, time, sys, re
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
OUT = G + '/canh/tho/dong_co/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/tho/dong_co/'
AID = G + '/gen_ai/ban_do/tho/dong_co/ai/'; AIC = G + '/gen_ai/ban_do/tho/cao_nguyen_gio/ai/'; aC = lambda k: Image.open(AIC + k + '.png').convert('RGBA'); aC_ = lambda k: (lambda t: t.crop(t.getbbox()))(aC(k))
rng = np.random.default_rng(1210); moc_chung.rng = rng; at2 = Atlas(4096); here = os.path.dirname(os.path.abspath(__file__))
class _A1: n = 1.
def lay_ma(tep, dau, cuoi=None):                                                             # mượn nguyên một đoạn mã của map đã duyệt
    t = open(os.path.join(here, tep), encoding='utf8').read(); i = t.index(dau); j = t.index(cuoi, i) if cuoi else len(t); exec(compile(t[i:j], tep, 'exec'), globals())
o0 = lambda V: [(x, z, 0) for x, z in V]
lay_ma('tho_cao_nguyen_nen.py', 'VIA = .50', '# ======================== mặt tầng dưới')          # lat_duong, bong_, co_cn, mon
lay_ma('tho_cao_nguyen_vach.py', 'VC = van_da', 'mv = M(at); vach(mv')                       # vach, chan_vach, tam_
# ======================== bố cục ========================
muot = lambda ds: [tuple(p) for p in cong_muot(ds, .7)]
BX0, BZ0, W0, D0 = -76., -48., 152., 80.                                                     # mặt đất: góc tây bắc, rộng, sâu
SU = muot([(24, -39), (21, -30), (17.6, -21), (17.2, -11), (19, 0), (22, 11), (27, 21), (30.6, 29), (31.2, 33)]); HW = 2.5; YN = -.55      # lòng suối, nửa rộng, mặt nước
RANHN = muot([(18.4, -23.2), (12, -22.2), (4, -21.4), (-8, -20.8), (-13, -20.6), (-22, -20.4), (-30, -20.2), (-37, -19), (-43.6, -17)])      # rãnh dẫn nước
DDA = muot([(80, -9), (66, -8.4), (54, -7), (44, -6), (34, -2.4), (25, -.2), (19, .1), (12, .3), (4.6, .8), (.6, 3.6), (-1, 10), (-.2, 16), (.7, 21), (0, 27)]) + [(0, 31)]      # đường lát đá
DTAY = muot([(-80, 3), (-60, 2.6), (-50, 1.6), (-40, .3), (-28, -1), (-12, .2), (2, 1.6)]); DNHA = muot([(-33, -25), (-32.8, -15), (-32, -9), (-30.4, -1)]); DCH = muot([(-7, -24), (-7, -17.4), (-5, -10), (-3.4, .6)])
VONG = (-27., 15., 9.6, 6.0); BAI = (12.4, -11.6)
HET, YH, YD = 31., -5.4, -14.                                                                # mép nam, đất dưới bậc, đáy hẻm
ZS0, ZS1, XH = 40.4, 30., 22.                                                                # bậc nam: chân, đỉnh; từ XH trở ra đông là hẻm sâu
NHA, CHU, ROM = (-33., -30.), (-7., -30.4), (-20.4, -28.4)
GO_THONG = (43., -34.)
YNG = 9.5; NGS = muot([(27.5, -86), (26.6, -74), (23.2, -63), (22.4, -54), (24, -48.8), (24, -45.5)])      # núi nguồn sau đầu suối: cao, suối trên lưng núi chảy từ bắc về
SOI = [(36, 12), (43, 10.4), (49, 17), (37.6, 20), (44.4, 23)] + [(11.5, 18.5), (17, 20.5), (14, 14.5), (30.5, 14.5), (49, 24.5)]; HOANG = [(33, -19.6), (43.4, -17.6), (28.8, -31.4), (39.6, -27.4)] + [(48.5, -29), (37, -35.5), (26.5, -15.5)]   # thêm 28/12/2026 (user: quái các map hơi ít)
MO = [(43, -34, 16.5, 11, 3.5), (28, -48, 15, 8.4, 3.4), (7, -47, 14, 6, 1.7), (-20, 7, 7, 3.4, .5), (-15, -12.4, 9, 4.6, .62), (9.6, 18, 6.6, 7, .75), (-13, 21.6, 8.6, 5, .85), (45, 16.6, 11, 8, .95), (37, -15, 9, 5.4, .62), (49, 3.6, 7, 5, .7), (-41, 23, 6, 3.6, .5), (31, 10.4, 3.4, 5, .4), (62, -22, 12, 12, 2.0), (66, 14, 11, 12, 1.6)]
def gan_d(X, Z, ds, doc=False):                                                              # khoảng cách tới đường gấp khúc; doc=True: kèm quãng đường dọc theo ds
    d = np.full(np.shape(X), 999., np.float32); s = np.zeros(np.shape(X), np.float32); L0 = 0.
    for (a, b), (c_, e) in zip(ds, ds[1:]):
        vx, vz = c_ - a, e - b; l2 = vx * vx + vz * vz; t = np.clip(((X - a) * vx + (Z - b) * vz) / l2, 0, 1); q = np.hypot(X - a - t * vx, Z - b - t * vz); m_ = q < d; d = np.where(m_, q, d); s = np.where(m_, L0 + t * math.sqrt(l2), s); L0 += math.sqrt(l2)
    return (d, s) if doc else d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0]); sm = lambda t: (lambda q: q * q * (3 - 2 * q))(np.clip(t, 0, 1))
# mép nam gãy khúc tự nhiên; chỗ bậc thang và chỗ thác thì thẳng
_e = ke_bo([(-78., 31.4), (-52., 30.6), (-30., 31.8), (-9., 30.8)], 7, 1.6, .34) + [(-5.6, 30.), (5.6, 30.)] + ke_bo([(9., 30.9), (16., 31.6), (27., 31.)], 8, 1.5, .3) + [(28., 31.2), (34.4, 31.2)] + ke_bo([(35.4, 31.), (44., 31.8), (56., 30.6), (78., 31.4)], 9, 1.6, .34); _e = sorted(_e); EX, EZ = np.array([p[0] for p in _e]), np.array([p[1] for p in _e]); mep_nam = lambda x: np.interp(x, EX, EZ)

# ======================== địa hình (0.25 một ô) ========================
BS = .25; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def dia_hinh(X, Z):
    """-> cao (gồm cả lòng suối âm), cách tim suối"""
    H = np.zeros(np.shape(X), np.float32)
    for x, z, a, b, h in MO: r = np.hypot((X - x) / a, (Z - z) / b); H = np.maximum(H, h * sm((1.06 - r) / .92))
    dd = np.minimum.reduce([gan_d(X, Z, DDA) - 1.0, gan_d(X, Z, DTAY), gan_d(X, Z, DNHA) + .6, gan_d(X, Z, DCH) + .6, gan_d(X, Z, RANHN) + 1.4]); H *= sm((dd - 2.6) / 3.4) * sm((28.6 - Z) / 3.) * sm((np.hypot((X - VONG[0]) / VONG[2], (Z - VONG[1]) / VONG[3]) - 1.) * 2.4)
    d = gan_d(X, Z, SU); bai = 3.0 * np.exp(-(((X - BAI[0]) / 6.) ** 2 + ((Z - BAI[1]) / 4.4) ** 2)); H *= sm((d - HW - .9 - bai * .4) / 3.); s = -1.35 * (1 - sm((d - (HW - .55)) / (1.5 + bai))); H = np.where(s < -.02, s, H); H[np.abs(H) < .02] = 0; return H, d
CAO_, DSU = dia_hinh(bx, bz); DSU = DSU.astype(np.float32); CMAX = 4.
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
cao_d = lambda x, z: round(float(tra(CAO_, x, z)[0]), 3)
Image.fromarray(np.round(np.clip(CAO_ / CMAX, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png'); moc('dia hinh')      # canh/mat_cao_anh.gd đọc, he = 4

# ======================== mặt đất ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U + BX0, (yy + .5) * U + BZ0; del xx, yy; pz = lambda A, o=1: nd.zoom(A.astype(np.float32), (H_ / bh, W_ / bw), order=o, grid_mode=True, mode='nearest')[:H_, :W_]
    a = co_cn(X, Z, 7, 1.75).astype(np.float32); moc_chung.rng = np.random.default_rng(12); n0, n1, n2 = on(16, 8, X.shape).astype(np.float32), on(5, 4, X.shape).astype(np.float32), on(2, 4, X.shape).astype(np.float32); hat = np.kron(np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), np.ones((2, 2), np.float32))[:H_, :W_]; moc('nen: co')
    ds = pz(DSU); xs = np.interp(Z[:, 0], [p[1] for p in SU], [p[0] for p in SU])[:, None]; dong = X > xs; hp = pz(np.clip(CAO_, 0, 9))
    a[dong] = a[dong] * np.array((.93, .95, .84), np.float32); k = dong & (n1 * .6 + n0 * .5 > .75); a[k] = a[k] * .55 + np.array((150., 142, 66), np.float32) * .45      # bờ đông cỏ hoang: sẫm, loang cỏ khô
    k = ~dong & (n0 * .6 + n1 * .3 > .35); a[k] = a[k] * np.array((.97, 1.03, .92), np.float32)                                                    # bờ tây cỏ non bò gặm thấp
    a *= (1 + .10 * np.round(np.clip(hp / 1.4, 0, 1) * 5) / 5)[..., None]                                                                       # đỉnh gò sáng hơn
    for c_, n_, b in (((236, 214, 96), .9988, n1), ((244, 240, 214), .9992, n0), ((226, 134, 60), .99945, n1)): k = (hat > n_) & (b > -.2); a[k] = c_        # hoa dại li ti
    dat = np.array((206., 158, 100), np.float32) * (1 + .05 * np.round(n1 * 1.5) / 1.5 + .035 * np.round(n2 * 1.5) / 1.5)[..., None]; k = hat > .985; dat[k] *= .87; k = hat < .012; dat[k] *= 1.10
    def phu(m_, mau=dat, bac=4): m_ = np.round(np.clip(m_, 0, 1) * bac) / bac; a[:] = a * (1 - m_[..., None]) + mau * m_[..., None]
    # ---- đường đất: mép loang, vệt bánh xe, dấu móng bò ----
    dt, dn, dc = (pz(gan_d(bx, bz, q)) for q in (DTAY, DNHA, DCH)); m1 = np.maximum.reduce([(2.7 - dt) / .7, (1.45 - dn) / .6, (1.3 - dc) / .6]) + .30 * n1 + .22 * n2; phu(m1)
    for q, o in ((dt, 1.05), (dn, .62)): k = (np.abs(q + .06 * n2 - o) < .13) & (m1 > .6) & (n2 > -1.2); a[k] *= np.array((.90, .875, .85), np.float32); k = (np.abs(q + .06 * n2 - o - .2) < .06) & (m1 > .6); a[k] *= 1.05
    phu((1.12 - np.hypot((X - NHA[0]) / 8.6, (Z - NHA[1] - 5.6) / 3.0)) * 2.6 + .25 * n1 + .15 * n2); phu((1.08 - np.hypot((X - CHU[0]) / 11.6, (Z - CHU[1] - .6) / 7.6)) * 4 + .25 * n1 + .15 * n2, dat * np.array((.93, .90, .86), np.float32)); phu((1.05 - np.hypot((X + 13), (Z + 18.6) / .62) / 5.) * 2.4 + .3 * n1 + .15 * n2, dat * .95)
    # ---- khoảng đất bò húc: đất bị cày, vết móng trượt dài theo chiều ngang ----
    q = np.hypot((X - VONG[0]) / VONG[2], (Z - VONG[1]) / VONG[3]); phu((1.06 - q) * 5 + .34 * n1 + .2 * n2, dat * 1.03, 5); r_ = np.random.default_rng(6); im = Image.new('L', (W_, H_)); D = ImageDraw.Draw(im); px = lambda x, z: ((x - BX0) / U, (z - BZ0) / U)
    for _ in range(190):
        g_, l_ = r_.uniform(0, 6.28), math.sqrt(r_.random()) * .86; x, z = VONG[0] + VONG[2] * l_ * math.cos(g_), VONG[1] + VONG[3] * l_ * math.sin(g_); u, v = px(x, z); L = r_.uniform(4, 22) * (1.6 if abs(z - VONG[1]) < 1.6 else .6); D.line([u, v, u + L, v + r_.uniform(-2, 2)], fill=1, width=int(r_.integers(2, 4)))
    k = np.array(im) > 0; a[k] *= np.array((.86, .83, .80), np.float32); k = np.roll(k, 3, 0) & ~k; a[k] *= 1.05
    phu((1. - np.hypot((X - 41) / 3.2, (Z + 20.6) / 1.6)) * 1.5 + .4 * n1, dat * .9)                                                              # chỗ bò hoang cào đất
    # ---- suối: bờ đất ẩm, sỏi, đáy ----
    bai = 3.0 * np.exp(-(((X - BAI[0]) / 6.) ** 2 + ((Z - BAI[1]) / 4.4) ** 2)); e = ds - HW; phu((1.75 + bai * 1.1 - e + .42 * n1 + .25 * n2) / .7, np.array((172., 128, 82), np.float32) * (1 + .05 * n1 + .04 * n2)[..., None]); m_ = np.clip((.95 + bai * .55 - e + .2 * n2) / .4, 0, 1); a *= (1 - .22 * np.round(m_ * 4) / 4)[..., None]
    P = phien(X[0], Z[:, 0], 77, (.20, .34), (.22, .5), (.06, .12), .03); g_ = P[5][..., 0]; so_ = (P[0] > 0) & (P[5][..., 1] < np.clip(.95 - np.abs(e - .5 - bai * .5) / (.9 + bai * .75), 0, .9) * (.30 + .70 * np.clip(bai / 1.6, 0, 1))); SOI_ = np.array([(168., 158, 140), (194., 180, 154), (148., 134, 116), (206., 196, 174), (178., 150, 118)], np.float32); so_m = SOI_[(g_ * 5).astype(int) % 5] * (.92 + .16 * P[5][..., 2])[..., None]; so_m[P[2] > 0] *= .90; so_m[P[2] < 0] *= 1.05; k = np.roll(so_, (2, 1), (0, 1)) & ~so_; a[k] *= .82; a[so_] = so_m[so_]
    k = e < -.1; day = np.array((112., 118, 92), np.float32) * (1 + .10 * np.round(n1) + .06 * np.round(n2))[..., None]; day[so_] = so_m[so_] * np.array((.66, .74, .66), np.float32); k2 = np.clip((-.1 - e) / .7, 0, 1)[..., None]; a[k] = (a * (1 - k2) + day * k2)[k]; del P, so_m, day
    # ---- rãnh nước: đất ẩm sẫm hai bên ----
    dr = pz(gan_d(bx, bz, RANHN)); phu((1.2 - dr + .25 * n1 + .15 * n2) / .5, dat * np.array((.80, .78, .74), np.float32)); a[dr < .5] *= .7; moc('nen: suoi')
    # ---- đường lát đá liền một mạch ----
    LAT = pz(gan_d(bx, bz, DDA)) < 3.1; LAT |= (np.abs(X) < 3.1) & (Z > 27.) & (Z < HET + 2)
    a = lat_duong(a.astype(np.float64), X, Z, LAT, 31).astype(np.float32); moc('nen: duong')
    # ---- bóng quanh nhà, chuồng, đống rơm, cầu ----
    for x0, x1, z0, z1, k_, r in ((NHA[0] - 6.4, NHA[0] + 6.4, NHA[1] - 4, NHA[1] + 4.1, .34, .9), (CHU[0] - 9.6, CHU[0] + 9.6, CHU[1] - 5.8, CHU[1] - 4.8, .3, .7), (CHU[0] - 9.9, CHU[0] - 9.1, CHU[1] - 5, CHU[1] + 5.6, .26, .5), (CHU[0] + 9.1, CHU[0] + 9.9, CHU[1] - 5, CHU[1] + 5.6, .26, .5)): a = bong_(a, X, Z, x0, x1, z0, z1, k_, r)
    q = np.hypot(X - ROM[0], Z - ROM[1]); a *= (1 - .32 * np.exp(-np.clip(q - 2.2, 0, 9) / .6))[..., None]
    e = np.interp(X[0], EX, EZ)[None] - Z; a *= np.where((e < .20) & (ds > HW + 1), 1.10, np.where((e < .36) & (ds > HW + 1), .90, 1.)).astype(np.float32)[..., None]
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + 'nen_co.png', compress_level=3); moc('nen')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_co.png')): ve_nen()
chay = lambda t: exec(compile(open(os.path.join(here, t), encoding='utf8').read(), t, 'exec'), globals())
if not os.environ.get('CHI_NEN'): chay('tho_dong_co_do.py'); os.environ.get('CHI_DO') or chay('tho_dong_co_dat.py')
