"""Bản đồ Thủy 10 - Bãi San Hô, MAP CÓ QUÁI (ảnh chốt gen_ai/ban_do/thuy/y_tuong/bai_san_ho_chot.png,
   bố cục duyệt 23/12/2026: gen_ai/ban_do/thuy/bai_san_ho/ban_phac_bo_cuc.png).   py -X utf8 tools/thuy_bai_san_ho.py <thu-muc-project>   ->  canh/thuy/bai_san_ho/   (GIU_NEN=1: khỏi vẽ lại mặt đất, đáy biển)
   Bãi cát y = 0, mực nước -0.34, chỗ lội sâu tới cổ chân (-0.70), ra khỏi mép nước sâu thì bị chặn. Lạch nước đen bên tây, vườn san hô bên đông.
   Nước MẶN: không sen, không bèo. San hô chỉ mọc dưới nước. Dựng xong nướng lại bóng soi nước: tools/_nuong_phan_chieu.gd (mực nước -0.34)."""
from thuy_chung import *
import moc_mai, moc_chung, thuy_chung, time
from ban_do import _qa
from PIL import ImageDraw
T0 = time.time(); moc = lambda t: print(f'{time.time() - T0:5.1f}s', t, flush=True)
TH_ = G + '/gen_ai/ban_do/thuy/'; AIS = TH_ + 'bai_san_ho/ai/'; sh = lambda k: anh(k, AIS); a7 = lambda k: anh(k, TH_ + 'dai_tuyen_nguoi/ai/')
OUT = G + '/canh/thuy/bai_san_ho/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/bai_san_ho/'
rng = np.random.default_rng(1210); moc_chung.rng = rng
W0, D0 = 148., 116.; NUOC = -.34; SAU = -.70; HV_ = 9.4
# ======================== bố cục ========================
BT = [(-92, -11.8), (-54, -10.6), (-46, -9.6), (-40, -5), (-33, .6), (-25, 4), (-18, 9), (-12, 15), (-7.4, 21), (-6, 27), (-6.4, 43), (-7, 70)]
BD_ = [(92, -10), (54, -8.6), (44, -7), (35, -3.4), (28, 1), (23.6, 7.6), (18.6, 13.6), (14.4, 19.6), (13, 27), (13.4, 43), (14, 70)]
SAU_T = [(-92, 5), (-54, 6), (-44, 8), (-36, 13), (-27, 18), (-20, 25), (-15, 32), (-12, 43), (-12, 70)]; SAU_D = [(92, 15), (54, 15), (46, 15), (38, 19), (31, 21.6), (24, 26), (20, 33), (19, 43), (19, 70)]
BIEN_T = [(-92, 16), (-54, 17), (-45, 20), (-39, 28), (-37, 43), (-37, 70)]; BIEN_D = [(92, 29), (54, 30), (46, 33), (42, 43), (42, 70)]
LACH = [(-92, -4), (-54, -3.6), (-44, -2.6), (-36, 1), (-28, 1.6), (-20, -.6), (-15.4, -3.6), (-12.6, -6), (-14, -1.4), (-18, 2.6), (-26, 6.4), (-36, 7), (-46, 4), (-54, 4), (-92, 4)]
VA = [(-92, -27), (-54, -27), (-46, -25.4), (-36, -25), (-29, -20.6), (-23, -16.6), (-17, -17), (-12, -20.6), (-4, -21.4), (6, -21), (16, -22), (24, -25.6), (38, -25.6), (46, -21), (54, -17.6), (92, -14)]
VUNG = [(26.4, -12, 3.0, 1.7, 0), (17.4, -5, 3.0, 1.7, 0), (13.4, 3.6, 2.2, 1.4, 0)]
QUAI = [(-41, .8, 'nhong_den'), (-32, 4.0, 'nhong_den'), (-24, 3.6, 'nhong_den'), (-17.4, -.4, 'nhong_den'), (20, -10, 'cua_da'), (28.6, -7, 'cua_da'), (38, -8.6, 'cua_da'), (24, 2.6, 'cua_da'), (33, 1, 'cua_da')] + [(-47, 1, 'nhong_den'), (-36.5, 2.5, 'nhong_den'), (-28, 3.5, 'nhong_den'), (-20.5, 1.5, 'nhong_den'), (-31, -9.5, 'cua_da'), (-21, -9.5, 'cua_da'), (-6.5, -13, 'cua_da'), (45, -4.5, 'cua_da'), (40, 8, 'cua_da')]   # thêm 28/12/2026 (user: quái các map hơi ít)
BA, CAO, LINH = (-7.6, 12.4), (9.4, 6.4), (23.2, -17.0)
CHOI = (31, -20.0, -23.8, 9.0)
TAYD = [(-76, -18.4), (-54, -18), (-44, -17), (-30, -13), (-18, -12), (-4, -8), (3, 2), (3.6, 20), (3.6, 64)]      # lối người hay đi: cát nén, dấu chân cũ
def gan_d(X, Z, ds):
    d = np.full(np.shape(X), 999., np.float32)
    for (a, b), (c_, e) in zip(ds, ds[1:]): vx, vz = c_ - a, e - b; t = np.clip(((X - a) * vx + (Z - b) * vz) / (vx * vx + vz * vz), 0, 1); d = np.minimum(d, np.hypot(X - a - t * vx, Z - b - t * vz))
    return d
gan = lambda x, z, ds: float(gan_d(np.array([float(x)]), np.array([float(z)]), ds)[0])
muot = lambda ds: [tuple(p) for p in cong_muot(ds, .8)]
VAC = muot(VA)

# ======================== lưới nước, độ cao (0.25 một ô) ========================
BX0, BZ0, BW, BD, BS = -78., -62., 156., 124., .25; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS + BX0, (by + .5) * BS + BZ0
def na(V): im = Image.new('L', (bw, bh)); ImageDraw.Draw(im).polygon([((x - BX0) / BS, (z - BZ0) / BS) for x, z in V], fill=1); return np.array(im) > 0
co_dau = lambda m: ((nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) * BS).astype(np.float32)      # > 0 trong mặt nạ
_g = np.random.default_rng(31); _nh = nd.zoom(_g.standard_normal((bh // 10 + 2, bw // 10 + 2)), 10, order=3)[:bh, :bw]; _nh /= _nh.std()
bien_ = na(muot(BT) + [(-92, 70)]) | na(muot(BD_) + [(92, 70)]); lach_ = na(LACH); vung_ = np.zeros_like(bien_)
for x, z, a, b, q in VUNG: vung_ |= ((bx - x) / a) ** 2 + ((bz - z) / b) ** 2 + .10 * _nh < 1
SD = -co_dau(bien_ | lach_) + .30 * _nh; SDV = -co_dau(vung_); SD = np.minimum(SD, SDV); SDB = -co_dau(bien_) + .30 * _nh                                   # > 0: trên cạn
sau_ = na(muot(SAU_T) + [(-92, 70)]) | na(muot(SAU_D) + [(92, 70)]); SDS = -co_dau(sau_) + .35 * _nh; khoi_ = na(muot(BIEN_T) + [(-92, 70)]) | na(muot(BIEN_D) + [(92, 70)]); SDK = -co_dau(khoi_) + .5 * _nh
CAO_ = np.where(SD > 0, NUOC - NUOC * np.clip(SD / 2.0, 0, 1), NUOC + (SAU - NUOC) * np.clip(-SD / 2.4, 0, 1)); CAO_ = nd.gaussian_filter(CAO_, 1.6); CAO_ = np.where(SD > 2.8, 0, CAO_)
def tra(A, x, z): u, v = np.clip((np.asarray(z) - BZ0) / BS - .5, 0, bh - 1), np.clip((np.asarray(x) - BX0) / BS - .5, 0, bw - 1); return nd.map_coordinates(A, [np.atleast_1d(u), np.atleast_1d(v)], order=1)
cao_d = lambda x, z: round(float(tra(CAO_, x, z)[0]), 3); sd_ = lambda x, z: float(tra(SD, x, z)[0]); sds_ = lambda x, z: float(tra(SDS, x, z)[0])
Image.fromarray(np.round(np.clip(-CAO_, 0, 1) * 255).astype(np.uint8)).save(OUT + 'cao_thap.png')                                                       # canh/mat_cao_anh.gd đọc
DAT_K = SD > 0

# ======================== bản đồ nước ========================
g_ = np.where(SDS > 0, .50 + .50 * np.exp(-np.clip(-SD, 0, 99) / 2.6) - .10 * np.clip(1 - SDS / 3, 0, 1), .40 - .28 * np.clip(-SDS / 5, 0, 1)); g_ = np.where(SDK < 2, g_ - .12 * np.clip((2 - SDK) / 3, 0, 1), g_) + .025 * _nh * (SDS < 4); g_ = np.where(SDV < .6, np.minimum(g_, .78), g_); g_ = np.clip(nd.gaussian_filter(g_, 1.2), 0, 1)
den_ = co_dau(lach_); den_ = np.clip(.64 + den_ / 3.4, 0, 1) * np.clip(1.06 - np.clip((bx + 22) / 11, 0, 1) * .16, 0, 1)                                    # lõi đen, nhạt dần ở đầu lạch
SAN_HO = [(36.6, 5, 'do'), (46.6, .6, 'do_to'), (50.4, 5, 'hong'), (43, 9.6, 'vang'), (30, 12, 'vang'), (36, 14.4, 'hong'), (47.4, 14.6, 'do_to'), (27, 21.4, 'vang'), (40, 23.6, 'hong'), (50, 24, 'vang'), (33, 29, 'do'), (-46, 14.6, 'do'), (-33, 21, 'vang'), (-39, 11.6, 'hong'), (-26, 29, 'do'),
          (40.4, 1.4, 'cam_nho'), (52.4, 9.6, 'do'), (32.4, 8.0, 'cam_nho'), (41.6, 17.6, 'do'), (55.6, 1.8, 'vang'), (57.6, 12.6, 'do_to'), (45, 27.4, 'cam_nho'), (24.4, 17.2, 'hong_nho'), (-51.6, 21.6, 'hong')]
DA_BIEN = [(-50, 10.6, 'da_to'), (-30, 34, 'da_to'), (17.6, 17.8, 'da_vua'), (-42, 25, 'da_dung'), (28.6, 32.6, 'da_vua'), (55.2, 19.6, 'da_to'), (38.4, 33.6, 'da_dung_nho'), (52, 4.0 - 6.4, 'da_dung_nho'), (-22.6, 14.8, 'da_reu_nho'), (-57.4, 12.4, 'da_dung'), (46.4, 37.0, 'da_to')]
DUOC = [(-12, 27.6, 1.0, 0), (-18.6, 33.4, 1.1, 1), (-11.4, 37, .95, 2), (-25, 40, 1.1, 0), (18, 28, 1.0, 1), (24.6, 34.6, 1.1, 2), (18, 38, .95, 0), (32, 40, 1.05, 1), (-32.6, 41, 1.0, 2), (-15.6, 44.6, 1.1, 1), (23.8, 45.0, 1.1, 0), (-23, 49, 1.15, 2), (31.4, 49.6, 1.15, 2), (-37.4, 48, 1.0, 1), (16.6, 49, 1.0, 1), (-11, 50.6, 1.0, 0)]
vat_ = np.zeros((bh, bw), bool); RSH = dict(do=1.2, do_to=1.7, hong=1.0, hong_nho=.7, vang=1.0, cam_nho=.8); RDA = dict(da_to=2.3, da_vua=1.4, da_dung=1.4, da_dung_nho=1.0, da_reu_nho=.8)
for x, z, k in SAN_HO: vat_ |= ((bx - x) / RSH[k]) ** 2 + ((bz - z) / (RSH[k] * .7)) ** 2 < 1
for x, z, k in DA_BIEN: vat_ |= ((bx - x) / RDA[k]) ** 2 + ((bz - z) / (RDA[k] * .5)) ** 2 < 1
for x, z, s, _ in DUOC: vat_ |= np.abs(np.hypot((bx - x), (bz - z) * 1.2) - 2.6 * s) < .22
r_ = np.clip(1 - nd.distance_transform_edt(~vat_) * BS / 1.8, 0, 1) * (1 - .35 * (np.abs(bx) < 40) * (bz > 25)); b_ = np.clip(1 - np.maximum(SDV, 0) / .5, 0, 1) * (SDV < .5) + .85 * np.clip((den_ - .3) * 3, 0, 1) * (SDB > -1)
Image.fromarray((np.dstack([nd.gaussian_filter(r_, .7), g_, np.clip(b_, 0, 1)]) * 255).astype(np.uint8)).save(OUT + 'ban_do_nuoc.png')
ran_ = np.clip(1 - np.abs(SDS) / 3.0, 0, 1)                                                                                                              # mép rạn: sóng vỡ trắng
Image.fromarray((np.dstack([nd.gaussian_filter(den_, 2.2), nd.gaussian_filter(ran_, 1.), np.clip(-SDK / 8, 0, 1)]) * 255).astype(np.uint8)).save(OUT + 'nuoc_den.png')
_rong = a6('rong'); _lb, _ = nd.label(np.array(_rong)[..., 3] > 0); MAU = [Image.fromarray(np.array(_rong)[o] * (_lb[o] == i + 1)[..., None].astype(np.uint8)) for i, o in sorted(enumerate(nd.find_objects(_lb)), key=lambda t: (t[1][0].start > _rong.height * .4, t[1][1].start)) if (o[0].stop - o[0].start) > 20]      # rong xanh, rong nâu, san hô hồng, san hô ống, đá hà, sao biển
CATM = np.array((250., 218, 160))
def dan(im, o, X, Y, w, h, lat=False):
    o = (ImageOps.mirror(o) if lat else o).resize((max(3, round(w)), max(3, round(h))), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round(X - o.width / 2), round(Y - o.height)), o)
def ve_day_bien():
    q = 12; h, w = round(BD * q), round(BW * q); r = np.random.default_rng(45); y, x = np.mgrid[0:h, 0:w] / q; n = nd.zoom(r.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2 = np.kron(r.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .05 * np.round(n * 2) / 2 + .025 * n2 - .07 * (np.sin(y * 5.2 + n * 2.2 + np.sin(x * .9) * .8) > .72); im = Image.fromarray((CATM * .97 * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA'); V = []
    for _ in range(4200):
        X, Y = r.uniform(BX0 + 2, BX0 + BW - 2), r.uniform(BZ0 + 2, BZ0 + BD - 2); s = sd_(X, Y); ss = sds_(X, Y)
        if s > -1.6 or float(tra(den_, X, Y)[0]) > .34 or ss < -14 or r.random() > (.55 if X > 20 else .30): continue
        l = r.choice(6, p=(.16, .14, .26, .20, .18, .06)); V.append((Y, X, l, r.uniform(.5, .95)))
    for Y, X, l, t in sorted(V): o = MAU[l]; t *= .24 if l == 5 else .72 if l in (2, 3) else .9; dan(im, o, (X - BX0) * q, (Y - BZ0) * q, o.width * t * .45, o.height * t * .45 * (1 if l == 5 else 1.5), r.random() < .5)
    im.convert('RGB').save(OUT + 'day_bien.png')

# ======================== mặt cát ========================
H_, W_ = round(D0 / U), round(W0 / U)
def ve_nen():
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); X, Z = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2; r = np.random.default_rng(5)
    def nh(sg, c=4): n = nd.gaussian_filter(r.standard_normal((H_ // c + 1, W_ // c + 1)), sg); return np.kron(n / n.std(), np.ones((c, c)))[:H_, :W_].astype(np.float32)
    n0, n1, n2, n3 = nh((7, 18)), nh((2.2, 7)), nh((.8, 2.4)), nh((.6, 2.2), 2); hat = np.kron(r.random((H_ // 2 + 1, W_ // 2 + 1)), np.ones((2, 2)))[:H_, :W_].astype(np.float32); hat3 = np.kron(r.random((H_ // 2 + 1, W_ // 6 + 1)), np.ones((2, 6)))[:H_, :W_].astype(np.float32)
    pz = lambda A: nd.zoom(A[max(0, round((-D0 / 2 - BZ0) / BS)):round((D0 / 2 - BZ0) / BS), round((-W0 / 2 - BX0) / BS):round((W0 / 2 - BX0) / BS)], (H_ / round(D0 / BS), W_ / round(W0 / BS)), order=1)[:H_, :W_]
    sd, dn, sb, sv = pz(SD), pz(den_), pz(SDB), pz(SDV); va = pz(gan_d(bx, bz, VAC).astype(np.float32)); dl = pz(gan_d(bx, bz, TAYD).astype(np.float32))
    TONG = np.array([(226, 184, 124), (238, 198, 137), (247, 210, 149), (252, 219, 160), (255, 228, 176)], np.float32)
    k = n0 * .42 + n1 * .30 + n2 * .30 + (hat3 - .5) * .5 + (hat - .5) * .18; a = TONG[np.digitize(k, (-1.35, -.62, .38, 1.15))]
    g = np.sin(Z * 4.6 + n0 * 1.6 + np.sin(X * .55) * .9 + n2 * .35); s_ = (g > .90) & (n1 > -.3) & (sd > 1.8); a[s_] *= .955; s_ = (g < -.93) & (n1 > .1) & (sd > 1.8); a[s_] *= 1.03                       # gợn gió
    lm = np.clip(1 - dl / 3.0, 0, 1) * (sd > 1.2); s_ = lm + .16 * n2 + .1 * n1 > .55; a[s_] = a[s_] * .965 + np.array((4, 1, -3), np.float32)                                                       # lối cát nén
    # cát ướt sát nước, ngấn triều
    u = sd + .16 * n1 + .10 * n2; a[u < 2.5] *= np.array((.965, .955, .945), np.float32); a[u < 1.7] *= np.array((.93, .915, .91), np.float32); a[u < .9] *= np.array((.93, .92, .925), np.float32)
    s_ = (np.abs(sb + .30 * n1 + .22 * n2 - 3.2) < .07) & (sb > 0) & (n3 > -.7); a[s_] = a[s_] * .62 + np.array((112, 92, 62), np.float32) * .38                                                       # vệt rong khô ngấn triều
    s_ = (np.abs(u - 1.72) < .045) & (n3 > -.3) & (sv > 2); a[s_] = a[s_] * .4 + 255 * .6
    # cát nhuốm đen quanh lạch
    dm = np.clip((dn - .10) / .40, 0, 1) * (sd > -.4); q_ = np.round(np.clip(dm + (.10 * n1 + .10 * n2) * (dm > .03), 0, 1) * 5) / 5 * .74; a = a * (1 - q_[..., None]) + np.array((86, 58, 66), np.float32) * q_[..., None]
    # chân vách: bóng, sỏi, cỏ
    trong = va; a *= (1 - .34 * np.round(np.clip(np.exp(-trong / 1.7) + .06 * n1, 0, 1) * 5) / 5)[..., None]
    C = co(H_, W_).astype(np.float32) * np.array((.98, .96, .92), np.float32); s_ = (trong + .55 * n1 + .35 * n2 < 1.5) & (n0 > -.2); a[s_] = C[s_]; s_ = (trong + .55 * n1 + .35 * n2 < 1.8) & (n0 > -.2) & (n3 > 0); a[s_] = a[s_] * .6 + np.array((128, 128, 60), np.float32) * .4
    s_ = hat > .992; a[s_] *= .84; s_ = hat < .008; a[s_] = a[s_] * .7 + 255 * .3
    # vũng triều: viền ẩm, rêu
    s_ = (sv > 0) & (sv + .2 * n2 < .5); a[s_] *= np.array((.84, .86, .84), np.float32)
    im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); D = ImageDraw.Draw(im); moc('nen: mau'); px = lambda x, z: ((x + W0 / 2) / U, (z + D0 / 2) / U); gg = np.random.default_rng(8)
    VS_ = Image.open(AI6 + 'vo_so.png').convert('RGBA'); VSO, SAO = (lambda q: q.crop(q.getbbox()))(VS_.crop((0, 0, 24, 48))), (lambda q: q.crop(q.getbbox()))(VS_.crop((25, 0, 64, 48))); SAO2 = MAU[5]
    dem = 0
    while dem < 1500:                                                                      # sỏi, vụn vỏ sò, mẩu rong dạt: dày quanh ngấn triều, thưa ở giữa bãi
        x, z = gg.uniform(-73, 73), gg.uniform(-28, 57); s = sd_(x, z)
        if s < .5 or gg.random() > (.95 if 2 < s < 4.6 else .22) or float(tra(den_, x, z)[0]) > .2: continue
        vtr = np.interp(x, [p[0] for p in VA], [p[1] for p in VA])
        if z < vtr + .5: continue
        dem += 1; X_, Y_ = px(x, z); t = gg.random()
        if t < .42: w = int(gg.integers(3, 7)); D.ellipse([X_, Y_ + 1, X_ + w, Y_ + w * .7 + 1], fill=(178, 142, 100)); D.ellipse([X_, Y_, X_ + w - 1, Y_ + w * .6], fill=((168, 156, 142), (196, 184, 166), (146, 138, 134))[int(gg.integers(3))]); D.line([X_ + 1, Y_, X_ + w * .5, Y_], fill=(224, 214, 198))
        elif t < .80: c_ = ((255, 246, 232), (248, 210, 190), (236, 176, 160))[int(gg.integers(3))]; D.rectangle([X_, Y_ + 1, X_ + 3, Y_ + 2], fill=(196, 152, 106)); D.rectangle([X_, Y_, X_ + int(gg.integers(1, 4)), Y_ + 1], fill=c_)
        else: go = gg.uniform(0, 6.28); L = gg.uniform(4, 11); D.line([X_, Y_, X_ + L * math.cos(go), Y_ + L * .6 * math.sin(go)], fill=((98, 104, 52), (122, 96, 58))[int(gg.integers(2))], width=1)
    for i, (x, z) in enumerate([(-15.6, 5.2), (-3.4, 24.6), (9.6, 23.2), (15.4, 10.6), (33.4, -6.4), (43.2, -12.4), (22.2, -1.4), (-9.6, 6.6), (-27.6, -5.4 - 4), (19.4, 7.2), (6.6, 34.0), (-2.8, 37.6), (49.6, -12.2), (11.6, 30.4), (-46.2, -14.2), (2.6, -13.6)]):      # vỏ sò, sao biển to rõ
        o, t = ((VSO, .62), (SAO, .66), (SAO2, .36))[i % 3]; X_, Y_ = px(x, z); D.ellipse([X_ - o.width * t * .45, Y_ - 5, X_ + o.width * t * .55, Y_ + 2], fill=(206, 164, 116)); dan(im, o, X_, Y_, o.width * t, o.height * t, i % 2 == 0)
    im.convert('RGB').save(OUT + 'nen_phu.png'); moc('nen')
_co = co(384, 384); _co[:] = _co * np.array((.98, 1.0, .86)); Image.fromarray(_co.clip(0, 255).astype(np.uint8)).save(OUT + 'co_dinh.png'); Image.new('RGBA', (8, 8), (0, 0, 0, 0)).save(OUT + 'nen.png')
if not (os.environ.get('GIU_NEN') and os.path.exists(OUT + 'nen_phu.png')): ve_nen(); ve_day_bien(); moc('day bien')
here = os.path.dirname(os.path.abspath(__file__)); chay = lambda t: exec(open(os.path.join(here, t), encoding='utf8').read(), globals())
if not os.environ.get('CHI_NEN'): chay('thuy_bai_san_ho_do.py'); chay('thuy_bai_san_ho_dat.py')
