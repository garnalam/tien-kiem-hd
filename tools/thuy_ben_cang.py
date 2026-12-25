"""Ban do Thuy 01 - Thuy Do: Ben Cang (anh chot gen_ai/ban_do/thuy/y_tuong/ben_cang_chot.png,
   bo cuc user duyet 20/12/2026: gen_ai/ban_do/thuy/ben_cang/ban_phac_bo_cuc.png). Do nghe chung: tools/moc_mai.py (keo theo moc_chung.py).
   py tools/thuy_ben_cang.py <thu-muc-project>   ->  canh/thuy/ben_cang/
   Nuoc quanh ben la nuoc MAN: khong sen, khong beo (user che 20/12/2026); sen chi trong trong bon nuoc ngot. Ca, chim: tools/thuy_sinh_vat.py.
   Dung xong phai nuong bong soi nuoc: tools/_nuong_phan_chieu.gd (doi vat nao cao ven nuoc thi nuong lai).
   Mat dat bi khoet o cho co nuoc (nen_ke.gdshader), mat bien that nam thap hon 1.5 (bien.gdshader).
   Bac: bon cau tau, thuyen buom, hai dang. Tay: nha trong ben, ben do. Dong: bai cat doc xuong bien. Nam: pho da giua hai dam sen. Khong co quai."""
from moc_mai import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI6 = G + '/gen_ai/ban_do/thuy/ben_cang/ai/'; a6 = lambda k: anh(k, AI6); a4 = lambda k: anh(k, G + '/gen_ai/ban_do/moc/cho_thao_duoc/ai/')
OUT = G + '/canh/thuy/ben_cang/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/ben_cang/'
rng = np.random.default_rng(601); moc_chung.rng = rng
W0, D0 = 128., 96.; NUOC = -1.5
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== bo cuc ========================
KHOI = [(-47., -19., -22., -6.), (-30., 32.6, -8., 11.), (-9.6, 10.8, 11., 48.), (-41., -9.6, 24., 29.), (10.8, 42., 24., 29.)]      # nen nha, ben, pho nam, hai dai kenh: x0 x1 z0 z1
CAU_T = [(-10.6, -23., 4.6), (-.4, -26., 6.), (13., -23., 4.6), (29.8, -23., 4.6)]   # cau tau: x giua, z dau, rong
DO = (-39., -29.6, .4, 6.)                                                        # ben do tay
HD, HR = (34., -26.2), 4.7                                                        # hai dang
DAT_ = vong([(31, -5), (35, -9), (41, -12), (50, -13), (64, -15), (64, 48), (45, 48), (41.5, 36), (40, 29), (38.6, 22), (36, 16), (31, 11.5)], 8); DAT_ = np.clip(DAT_, [-60, -60], [64, 48])

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2
N = lambda s, chia=4: on(s, chia, (H_, W_))
def ve_da_giac(ds, w, h, f): im = Image.new('L', (w, h)); ImageDraw.Draw(im).polygon([tuple(f(*p)) for p in ds], fill=1); return np.array(im) > 0
m_da = np.zeros((H_, W_), bool)
for x0, x1, z0, z1 in KHOI: m_da |= (XX > x0) & (XX < x1) & (ZZ > z0) & (ZZ < z1)
P8 = 4; _s = ve_da_giac(DAT_, W_ // P8, H_ // P8, lambda x, z: ((x + W0 / 2) / U / P8, (z + D0 / 2) / U / P8)); _f = (nd.distance_transform_edt(~_s) - nd.distance_transform_edt(_s)) * U * P8; F_ = np.kron(_f, np.ones((P8, P8)))      # > 0: ngoai bo cat
n1, n2, n3 = N(6), N(2), N(.7); hat = np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)); hat = np.kron(hat, np.ones((2, 2)))[:H_, :W_]
L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .5
def lat_(mau, k=1.): g = lat_so(L_, H_, W_); v = np.random.default_rng(5).uniform(-.05, .05, (H_ // 21 + 2, W_ // 36 + 2)); v = np.kron(v, np.ones((21, 36)))[:H_, :W_]; return np.array(mau) * (1 + (g - 1) * k + v + .035 * np.round(n1 * 1.4) / 1.4 + .02 * np.round(n2))[..., None]
san = lat_((178., 168, 153))
LN = da(H_, W_, .5); LN = lum(LN); LN = np.clip(LN / np.median(LN), .5, 1.2); LN = np.array((190., 182, 169)) * (1 + (LN - 1) * .55 + .03 * np.round(n1 * 1.4) / 1.4)[..., None]
def vung(x0, x1, z0, z1): return (XX > x0) & (XX < x1) & (ZZ > z0) & (ZZ < z1)
PX0, PX1 = -5.2, 6.4
s_ = vung(PX0, PX1, -7.4, 48); san[s_] = LN[s_]
for x in (PX0, PX1):                                                              # hai duong vien da doc pho
    s_ = (np.abs(XX - x) < .42) & (ZZ > -7.4) & m_da; b_ = 1 + .05 * n3[s_] * .5 - .28 * (np.abs(np.abs(XX[s_] - x) - .42) < .05) - .22 * ((ZZ[s_] % 1.5) < .05); san[s_] = np.array((206., 198, 184)) * b_[:, None]
HH = a6('huy_hieu')
def dat_huy_hieu(x, z, R):
    w = round(2 * R / U); im = toi(HH.resize((w, w), Image.LANCZOS), (1.18, 1.14, 1.06), .1); a = np.array(im).astype(float); X, Y = px(x - R, z - R); al = (a[..., 3:] > 120) * .92; san[Y:Y + w, X:X + w] = san[Y:Y + w, X:X + w] * (1 - al) + a[..., :3] * al
for z in (1.2, 15.8, 31.2): dat_huy_hieu(.6, z, 3.3)
# --- bai cat, co ---
def cat_(mau, gon=.05): b = 1 + gon * np.round(n1 * 1.5) / 1.5 + gon * .7 * np.round(n2 * 1.4) / 1.4 + np.where(hat > .988, .13, 0) - np.where(hat < .014, .16, 0) - np.where(n3 > 1.6, .06, 0); return np.array(mau) * b[..., None]
m_dat = (F_ < 7) & ~m_da; CAT = cat_((236., 208, 156)); san[m_dat] = CAT[m_dat]
uot = np.clip((F_ + 1.6) / 2.4, 0, 1)[..., None]; san = np.where(m_dat[..., None], san * (1 - .30 * uot * np.array([.9, .8, .5])), san)      # cat uot sat nuoc
g_ = np.sin(F_ * 5.2 + n1 * 1.8); s_ = m_dat & (F_ > -4.4) & (g_ > .93) & (n2 > -.6); san[s_] *= .94                                        # gon cat
CO_ = co(H_, W_) * np.array([1.06, 1.22, 1.06]); d_duong = 2.9 + n1 * .5 + n2 * .35 - np.abs(ZZ - 1.2 - .06 * (XX - 32) ** 1.0 * np.sin(XX / 7)); d_kenh = 3.0 + n2 * .4 - np.abs(ZZ - 26.5)
m_co = m_dat & (F_ + n1 * .8 + n2 * .5 < -4.6) & (d_duong < 0) & (d_kenh < 0) & ~((XX < 35.6 + n2 * .4) & (ZZ < 12)); san[m_co] = CO_[m_co]; v_ = m_co & ~nd.binary_erosion(m_co, iterations=2); san[v_] *= .78
# --- toi chan vat, mep ke ---
VC = np.zeros((H_, W_), bool); VC |= vung(-36.4, -22.2, -22, -10.2)
san *= (1 - .36 * np.exp(-nd.distance_transform_edt(~VC) * U / .8))[..., None]
gan = np.zeros((H_, W_))
for x, z, rx, rz, k in ((-40, -9, 6, 4, 1.), (47, 6, 9, 14, .9), (42, 12, 5, 4, .8)): gan = np.maximum(gan, k * np.exp(-((XX - x) / rx) ** 2 - ((ZZ - z) / rz) ** 2))
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 + gan * 1.7 - 1.75
for nguong, he in ((0, .84), (.5, .88)): san[q > nguong] *= he
anpha = np.where(m_da | (F_ < .05), 255., 0.)
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
def rai(n, f, ds, bong=True):
    for _ in range(n):
        x, z = f(); X, Y = px(x, z)
        if not (4 < X < W_ - 64 and 4 < Y < H_ - 44) or (not m_da[Y, X] and F_[Y, X] > -.6): continue
        l = ds[rng.integers(len(ds))]; l = ImageOps.mirror(l) if rng.random() < .5 else l; nen.paste(l, (X, Y), l)
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214)) for h, w in ((2, 2), (2, 3), (3, 2))]
rai(150, lambda: (-40 + rng.normal(0, 4), -8 + rng.normal(0, 2)), CANH_); rai(150, lambda: (rng.uniform(-28, 32), rng.uniform(-7, 10)), CANH_); rai(130, lambda: (rng.uniform(-9, 10), rng.uniform(11, 45)), CANH_); rai(90, lambda: (40 + rng.normal(0, 3), 9 + rng.normal(0, 3)), CANH_)
VS = a6('vo_so'); lb, n_ = nd.label(np.array(VS)[..., 3] > 0); SO = []
for i, o in enumerate(nd.find_objects(lb)):
    if (o[0].stop - o[0].start) > 8: a = np.array(VS)[o].copy(); a[lb[o] != i + 1] = 0; t = Image.fromarray(a); SO.append(t.resize((round(t.width * .6), round(t.height * .6)), Image.LANCZOS)); a = np.array(SO[-1]); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); SO[-1] = Image.fromarray(a)
rai(46, lambda: (rng.uniform(33.4, 44), rng.uniform(-9, 22)), SO)
_a = np.array(nen); _a[..., 3] = anpha; Image.fromarray(_a).save(OUT + 'nen.png')
# --- ban do nuoc: r gan bo da, g bai can, b dam sen ---
BX0, BZ0, BW, BD, BS = -64., -60., 128., 108., .25; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS + BX0, (by + .5) * BS + BZ0
vat_ = np.zeros((bh, bw), bool)
for x0, x1, z0, z1 in KHOI: vat_ |= (bx > x0) & (bx < x1) & (bz > z0) & (bz < z1)
for x, z0, w in CAU_T:
    for z in np.arange(z0 + .2, -8, 3.0): vat_ |= np.abs(np.abs(bx - x) - w / 2) + np.abs(bz - z) < .42
for x in (-38.7, -35.6, -32.5):
    for z in (.6, 5.8): vat_ |= np.hypot(bx - x, bz - z) < .4
vat_ |= np.hypot(bx - HD[0], bz - HD[1]) < HR
THUYEN = [('thuyen_kem', -16.4, -16.2, 180, 5.2, 11.5), ('thuyen_lam', 18.6, -18.8, 180, 5.0, 10.6), ('thuyen_kem_nho', 24.6, -14.4, 180, 4.4, 9.2), ('ta_lang', 6.2, -15.6, 0, 2.3, 7.8), ('do', -35.2, 8.1, -90, 2.2, 6.6), ('do', -20.6, 16.2, 90, 2.2, 6.6), ('do', 24.2, 16.4, -90, 2.2, 6.6)]
DA_NUOC = [(37.0, -14.6, 'da_vua'), (41.2, -16.4, 'da_dung'), (-50.6, -14.0, 'da_to'), (-49.4, -19.0, 'da_dung'), (-50.0, -8.2, 'da_vua'), (-48.6, -23.0, 'da_to'), (47.0, -18.4, 'da_to')]
for _, x, z, g, B, L in THUYEN:
    a, b = (L / 2, B / 2) if abs(g) == 90 else (B / 2, L / 2); vat_ |= ((bx - x) / a) ** 2 + ((bz - z) / b) ** 2 < .9
for x, z, k in DA_NUOC: w_ = dict(da_to=2.2, da_vua=1.5, da_dung=1.4)[k]; vat_ |= ((bx - x) / w_) ** 2 + ((bz - z) / 1.0) ** 2 < 1
r_ = np.clip(1 - nd.distance_transform_edt(~vat_) * BS / 3.2, 0, 1)
_s = ve_da_giac(DAT_, bw, bh, lambda x, z: ((x - BX0) / BS, (z - BZ0) / BS)); f_ = nd.distance_transform_edt(~_s) * BS; g_ = np.clip(1 - (f_ - 3.3) / 10., 0, 1)      # mep nuoc that cach bo cat 3.3 (bai doc)
b_ = np.zeros((bh, bw)); b_[bz > 10] = 1; b_[(bz > -4) & (bx < -29)] = 1; b_ = nd.gaussian_filter(b_, 14, mode='nearest')
_rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 14 + 2, bw // 14 + 2)), 14, order=3)[:bh, :bw]; g_ = np.maximum(g_, np.clip((.40 + .07 * _n) * b_ + (.17 + .05 * _n) * (bz > -20) * (1 - b_), 0, .52)); g_ = np.clip(nd.gaussian_filter(g_, 1.2), 0, 1)
def ve_day_bien():
    """anh day bien nhin xuyen nuoc: cat gon, rong, san ho, da, sao bien; 14 px mot don vi nhu luoi pixel mat nuoc"""
    q = 14; h, w = round(BD * q), round(BW * q); r_ = np.random.default_rng(45); y, x = np.mgrid[0:h, 0:w] / q; n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .05 * np.round(n * 2) / 2 + .025 * n2 - .07 * (np.sin(y * 5.2 + n * 2.2 + np.sin(x * .9) * .8) > .72); im = Image.fromarray((np.array((214., 190, 140)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    R = a6('rong'); lb, c = nd.label(np.array(R)[..., 3] > 0); O = [np.array(R)[o] * (lb[o] == i + 1)[..., None].astype(np.uint8) for i, o in sorted(enumerate(nd.find_objects(lb)), key=lambda t: (t[1][0].start > R.height * .4, t[1][1].start)) if (o[0].stop - o[0].start) > 20]; O = [Image.fromarray(a) for a in O]; print('vat day bien', len(O)); V = []
    gz = nd.zoom(g_, q * BS, order=1)[:h, :w]; kho = nd.zoom((vat_ | (f_ < 2.6)).astype(float), q * BS, order=0)[:h, :w] > .5
    for _ in range(2600):
        X, Y = r_.uniform(BX0 + 2, BX0 + BW - 2), r_.uniform(BZ0 + 2, BZ0 + BD - 2); i, j = int((Y - BZ0) * q), int((X - BX0) * q); gs = gz[i, j]; san_ho = gs > .52 or (X > 30 and Y < -8)
        if gs < .15 or kho[i, j] or r_.random() > .30 + gs * .6: continue
        l = r_.choice(6, p=(.18, .14, .28, .20, .14, .06) if san_ho else (.46, .26, .02, .04, .18, .04)); V.append((Y, X, l, r_.uniform(.5, .95)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .24 if l == 5 else .72 if l in (2, 3) else .9; w_, h_ = max(6, round(o.width * t * .52)), max(6, round(o.height * t * .52 * (1 if l == 5 else 1.5))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_bien.png')
ve_day_bien()
Image.fromarray((np.dstack([nd.gaussian_filter(r_, .7), g_, b_]) * 255).astype(np.uint8)).save(OUT + 'ban_do_nuoc.png')

# ======================== chat lieu rieng ========================
def lam(im, k=1.): a = np.array(im.convert('RGBA')).astype(float); L = lum(a) / 110.; a[..., :3] = np.dstack([L * 56, L * 92, L * 162]) * k + np.clip(L - 1.15, 0, 1)[..., None] * 60; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
moc_mai.NGT = lam(moc_mai.NGT, .92); moc_mai.NOC = lam(moc_mai.NOC, .78); moc_mai.NOC_N = moc_mai.NOC.rotate(90, expand=True); NGL = moc_mai.NGT
KE = a6('ke'); KE = KE.resize((170, 64), Image.LANCZOS); _a = np.array(KE).astype(float); _a[..., :3] = _a[..., :3] * np.array([1.22, 1.16, 1.08]) + 14; KE = Image.fromarray(_a.clip(0, 255).astype(np.uint8)); KE = Image.fromarray(np.concatenate([np.array(KE), np.array(ImageOps.mirror(KE))], 1))
_a = np.array(moc_chung.DEN).astype(float); _g = (_a[..., 1] > _a[..., 0] * 1.04) & (_a[..., 1] > _a[..., 2] * 1.1) & (lum(_a) > 60); _l = lum(_a)[..., None] / 190.; _a[..., :3] = np.where(_g[..., None], np.array((268., 196, 104)) * _l + np.clip(_l - .9, 0, 1) * 90, _a[..., :3]); moc_chung.DEN = DEN = Image.fromarray(_a.clip(0, 255).astype(np.uint8))      # den giay vang am cho ben cang
_r = np.random.default_rng(12); _n = np.kron(_r.standard_normal((32, 64)), np.ones((2, 2))) * .025 + np.kron(_r.standard_normal((8, 16)), np.ones((8, 8))) * .03
def phang(mau): return Image.fromarray(np.dstack([np.clip(np.array(mau, float) * (1 + _n[..., None]), 0, 255), np.full((64, 128), 255)]).astype(np.uint8))
DAB, DAN_, DAM_ = phang((202, 195, 182)), phang((219, 212, 199)), phang((160, 153, 144)); VOI = phang((240, 236, 226))
VG1, VG2, VG3 = (toi(VAN_S, k_, .05) for k_ in ((1.22, 1.16, 1.02), (1.10, 1.02, .9), (1.32, 1.28, 1.14))); GO_D = toi(GO_X, (.92, .86, .84)); THAN_T = toi(VAN_N, (1.0, .86, .76)); SON_L = phang((52, 84, 148)); SON_D = phang((150, 62, 50))
_t = a4('day_thung'); DAY = lat2(toi(_t.crop((4, 0, _t.width - 4, _t.height)), (1.2, 1.12, .9)), 512, 64)
def keo(im, q, w, h): return im.convert('RGBA').transform((w, h), Image.QUAD, (q[0][0], q[0][1], q[3][0], q[3][1], q[2][0], q[2][1], q[1][0], q[1][1]), Image.NEAREST)      # q: tren trai, tren phai, duoi phai, duoi trai
BK, BL_ = tho('buom_kem', AI6), tho('buom_lam', AI6); BK = keo(BK, ((27, 24), (109, 7), (135, 165), (8, 165)), 132, 168); BK = toi(BK, (1.08, 1.06, 1.02)); BL_ = keo(BL_, ((9, 15), (134, 4), (134, 158), (9, 158)), 128, 160); BL_ = toi(BL_, (1.05, 1.1, 1.28))
VSEN = keo(tho('vai_sen', AI6), ((17, 6), (124, 6), (138, 52), (6, 52)), 128, 68); VSEN = toi(VSEN, (1.14, 1.12, 1.12)); VX_ = lat2(phang((232, 120, 150)), 60, 8)
COT = tho('cot_tre', AI6).crop((6, 14, 76, 70)); COT = Image.fromarray(np.concatenate([np.array(COT), np.array(ImageOps.mirror(COT))], 1)); COT = lat2(COT, 140, 112)
CS6 = a6('co_sen'); _w = tho('tuong', AI6); BAY = [(8, 17), (104, 166), (96, 105), (173, 266), (266, 275)]
TG = Image.new('RGBA', (2 * 62 + 93 + 4 * 9, 78)); _x = 0
for c0, c1 in ((8, 17), (104, 166), (8, 17), (173, 266), (8, 17), (104, 166), (8, 17)): t = _w.crop((c0, 0, c1, 78)); TG.paste(t, (_x, 0)); _x += c1 - c0
TG = TG.crop((0, 0, _x, 78)); TB = _w.crop((104, 0, 113, 78)); TB = lat2(TB, 120, 78); print('tuong', TG.size)
LDA = [a6('gio_ca'), a6('chum'), a6('luoi'), a6('muc')]

# ======================== bo ke, lan can ========================
def trong_khoi(x, z, bo=None): return any(i != bo and x0 < x < x1 and z0 < z < z1 for i, (x0, x1, z0, z1) in enumerate(KHOI))
def trong_dat(x, z):
    """diem nam trong vung bo cat (dem so canh cat tia ngang)"""
    X, Z = DAT_[:, 0], DAT_[:, 1]; X2, Z2 = np.roll(X, -1), np.roll(Z, -1); c_ = (Z > z) != (Z2 > z); return bool((c_ & (x < (X2 - X) * (z - Z) / np.where(Z2 == Z, 1, Z2 - Z) + X)).sum() % 2)
def canh():
    """cac doan mep ke nhin ra nuoc: (truc, co dinh, a, b, phap tuyen)"""
    o = []
    for i, (x0, x1, z0, z1) in enumerate(KHOI):
        for truc, cd, a, b, n in (('x', z1, x0, x1, 1), ('x', z0, x0, x1, -1), ('z', x1, z0, z1, 1), ('z', x0, z0, z1, -1)):
            t = np.arange(a, b, .2); ok = []
            for u in t: p = (u + .1, cd + .12 * n) if truc == 'x' else (cd + .12 * n, u + .1); ok.append(not trong_khoi(*p, bo=i) and not trong_dat(*p) and abs(p[1]) < 47.9)
            e = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0])))); o += [(truc, cd, float(a + e_ * .2), float(min(b, a + f * .2)), n) for e_, f in zip(e[::2], e[1::2])]
    return o
MEP = canh(); m = M(at)
for truc, cd, a, b, n in MEP:
    if truc == 'x' and n < 0: q = None
    for u in np.arange(a, b, 340 * U):
        v = min(b, u + 340 * U); t = KE.crop((0, 0, max(1, round((v - u) / U)), 64)); h = 64 * U * DOC
        if truc == 'x': A, B = ((u, v) if n > 0 else (v, u)); _qa(m, t, (A, -h, cd), (B, -h, cd), (B, 0, cd), (A, 0, cd), (0, 0, n))
        else: A, B = ((v, u) if n > 0 else (u, v)); _qa(m, t, (cd, -h, A), (cd, -h, B), (cd, 0, B), (cd, 0, A), (n, 0, 0))
    dai_ = np.arange(a, b, 1.6)                                                   # da vien mep: tung phien lech nhe
    for j, u in enumerate(dai_):
        v = min(b, u + 1.6) - .03; y_ = .10 + .015 * (j % 3); tx = (DAB, DAN_, DAB)[j % 3]
        if v - u < .1: continue
        hop6(m, *((u, v, -.16, y_, cd + (.12 if n > 0 else .42), cd - (.42 if n > 0 else .12)) if truc == 'x' else (cd - (.42 if n > 0 else .12), cd + (.12 if n > 0 else .42), -.16, y_, v, u)), tx)
MH['bo_ke'] = m
def lan_can(m, a, b, truc):
    """lan can da thap: tru co mu tron, tay vin, chan song"""
    (x0, z0), (x1, z1) = a, b; L = abs(x1 - x0) + abs(z1 - z0); n = max(1, round(L / 2.5)); d = np.array((x1 - x0, z1 - z0)) / n; g = 0 if truc == 'x' else 90
    for i in range(n + 1):
        x, z = np.array(a) + d * i; hop6(m, x - .2, x + .2, 0, 1.06, z + .2, z - .2, DAB); hop6(m, x - .27, x + .27, 1.06, 1.18, z + .27, z - .27, DAN_); hop6(m, x - .15, x + .15, 1.18, 1.36, z + .15, z - .15, DAN_)
    for i in range(n):
        p = np.array(a) + d * i; q = p + d; i0 = len(m.v); w = L / n / 2
        hop6(m, -w, w, .74, .92, .13, -.13, DAN_); hop6(m, -w, w, .1, .26, .15, -.15, DAB)
        for t in (-.5, 0, .5): hop6(m, t * w * 1.2 - .1, t * w * 1.2 + .1, .26, .74, .08, -.08, DAB)
        xoay_m(m, g, *((p + q) / 2), i0)
LC_ = M(at); CO_LC = [((-46.6, -6.3), (-30.4, -6.3), 'x'), ((-29.7, -5.8), (-29.7, 0.1), 'z'), ((-29.7, 6.3), (-29.7, 10.7), 'z'), ((-29.7, 10.7), (-9.4, 10.7), 'x'), ((10.6, 10.7), (31.0, 10.7), 'x'), ((-9.3, 11.2), (-9.3, 24.2), 'z'), ((10.5, 11.2), (10.5, 24.2), 'z'),
      ((-40.6, 24.3), (-9.6, 24.3), 'x'), ((10.8, 24.3), (38.2, 24.3), 'x'), ((-40.6, 28.7), (-9.6, 28.7), 'x'), ((10.8, 28.7), (39.4, 28.7), 'x'), ((-40.7, 24.6), (-40.7, 28.4), 'z'), ((-9.3, 29), (-9.3, 47.8), 'z'), ((10.5, 29), (10.5, 47.8), 'z')]
for a, b, t in CO_LC: lan_can(LC_, a, b, t)
MH['lan_can'] = LC_

# ======================== cau tau ========================
def tru_go(m, x, z, y1=1.1, r=.2): hop6(m, x - r, x + r, -2.6, y1, z + r, z - r, GO_S); hop6(m, x - r - .07, x + r + .07, y1, y1 + .14, z + r + .07, z - r - .07, DONG); hop6(m, x - r - .04, x + r + .04, y1 - .42, y1 - .30, z + r + .04, z - r - .04, DONG)
def day_vong(m, A, B, vo=.3, r=.055, n=7):
    A, B = np.array(A, float), np.array(B, float); ong(m, [A + (B - A) * t - np.array((0, vo * 4 * t * (1 - t), 0)) for t in np.linspace(0, 1, n)], [r] * n, DAY, 5)
def cau_tau(k, x, z0, w, seed, z1=-7.7):
    m = M(at); r_ = np.random.default_rng(seed); z = z0; i = 0
    while z < z1 - .05:
        b = min(z1, z + r_.uniform(.34, .44)); du = r_.uniform(-.05, .09, 2); hop6(m, x - w / 2 - .08 - du[0], x + w / 2 + .08 + du[1], -.1, .035 + r_.uniform(0, .02), b - .03, z, (VG1, VG2, VG3, VG1)[r_.integers(4)].crop((0, 16 * (i % 8), 200, 16 * (i % 8) + 16)), None, DAU); z = b; i += 1
    for e in (-1, 1): hop6(m, x + e * (w / 2 - .12) - .14, x + e * (w / 2 - .12) + .14, -.46, -.1, z1, z0 + .1, GO_T); hop6(m, x + e * (w / 2 - .05) - .11, x + e * (w / 2 - .05) + .11, .05, .18, z1, z0, GO_D)
    hop6(m, x - w / 2, x + w / 2, -.5, -.1, z0 + .22, z0, GO_T)
    zs = list(np.arange(z0 + .2, z1 - 1.2, 3.0))
    for e in (-1, 1):
        for a in zs: tru_go(m, x + e * w / 2, a)
        for a, b in zip(zs, zs[1:]): day_vong(m, (x + e * w / 2, .92, a), (x + e * w / 2, .92, b))
    MH[k] = m
for i, (x, z0, w) in enumerate(CAU_T): cau_tau(f'cau_{i + 1}', x, z0, w, 30 + i)
m = M(at); z = DO[2]; r_ = np.random.default_rng(8); x = DO[0]; i = 0                 # ben do tay: van doc theo z
while x < DO[1] - .05: b = min(DO[1], x + r_.uniform(.36, .46)); hop6(m, x, b - .03, -.1, .035 + r_.uniform(0, .02), DO[3] + .08, DO[2] - .08, (VG1, VG2, VG3)[r_.integers(3)].rotate(90, expand=True).crop((16 * (i % 8), 0, 16 * (i % 8) + 12, 200)), None, GO_D); x = b; i += 1
for z in (DO[2] + .1, DO[3] - .1): hop6(m, DO[0], DO[1], -.46, -.1, z + .14, z - .14, GO_T); hop6(m, DO[0], DO[1], .05, .18, z + .11, z - .11, GO_D)
for z in (DO[2], DO[3]):
    for a in (-38.8, -35.7, -32.6): tru_go(m, a, z)
    for a, b in ((-38.8, -35.7), (-35.7, -32.6)): day_vong(m, (a, .92, z), (b, .92, z))
tru_go(m, -38.8, 3.2); MH['ben_do'] = m
# --- cong den dau cau 2 ---
x, z0, w = CAU_T[1]; m = M(at); zc = z0 + 1.3
for e in (-1, 1): hop6(m, x + e * 3.0 - .5, x + e * 3.0 + .5, 0, .5, zc + .5, zc - .5, DAB); hop6(m, x + e * 3.0 - .24, x + e * 3.0 + .24, .5, 5.0, zc + .24, zc - .24, GO_S); hop6(m, x + e * 3.0 - .3, x + e * 3.0 + .3, 4.5, 4.66, zc + .3, zc - .3, DONG); hop6(m, x + e * 3.0 - .3, x + e * 3.0 + .3, 5.0, 5.16, zc + .3, zc - .3, DONG); hop6(m, x + e * 3.0 - .13, x + e * 3.0 + .13, 5.16, 5.5, zc + .13, zc - .13, DONG)
ong(m, [(x + t, 4.72 + .42 * (abs(t) / 4.3) ** 3, zc) for t in np.linspace(-4.3, 4.3, 11)], [.24] * 11, GO_X, 6); hop6(m, x - 3.5, x + 3.5, 3.86, 4.1, zc + .13, zc - .13, GO_X); hop6(m, x - .7, x + .7, 4.1, 4.5, zc + .1, zc - .1, SON_L)
for e in (-1, 1): hop6(m, x + e * 4.3 - .16, x + e * 4.3 + .16, 4.9, 5.4, zc + .28, zc - .28, DONG); den_treo(m, x + e * 3.9, 4.75, zc, .62, .25, .12); den_treo(m, x + e * 1.5, 3.88, zc, .5, .15, .12)
MH['cong_den'] = m

# ======================== nha trong ben ========================
def dai_nha():
    xc, zf, zb, w = -29.3, -12.6, -19.6, 11.4; y0 = .5; hw = 3.8; x0, x1 = xc - w / 2, xc + w / 2; m = M(at)
    hop6(m, x0 - 1.0, x1 + 1.0, 0, y0, zf + 2.2, zb - .6, DAB, DAM_); hop6(m, x0 - 1.12, x1 + 1.12, y0 - .12, y0 + .02, zf + 2.32, zb - .7, DAN_)
    for i in range(2): hop6(m, xc - 1.9, xc + 1.9, 0, y0 * (2 - i) / 3, zf + 2.6 + i * .34, zf + 2.2, DAN_)
    T = TG.resize((round(w / U), round(hw * .839 / U)), 0); _qa(m, T, (x0, y0, zf), (x1, y0, zf), (x1, y0 + hw, zf), (x0, y0 + hw, zf), (0, 0, 1)); tb = TB.resize((round((zf - zb) / U), T.height), 0)
    _qa(m, tb, (x1, y0, zf), (x1, y0, zb), (x1, y0 + hw, zb), (x1, y0 + hw, zf), (1, 0, 0)); _qa(m, tb, (x0, y0, zb), (x0, y0, zf), (x0, y0 + hw, zf), (x0, y0 + hw, zb), (-1, 0, 0))
    GC = toi(GO_S, (1.25, 1.02, .9))
    for t in (0, .268, .732, 1): x = x0 + .2 + (w - .4) * t; hop6(m, x - .19, x + .19, y0 + .28, y0 + hw + .1, zf + 1.75 + .19, zf + 1.75 - .19, GC); hop6(m, x - .32, x + .32, y0, y0 + .28, zf + 1.75 + .32, zf + 1.75 - .32, DAN_); hop6(m, x - .23, x + .23, y0 + hw - .7, y0 + hw - .56, zf + 1.75 + .23, zf + 1.75 - .23, DONG); hop6(m, x - .1, x + .1, y0 + hw - .3, y0 + hw, zf + 1.7, zf, GO_X)
    hop6(m, x0 - .3, x1 + .3, y0 + hw - .14, y0 + hw + .2, zf + 1.95, zf + 1.55, GO_X); hop6(m, x0 - .1, x1 + .1, y0 + hw - .46, y0 + hw - .30, zf + 1.86, zf + 1.66, GO_T)
    for t in (.134, .866): x = x0 + w * t; i0 = len(m.v); tl = .62; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; _qa(m, CS6, (x - ww, y0 + hw - .5 - hh, zf + 1.98), (x + ww, y0 + hw - .5 - hh, zf + 1.98), (x + ww, y0 + hw - .5, zf + 1.98), (x - ww, y0 + hw - .5, zf + 1.98), (0, 0, 1)); yt = y0 + hw - .5; vai_rung(m, i0, lambda p: .46 * max(0, yt - p[1]) / hh)
    for t in (.36, .64): den_treo(m, x0 + w * t, y0 + hw - .14, zf + 1.75, .56, .14, .12)
    MH['nha_ben'] = m; m = M(at); mai_lon(m, x0 - 1.5, x1 + 1.5, (zf + 1.3 + zb) / 2, (zf + 1.3 - zb) / 2 + 1.25, y0 + hw + .34, 3.1, (3.2, 3.2), .95, kt=1.35); MH['mai_nha_ben'] = m
dai_nha()

# ======================== hai dang ========================
def tien(m, prof, tex, n=28, ngang=None, x=0., z=0.):
    """khoi tron xoay: prof [(r, y)] tu duoi len"""
    prof = np.array(prof, float); th = np.linspace(0, 2 * math.pi, n + 1); s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T)))) * .839 / U; P = np.zeros((len(prof), n + 1, 3)); uv = np.zeros((len(prof), n + 1, 2)); vv = ngang or tex.width - 2
    for i, (r, y) in enumerate(prof): P[i] = np.stack([x + r * np.sin(th), np.full(n + 1, y), z + r * np.cos(th)], -1); uv[i] = np.stack([np.linspace(0, vv, n + 1), np.full(n + 1, tex.height - 1 - s[i] % tex.height if s[-1] >= tex.height else tex.height - 1 - s[i])], -1)
    luoi(m, P, tex, uv)
def gach(w, h, mau, hg=13, rg=26, seed=2):                                          # da khoi xay thap
    r_ = np.random.default_rng(seed); a = np.zeros((h, w, 3)); a[:] = mau
    for j in range(0, h, hg):
        o = (j // hg % 2) * rg // 2
        for i in range(-rg, w, rg): k_ = 1 + r_.uniform(-.055, .055); x0, x1 = max(0, i + o), min(w, i + o + rg); a[j:j + hg, x0:x1] *= k_; a[j:j + 1, x0:x1] *= 1.05; a[j + hg - 1:j + hg, x0:x1] *= .80; a[j:j + hg, max(0, x1 - 1):x1] *= .82
    a *= 1 + np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w, None] * .02; return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w), 255)]).astype(np.uint8))
GT, GB = gach(416, 190, (232., 227, 214)), gach(624, 70, (186., 180, 170), 17, 39, 3); m = M(at)
tien(m, [(HR + .1, -2.6), (HR, .02)], GB, 32); P = np.array([[(HR * f * math.sin(a), .03, HR * f * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 33)] for f in (1, .75, .5, .01)]); _g = gach(230, 230, (206., 199, 187), 20, 34, 4); luoi(m, P, _g, np.array([[(115 + p[0] / HR * 112, 115 + p[2] / HR * 112) for p in r] for r in P]))
tien(m, [(HR + .02, .0), (HR + .02, .12), (HR - .42, .14)], DAN_, 32, 120)
tien(m, [(2.62, .0), (2.62, .62), (2.4, .74)], GB.crop((0, 0, 416, 30)), 28); tien(m, [(2.28, .7), (2.1, 2.6), (1.9, 5.0), (1.72, 7.4)], GT, 28); tien(m, [(1.76, 7.3), (2.25, 7.75), (2.25, 8.0), (1.0, 8.02)], DAN_, 28, 120)
for y, r in ((2.75, 2.12), (5.1, 1.92)): tien(m, [(r, y), (r + .08, y + .05), (r + .08, y + .2), (r, y + .25)], SON_L, 28, 120)
for a in np.linspace(0, 2 * math.pi, 12, endpoint=False): s_, c_ = math.sin(a), math.cos(a); hop6(m, 2.12 * s_ - .06, 2.12 * s_ + .06, 8.0, 8.62, 2.12 * c_ + .06, 2.12 * c_ - .06, GO_S)
ong(m, [(2.12 * math.sin(a), 8.62, 2.12 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 25)], [.07] * 25, GO_X, 5)
KINH = Image.new('RGBA', (96, 40), (255, 226, 150, 255)); _d = ImageDraw.Draw(KINH); [_d.rectangle([x, 0, x + 2, 39], fill=(120, 74, 44, 255)) for x in range(0, 96, 12)]; _d.rectangle([0, 19, 95, 20], fill=(150, 96, 56, 255)); _d.rectangle([0, 0, 95, 2], fill=(120, 74, 44, 255)); [_d.rectangle([x + 4, 6, x + 9, 16], fill=(255, 246, 206, 255)) for x in range(0, 96, 12)]
tien(m, [(1.22, 8.0), (1.22, 9.55)], KINH, 16, 95); tien(m, [(1.3, 9.45), (1.3, 9.62)], GO_X, 16, 120)
tien(m, [(2.45, 9.5), (1.9, 9.85), (1.2, 10.35), (.6, 11.0), (.12, 11.8)], lat2(NGL, 200, 80), 24, 198); tien(m, [(2.3, 9.42), (2.5, 9.44), (2.5, 9.56)], DONG, 24, 46); tien(m, [(.1, 11.7), (.3, 11.95), (.1, 12.25), (.04, 12.9), (.0, 12.95)], DONG, 10, 46)
_dr = _w.crop((30, 17, 82, 77)); hop6(m, -.82, .82, .7, 2.75, 2.42, 2.0, DAN_); _qa(m, _dr, (-.66, .7, 2.43), (.66, .7, 2.43), (.66, 2.6, 2.43), (-.66, 2.6, 2.43), (0, 0, 1)); hop6(m, -1.1, 1.1, 0, .35, 3.1, 2.4, DAN_); hop6(m, -.95, .95, .35, .7, 2.8, 2.2, DAB)
for y, z in ((6.2, 1.86), (3.9, 2.06)): hop6(m, -.36, .36, y - .46, y + .46, z + .02, z - .2, GO_X); hop6(m, -.25, .25, y - .35, y + .35, z + .04, z - .2, KINH.crop((4, 4, 10, 18)))
for e in (-1, 1): i0 = len(m.v); tl = .5; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; _qa(m, CS6, (-ww, 7.2 - hh, 2.02), (ww, 7.2 - hh, 2.02), (ww, 7.2, 1.84), (-ww, 7.2, 1.84), (0, 0, 1)); vai_rung(m, i0, lambda p: .22 * max(0, 7.2 - p[1]) / hh); xoay_m(m, e * 38, 0, 0, i0)
for a in np.linspace(0, 2 * math.pi, 14, endpoint=False):
    if abs(math.remainder(a - math.radians(-52), 2 * math.pi)) < .62: continue
    s_, c_ = math.sin(a) * (HR - .22), math.cos(a) * (HR - .22); hop6(m, s_ - .17, s_ + .17, .1, 1.05, c_ + .17, c_ - .17, DAB); hop6(m, s_ - .23, s_ + .23, 1.05, 1.18, c_ + .23, c_ - .23, DAN_)
    b = a + 2 * math.pi / 14
    if abs(math.remainder(b - math.radians(-52), 2 * math.pi)) >= .62: day_vong(m, (s_, .85, c_), (math.sin(b) * (HR - .22), .85, math.cos(b) * (HR - .22)), .22)
MH['hai_dang'] = m

# ======================== thuyen ========================
def vo_thuyen(m, L, B, be, cao, tex, son, day=-.7, n=22, lo=.42):
    """vo thuyen: t 0 = duoi (z = +L/2), 1 = mui (z = -L/2). be(t): nua be rong, cao(t): mep tren"""
    T = np.linspace(0, 1, n); MC_ = [(1, 1.0), (.985, .72), (.93, .42), (.80, .16), (.52, 0)]                     # (ti le rong, ti le cao)
    tv = lat2(tex, min(500, L / U), 96)
    for s in (1, -1):
        P = np.zeros((5, n, 3)); uv = np.zeros((5, n, 2))
        for i, (a, h) in enumerate(MC_[::-1]):
            for j, t in enumerate(T): P[i, j] = (s * be(t) * a, day + (cao(t) - day) * h, L / 2 - L * t * (1 - .05 * (1 - h) * (t > .5)) - (.05 * L * (1 - h)) * (t < .12) * (1 - t / .12)); uv[i, j] = (min(499, L * t / U), 94 - 22 * i)
        luoi(m, P if s > 0 else P[:, ::-1], tv, uv if s > 0 else uv[:, ::-1])
        for tx, dy, r in ((son, -.16, .075), (GO_D, .02, .1)): ong(m, [(s * (be(t) + .02), cao(t) + dy, L / 2 - L * t) for t in T], [r] * n, tx, 6)
    for t, nn in ((0, 1), (1, -1)):                                               # hai dau
        if be(t) < .12: continue
        z = L / 2 - L * t; b, h = be(t), cao(t); _qa(m, lat2(tex, 2 * b / U, (h - day) * .839 / U), *(((-b, day, z), (b, day, z), (b, h, z), (-b, h, z)) if nn > 0 else ((b, day, z), (-b, day, z), (-b, h, z), (b, h, z))), (0, 0, nn)); ong(m, [(-b, h + .02, z), (0, h + .06, z), (b, h + .02, z)], [.1] * 3, GO_D, 6)
    P = np.zeros((2, n, 3)); uv = np.zeros((2, n, 2)); tv = lat2(VG1.rotate(90, expand=True), min(500, L / U), 140)     # san thuyen
    for j, t in enumerate(T):
        for i, s in enumerate((1, -1)): P[i, j] = (s * be(t) * .97, cao(t) - lo, L / 2 - L * t); uv[i, j] = (min(499, L * t / U), 70 + s * min(68, be(t) / U))
    luoi(m, P, tv, uv)
def mui_tre(m, z0, z1, b, y, h, n=10):                                             # mai vom cot tre
    P = np.zeros((4, n + 1, 3)); uv = np.zeros((4, n + 1, 2)); w = min(139, (b * 3.0) / U)
    for i, t in enumerate(np.linspace(0, 1, 4)):
        for j, a in enumerate(np.linspace(0, math.pi, n + 1)): P[i, j] = (-b * math.cos(a), y + h * math.sin(a) ** .8, z0 + (z1 - z0) * t); uv[i, j] = (j / n * w, min(111, t * abs(z1 - z0) / U))
    luoi(m, P, COT, uv)
    for z in (z0, (z0 + z1) / 2, z1): ong(m, [(-b * math.cos(a) * 1.01, y + h * math.sin(a) ** .8 + .03, z) for a in np.linspace(0, math.pi, 11)], [.06] * 11, GO_X, 5)
    P = np.array([[(-b * .98 * math.cos(a) * f, y + (h * .97 * math.sin(a) ** .8) * f, z0 - .12 * np.sign(z0 - z1)) for a in np.linspace(0, math.pi, n + 1)] for f in (1, .02)]); luoi(m, P, TOI_, np.full((2, n + 1, 2), 4.))
TOI_ = phang((58, 42, 38))
def buom(m, im, x, y0, w, h, z, yaw, seed=0, g=.30):
    """canh buom co nep tre: phong nhe, dung dua theo gio"""
    i0 = len(m.v); R, C = 9, 9; P = np.zeros((R, C, 3)); uv = np.zeros((R, C, 2)); W, H = im.size
    for i, v in enumerate(np.linspace(0, 1, R)):
        for j, u in enumerate(np.linspace(0, 1, C)): be_ = 1 - .26 * v; P[i, j] = ((u - .46) * w * be_, y0 + h * v + .10 * h * (u - .5) * v, .16 * w * math.sin(u * math.pi) * (.5 + .5 * math.sin(v * math.pi)) + .07 * math.sin(v * 8 * math.pi)); uv[i, j] = (u * (W - 1), (1 - v) * (H - 1))
    luoi(m, P, im, uv); k = len(m.v)
    for i in range(0, R): v = i / (R - 1); ong(m, [P[i, j] + np.array((0, 0, .05)) for j in range(0, C, 2)], [.05] * 5, GO_X, 5)
    vai_rung(m, i0, lambda p: g * (.3 + .7 * (p[1] - y0) / h)); xoay_m(m, yaw, x, z, i0)
def co_duoi(m, x, y, z, dai_=1.5, cao_=.5, tex=None):                                # co duoi nheo tren cot
    i0 = len(m.v); P = np.zeros((3, 7, 3)); uv = np.zeros((3, 7, 2))
    for i, v in enumerate((-1, 0, 1)):
        for j, u in enumerate(np.linspace(0, 1, 7)): P[i, j] = (x + dai_ * u * (1 if v else .78 if u == 1 else 1), y + v * cao_ / 2 * (1 - .35 * u), z + .12 * math.sin(u * 5)); uv[i, j] = (4 + u * 60, 10 + 8 * v)
    luoi(m, P, tex or SON_L, uv); vai_rung(m, i0, lambda p: .95 * max(0, p[0] - x) / dai_)
VT = [toi(v, k_, .1) for v, k_ in ((VG1, (1.22, 1.16, 1.02)), (VG2, (1.22, 1.14, .98)), (VG3, (1.14, 1.10, .98)))]; GO_V = toi(VG2, (.84, .78, .70)).crop((0, 0, 60, 60))
def thung(m, x, y, z, s, k=0, q=0.):
    i0 = len(m.v); t = VT[k % 3]; hop6(m, -s / 2, s / 2, .02, s * .92, s / 2, -s / 2, t.crop((0, 0, 60, 60)))
    for yy_ in (.02, s * .92 - .12): hop6(m, -s / 2 - .04, s / 2 + .04, yy_, yy_ + .14, s / 2 + .04, -s / 2 - .04, GO_V)
    for a in (-1, 1):
        for b in (-1, 1): hop6(m, a * s / 2 - .08, a * s / 2 + .08, 0, s * .94, b * s / 2 + .08, b * s / 2 - .08, GO_V)
    thanh(m, (-s / 2 + .1, .18, s / 2 + .03), (s / 2 - .1, s * .8, s / 2 + .03), .06, .12, GO_V); m.v[i0:] = [np.asarray(p) + (0, y, 0) for p in m.v[i0:]]; xoay_m(m, q, x, z, i0)
def thuyen_buom(k, L, B, im, son, seed, bh):
    m = M(at); be = lambda t: B / 2 * (.74 + .26 * math.sin(min(1, t / .5) * math.pi / 2) if t < .5 else 1 - .56 * ((t - .5) / .5) ** 2.2); cao = lambda t: 1.75 + 1.5 * max(0, (.42 - t) / .42) ** 1.7 + 1.35 * max(0, (t - .55) / .45) ** 1.8
    vo_thuyen(m, L, B, be, cao, THAN_T, son); z_ = lambda t: L / 2 - L * t
    hop6(m, -B * .33, B * .33, 1.6, 3.05, z_(.07), z_(.27), VG2); mui_tre(m, z_(.04), z_(.33), B * .38, 2.75, 1.0)
    ym = bh + 2.9; hop6(m, -.17, .17, 1.2, ym, z_(.52) + .17, z_(.52) - .17, GO_S); hop6(m, -.23, .23, 3.2, 3.4, z_(.52) + .23, z_(.52) - .23, DONG); co_duoi(m, .1, ym - .2, z_(.52), 1.7, .55, son)
    hop6(m, -.12, .12, 1.5, bh * .62 + 2.4, z_(.80) + .12, z_(.80) - .12, GO_S)
    for i, (x, t, s) in enumerate(((-.9, .42, .9), (.35, .40, .8), (-.8, .66, .75), (.9, .64, .85))): thung(m, x * B / 5, 1.32, z_(t), s * B / 5.2, i + seed, 10 * i)
    return m, z_, ym
def thuyen_xong(k, m): MH[k] = m
# thuyen khac deu cam mui vao bo (xoay 180): canh buom dung ve theo mat nhin thay
for k, L, B, im, son, seed, bh in (('thuyen_kem', 11.5, 5.2, BK, SON_D, 1, 6.6), ('thuyen_lam', 10.6, 5.0, BL_, SON_L, 2, 6.2), ('thuyen_kem_nho', 9.2, 4.4, BK, SON_L, 3, 5.4)):
    m, z_, ym = thuyen_buom(k, L, B, im, son, seed, bh); buom(m, im, 0, 2.9, bh * .80, bh, z_(.52) - .3, 180 + 16); buom(m, im, 0, 2.5, bh * .46, bh * .56, z_(.80) - .25, 180 + 20)
    for s in (-1, 1): day_vong(m, (0, ym - .5, z_(.52)), (s * B * .42, 1.9, z_(.30)), .1, .035, 5); day_vong(m, (0, ym - .5, z_(.52)), (s * B * .40, 1.9, z_(.70)), .1, .035, 5)
    den_treo(m, B * .2, 2.75, z_(.98), .5, .1, .1); hop6(m, B * .2 - .05, B * .2 + .05, 2.2, 2.85, z_(.97) + .05, z_(.97) - .05, GO_S); MH[k] = m
def thuyen_nho(k, L, B, son, ta_lang):
    m = M(at); be = lambda t: B / 2 * (.60 + .40 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.04, 1 - ((t - .42) / .58) ** 2.1)); cao = lambda t: .62 + .34 * max(0, (.25 - t) / .25) ** 1.6 + 1.0 * max(0, (t - .55) / .45) ** 2.0
    vo_thuyen(m, L, B, be, cao, THAN_T, son, -.5, 22, .3); z_ = lambda t: L / 2 - L * t; mui_tre(m, z_(.34), z_(.62), B * .44, .62, 1.05)
    hop6(m, -B * .34, B * .34, .62, .74, z_(.18) + .2, z_(.18) - .2, VG3); hop6(m, -.05, .05, .5, 2.3, z_(.05) + .05, z_(.05) - .05, GO_S); thanh(m, (0, 2.26, z_(.05)), (0, 2.26, z_(-.03)), .06, .08, GO_X); den_treo(m, 0, 2.24, z_(-.03), .5, .06, .16)
    thanh(m, (B * .30, 1.0, z_(.16)), (B * .62, -.5, z_(-.12)), .09, .09, GO_X); thanh(m, (B * .58, -.32, z_(-.08)), (B * .72, -.95, z_(-.20)), .3, .06, VG2)
    if ta_lang: hop6(m, -.05, .05, .6, 3.9, z_(.70) + .05, z_(.70) - .05, GO_S); co_duoi(m, .05, 3.6, z_(.70), 1.5, .55, SON_L); thung(m, -.3, .34, z_(.26), .5, 1, 8); ong(m, [(.38 + .2 * math.cos(a), .42 + .03 * a / 6, z_(.24) + .2 * math.sin(a)) for a in np.linspace(0, 12, 22)], [.05] * 22, DAY, 5)
    MH[k] = m
thuyen_nho('ta_lang', 7.8, 2.3, SON_L, True); thuyen_nho('do', 6.6, 2.2, SON_D, False)

# ======================== do tren ben ========================
m = M(at); COC = [-27.6, -23.4, -17.6, -14.4, -6.2, 5.0, 9.2, 16.6, 20.8, 25.2]           # coc neo + day
for x in COC: tien(m, [(.42, 0), (.42, .16), (.27, .24), (.25, .78), (.38, .88), (.38, 1.04), (.2, 1.14), (0, 1.16)], DAM_, 12, 60, x, -7.3); ong(m, [(x + .31 * math.sin(a), .42 + .02 * a, -7.3 + .31 * math.cos(a)) for a in np.linspace(0, 12.5, 24)], [.055] * 24, DAY, 5)
for a, b in ((-27.6, -23.4), (-17.6, -14.4), (5.0, 9.2), (16.6, 20.8), (20.8, 25.2)): day_vong(m, (a, .84, -7.3), (b, .84, -7.3), .34)
for a, b in (((-17.6, .6, -7.4), (-17.4, .2, -10.6)), ((16.6, .6, -7.4), (18.0, .5, -13.4)), ((25.2, .6, -7.4), (25.2, .1, -9.8)), ((5.0, .6, -7.4), (5.8, -1.0, -11.8))): day_vong(m, a, b, .55, .05, 9)         # day buoc thuyen
MH['coc_neo'] = m
def cuon_day(k, R, n):
    m = M(at); t = np.linspace(0, n * 2 * math.pi, n * 14); r = R - .10 * ((t // (2 * math.pi)) % 3); ong(m, [(r_ * math.sin(a), .08 + .13 * (a // (2 * math.pi) // 3), r_ * math.cos(a)) for a, r_ in zip(t, r)], [.085] * len(t), DAY, 6); MH[k] = m
cuon_day('cuon_day', .72, 6); cuon_day('cuon_day_nho', .52, 4)
def cot_den_co(k, co_=True):
    """cot den ben cang: hai tay dem hai den, giua treo co sen"""
    m = M(at); hop6(m, -.55, .55, 0, .36, .55, -.55, DAB); hop6(m, -.42, .42, .36, .62, .42, -.42, DAN_); hop6(m, -.17, .17, .62, 4.7, .17, -.17, GO_S); hop6(m, -1.5, 1.5, 4.2, 4.42, .11, -.11, GO_X); hop6(m, -.24, .24, 4.7, 4.86, .24, -.24, DONG); hop6(m, -.12, .12, 4.86, 5.1, .12, -.12, DONG)
    for e in (-1, 1): thanh(m, (0, 3.5, 0), (e * .85, 4.24, 0), .12, .13, GO_X); hop6(m, e * 1.5 - .09, e * 1.5 + .09, 4.12, 4.62, .16, -.16, DONG); den_treo(m, e * 1.28, 4.22, 0, .62, .1, .1)
    if co_: i0 = len(m.v); tl = .6; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; yt = 3.66; hop6(m, -ww, ww, yt - .05, yt + .05, .34, .22, GO_X); _qa(m, CS6, (-ww, yt - hh, .33), (ww, yt - hh, .33), (ww, yt, .33), (-ww, yt, .33), (0, 0, 1)); vai_rung(m, i0, lambda p: .52 * max(0, yt - p[1]) / hh)
    MH[k] = m
cot_den_co('cot_den')
def cot_co(k):                                                                    # cot co don o dau cau tau
    m = M(at); hop6(m, -.09, .09, 0, 4.0, .09, -.09, GO_S); hop6(m, -.5, .5, 3.7, 3.84, .07, -.07, GO_X); hop6(m, -.14, .14, 4.0, 4.14, .14, -.14, DONG); tl = .55; hh = CS6.height * U * DOC * tl; ww = CS6.width * U * tl / 2; i0 = len(m.v); _qa(m, CS6, (-ww, 3.7 - hh, .12), (ww, 3.7 - hh, .12), (ww, 3.7, .12), (-ww, 3.7, .12), (0, 0, 1)); vai_rung(m, i0, lambda p: .56 * max(0, 3.7 - p[1]) / hh); MH[k] = m
cot_co('cot_co')
GCA, CHUM_, LUOI_, MUC_ = LDA; GCA = toi(GCA, (1.06, 1.06, 1.06)); GC2 = ImageOps.mirror(GCA)
sap('sap_ca', [(GCA, -1.35, .55, .58), (GC2, 0, .6, .58), (GCA, 1.35, .55, .58)], 4.6, 2.2, VSEN.resize((134, 68), 0), VX_)
khoi('gio_ca', GCA, 16, 4, .74); khoi('gio_ca_nho', GC2, 14, 4, .58); khoi('chum', CHUM_, 16, 4, .60); khoi('dong_luoi', toi(LUOI_, (1., .98, .92)), 18, 4, .74); khoi('san_ho', a6('san_ho'), 14, 4, .95); khoi('san_ho_nho', ImageOps.mirror(a6('san_ho')), 12, 4, .66); khoi('san_ho_cam', toi(a6('san_ho'), (1.1, 1.12, .62)), 12, 4, .74)
LM = Image.new('RGBA', (120, 60)); _a = np.zeros((60, 120, 4), np.uint8)                    # luoi danh ca: mat luoi that (o ho)
for y in range(60):
    for x in range(120):
        if (x + y) % 6 == 0 or (x - y) % 6 == 0: _a[y, x] = (196, 168, 120, 255)
_a[:3] = (150, 106, 66, 255); _a[-2:] = (150, 106, 66, 255); LM = Image.fromarray(_a)
m = M(at)                                                                         # gian phoi luoi
for e in (-1, 1): hop6(m, e * 2.5 - .12, e * 2.5 + .12, 0, 2.75, .12, -.12, GO_S); thanh(m, (e * 2.5, .9, 0), (e * 2.5, .02, .9), .13, .13, GO_X); thanh(m, (e * 2.5, .9, 0), (e * 2.5, .02, -.9), .13, .13, GO_X)
ong(m, [(-2.9, 2.62, 0), (0, 2.56, 0), (2.9, 2.62, 0)], [.1] * 3, GO_X, 6)
for s, z1 in ((1, .75), (-1, -.7)):
    i0 = len(m.v); P = np.zeros((7, 11, 3)); uv = np.zeros((7, 11, 2))
    for i, v in enumerate(np.linspace(0, 1, 7)):
        for j, u in enumerate(np.linspace(0, 1, 11)): P[i, j] = ((u - .5) * 4.5, .42 + 2.16 * v - .22 * math.sin(u * math.pi * 3) ** 2 * (1 - v), z1 * (1 - v) ** 1.5 + s * .08 + .06 * math.sin(u * 12)); uv[i, j] = (u * 118, 58 - v * 57)
    luoi(m, P, LM, uv); vai_rung(m, i0, lambda p: .50 * max(0, 2.5 - p[1]) / 2.2)
for i in range(9): p = (-2.1 + i * .52, .36 + .05 * math.sin(i * 2.), .82); hop6(m, p[0] - .1, p[0] + .1, p[1], p[1] + .16, p[2] + .08, p[2] - .08, SON_D if i % 2 else VG3)
MH['gian_luoi'] = m; m = M(at)                                                      # gian phoi muc: hai tang
for e in (-1, 1): hop6(m, e * 2.1 - .11, e * 2.1 + .11, 0, 3.0, .11, -.11, GO_S); hop6(m, e * 2.1 - .12, e * 2.1 + .12, 0, .16, .7, -.7, GO_X); thanh(m, (e * 2.1, 1.0, 0), (e * 2.1, .1, .62), .1, .1, GO_X)
for y, z in ((2.86, .0), (1.75, .16)):
    hop6(m, -2.35, 2.35, y, y + .13, z + .07, z - .07, GO_X); i0 = len(m.v); tl = 4.0 / (MUC_.width * U); hh = MUC_.height * U * DOC * tl; _qa(m, MUC_, (-2.0, y + .2 - hh, z + .1), (2.0, y + .2 - hh, z + .1), (2.0, y + .2, z + .1), (-2.0, y + .2, z + .1), (0, 0, 1)); vai_rung(m, i0, lambda p: .4 * max(0, y - p[1]) / hh)
MH['gian_muc'] = m
for k, ds in (('thung_1', ((0, 0, 0, 1.35, 0, 4),)), ('thung_2', ((-.72, 0, 0, 1.3, 1, -3), (.72, 0, .05, 1.25, 2, 5), (-.1, 1.2, 0, 1.1, 0, 12))), ('thung_3', ((-1.3, 0, 0, 1.3, 1, 0), (.05, 0, -.1, 1.25, 2, 6), (1.36, 0, .05, 1.15, 0, -5), (-.7, 1.2, 0, 1.15, 2, 8), (.7, 1.16, -.05, 1.0, 1, -10)))):
    m = M(at); [thung(m, *d) for d in ds]; MH[k] = m
# --- sen ---
LS = a3('la_sen2'); lb, n_ = nd.label(np.array(LS)[..., 3] > 0); LA = []
for i, o in enumerate(nd.find_objects(lb)):
    a = np.array(LS)[o].copy(); a[lb[o] != i + 1] = 0
    if a.shape[0] > 9: LA.append(Image.fromarray(a))
LA = [toi(l, k_) for l in LA for k_ in ((1.0, 1.04, .9), (1.25, 1.16, .84))]; SN_ = Image.open(TC + 'hau_uyen/ai/sen_no.png').convert('RGBA'); SN_ = SN_.crop(SN_.getbbox()); _a = np.array(SN_).astype(float); _m = (_a[..., 0] > _a[..., 1] * 1.08) & (_a[..., 2] > _a[..., 1]); _l = lum(_a)[..., None] / 104.; _a[..., :3] = np.where(_m[..., None], np.array((244., 126, 152)) * _l ** .8 + np.clip(_l - 1.05, 0, 1) * 110, _a[..., :3]); SN_ = Image.fromarray(_a.clip(0, 255).astype(np.uint8))
MAT_N = phang((48, 122, 132)); m = M(at)
def bon_sen(k, seed):
    """bon da chua nuoc NGOT trong sen: mat nuoc thap hon mieng bon, la noi, hoa vuon len"""
    m = M(at); r_ = np.random.default_rng(seed); hop6(m, -2.1, 2.1, 0, .74, 1.35, -1.35, DAB, MAT_N); hop6(m, -2.22, 2.22, 0, .16, 1.47, -1.47, DAM_)
    for z in (1.35, -1.35): hop6(m, -2.24, 2.24, .62, .94, z + .13, z - .17, DAN_, DAN_, DAN_)
    for x in (-2.1, 2.1): hop6(m, x - .15, x + .15, .62, .94, 1.3, -1.3, DAN_, DAN_, DAN_)
    D = []
    for _ in range(90):
        x, z, t = r_.uniform(-1.75, 1.75), r_.uniform(-.98, .98), r_.uniform(.42, .72)
        if any(math.hypot(x - a, z - b) < (t + c_) * .62 for a, b, c_ in D): continue
        D.append((x, z, t)); l = LA[r_.integers(len(LA))]; w = .52 * t * l.width / max(l.width, l.height); d = .52 * t * l.height / max(l.width, l.height) ; y = .77 + .012 * len(D) % .05; i0 = len(m.v); _qa(m, l, (-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d), (0, 1, 0)); xoay_m(m, int(r_.integers(0, 4)) * 90, x, z, i0)
    for x, z, t, y in ((-1.35, .45, 1.05, .74), (-.35, -.55, 1.25, .95), (.55, .5, 1.1, .78), (1.4, -.35, 1.15, .9), (.1, .1, .8, 1.25)):
        hop6(m, x - .025, x + .025, .74, y + .1, z + .025, z - .025, XANH_C)
        for q_ in (15, 105): i0 = len(m.v); dun_khoi(m, SN_, .05, 0, y, 0, t, sau=True); xoay_m(m, q_, x, z, i0); vai_rung(m, i0, lambda p: .14)
    MH[k] = m
XANH_C = phang((82, 128, 70))
bon_sen('bon_sen_a', 1); bon_sen('bon_sen_b', 2)
# --- bai cat doc xuong bien (luoi rieng, dung anh nen) ---
class _A: n = 1.
mb = M(_A()); bu = .8; gx, gz = np.arange(28.8, 64.1, bu), np.arange(-22.4, 48.1, bu); FF = nd.map_coordinates(_f, [((gz[:, None] + D0 / 2) / U / P8 - .5).repeat(len(gx), 1), ((gx[None] + W0 / 2) / U / P8 - .5).repeat(len(gz), 0)], order=1, mode='nearest')
def cao_bai(f): f = max(0, f); return -2.9 * (1 - math.cos(min(1, f / 6.8) * math.pi)) / 2
YB = np.vectorize(cao_bai)(FF) - .012
for i in range(len(gz) - 1):
    for j in range(len(gx) - 1):
        c_ = [(i + 1, j), (i + 1, j + 1), (i, j + 1), (i, j)]; fs = [FF[a] for a in c_]
        if max(fs) < -.1 or min(fs) > 6.6: continue
        xm, zm = gx[j] + bu / 2, gz[i] + bu / 2
        if trong_khoi(xm, zm): continue
        q = [np.array((gx[b], YB[a, b], gz[a])) for a, b in c_]; nn = np.cross(q[1] - q[0], q[3] - q[0]); nn = nn / np.linalg.norm(nn); t = [((p[0] + W0 / 2) / W0, (p[2] + D0 / 2) / D0) for p in q]
        for a in (0, 1, 2, 0, 2, 3): mb.v.append(q[a]); mb.t.append(t[a]); mb.n.append(tuple(nn))
mb.save(OUT + 'bai_cat.obj')
# --- cay, da, dao ---
CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.5, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 5, 1.9, .3); khoi('cay_hong_nho', CHG, 18, 5, 1.0, .3)
CS_ = toi(Image.open(G + '/canh/cay_to.png').convert('RGBA'), (1.12, 1.08, .92)); CS_ = CS_.crop(CS_.getbbox()); khoi('cay_la', CS_, 20, 5, 1.35, .35); khoi('cay_la_to', ImageOps.mirror(CS_), 22, 5, 1.7, .35)
DD = toi(a3('da_dung'), (1.12, 1.1, 1.1)); khoi('da_dung', DD, 16, 4, 1.15); khoi('da_dung_nho', ImageOps.mirror(DD), 14, 4, .7); RX_ = toi(REU, (1.0, 1.02, 1.1), .25); khoi('da_to', RX_, 18, 4, 1.7); khoi('da_vua', ImageOps.mirror(RX_), 16, 4, 1.05)
BX_ = toi(bo_co(anh('bui_la'), 8), (.86, .98, .86), .1); khoi('bui', BX_, 18, 5, 1.0, .4); khoi('bui_nho', ImageOps.mirror(BX_), 16, 5, .66, .4); khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .96)), 12, 4, .9, .3)
DAO = a6('dao'); DAO = toi(DAO, (.95, .98, 1.02))
for k, im, tl in (('dao_a', DAO, 2.0), ('dao_b', ImageOps.mirror(DAO), 1.5)): m = M(at); phong_m(m, im, 20, 8); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('bo_ke', 'lan_can', 'cau_1', 'cau_2', 'cau_3', 'cau_4', 'ben_do', 'cong_den', 'nha_ben', 'mai_nha_ben', 'coc_neo'): add(k, 0, 0)
add('hai_dang', *HD)
DEN_C = [(-28.8, -5.0), (-8.5, 11.5), (9.7, 11.5), (26.2, -6.2), (31.3, 9.5), (-28.6, 9.5), (-8.2, 22.8), (9.4, 22.8), (-8.2, 34.8), (9.4, 34.8), (-8.2, 44), (9.4, 44), (-24, 25.1), (25, 25.1), (-21.2, -9.6), (-38.2, -9.4)]
for x, z in DEN_C: add('cot_den', x, z)
for x, z0, w in CAU_T[1:2]: [add('cot_co', x + e * (w / 2 + .05), -11.4) for e in (-1, 1)]
for x, z in ((-12.95, -10.6), (27.45, -10.6)): add('cot_co', x, z)
add('sap_ca', -21.4, 3.0); add('thung_2', -16.4, .8, q=-5); add('gio_ca', -25.0, 4.6); add('gio_ca_nho', -17.9, 3.6); add('chum', -25.2, 1.6); add('chum', -26.8, 2.2)
add('gian_luoi', -12.6, 5.2, q=-3); add('dong_luoi', -15.9, 8.6); add('dong_luoi', -8.0, 2.4, q=14)
add('gian_muc', 13.0, 3.4, q=3); add('cuon_day', 13.4, 7.4); add('gio_ca', 18.8, 4.0); add('gio_ca', 21.2, 5.2); add('gio_ca_nho', 17.6, 5.8); add('chum', 23.4, 3.0); add('thung_3', 27.4, 2.4); add('thung_1', 25.2, 6.8, q=8)
add('thung_2', -20.8, -5.0, q=4); add('cuon_day', -12.2, -5.0); add('cuon_day_nho', -4.6, -6.3); add('cuon_day', 21.6, -5.2); add('thung_1', 23.6, -5.4, q=-6); add('gio_ca_nho', 18.8, -5.6); add('chum', 8.8, -5.6)
add('thung_1', -12.0, -12.4, .04, 10); add('gio_ca_nho', 14.4, -18.4, .05); add('cuon_day_nho', 11.6, -20.6, .05); add('thung_1', 31.2, -15.0, .04, -8); add('gio_ca_nho', -33.6, 1.4, .05); add('cuon_day_nho', -37.6, 4.8, .05)
add('bon_sen_a', -7.0, 13.8); add('bon_sen_b', 8.2, 13.8); add('bon_sen_b', -7.0, 31.6); add('bon_sen_a', 8.2, 31.6)
add('thung_3', -38.0, 25.8); add('dong_luoi', -33.6, 27.4); add('gian_luoi', -31, 25.6); add('chum', 14, 25.4)
for x, z in ((-35.8, -8.4), (-23.0, -8.5)): add('chau_hoa', x, z)
for x, z, k in ((-42.4, -11.4, 'cay_hong_to'), (-44.8, -16.8, 'cay_la_to'), (-39.6, -18.6, 'cay_la'), (-45.6, -8.8, 'bui'), (-41.0, -8.6, 'hoa_trang'), (-20.6, -19.6, 'cay_hong'), (-44.2, -13.8, 'bui'), (-39.8, -14.2, 'bui'), (-38.4, -11.6, 'bui_nho'), (-37.8, -20.4, 'cay_hong'), (-19.9, -16.0, 'bui_nho'), (-44.0, -20.6, 'cay_la'), (-19.9, -12.4, 'bui_nho')): add(k, x, z)
# bo dong: da, cay, san ho
for x, z, k in ((36.6, -8.2, 'san_ho'), (39.6, -10.8, 'san_ho_cam'), (34.2, -6.4, 'san_ho_nho'), (42.6, -10.4, 'da_to'), (40.8, -7.4, 'san_ho_nho'), (37.8, -5.6, 'da_dung_nho'), (45.8, -10.2, 'san_ho'), (39.6, 9.4, 'bui'), (43.0, 6.2, 'bui'), (42.0, 9.2, 'da_vua'), (45.2, 14.8, 'cay_hong'), (41.4, 6.4, 'hoa_trang'), (36.2, 10.6, 'da_vua'), (39.6, 14.6, 'da_to'), (37.6, 13.6, 'bui'), (44.0, -4.6, 'da_dung'), (45.2, -2.6, 'bui'), (47.4, -5.6, 'cay_la'), (51.4, 15.4, 'cay_la_to'), (47.8, 17.6, 'cay_la'), (43.4, 18.8, 'cay_hong_to'), (44.0, 20.4, 'bui'), (42.2, 22.4, 'da_vua'), (47.2, 21.6, 'cay_la_to'), (34.8, 11.6, 'bui_nho'), (35.0, 9.2, 'bui_nho'), (38.0, 18.2, 'da_vua'), (39.4, 20.6, 'bui_nho'),
                (46.4, 26.0, 'da_to'), (45.6, 29.6, 'bui'), (45.4, 23.6, 'bui'), (44.2, 33.0, 'cay_hong'), (47.8, 31.0, 'cay_la'), (43.4, 30.6, 'hoa_trang'), (48.4, 36.4, 'cay_la_to'), (44.4, 38.4, 'bui'), (50.6, 25.0, 'cay_la'), (54.0, 14.0, 'cay_la'), (52.6, 18.6, 'cay_hong_to'), (51.6, -4.0, 'cay_hong'), (54.2, 2.0, 'cay_la_to'), (49.4, -8.8, 'da_to'), (55.2, -8.6, 'cay_la'), (58.4, 12.4, 'cay_hong_to'), (57.0, 24.0, 'cay_la_to'), (54.6, 31.6, 'cay_la'), (53.4, -11.4, 'da_dung'), (46.8, 1.2 - 4.2, 'bui_nho'), (46.4, 4.2, 'bui_nho'), (58.6, -2.4, 'cay_la'), (59.0, 4.4, 'bui')): add(k, x, z)
for x, z, k in DA_NUOC: add(k, x, z, NUOC - .35)
for x, z, k in ((-30, -50, 'dao_a'), (4, -56, 'dao_b'), (30, -51, 'dao_a'), (-56, -46, 'dao_b'), (58, -47, 'dao_b')): add(k, x, z, NUOC - .5)
dung = {p[0] for p in P} | {t[0] for t in THUYEN}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); la_rung(OUT + 'la_rung.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cot_den=[(1.1, 1.0, 0, 0)], sap_ca=[(4.6, 2.0, 0, .1)], thung_1=[(1.45, 1.4, 0, 0)], thung_2=[(2.8, 1.4, 0, 0)], thung_3=[(4.0, 1.5, 0, 0)], gio_ca=[(2.4, 1.1, 0, -.1)], gio_ca_nho=[(1.8, .9, 0, -.1)], chum=[(1.6, 1.0, 0, -.1)], dong_luoi=[(2.9, 1.3, 0, -.1)], gian_luoi=[(5.4, 1.4, 0, 0)], gian_muc=[(4.6, 1.0, 0, 0)], cuon_day=[(1.5, 1.3, 0, 0)], cuon_day_nho=[(1.1, 1.0, 0, 0)], bon_sen_a=[(4.4, 2.9, 0, 0)], bon_sen_b=[(4.4, 2.9, 0, 0)], chau_hoa=[(1.6, 1.0, 0, 0)],
          cay_hong=[(1.4, 1.0, 0, 0)], cay_hong_to=[(1.6, 1.2, 0, 0)], cay_la=[(1.5, 1.1, 0, 0)], cay_la_to=[(1.8, 1.3, 0, 0)], da_to=[(4.2, 1.8, 0, -.1)], da_vua=[(2.8, 1.3, 0, -.1)], da_dung=[(3.4, 1.5, 0, 0)], da_dung_nho=[(2.1, 1.1, 0, 0)], bui=[(3.6, 1.2, 0, 0)], san_ho=[(2.6, 1.1, 0, 0)], san_ho_nho=[(1.8, .9, 0, 0)], san_ho_cam=[(2.0, 1.0, 0, 0)], hai_dang=[(4.9, 3.2, 0, 0), (3.2, 4.9, 0, 0)], cot_co=[(.5, .5, 0, 0)])
SP = (.6, 6.6); cay_ = [k for k in MH if k.startswith(('cay_', 'bui'))]; mai_ = ['mai_nha_ben']; nha_ = ['nha_ben', 'hai_dang', 'cong_den']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'BenCang', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-46.0, -31.2), gioi_max=(43.0, 37.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'ben_cang.tscn')

# ======================== canh ========================
TEP = OUT + 'ben_cang.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('hai_au', 's_au'), ('den_quay', 's_quay'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('gio_bien', 's_gio')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/khong_khi/nen.gdshader', 'sh_bai'); ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Shader', 'res://canh/khong_khi/chum_den.gdshader', 'sh_chum'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'nen.png', 't_nen'); SV = 'res://canh/thuy/sinh_vat/'; ext('Texture2D', RES + 'day_bien.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan'); ext('Texture2D', SV + 'mong_dau.png', 't_au_dau'); ext('Texture2D', SV + 'mong_bien.png', 't_au'); ext('ArrayMesh', SV + 'mong_bien.obj', 'mb_au')
for k_ in ('hai_au', 'ca_bien', 'vong_nuoc', 'vet_gio'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
ext('ArrayMesh', RES + 'bai_cat.obj', 'mb_bai')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.4), ('mat_cay', 4.2), ('mat_mai', 3.0)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(230, 180){NL}subdivide_width = 114{NL}subdivide_depth = 89')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, -34){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bai"]{NL}shader = ExtResource("sh_bai"){NL}shader_parameter/anh = ExtResource("t_nen")'); N_.append(f'[node name="BaiCat" type="MeshInstance3D" parent="."]{NL}cast_shadow = 0{NL}material_override = SubResource("m_bai"){NL}mesh = ExtResource("mb_bai")')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    nho = k in ('ta_lang', 'do'); ten = k + ('' if not any(t[0] == k for t in THUYEN[:i]) else str(i))
    if ten == k: ext('ArrayMesh', mesh[k], f'mt_{k}')
    N_.append(f'[node name="Thuyen_{ten}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = {1.5 if nho else .8}{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{ten}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
# ---- ranh va cham ----
RANH = []; R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
def ranh_doan(a, b, day=.4, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
HO_M = [('x', -8., x - w / 2 + .1, x + w / 2 - .1) for x, z0, w in CAU_T] + [('z', -30., DO[2] + .1, DO[3] - .1)]
for truc, cd, a, b, n_ in MEP:                                                     # mep ke: chan ro roi, chua loi ra cau
    doan = [(a, b)]
    for t2, c2, u0, u1 in HO_M:
        if t2 == truc and abs(c2 - cd) < .01: doan = [(p, q) for v0, v1 in doan for p, q in ((v0, min(v1, u0)), (max(v0, u1), v1)) if q - p > .05]
    day = .9 if n_ < 0 or truc == 'z' else .9
    for p, q in doan: R_(p, q, cd - (.75 if n_ > 0 else .15), cd + (.15 if n_ > 0 else .75)) if truc == 'x' else R_(cd - (.75 if n_ > 0 else .15), cd + (.15 if n_ > 0 else .75), p, q)
for x, z0, w in CAU_T:
    mo4 = x > 25
    R_(x - w / 2 - .25, x - w / 2 + .12, z0, -7.4); R_(x + w / 2 - .12, x + w / 2 + .25, z0 + (1.2 if mo4 else 0), -7.4)
    if not mo4: R_(x - w / 2, x + w / 2, z0 - .2, z0 + .2)
R_(DO[0] - .25, DO[0] + .15, DO[2], DO[3]); R_(DO[0], -30, DO[2] - .25, DO[2] + .12); R_(DO[0], -30, DO[3] - .12, DO[3] + .25)
A14 = [2 * math.pi * i / 28 for i in range(28)]
for a in A14:                                                                     # quanh hai dang, chua cho noi cau 4
    b = a + 2 * math.pi / 28; p, q = [(HD[0] + (HR - .25) * math.sin(t), HD[1] + (HR - .25) * math.cos(t)) for t in (a, b)]; mx, mz = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    if 27.6 < mx < 32.0 and mz > -25.6: continue
    ranh_doan(p, q, .35, .1)
R_(27.3, 27.7, -24.6, -22.8)
R_(-36.6, -22.0, -22, -10.5); R_(-47, -36.6, -22, -12.4); R_(-22.0, -19, -22, -11.6)                    # nha trong ben
VONG = chia(DAT_, 1.6); TRD = [tuple(p) for p in VONG]
for a, b in zip(TRD, TRD[1:]):                                                     # mep nuoc o bai cat
    mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if trong_khoi(mx, mz) or mx > 62 or mz > 46 or (mx < 33 and -5.4 < mz < 11.2): continue
    ranh_doan(a, b, .6, .2)
for a, b in (((41.4, 5.0), (44.4, 7.0)), ((41.4, 5.0), (40.6, 13.0)), ((40.6, 13.0), (41.2, 18.4)), ((41.2, 18.4), (43.6, 23.2)), ((43.6, 23.2), (43.6, 29.6)), ((43.6, 29.6), (40.4, 31.6)), ((43.6, -2.6), (42.6, -10.6))): ranh_doan(a, b, .7)
R_(-9.6, 10.8, 36.6, 37.4)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
# ---- den, hai au ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenNha', -29.3, 3.2, -9.6, 1.1, 6.0); den('DenCong', CAU_T[1][0], 3.4, CAU_T[1][1] + 2.2, 1.0, 5.4); den('DenThap', HD[0], 9.0, HD[1] + 2.4, 1.6, 6.0); den('DenSap', -21.4, 2.6, 4.6, .5, 3.6)
for i, (x, z) in enumerate(((-8.5, 11.5), (9.7, 11.5), (26.2, -6.2), (-28.8, -5.0))): den(f'DenCot{i}', x, 3.5, z + .8, .6, 4.4)
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_chum"]{NL}shader = ExtResource("sh_chum")'); SR_.append(f'[sub_resource type="QuadMesh" id="q_chum"]{NL}material = SubResource("m_chum"){NL}size = Vector2(17, 3.2){NL}center_offset = Vector3(9.4, 0, 0)')
N_.append(f'[node name="ChumDen" type="Node3D" parent="."]{NL}position = Vector3({HD[0]}, 8.85, {HD[1]}){NL}script = ExtResource("s_quay")')
for i, (g, rx) in enumerate(((0, 0), (0, 90), (180, 0), (180, 90))): N_.append(f'[node name="Chum{i}" type="MeshInstance3D" parent="ChumDen"]{NL}rotation_degrees = Vector3({rx}, {g}, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_chum")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_au"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_au")')
AU = [(-3, 6.6, -18, 8.5), (12, 7.6, -20, 10), (-19, 7.0, -15, 8), (24, 6.8, -12, 9), (2, 6.2, 2, 9)]                      # dang luon: x, cao, z, ban kinh
DAU_ = [(-8.3, 1.25, -16.8), (15.3, 1.25, -19.8), (-3.4, 1.25, -13.8), (20.8, 1.17, -7.3), (15.4, 0, 8.4), (-27.0, 0, 7.0), (-33.4, 1.25, 6.0)]      # dang dau: dau coc, coc neo, mat ben
N_.append(f'[node name="HaiAu" type="Node3D" parent="."]{NL}script = ExtResource("s_au"){NL}luoi = ExtResource("mb_au"){NL}chat = SubResource("m_au"){NL}anh_dau = ExtResource("t_au_dau"){NL}vung = {V4(AU)}{NL}cho_dau = {V3(DAU_)}')
# ca bien theo cho o: ca doi quanh cau tau va vung nam; ca thia, ca buom quanh san ho va da; ca trich, ca chuon, ca duoi ngoai khoi
CA = [('CaDoi', 'ca_doi', 'dan', 0, 8, 1.25, .42, 1.30, 6.0, .10, 3.6, [(-5.9, -14.5, 1.0, 4.4), (8.8, -23.6, 2.6, 2.0), (-28.5, 18.6, 5.4, 2.2), (17.6, 19.6, 3.4, 2.0), (-24, 35, 8, 3.2), (23, 35, 6, 3.0), (-42.5, 7.5, 2.6, 4.4)]),
      ('CaTrich', 'ca_trich', 'dan', 0, 20, 2.3, .46, .62, 0, .10, 4.4, [(-6, -31, 8, 2.8), (16, -30, 6.5, 2.8), (-25, -28, 5, 3.4)]),
      ('CaThia', 'ca_thia', 'dan', 0, 8, .62, .30, .78, 0, .07, 4.2, [(38.2, -17.6, 2.2, 1.0), (44.6, -19.2, 2.4, .9), (29.4, 19.4, 1.8, 1.7)]),
      ('CaBuom', 'ca_buom', 'doi', 0, 2, .42, .26, .80, 0, .05, 3.6, [(35.6, -16.4, 1.2, .8), (41.4, -18.6, 1.4, .6), (43.8, -17.8, 1.0, .5), (30.6, 21.4, .8, .8)]),
      ('CaChuon', 'ca_chuon', 'chuon', 2, 3, 1., 0, 1.45, 0, .05, 5.0, [(-4, -34, 13, 4), (-27, -30, 8, 3), (12, -38, 12, 3)]),
      ('CaDuoi', 'ca_duoi', 'duoi', 1, 1, 1.15, .95, 3.4, 0, 0, 1., [(6, -33, 15, 3.0), (-26, -31, 9, 3.0)])]
for ten, k, kieu, kd, so, toc, sau, co, nhay, uon, song_, vung_ in CA:
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = {kd}{NL}shader_parameter/uon = {uon}{NL}shader_parameter/song = {song_}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co}{NL}nhay = {float(nhay)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
DAP = [(x, z, k) for x, z, k in ((37.0, -13.7, 1.1), (41.0, -15.6, 1.0), (47.2, -17.4, 1.4), (-49.6, -13.0, 1.3), (-48.8, -21.8, 1.5), (-12.9, -22.6, .8), (2.7, -25.7, .9), (10.6, -22.6, .8))] + [(round(HD[0] + (HR + .25) * math.sin(a), 2), round(HD[1] + (HR + .25) * math.cos(a), 2), 1.5) for a in (.35, 1.1, 1.9, -1.9)]
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot"){NL}cho_dap = {V3(DAP)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio")'); N_.append(f'[node name="GioBien" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('QuanBen', 'quan_ben', (-26.4, 0, -8.8), RG(.5, 6.0)), ('LinhCauTrai', 'linh_ben', (-4.4, 0, -5.0 + .4), RG(.25, 6.0)), ('LinhCauPhai', 'linh_ben', (3.8, 0, -4.6), RG(.25, 6.0)), ('BanCa', 'ban_ca', (-18.6, 0, 6.0), RG(.45, 6.5)), ('KhachMuaCa', 'ban_nu', (-22.4, 0, 6.0), 'rieng = 0.0\nhuong_dung = "len"'),
         ('NguDan', 'ngu_dan', (-12.0, 0, 7.7), RG(.45, 6.5)), ('LaoChai', 'lao_chai', (-11.9, .05, -20.4), 'rieng = 0.5\nhuong_dung = "trai"\nnhip = 5.0'), ('ThuyThu', 'thuy_thu', (14.0, .05, -14.6), RG(.45, 6.5)), ('ThuyThuTre', 'thuy_thu', (28.8, .05, -12.4), RG(.4, 6.5)),
         ('DeTuThuyCung', 'de_tu_thuy', (-1.8, .05, -20.6), RG(.55, 6.5)), ('LaiDo', 'ngu_dan', (-34.6, .05, 3.6), RG(.35, 6.5)), ('BaGiaNgongCon', 'ba_gia', (6.9, 0, -5.8), 'rieng = 0.0\nhuong_dung = "len"'), ('PhoiMuc', 'ban_nu', (15.6, 0, 6.2), RG(.3, 7.0)),
         ('ThuSinhDao', 'thu_sinh', (-3.0, 0, 19.6), RG(.3, 7.0)), ('TieuThuNgamSen', 'tieu_thu', (7.6, 0, 18.2), 'rieng = 0.0\nhuong_dung = "phai"'), ('BeNhatVoSo', 'tre_con', (36.0, 0, 3.4), RG(.5, 8.0, '\nco = 0.78')), ('GacHaiDang', 'linh_ben', (31.6, .05, -21.0), RG(.25, 6.0)),
         ('KhuanThung', 'phu_ganh', [(24.6, .4, 3, 'phai'), (16.4, -2.6, 0, ''), (-13.0, -2.4, 0, ''), (-24.6, -3.0, 4, 'phai'), (-13.0, -1.4, 0, ''), (16.4, -1.0, 0, '')], 'toc = 1.2'),
         ('BeChayBen', 'tre_con', [(-2.6, 9.6, 1, 'xuong'), (-3.2, 27.0, 2, 'trai'), (4.0, 27.4, 0, ''), (5.2, 9.2, 1, 'len')], 'toc = 2.3\nco = 0.78'), ('NguoiDiCho', 'ban_nam', [(-28, 27.3, 2, 'trai'), (-2.4, 27.0, 0, ''), (-2.0, 12.2, 2, 'len'), (-1.0, 27.2, 0, '')], 'toc = 1.3'), ('KhachBen', 'ban_nam', (22.6, 0, 7.8), RG(.3, 7.0))]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Giữa những con thuyền cập bến, có một chiếc lúc nào cũng quay sẵn mũi ra khơi."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Nam', .6, 35.4, 20, 1.2, '@toi = "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3)\nhuong_vao = "len"'), ('Bac', CAU_T[1][0], CAU_T[1][1] + .9, 5.4, 1.0, '@toi = "res://canh/thuy/van_dao/van_dao.tscn"\ncong_den = "Dong"', 'vao = Vector3(0, 0, 3)\nhuong_vao = "xuong"'),
                              ('Tay', DO[0] + .7, 3.2, 1.0, 5.2, 'Đò sang Cửa Long Vương Huyệt chưa chở khách.', 'vao = Vector3(3, 0, 0)\nhuong_vao = "phai"'), ('Dong', 42.6, 1.2, 1.2, 7.4, '@toi = "res://canh/thuy/bai_san_ho/bai_san_ho.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.4, 0, 0)\nhuong_vao = "trai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh[1:] if kh[0] == "@" else f'khoa = "{kh}"'}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-7.0, 2.4, 14.4), (8.2, 2.4, 14.4), (-40.6, 1.8, -8.0), (39.4, 1.8, 6.8)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.70, 0.86, 0.94, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
for k_ in ('dao_a', 'dao_b'): sua(f'mesh = ExtResource("m_{k_}")', f'cast_shadow = 0{NL}mesh = ExtResource("m_{k_}")', -1)      # bong cua la sen, dao xa gan nhu khong thay: bo cho nhe
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'mep', len(MEP), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
