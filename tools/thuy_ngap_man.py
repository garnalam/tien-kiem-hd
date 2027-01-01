"""Bản đồ Thủy 11 - Rừng Ngập Mặn, MAP CÓ QUÁI (ảnh gốc gen_ai/ban_do/thuy/rung_ngap_man/anh_goc.png, user chọn Bản 1;
   bố cục duyệt 29/12/2026: gen_ai/ban_do/thuy/rung_ngap_man/ban_phac_bo_cuc.png, số đo lấy từ ve_ban_phac.py).
   GIU_NEN=1 py -X utf8 tools/chay_dung.py tools/thuy_ngap_man.py   ->  canh/thuy/rung_ngap_man/   (GIU_NEN=1: khỏi vẽ lại mặt đất, đáy rạch)
   Ba bãi bùn nối nhau bằng cầu ván và chỗ cạn; trại buôn lậu góc đông bắc, nhà sàn góc tây bắc (chỗ nghỉ). Mặt bùn y = 0, mực nước -0.34,
   quanh bãi có thềm lội được rộng 1,8 (-0.62), ra khỏi thềm là rạch sâu, bị chặn. Dựng xong nướng lại bóng soi nước: tools/_nuong_phan_chieu.gd (mực nước -0.34)."""
from thuy_chung import *
import moc_mai, moc_chung, time
from ban_do import _qa
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
TH_ = G + '/gen_ai/ban_do/thuy/'; AIN = TH_ + 'rung_ngap_man/ai/'; AI8 = TH_ + 'pho_kenh/ai/'; AI7 = TH_ + 'dai_tuyen_nguoi/ai/'; a8, a7 = (lambda k: anh(k, AI8)), (lambda k: anh(k, AI7))
OUT = G + '/canh/thuy/rung_ngap_man/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/rung_ngap_man/'
rng = np.random.default_rng(1111); moc_chung.rng = rng
W0, D0 = 132., 116.; NUOC = -.34; SAU = -.62
# ======================== bố cục (chép nguyên từ bản phác; phần ngoài x ±46, z < -40 là cảnh nền thêm vào) ========================
def muot(ps, n=3):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
CHINH = muot([(-6, -44), (6, -44), (7, -34), (14, -32), (40, -33), (41, -21), (34, -18.6), (27, -17.4), (21, -13), (17, -9), (15, -4), (14, 2), (18, 9), (27, 11), (35, 12.4), (38, 18), (33, 24.6), (24, 26), (20, 31), (9, 31.6), (5, 30), (-5, 30), (-10, 27), (-18, 22), (-28, 18), (-29, 12.6), (-21, 9), (-14, 5), (-12, 0), (-14, -5), (-16, -10), (-17, -16), (-21, -20), (-21, -27), (-9, -32), (-7, -36)])
TAY = muot([(-74, -13), (-52, -14), (-38, -15), (-28, -12), (-23, -7), (-23, 0), (-27, 6), (-36, 8.4), (-52, 9), (-74, 8)]); BDONG = muot([(74, -13), (52, -14), (37, -13), (27, -11), (23, -6), (24, 1), (29, 5.6), (38, 7), (52, 7), (74, 6)])
BAI_BIEN = muot([(-16, -46.4), (-6, -43.4), (6, -43.4), (17, -46), (24, -50), (12, -52.4), (-12, -52.4), (-24, -50)]); NG = 1.8
NONG_ = [[(-37, 7), (-27, 4), (-22, 11), (-28, 15)], [(28, 4), (38, 5), (36, 14), (27, 12)]]                   # hai chỗ cạn lội qua
CAT = [(-6, -46), (6, -46), (6.4, -35.6), (3, -34), (-3, -34.4), (-6.4, -35.6)]                                 # cát trắng dẫn ra Bãi San Hô
MON = [([(0, -44), (0, -40), (.6, -30), (-1, -20), (1, -10), (0, 0), (.6, 12), (0, 30)], 5.4), ([(0, -8), (-14, -8)], 3), ([(0, -7), (15, -7)], 3), ([(1, -22), (14, -24), (26, -24)], 3.4), ([(-1, -20), (-19, -23)], 2.4), ([(-24, -8), (-44, -4)], 2.4), ([(25, -7), (44, -4)], 2.4), ([(37, -11), (35, -4)], 2.4)]
VUNG = [(-6, 9, 1.7), (7, 6, 1.4), (5, -9, 1.3), (20, 21, 1.6), (-35, 1, 1.8), (36, -7, 1.3), (-15, 17, 1.2)]; AO = (8.6, 17.6, 2.6)
CAU = [((-12.6, -8), (-25, -8), 4.2), ((14, -7), (25.6, -7), 4.2), ((37, -20), (37, -11.6), 3.6), ((-19, -23), (-27, -23), 3.2)]; DA_Z, DA_W = (28.6, 50.), 7.
SAN = (-38, -31, -26, -20); LEU = (23, -31.4, 33, -26.4); THUNG = [(20, -29), (20.6, -26.8), (35, -28.4), (36.6, -26.6)]; THUYEN = [(29.5, -16.4, 5), (33.6, -16.9, -7)]
DUOC = [(-9.6, -12.4, 1.9, 4.2), (13, -17.4, 1.9, 4.2), (-18.4, 14.4, 1.4, 3), (15.6, 15.6, 1.9, 4.2), (-41, -9, 1.8, 4), (-42.4, 3.4, 1.8, 4), (42, -9, 1.8, 4), (42.6, 3, 1.8, 4), (-14, -28.6, 1.8, 4), (15, -31, 1.6, 3.8), (31, 21, 1.3, 2.8), (10.6, 29.4, 1.2, 2.6), (-30, -13, 1.2, 2.6), (29, -10, 1.2, 2.6)]
DUOC_N = [(-42, -34, 4.4), (-22, -36, 4.2), (-12.6, -37, 3.6), (12.6, -37.4, 3.6), (22, -37, 4.2), (32, -37, 4.4), (42, -36, 4.4), (-43, 32, 4.8), (-32, 35.4, 3), (43, 33, 4.8), (43.6, 14, 3.2), (-43.6, 16.6, 3.4), (-24, 35, 2.6)]
DEN_C = [(-7.4, -34), (7.4, -34), (-5.4, 27.4), (5.4, 27.4), (-24.4, -11), (25, -10)]
QUAI = {'ca_sau': [(-29, 1), (-35, -9.6), (30.4, 0), (26, 16.4)], 'ca_sau_nuoc': [(-15.2, 7.6), (-24, 17.4), (18.6, 11), (36, 3.4)], 'cua_bun': [(-8, 14), (-12, 21.6), (8, 24), (22, 23.4), (-31.4, 6.8), (-37.4, 5), (37.6, -3), (33.4, 15)],
        'lau_dao': [(24, -23.4), (29, -21.6), (33.6, -24), (17.6, -23), (9.6, -26), (-6, -22), (9, -12.6)], 'lau_no': [(28, -24.8), (37.6, -22.4), (13.6, -27.6), (-12, -21), (8.6, -2.6)], 'yeu_ngu': [(-19.9, -2.4), (18.5, 3.3), (-33.1, 14.7), (29.6, 28.1), (-15.6, 27.1), (44.5, -16.8)]}
for _k, _v in {'ca_sau': [(-41.5, -3.4), (-11.2, -.9), (12.6, 12.2)], 'ca_sau_nuoc': [(23.1, -3.4), (15.6, 32), (-43.4, -14.9), (-9.9, -32.9)], 'cua_bun': [(-3.4, 4.4), (-2.6, 24.4), (-22.4, 11.2), (42.6, 6.4), (35, 19.4)],
               'lau_dao': [(-5.4, -6.4), (5.4, 9.6), (.4, -15.6), (.4, -25.2), (31.4, -6), (3, 18)], 'lau_no': [(-6.6, -10), (33.2, -9.8), (-2.4, 16)], 'yeu_ngu': [(43.9, 10.2), (-43.9, 11.8), (42.9, -29.9)]}.items(): QUAI[_k] += _v      # user chơi thử thấy ít quái: thêm 24 con, lấp giữa đường và các góc trống
def goc_cau(a, b, w):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); return [(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])]
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
hcn = lambda x0, z0, x1, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# ======================== lưới nước, độ cao (0.125 một ô) ========================
BX0, BZ0, BW, BD, BS = -70., -60., 140., 120., .125; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = ((bx + .5) * BS + BX0).astype(np.float32), ((by + .5) * BS + BZ0).astype(np.float32)
def na(ds):
    im = Image.new('L', (bw, bh)); D = ImageDraw.Draw(im); [D.polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1) for V in ds]; return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
_ao = np.hypot(bx - AO[0], (bz - AO[1]) * 1.12) < AO[2]; choi = na([CHINH, TAY, BDONG]); bun_ = (choi & ~_ao) | na([BAI_BIEN]); cau_ = na([goc_cau(*q) for q in CAU] + [hcn(-DA_W / 2, DA_Z[0], DA_W / 2, DA_Z[1]), hcn(*SAN)])
can_ = na(NONG_); _nn = nd.distance_transform_edt(~(choi | can_)) * BS <= NG; _nn[bz < -37] = choi[bz < -37]
SDM, SDQ, SDN = co_dau(bun_), co_dau(cau_), co_dau(_nn | na([BAI_BIEN])); DI = co_dau((_nn & (np.abs(bx) < 50)) | cau_)             # bùn, cầu, thềm nông; DI: chỗ người đi được
CAO_ = np.interp(SDM, [-1.7, -.35, .9], [SAU, NUOC - .05, 0]); CAO_ = nd.gaussian_filter(CAO_, 1.2); CAO_[SDM > 1.1] = 0; CAO_[cau_] = 0
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
tr1 = lambda A, x, z: float(tra(A, x, z)[0]); cao_d = lambda x, z: round(tr1(CAO_, x, z), 3)
Image.fromarray(np.round(np.clip(-CAO_, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                                       # canh/mat_cao_anh.gd đọc
# cá sấu nước: kéo ra thềm lội gần nhất, cách mép bùn 1 đơn vị
def ra_them(x, z):
    k = (np.abs(SDM + 1.) < .1) & (DI > .75) & (SDQ < -1.2) & ~nd.binary_dilation(_ao, iterations=4); d = np.hypot(bx - x, bz - z); d[~k] = 999; i = np.unravel_index(d.argmin(), d.shape); return round(float(bx[i]), 1), round(float(bz[i]), 1)
QUAI['ca_sau_nuoc'] = [ra_them(*q) for q in QUAI['ca_sau_nuoc']]; print('ca sau duoi nuoc', QUAI['ca_sau_nuoc'])
_ds = [(q, k) for k, v in QUAI.items() for q in v]; print('quai', len(_ds), 'sat nhau nhat', sorted((round(math.dist(a[0], b[0]), 1), a, b) for i, a in enumerate(_ds) for b in _ds[i + 1:])[:2], 'gan cong nhat', [min((round(math.dist(q, c_), 1), q, k) for q, k in _ds) for c_ in ((0, -39), (0, 37))], 'gan cho nghi', min((round(math.dist(q, (-32, -22.4)), 1), k) for q, k in _ds))
print('dung vuong:', [(q, k, round(tr1(DI, *q), 1)) for q, k in _ds if (tr1(DI, *q) < .8) != (k == 'yeu_ngu')])
# ======================== bản đồ nước: r sát bờ, g nông, b lặng ========================
_g = np.random.default_rng(31); _nh = nd.zoom(_g.standard_normal((bh // 20 + 2, bw // 20 + 2)), 20, order=3)[:bh, :bw]; _nh /= _nh.std()
_sn = np.maximum(SDN, SDM + .7); g_ = np.where(_sn > 0, np.clip(.40 + .12 * np.clip(_sn / .8, 0, 1), 0, .54), .10 + .30 * np.exp(np.minimum(_sn, 0) / 1.1)) + .014 * _nh; r_ = np.clip(1 + SDM / 1.5, 0, 1); r_[SDM > 0] = 1
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.6), np.clip(nd.gaussian_filter(g_, 2.4), 0, .55), np.ones_like(r_)]) * 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png'); moc('luoi')

# ======================== mặt bùn ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2; r = np.random.default_rng(5)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    pz = lambda A: nd.zoom(A[round((-D0 / 2 - BZ0) / BS):round((D0 / 2 - BZ0) / BS), round((-W0 / 2 - BX0) / BS):round((W0 / 2 - BX0) / BS)].astype(np.float32), (H_ / round(D0 / BS), W_ / round(W0 / BS)), order=1)[:H_, :W_]
    n0, n1, n2, n3 = nh(9), nh(4), nh(1.6), nh(1.2, 2); sm = pz(SDM); u = sm + .22 * n1 + .1 * n2
    a = np.array([(136, 101, 78), (154, 115, 89), (171, 129, 100), (187, 144, 112)], np.float32)[np.digitize(n0 * .5 + n1 * .5 + n2 * .35, (-.8, .05, .95))]
    dl = np.min([pz(gan_d(bx, bz, ds)) - w / 2 for ds, w in MON], 0); k = dl + .55 * n1 + .30 * n2 + .35 * n0; s_ = k < .9; a[s_] = a[s_] * .62 + np.array((204, 162, 126), np.float32) * .38; s_ = k < .1; a[s_] = a[s_] * .55 + np.array((206, 162, 126), np.float32) * .45; s_ = (k >= .9) & (k < 1.4) & (n3 > .1); a[s_] = a[s_] * .7 + np.array((204, 162, 126), np.float32) * .3      # lối người đi: đất nện nhạt
    s_ = (np.abs(n0 + .3 * n1 - .2) < .045) & (k > .6); a[s_] *= .82                                 # vân bùn khô
    a[u < 1.7] *= np.array((.90, .89, .88), np.float32); a[u < .9] *= np.array((.84, .84, .86), np.float32); a[u < .3] *= .82; s_ = (np.abs(u - 1.7) < .045) & (n3 > -.3); a[s_] = a[s_] * .55 + np.array((222, 190, 154), np.float32) * .45      # vệt triều rút
    s_ = (np.abs(u - .9) < .04) & (n3 > .2); a[s_] = a[s_] * .6 + np.array((206, 180, 150), np.float32) * .4
    c_ = Image.new('L', (W_, H_)); D = ImageDraw.Draw(c_); [D.polygon([((x + W0 / 2) / U, (z + D0 / 2) / U) for x, z in V], fill=255) for V in (CAT, BAI_BIEN)]; sc = nd.gaussian_filter(np.array(c_).astype(np.float32) / 255, 26) + .10 * n1 + .05 * n2
    S_ = np.array((238, 214, 160), np.float32) * (1 + .03 * n1 + .025 * n2)[..., None]; S_[u < .7] *= .9; s_ = sc > .5; a[s_] = S_[s_]; s_ = (sc > .38) & (sc <= .5) & (n3 > 0); a[s_] = a[s_] * .45 + S_[s_] * .55
    for x, z, R_ in VUNG:                                                                            # vũng nước đọng: nước xanh xám, vệt trời sáng
        d = np.hypot((X - x) / R_, (Z - z) / (R_ * .72)) + .10 * n1 + .04 * n2; a[d < 1.16] *= .80; s_ = d < 1; a[s_] = np.array((104, 146, 158), np.float32); s_ = d < .84; a[s_] = np.array((126, 172, 182), np.float32); s_ = (d < .84) & (np.abs(d * 2.2 - 1.0 + (Z - z) * .5) < .10) & (Z < z) & (n2 > -.6); a[s_] = np.array((206, 232, 232), np.float32); s_ = (d > 1.) & (d < 1.05) & (Z > z); a[s_] = np.array((224, 190, 154), np.float32)
    for x, z, w_, _ in DUOC: d = np.hypot(X - x, (Z - z)) + .22 * n1; a[d < w_ * 1.45] *= .86; a[d < w_ * .9] *= .84
    moc('nen: mau'); im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); D = ImageDraw.Draw(im); px = lambda x, z: ((x + W0 / 2) / U, (z + D0 / 2) / U); g = np.random.default_rng(8); dem = 0
    while dem < 1500:                                                                                # hang cua, vết chân cua, vỏ ốc, đá cuội, lá rụng
        x, z = g.uniform(-62, 62), g.uniform(-52, 32); s = tr1(SDM, x, z)
        if s < .9: continue
        dem += 1; X_, Y_ = map(round, px(x, z)); t = g.random(); mon = min(float(gan_d(np.array([x]), np.array([z]), ds)[0]) - w / 2 for ds, w in MON) < .3
        if t < .07 and s < 4 and not mon: w = int(g.integers(8, 14)); D.ellipse([X_ - w, Y_ - w * .6, X_ + w, Y_ + w * .6], fill=(196, 146, 108)); D.ellipse([X_ - w * .62, Y_ - w * .36, X_ + w * .62, Y_ + w * .36], fill=(54, 34, 28)); [D.ellipse([X_ + dx, Y_ + dy, X_ + dx + 3, Y_ + dy + 2], fill=(206, 156, 116)) for dx, dy in ((-w - 5, 3), (w + 3, -2), (w, 6), (-w - 2, -6))]
        elif t < .16 and not mon: go = g.uniform(0, 6.28); [D.rectangle([X_ + i * 5 * math.cos(go) + e * 4 * math.sin(go), Y_ + i * 3 * math.sin(go) - e * 3 * math.cos(go), X_ + i * 5 * math.cos(go) + e * 4 * math.sin(go) + 1, Y_ + i * 3 * math.sin(go) - e * 3 * math.cos(go)], fill=(110, 76, 56)) for i in range(7) for e in (-1, 1)]
        elif t < .52: w = int(g.integers(3, 8)); D.ellipse([X_, Y_ + 1, X_ + w, Y_ + w * .7 + 1], fill=(104, 72, 54)); q = ((214, 206, 192), (190, 178, 164), (222, 190, 158))[int(g.integers(3))]; D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=q); D.point([X_ + 1, Y_ + 1], fill=(246, 240, 228))
        elif t < .78: q = ((176, 186, 60), (224, 196, 72), (128, 146, 48), (206, 128, 60))[int(g.integers(4))]; D.line([X_, Y_, X_ + int(g.integers(3, 6)), Y_ + int(g.integers(-2, 3))], fill=q, width=2)
        else: q = ((240, 226, 204), (120, 84, 62), (246, 214, 186))[int(g.integers(3))]; D.rectangle([X_, Y_, X_ + int(g.integers(1, 4)), Y_ + 1], fill=q)
    im.convert('RGB').save(OUT + 'nen_phu.png'); moc('nen')
def ve_day():                                                                                     # đáy rạch: bùn nâu ở thềm nông, bùn xanh ở chỗ sâu
    q = 12; h, w = round(BD * q), round(BW * q); r = np.random.default_rng(45); n = nd.zoom(r.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    s = nd.zoom(_sn, (h / bh, w / bw), order=1)[:h, :w]; t = np.clip(.5 + s / 2.2, 0, 1)[..., None]; k = 1 + .06 * np.round(n * 2) / 2 + .035 * n2; im = Image.fromarray(((np.array((196., 162, 118)) * t + np.array((92., 116, 88)) * (1 - t)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(3800):
        X, Y = r.uniform(-62, 62), r.uniform(-52, 48)
        if tr1(SDM, X, Y) < -.3: V.append((Y, X, r.choice(6, p=(.30, .20, .05, .24, .17, .04)), r.uniform(.2, .46)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_ho.png'); moc('day rach')
Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_phu.png') and os.path.exists(OUT + 'day_ho.png')): ve_nen(); ve_day()
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
def muon(t, a, b): s = open(os.path.join(here, t), encoding='utf8').read(); i = s.index(a); exec(s[i:s.index(b, i)], globals())      # mượn nguyên một đoạn của map khác
if not os.environ.get('CHI_NEN'): chay('thuy_ngap_man_do.py'); chay('thuy_ngap_man_dat.py')
