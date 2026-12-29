"""Ban do Moc 04 - Thanh Lam thanh: Cho Thao Duoc (anh chot gen_ai/ban_do/moc/y_tuong/cho_thao_duoc_chot.png,
   bo cuc user duyet 20/12: gen_ai/ban_do/moc/cho_thao_duoc/ban_phac_bo_cuc.png). Do nghe chung: tools/moc_mai.py (keo theo moc_chung.py).
   py tools/moc_cho_thao_duoc.py <thu-muc-project>   ->  canh/moc/cho_thao_duoc/
   Bac: loi giua rung truc (cong Bac, khoa toi khi co Rung Truc Xanh), nha thuoc mai ngoc, hai co thu. Giua: san da lat de trong.
   Hai ben: bon sap mai la (moi phien la la mot tam rieng), gian phoi bo thuoc dung dua, dong go cam ban chang day thung.
   Nam: cong Nam -> Cong Chinh. Khong co quai."""
from moc_mai import *
import moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI4 = G + '/gen_ai/ban_do/moc/cho_thao_duoc/ai/'; a4 = lambda k: anh(k, AI4)
OUT = G + '/canh/moc/cho_thao_duoc/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/cho_thao_duoc/'
rng = np.random.default_rng(404); moc_chung.rng = rng
W0, D0 = 96., 88.; CAO = .6
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== bo cuc ========================
SAN = [(-3.4, -46), (3.4, -46), (3.6, -19), (5.6, -12), (19.4, -12), (19.6, -6), (24.6, -4.6), (29, -4.6), (29, 2), (27, 7), (27, 17), (9, 18.4), (5.4, 20), (5.4, 46), (-5.4, 46), (-5.4, 20), (-9, 18.4), (-27, 16.6), (-27, 5), (-24.6, 2), (-24.6, -8.6), (-9, -13), (-3.6, -19)]
CT = [(-21., -20.8, 1.5), (-10.2, -24.8, .66), (28.6, -20.2, 1.4)]                  # co thu: x, z, phong to
SAP = [('lo', -18., -3.2, 14, 1), ('nam', -20.4, 10.2, 14, 1), ('sam', 18.5, .4, -14, -1), ('hoa', 20.8, 13.0, -14, -1)]      # loai, x, z, goc, phia san (dau bo ngo)
NX, NZ = 12.5, -17.4                                                                # nha thuoc: tam
def loc(i, x, z): _, sx, sz, q, s = SAP[i]; a = math.radians(q); return (round(sx + x * s * math.cos(a) + z * math.sin(a), 2), round(sz - x * s * math.sin(a) + z * math.cos(a), 2))

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2
N = lambda s, chia=4: on(s, chia, (H_, W_))
def mat_na(q): im = Image.new('L', (W_, H_)); ImageDraw.Draw(im).polygon([px(*p) for p in q], fill=255); return np.array(im) > 0
san = co(H_, W_); CO_2 = co(H_, W_); MS = mat_na(SAN)
kd = np.where(MS, -nd.distance_transform_edt(MS), nd.distance_transform_edt(~MS)) * U + N(1.6) * .16 + N(5) * .14
DV = Image.open(AI4 + 'da_vuong.png').convert('RGB').resize((184, 184), Image.LANCZOS); DV = np.array(DV).astype(float); dl = lum(DV); med = np.median(dl); dl = dl / med
reu_ = (DV[..., 1] - np.maximum(DV[..., 0], DV[..., 2])) > 14                      # ke da co reu
f_ = np.where(dl < .72, .60 + .38 * np.clip((dl - .3) / .42, 0, 1), 1 + (dl - 1) * .42)
def o_da():                                                                       # xao tam: moi o 46 px lay ngau nhien mot trong 16 tam, lat guong, sang toi khac nhau
    o = np.ones((H_, W_)); r_ = np.zeros((H_, W_), bool); n = 46
    for i in range(0, H_, n):
        for j in range(0, W_, n):
            a, b = rng.integers(0, 4, 2); t, g = f_[a * n:a * n + n, b * n:b * n + n], reu_[a * n:a * n + n, b * n:b * n + n]
            if rng.random() < .5: t, g = t[:, ::-1], g[:, ::-1]
            if rng.random() < .5: t, g = t[::-1], g[::-1]
            h, w = min(n, H_ - i), min(n, W_ - j); o[i:i + h, j:j + w] = t[:h, :w] * rng.uniform(.93, 1.07); r_[i:i + h, j:j + w] = g[:h, :w]
    return o, r_
DS, RS = o_da(); DA_ = DS[..., None] * np.array([204., 186, 164]) * (1 + .05 * N(7) + .025 * N(2))[..., None]; DA_[RS] = DA_[RS] * .5 + np.array([70., 92, 40]) * .5
s_ = kd < 0; san[s_] = DA_[s_]; v_ = (kd >= 0) & (kd < .12); san[v_] *= .58; v_ = (kd < 0) & (kd > -.16); san[v_] *= .82
reu = (kd < 0) & (N(4) * .6 + N(1) * .35 - np.clip(-kd, 0, 2) * .95 > .42); san[reu] = san[reu] * .32 + CO_2[reu] * .66
dom = (kd < -1.2) & (dl[yy % 184, xx % 184] < .9) & (N(3) * .7 + N(.8) * .5 > 1.5); san[dom] = san[dom] * .45 + CO_2[dom] * .5             # co moc ke giua san
# --- dat toi goc cay, rung truc ---
q = np.maximum.reduce([np.exp(-(((XX - x) / (6.4 * t)) ** 2 + ((ZZ - z - 1.4) / (5.2 * t)) ** 2)) * 1.25 for x, z, t in CT] + [np.exp(-((XX - 25.4) / 5) ** 2 - ((ZZ + 9.6) / 3.4) ** 2) * 1.2] + [np.clip(1.15 - np.abs(np.abs(XX) - 8) / 4.6, 0, 1) * np.clip((-19 - ZZ) / 3, 0, 1)]) + N(4) * .17 + N(1.2) * .13
DAT = np.array((124., 96, 60)) * (1 + .07 * N(3) + .06 * N(.8))[..., None]; s_ = (q > .78) & (kd > .05); san[s_] = san[s_] * .32 + DAT[s_] * .68
# --- bong la: bac dam nhat, nang xuyen tan ---
gan = np.clip((-12 - ZZ) / 14, 0, .8)
for x, z, r in ((-21, -14, 13.), (28, -14, 12.), (-12, -17, 7.), (-27, 6, 6.), (27, 10, 6.)): gan = np.maximum(gan, np.exp(-((XX - x) / r) ** 2 - ((ZZ - z - 4.0) / (r * .8)) ** 2))
gan = np.maximum(gan, np.clip((np.abs(XX) - 25) / 8, 0, .85)); gan = np.maximum(gan, np.clip((ZZ - 24) / 8, 0, .6)); gan = np.maximum(gan, np.exp(-((XX + 6) / 6.5) ** 2 - ((ZZ + 5.0) / 4.2) ** 2) * .74); gan = np.maximum(gan, np.exp(-((XX - 6) / 6) ** 2 - ((ZZ - 12) / 3.6) ** 2) * .62); gan = np.maximum(gan, np.exp(-((XX + 9) / 4) ** 2 - ((ZZ - 6) / 3) ** 2) * .6)
BONG = np.ones((H_, W_)); q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 + gan * 1.5 - 1.1
for nguong, he in ((0, .80), (.5, .86)): BONG[q > nguong] *= he
san *= BONG[..., None] * np.array([.98, 1, 1.03]); nang = (q < -.5) & (gan > .12); san[nang] *= np.array([1.07, 1.05, .98])
# --- vet toi chan vat ---
VC = np.zeros((H_, W_), bool)
for x, z, t in CT: VC |= (((XX - x) / (4.2 * t)) ** 2 + ((ZZ - z) / (3.4 * t)) ** 2) < 1
VC |= (XX > NX - 6.8) & (XX < NX + 6.8) & (ZZ > -23) & (ZZ < -10.3)
for i in range(4):
    a = math.radians(SAP[i][3]); dx, dz = XX - SAP[i][1], ZZ - SAP[i][2]; lx, lz = dx * math.cos(a) - dz * math.sin(a), dx * math.sin(a) + dz * math.cos(a); VC |= (np.abs(lx) < 4.1) & (lz > -3.0) & (lz < 3.7)
san *= (1 - .42 * np.exp(-nd.distance_transform_edt(~VC) * U / .75))[..., None]
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
def rai(n, f, ds=None):
    for _ in range(n):
        x, z = f(); X, Y = px(x, z)
        if not (4 < X < W_ - 12 and 4 < Y < H_ - 12): continue
        l = (ds or KL)[rng.integers(len(ds or KL))]; bg = Image.new('RGBA', l.size, (30, 34, 20, 0)); bg.putalpha(l.getchannel('A').point(lambda v: v * 90 // 255)); nen.paste(Image.alpha_composite(nen.crop((X + 1, Y + 1, X + 1 + l.width, Y + 1 + l.height)), bg), (X + 1, Y + 1)); nen.paste(l, (X, Y), l)
XANH = [toi(l, (.62, 1.06, .7)) for l in KL]
rai(170, lambda: (rng.uniform(-26, 26), rng.uniform(-14, 26)), XANH); rai(150, lambda: (rng.uniform(-26, 26), rng.uniform(-14, 26))); rai(150, lambda: (rng.normal(0, 3.4), rng.uniform(-38, -14)), XANH); rai(120, lambda: (-18 + rng.normal(0, 6), -11 + rng.normal(0, 3))); rai(90, lambda: (25 + rng.normal(0, 4), -6 + rng.normal(0, 3)))
nen.save(OUT + 'nen.png'); Image.fromarray(co(384, 384).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); la_rung(OUT + 'la_rung.png')

# ======================== chat lieu rieng ========================
def tach(im):                                                                     # tach cac vat xep hang ngang trong mot anh
    a = np.array(im.convert('RGBA')); c_ = (a[..., 3] > 100).any(0).astype(int); e = np.flatnonzero(np.diff(np.concatenate(([0], c_, [0])))); o = []
    for x0, x1 in zip(e[::2], e[1::2]):
        if x1 - x0 > 8: b = im.crop((int(x0), 0, int(x1), im.height)); o.append(b.crop(b.getbbox()))
    return o
BO = tach(a4('bo_thuoc')); LO = tach(a4('lo_thuoc')); NAM = [a4('nam_huong')] + tach(a4('gio_nam'))[1:]; QUA = tach(a4('gio_qua')); MAM = tach(a4('mam_cu')); THUNG = tach(a4('thung')); NIA = tach(a4('nia')); print('tach', len(BO), len(LO), len(NAM), len(QUA), len(MAM), len(THUNG), len(NIA))
assert (len(BO), len(LO), len(QUA), len(MAM), len(THUNG), len(NIA)) == (7, 5, 3, 3, 2, 2)
COI, CHUM, HOP = a4('coi_gia'), a4('chum'), tho('hop_den', AI4); NAU_ = [toi(g, (.92, .90, .92)) for g in NAM[1:]]; NAM = [NAM[0]] + NAU_
BO_S = [BO[0], BO[2], BO[6], BO[1], BO[2], BO[5], BO[0], BO[3], BO[4], BO[6]]
KB = a4('khan_ban'); KHAN = toi(KB.crop((10, 19, 77, 42)), (1.28, 1.3, 1.15), .12); KHAN_T = toi(KB.crop((14, 4, 70, 18)), (.82, .84, .84), .12)
GO_S2 = toi(GO_S, (1.34, 1.5, 1.42), .28); GO_X2 = toi(GO_X, (1.3, 1.46, 1.36), .28); GTR = lat2(toi(GO_X, (1.5, 1.72, 1.56), .3), 512, 256); GTD = lat2(toi(GO_X, (1.12, 1.2, 1.14), .25), 512, 256); BAN = toi(VAN_S, (1.2, 1.22, 1.04), .05); BAN_M = toi(VAN_N, (1.16, 1.2, 1.1), .05)
_t = a4('day_thung'); THUNG_D = lat2(toi(_t.crop((4, 0, _t.width - 4, _t.height)), (1.0, .95, .82)), 512, 64); THUNG_N = THUNG_D.crop((0, 0, 40, 9))
VO_GO = toi(VO_N, (1.34, 1.06, .9), .3); DAU = a4('dau_go')
# --- tung phien la cat tu anh mai la ---
_m = np.array(Image.open(AI4 + 'mai_la.png').convert('RGB')).astype(int); PL = []
for y0, y1 in ((28, 75), (98, 154), (146, 208)):
    for i in range(6):
        b = _m[y0:y1, round(i * 42.6):round(i * 42.6) + 43]; R, G_, B = b[..., 0], b[..., 1], b[..., 2]; k_ = ((G_ > R + 6) & (G_ > 52)) | ((R > 150) & (G_ > 140) & (B < 110)); lb, n_ = nd.label(k_); k_ = lb == np.bincount(lb.ravel())[1:].argmax() + 1; k_ = nd.binary_fill_holes(nd.binary_closing(np.pad(k_, 3), iterations=2))[3:-3, 3:-3]
        im = Image.fromarray(np.dstack([b, k_ * 255]).astype(np.uint8)); PL.append(im.crop(im.getbbox()))
PL = [toi(p, k_) for p in PL for k_ in ((.9, .9, .86), (.68, .82, .9), (1.04, 1.0, .8))]; print('phien la', len(PL), PL[0].size)
def phien(m, P0, huong, dai, rong, im, vong_=.22, rx=0.):
    """mot phien la cong: cuong o P0, chay theo 'huong' (vec to 3D), ru xuong o ngon; mat la luon ngua len"""
    P0, d = np.array(P0, float), np.array(huong, float); d /= np.linalg.norm(d); up = np.array((0, 1., 0)); s = np.cross(up, d); s /= np.linalg.norm(s); n = np.cross(d, s); s = s * math.cos(rx) + n * math.sin(rx); n = np.cross(d, s); W, H = im.size; P = np.zeros((5, 4, 3)); uv = np.zeros((5, 4, 2)); ax, ay = m.at.patch(im)
    for i, t in enumerate(np.linspace(0, 1, 5)):
        for j, u in enumerate(np.linspace(-1, 1, 4)): P[i, j] = P0 + d * dai * t + s * rong / 2 * u - up * vong_ * dai * t ** 2.2 - n * rong * .16 * u * u; uv[i, j] = ((u + 1) / 2 * W, t * H)
    luoi(m, P[:, ::-1], im, uv[:, ::-1])
LOT = toi(Image.open(AI4 + 'mai_la.png').convert('RGBA').crop((4, 104, 252, 150)), (.62, .74, .62))       # lop la lot toi duoi phien la, khong ho go
def mai_la(m, xa, xb, yn, zn, yt, zt, ys, zs, r_, la=.16):
    """mai la hai doc: noc (yn, zn), diem truoc (yt, zt), diem sau (ys, zs)"""
    i0 = len(m.v)
    for (ye, ze), hang in (((ys, zs), 3), ((yt, zt), 4)):
        d = np.array((0, ye - yn, ze - zn)); L = np.linalg.norm(d); _qa(m, lat2(LOT, (xb - xa) / U, L / U), *((xa + .2, ye - .06, ze), (xb - .2, ye - .06, ze), (xb - .2, yn - .06, zn), (xa + .2, yn - .06, zn))[::1 if ze > zn else 1], (0, 1, 0))
        for h in range(hang - 1, -1, -1):                                         # xep tu diem len noc, hang tren de len hang duoi
            t = h / hang; n = max(4, round((xb - xa) / .98))
            for i in range(n + 1):
                x = xa + (xb - xa) * (i + (.5 if h % 2 else 0) * (i < n)) / n + r_.uniform(-.1, .1); P0 = np.array((x, yn + d[1] * t + .03 + .03 * (hang - h), zn + d[2] * t)); cuoi = h == hang - 1
                phien(m, P0, d / L + np.array((r_.uniform(-.2, .2), 0, 0)), r_.uniform(1.3, 1.5) * (1 if hang == 4 else 1.08), r_.uniform(1.3, 1.5), PL[r_.integers(len(PL))], (.2 if cuoi else .08), r_.uniform(-.14, .14))
    for i in range(round((xb - xa) / .8)):                                        # phien la vat ngang noc
        x = xa + (i + .5) * .8; sd = 1 if i % 2 else -1; phien(m, (x, yn + .16, zn - .12 * sd), (r_.uniform(-.25, .25), -.3, sd), 1.15, 1.2, PL[r_.integers(len(PL))], .22)
    for sx, x in ((-1, xa), (1, xb)):                                             # la ru hai dau hoi
        for t in (.2, .52, .85):
            for (ye, ze) in ((ys, zs), (yt, zt)): phien(m, (x - sx * .45, yn + (ye - yn) * t + .1, zn + (ze - zn) * t), (sx, -.3, (ze - zn) * .12), r_.uniform(.85, 1.05), 1.0, PL[r_.integers(len(PL))], .25)
    vai_rung(m, i0, lambda p: la * max(.15, min(1, (yn - p[1]) / (yn - yt))), 0)

# ======================== vat nho ========================
def coc(m, x, z, y0, y1, r=.15, tex=None, lx=.03, lz=0.): ong(m, [(x, y0, z), (x + lx / 2, (y0 + y1) / 2, z + lz / 2), (x + lx, y1, z + lz)], [r, r * .97, r * .92], tex or GTR, 7, int(abs(x * 31 + z * 17)) % 60); xx_, zz_ = x + lx, z + lz; hop6(m, xx_ - r * .6, xx_ + r * .6, y1 - .04, y1 + .015, zz_ + r * .6, zz_ - r * .6, GO_X)
def xa_(m, A, B, r=.12, tex=None): ong(m, [A, tuple((np.array(A) + np.array(B)) / 2 - np.array((0, .03, 0))), B], [r, r, r], tex or GTR, 7, int(abs(A[0] * 23 + A[2] * 11)) % 60)
def buoc(m, x, y, z, r=.2): hop6(m, x - r, x + r, y - .13, y + .13, z + r, z - r, THUNG_N)                                # moi buoc day thung
def vat(m, im, x, y, z, tl, R=10, st=4, q=0.): i0 = len(m.v); phong_m(m, im, R, st); m.v[i0:] = [np.asarray(p) * tl for p in m.v[i0:]]; xoay_m(m, q, x, z, i0); m.v[i0:] = [np.array((p[0], p[1] + y, p[2])) for p in m.v[i0:]]
def bo(m, im, x, y, z, tl=.6, g=.14): i0 = len(m.v); h = im.height * U * DOC * tl; dun_khoi(m, im, .2, x, y - h, z + .1, tl, sau=True); vai_rung(m, i0, lambda p: g * max(0, min(1, (y - p[1]) / h)))
def dia(m, im, x, y, z, r, ng=.3, n=14):
    """nia tre tron nghieng ve phia nguoi xem, co vanh day"""
    c_, s_ = math.cos(ng), math.sin(ng); f = lambda u, v, w: np.array((x + u * r, y - v * r * s_ + w * c_ + r * s_, z + v * r * c_ + w * s_)); _qa(m, im, f(-1, 1, .1), f(1, 1, .1), f(1, -1, .1), f(-1, -1, .1), (0, c_, s_)); v_ = toi(im.crop((im.width // 2 - 6, im.height - 6, im.width // 2 + 6, im.height - 1)), (.8, .78, .78)); e = np.linspace(0, 2 * math.pi, n + 1)
    for a, b in zip(e, e[1:]): A, B = (math.cos(b) * .97, math.sin(b) * .97), (math.cos(a) * .97, math.sin(a) * .97); _qa(m, v_, f(*A, -.12), f(*B, -.12), f(*B, .12), f(*A, .12), (math.cos((a + b) / 2), .1, math.sin((a + b) / 2)))
def ban(m, x0, x1, z0, z1, h, khan=None):                                        # ban go: mat day, bon chan, van lung, khan phu
    for x in (x0 + .2, x1 - .2):
        for z in (z0 + .2, z1 - .2): hop6(m, x - .12, x + .12, 0, h, z + .12, z - .12, GO_S2)
    hop6(m, x0, x1, h - .04, h + .13, z1, z0, GO_X, BAN); hop6(m, x0 + .14, x1 - .14, h - .34, h - .04, z1 - .1, z0 + .1, GO_X); hop6(m, x0 + .2, x1 - .2, .12, h - .3, z1 - .24, z1 - .32, BAN_M); hop6(m, x0 + .2, x1 - .2, .28, .38, z1 - .1, z0 + .1, GO_T, VAN_D)
    if khan: a, b = khan; i0 = len(m.v); w = (b - a) / U; t = KHAN.resize((round(w), round(h * .72 * .839 / U)), 0); hop6(m, a, b, h + .13, h + .17, z1 + .06, z0 + .25, KHAN_T, KHAN_T.resize((round(w), round((z1 - z0) / U)), 0)); _qa(m, t, (a, h * .28 + .13, z1 + .1), (b, h * .28 + .13, z1 + .1), (b, h + .16, z1 + .06), (a, h + .16, z1 + .06), (0, 0, 1)); vai_rung(m, i0, lambda p: .1 * max(0, h - p[1]))
def den_hop(m, x, y, z, k=1., chop=True):
    """dau den go: than hop bon mat cua so sang, mai chop cong bon phia"""
    w = .36 * k; S_ = HOP.crop((23, 27, 41, 47)); hop6(m, x - w - .12 * k, x + w + .12 * k, y, y + .12 * k, z + w + .12 * k, z - w - .12 * k, GO_X); hop6(m, x - w, x + w, y + .12 * k, y + .98 * k, z + w, z - w, S_.resize((max(2, round(2 * w / U)), max(2, round(.86 * k * .839 / U))), 0), GO_X)
    for a in (-1, 1):
        for b in (-1, 1): hop6(m, x + a * w - .05, x + a * w + .05, y + .12 * k, y + .98 * k, z + b * w + .05, z + b * w - .05, GO_S2)
    Y = y + .98 * k; rm = w + .26 * k; nb = 5; S = np.linspace(0, 1, nb); T = toi(NGT.crop((0, 0, 60, 30)), (1.0, .62, .62), .35)
    for g in range(4):
        P = np.zeros((nb, 5, 3)); uv = np.zeros((nb, 5, 2))
        for i, s in enumerate(S):
            rr = rm * (1 - s) ** 1.0 + .05 * k
            for j, u in enumerate(np.linspace(-1, 1, 5)): a = math.radians(90 * g); vx, vz = u * rr, rr; P[i, j] = (x + vx * math.cos(a) + vz * math.sin(a), Y + .62 * k * (s * .55 + s * s * .45) + .2 * k * u * u * u * u * (1 - s) ** 2, z - vx * math.sin(a) + vz * math.cos(a)); uv[i, j] = ((u * rr / rm + 1) * 29, 29 - s * 28)
        luoi(m, P, T, uv)
    hop6(m, x - .08 * k, x + .08 * k, Y + .58 * k, Y + .86 * k, z + .08 * k, z - .08 * k, GO_X)

# ======================== bon sap mai la ========================
def sap_la(k, loai, s, seed):
    """goc o tam sap, mat truoc +z. s = phia nhin ra san: mai la lop kin ca sap, mong, khong chua nua nao trong"""
    m = M(at); r_ = np.random.default_rng(seed); w = 4.0; X = lambda a, b: tuple(sorted((a * s, b * s)))
    for x in (-w, .9, w):
        for z, h in ((1.7, 4.5), (-2.7, 4.3)): hh = h + .26; coc(m, x * s, z, 0, hh, .15); hop6(m, x * s - .27, x * s + .27, 0, .16, z + .27, z - .27, DA_S); buoc(m, x * s + .02, h - .1, z)
    for z, h in ((1.7, 4.4), (-2.7, 4.2)): xa_(m, (-(w + .5), h, z + .16), (w + .5, h, z + .16), .12); xa_(m, (-(w + .3), h - 1.75 if z < 0 else h - .02, z - .14), (w + .3, h - 1.75 if z < 0 else h - .02, z - .14), .09)
    for x in (-w, .9, w): xa_(m, (x * s, 4.2, 2.2), (x * s + .02, 4.05, -3.1), .1)
    for x in (-w, .9, w): coc(m, x * s, -.7, 3.9, 6.05, .13)
    xa_(m, (-w - .85, 6.22, -.7), (w + .85, 6.22, -.7), .12); [buoc(m, x * s, 6.2, -.7, .17) for x in (-w, 0, w)]
    for sx in (-1, 1): xa_(m, (sx * w, 4.3, 1.8), (sx * w + .02, 5.95, -.6), .09)
    mai_la(m, -w - .5, w + .5, 6.0, -.7, 4.95, 2.0, 4.6, -3.05, r_)
    for i, x in enumerate(np.linspace(1.35, w - .35, 4)): bo(m, BO_S[(i + seed) % 10], x * s, 4.3, 1.72, .68)       # hang treo truoc, phan bo ngo
    for i, x in enumerate(np.linspace(1.2, w - .2, 5)): bo(m, BO_S[(i * 3 + seed + 1) % 10], x * s, 4.1, -2.6, .72)
    for i, x in enumerate((-3.5, -2.7)): bo(m, BO_S[(i * 2 + seed + 4) % 10], x * s, 4.25, 1.74, .6)
    xa_(m, (-w * s, 2.0, -2.7), (w * s, 2.02, -2.7), .07); hop6(m, -w + .1, w - .1, 0, 1.9, -2.78, -2.86, BAN_M); hop6(m, -w + .2, w - .2, 1.05, 1.15, -2.0, -2.76, GO_X, BAN)           # vach lung thap + ke
    for i, x in enumerate(np.linspace(-3.2, 3.2, 6)): vat(m, (LO[(i + seed) % 5], CHUM)[i % 3 == 1], x, 1.15, -2.3, .38 if i % 3 != 1 else .36, 6, 4)
    for i, x in enumerate((-3.1, -1.9)): vat(m, THUNG[(i + seed) % 2], x * s, 0, -1.2, .58, 8, 4)
    z0, z1, h = 2.5, 3.85, 1.12
    if loai == 'lo':
        ban(m, -w + .1, w + .1, z0, z1, h, (-1.3, 1.5)); [vat(m, LO[i], (-1.75, -1.2, -.65, 1.6, 2.1)[i], h + .17, 3.3, .54, 7, 3) for i in range(5)]; vat(m, COI, -2.6 * s, h + .13, 3.25, .5, 9, 4); vat(m, NAM[0], -3.4 * s, h + .13, 3.1, .42, 9, 4); vat(m, THUNG[0], 2.8 * s, h + .13, 3.15, .34, 8, 4); vat(m, LO[1], 3.5 * s, h + .13, 3.4, .5, 7, 4); vat(m, LO[0], 3.3 * s, h + .13, 2.95, .5, 7, 4)
        dat = [(QUA[1], 4.9, 3.2, .6), (THUNG[1], -2.4, 4.5, .6), (NAM[1], 5.0, 1.7, .56)]
    elif loai == 'nam':
        ban(m, -w + .1, w + .1, z0, z1, h + .1, (.75, 2.45)); [vat(m, NAM[i], (-3.3 + i * 1.42) * s, h + .23, 3.2, .52, 11, 4) for i in range(3)]; vat(m, MAM[2], 3.05 * s, h + .23, 3.4, .42, 8, 4); hop6(m, *X(3.45, 4.05), h + .23, h + .6, 3.1, 2.6, BAN_M, BAN); vat(m, QUA[2], 3.75 * s, h + .6, 2.85, .36, 8, 4)
        dat = [(QUA[1], -.5, 4.7, .66), (QUA[0], 5.0, 2.9, .64), (NAM[2], 5.1, 1.2, .6), (THUNG[0], -2.9, 4.6, .6)]
    elif loai == 'sam':
        ban(m, -w + .1, w + .1, z0, z1, h, (-2.45, -.75)); [vat(m, LO[i], (.2 - j * .52) * s, h + .17, 3.3, .52, 7, 3) for j, i in enumerate((0, 2, 1))]; vat(m, MAM[0], -2.0 * s, h + .13, 3.2, .58, 8, 4); vat(m, QUA[0], -3.4 * s, h + .13, 3.15, .48, 9, 4); vat(m, MAM[2], 3.3 * s, h + .13, 3.2, .54, 8, 4)
        dat = [(QUA[2], 5.0, 3.1, .68), (NAM[0], 5.1, 1.5, .58), (QUA[2], -1.4, 4.7, .62), (THUNG[1], -2.9, 4.6, .6)]
    else:
        ban(m, -w + .1, w + .1, z0, z1, h, (-3.4, -1.2)); vat(m, MAM[0], 3.15 * s, h + .13, 3.25, .62, 8, 4); vat(m, MAM[1], .1 * s, h + .13, 3.3, .6, 8, 4); vat(m, MAM[1], -1.4 * s, h + .13, 3.25, .52, 8, 4); vat(m, CHUM, -2.4 * s, h + .17, 3.1, .5, 9, 4)
        for i, x in enumerate((-3.6, -3.1)): vat(m, LO[(i * 2) % 5], x * s, h + .17, 3.3, .56, 7, 4)
        dat = [(QUA[2], 4.9, 3.3, .66), (THUNG[0], -1.6, 4.6, .6), (NAM[2], 4.9, 1.6, .56)]
    for im, x, z, tl in dat: vat(m, im, x * s, 0, z, tl, 12, 4)
    z_b = {'lo': .4, 'nam': 1.6, 'sam': 1.6, 'hoa': 1.65}[loai]; hop6(m, *X(z_b - .85, z_b + .85), 0, .3, 2.42, 1.4, GO_X, BAN)                                # buc go cho nguoi ban, nhin qua duoc mat ban
    den_treo(m, (1.32 if loai == 'lo' else .42) * s, 4.1, 2.1, .44, .16, .12, DG_)
    MH[k] = m
for i, (loai, _, _, _, s) in enumerate(SAP): sap_la('sap_' + loai, loai, s, 11 + i)

# ======================== gian phoi, dong go, ban gia thuoc ========================
def gian_phoi(k, L, h, seed):
    m = M(at)
    for x in (-L / 2, 0, L / 2): coc(m, x, 0, 0, h + .35, .14); hop6(m, x - .25, x + .25, 0, .15, .25, -.25, DA_S); buoc(m, x + .02, h, 0); thanh(m, (x, .1, -.9), (x, h * .62, -.05), .12, .12, GO_X)
    xa_(m, (-L / 2 - .5, h, .1), (L / 2 + .5, h, .1), .12); xa_(m, (-L / 2 - .3, h * .5, .02), (L / 2 + .3, h * .5, .02), .08); n = round(L / .82)
    for i in range(n):
        x = -L / 2 + (i + .5) * L / n
        if min(abs(x), abs(abs(x) - L / 2)) > .22: bo(m, BO_S[(i * 7 + seed) % 10], x, h - .05, .16, .8)
    MH[k] = m
gian_phoi('gian_cao', 9.6, 4.3, 0); gian_phoi('gian_thap', 8.4, 3.2, 3)
m = M(at); LR, LL = .68, 6.6                                                       # dong go tron: 4-3-2-1
for h in range(4):
    for i in range(4 - h):
        z = (i - (3 - h) / 2) * LR * 2.02; y = LR + h * LR * 1.76; du = [0, .25, -.2, .12, -.1, .3, -.28, .1, .18, 0][(h * 3 + i) % 10]; ong(m, [(-LL / 2 + du, y, z), (0, y + .02, z + .02), (LL / 2 + du * .5, y, z)], [LR, LR * .98, LR * .94], VO_GO, 12, 30 * i + 17 * h, 1.)
        for sd, x in ((-1, -LL / 2 + du - .01), (1, LL / 2 + du * .5 + .01)): r = LR * 1.04; a, b = (z - r, z + r) if sd < 0 else (z + r, z - r); _qa(m, DAU, (x, y - r, a), (x, y - r, b), (x, y + r, b), (x, y + r, a), (sd, .3, .4))
for x in (-2.2, 2.2): [hop6(m, x - .2, x + .2, 0, .9, s * 3.1 + .16, s * 3.1 - .16, GO_S2) for s in (-1, 1)]
MH['dong_go'] = m
m = M(at); RA, RB = -5.6, 5.6                                                     # hai tru + day thung vong
for x in (RA, 0, RB): coc(m, x, 0, 0, 1.75, .24, GTD); hop6(m, x - .3, x + .3, 1.2, 1.46, .3, -.3, THUNG_N); hop6(m, x - .38, x + .38, 0, .2, .38, -.38, DA_S)
for a, b in ((RA, 0), (0, RB)): t = np.linspace(0, 1, 11); ong(m, np.stack([a + (b - a) * t, 1.34 - .46 * 4 * t * (1 - t), .12 * np.sin(t * 3)], -1), [.1] * 11, THUNG_D, 7)
MH['day_chan'] = m
m = M(at); ban(m, -2.0, 2.0, -.8, .8, 1.02); vat(m, COI, -.9, 1.15, .2, .58, 10, 4); vat(m, MAM[2], .5, 1.15, .1, .56, 8, 4); vat(m, LO[1], 1.4, 1.15, .3, .5, 7, 4); vat(m, NAM[0], 2.6, 0, .3, .52, 11, 4); MH['ban_gia'] = m
m = M(at)                                                                         # nia phoi tren chan ba coc
for x, z, im, r in ((-.95, 0, NIA[0], 1.0), (1.15, .3, NIA[1], 1.0)):
    for a in (90, 210, 330): c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); thanh(m, (x + c_ * .62, 0, z + s_ * .5), (x - c_ * .2, 1.0, z - s_ * .16), .1, .1, GO_X)
    dia(m, im, x, .78, z, r)
MH['nia_phoi'] = m
m = M(at); hop6(m, -.5, .5, 0, .3, .5, -.5, DA_G, DA_S); hop6(m, -.36, .36, .3, .5, .36, -.36, DA_S); hop6(m, -.17, .17, .5, 1.7, .17, -.17, GO_S2); hop6(m, -.24, .24, 1.56, 1.7, .24, -.24, GO_X); den_hop(m, 0, 1.7, 0, 1.12); MH['tru_den'] = m

# ======================== nha thuoc mai ngoc ========================
m = M(at); x0, x1, z0, z1 = NX - 6.1, NX + 6.1, -14.1, -22.0; YE = CAO + 5.5
hop6(m, x0 - .5, x1 + .5, 0, CAO, -11.2, z1 - .4, DA_G, DA_S); hop6(m, x0 - .62, x1 + .62, CAO - .16, CAO + .01, -11.08, z1 - .5, DA_S, toi(DA_K, (1.16, 1.14, 1.14), .25)); i0 = len(m.v); cau_thang(m, 7.8, CAO, 1.1, toi(DA_K, (1.16, 1.14, 1.14), .25), toi(DA_G, (.84, .82, .84)), DA_G, DA_S, w_ma=.34, h_ma=.16, h_bac=.3); xoay_m(m, 0, NX, -10.1, i0)
hop6(m, x0, x1, CAO, CAO + .12, z0, z1, GO_X, VAN_S)
for x in (-5.9, -3.2, 3.2, 5.9): cot(m, NX + x, z0, CAO, YE - .1, .21)
for x in (-5.9, 5.9): cot(m, NX + x, -12.0, CAO, YE - .2, .17); hop6(m, NX + x - .1, NX + x + .1, YE - .7, YE - .44, -11.9, z0, GO_X)
hop6(m, x0 - .2, x1 + .2, YE - .56, YE - .1, z0 + .18, z0 - .18, GO_X); hop6(m, x0 - .2, x1 + .2, YE - .7, YE - .56, z0 + .22, z0 - .1, DONG); hop6(m, x0, x1, YE - .6, YE - .3, -11.88, -12.12, GO_X)
for s in (-1, 1):                                                                 # hai gian ben: chan van + song cua go, chau sau toi
    a, b = sorted((NX + s * 3.35, NX + s * 5.75)); hop6(m, a, b, CAO, CAO + 1.25, z0 + .08, z0 - .12, VAN_D, GO_X); hop6(m, a, b, CAO + 1.25, CAO + 1.39, z0 + .16, z0 - .16, GO_X); _qa(m, CSN.resize((round(2.4 / U), round(2.3 * .839 / U)), 0), (a, CAO + 1.4, z0 - .05), (b, CAO + 1.4, z0 - .05), (b, CAO + 3.7, z0 - .05), (a, CAO + 3.7, z0 - .05), (0, 0, 1)); hop6(m, a, b, CAO + 3.7, YE - .5, z0 + .05, z0 - .12, VAN_N); hop6(m, a, b, CAO + 3.66, CAO + 3.8, z0 + .14, z0 - .1, GO_X)
    hop6(m, NX + s * 6.0 - .1, NX + s * 6.0 + .1, CAO, YE, z0, z1, VAN_N); [hop6(m, NX + s * 6.0 - .2, NX + s * 6.0 + .2, CAO, YE, z + .16, z - .16, GO_S) for z in (-17.6, -21.8)]; hop6(m, NX + s * 6.0 - .16, NX + s * 6.0 + .16, CAO + 2.0, CAO + 2.2, z0, z1, GO_X)
    thanh(m, (NX + s * 3.0, YE - 1.6, z0), (NX + s * 1.9, YE - .62, z0), .14, .18, GO_X); bo(m, BO_S[2 + s], NX + s * 4.0, YE - .6, -11.85, .7); bo(m, BO_S[5 + s], NX + s * 4.8, YE - .6, -11.85, .7); bo(m, BO_S[7 + s], NX + s * 3.3, YE - .6, -11.85, .66)
    den_treo(m, NX + s * 2.3, YE - .6, -11.9, .5, .25, .12, DG_)
hop6(m, x0, x1, CAO, YE, z1 + .1, z1 - .1, VAN_N); KE = a4('ke_thuoc'); kt = 5.9 / (KE.width * U); hop6(m, NX - 3.3, NX + 3.3, CAO, YE, -16.5, -16.7, VAN_N); dun_khoi(m, KE, .3, NX, CAO + .14, -16.2, kt)
for s in (-1, 1): hop6(m, NX + s * 3.3 - .1, NX + s * 3.3 + .1, CAO, YE, z0, -16.6, VAN_N)
hop6(m, NX - 3.0, NX + 3.0, CAO, CAO + 1.05, z0 + .25, z0 - .45, VAN_D, GO_X); hop6(m, NX - 3.12, NX + 3.12, CAO + 1.05, CAO + 1.2, z0 + .4, z0 - .55, GO_X, BAN); tl_ = 2.8 / (CHAM.width * U); [dun_khoi(m, CHAM, .08, NX + s * 1.46, CAO + .2, z0 + .34, tl_) for s in (-1, 1)]      # quay
for i, x in enumerate((-2.6, -2.1, -1.6, 1.2, 1.7, 2.2, 2.65)): vat(m, LO[(i * 2) % 5] if i != 3 else COI, NX + x, CAO + 1.2, z0 + .02, .5, 7, 4)
tl_ = 5.0 / (CHAM.width * U); dun_khoi(m, CHAM, .14, NX, YE - 1.22, z0 + .2, tl_)
vat(m, CHUM, NX - 5.1, CAO, -12.6, .92, 13, 4); vat(m, anh('chau_hoa'), NX + 5.0, CAO, -12.5, .78, 11, 4); vat(m, THUNG[0], NX - 3.9, CAO, -13.4, .6, 9, 4); vat(m, NAM[0], NX + 3.9, CAO, -13.3, .56, 10, 4)
MH['nha_thuoc'] = m
m = M(at); YN = mai_lon(m, NX - 8.1, NX + 8.1, -17.2, 5.6, YE + .1, 3.7, (3.2, 3.2), 1.15, kt=1.6); MH['mai_thuoc'] = m

# ======================== co thu, tan la ========================
than('ct_tay', 8, False, CT[0][2], [((-1.6, 2.4), (-3.2, 3.6), (-4.6, 5.2), .62), ((1.6, 2.6), (2.6, 4.4), (4.8, 5.2), .56)]); than('ct_nho', 5, False, CT[1][2]); than('ct_dong', 12, False, CT[2][2], [((-2.2, 1.8), (-4.0, 2.2), (-6.2, 3.0), .66), ((-1.6, 2.4), (-3.0, 3.8), (-4.0, 5.2), .58), ((-2.8, .4), (-4.6, -.4), (-6.4, .2), .5)])
tan('tan_tay', -1, 1.36); tan('tan_dong', 1, 1.3)
CLV = toi(CL, (1.0, 1.06, .84)); TLV = toi(TL, (1.22, 1.10, .86)); m = M(at)      # tan giua hai cay + tren cay nho
for i, (im, x, y, z, tl) in enumerate(((CLV, -10.4, 8.6, -22.6, .95), (TLV, -13.4, 9.8, -23.6, 1.0), (CL, -7.4, 9.4, -23.8, .85), (TLV, -9.6, 11.4, -25.0, 1.1), (CLV, -14.6, 12.4, -22.0, .95), (TL, -5.4, 11.8, -26.0, .9))): la_cum(m, im if i % 2 else ImageOps.mirror(im), x, y, z, 20, 7, tl)
MH['tan_nho'] = m
m = M(at)
for i, (im, x, y, z, tl) in enumerate(((CLV, 22.6, 10.8, -15.2, .8), (TLV, 33.2, 10.4, -15.4, .8), (CL, 26.4, 12.4, -15.0, .85), (CLV, -27.6, 11.0, -15.8, .85), (TLV, -14.6, 12.6, -15.8, .7), (CLV, -22.4, 13.2, -15.4, .85), (CL, -13.4, 14.4, -16.4, .8), (CLV, -8.6, 14.6, -15.2, .75), (TLV, -5.4, 6.6, -21.8, .42), (CLV, -4.6, 8.6, -25.4, .5))): la_cum(m, im if i % 2 else ImageOps.mirror(im), x, y, z, 20, 7, tl)
MH['tan_truoc'] = m

# ======================== rung truc ========================
CTR = tho('cum_tre', AI4); _c = CTR.crop((75, 96, 82, 156)); DOT = toi(_c, (1.18, 1.24, 1.0)); DOT2 = toi(_c, (.86, 1.0, .92))            # doan than co hai dot (cach 35 px)
NH = [cat(CTR, (0, 40, 36, 84)), cat(CTR, (110, 58, 142, 92))]; LT = toi(a4('la_tre3'), (1.5, 1.66, 1.2)); LT = vien_la(LT, 5); LT2 = toi(LT, (.72, .84, .86)); LT3 = toi(ImageOps.mirror(LT), (1.1, 1.06, .9)); print('nhanh truc', [n.size for n in NH], LT.size)
def than_tre(m, x, z, h, r, nx, nz, tex):
    n, v = 9, 5; P = np.zeros((n, v + 1, 3)); uv = np.zeros((n, v + 1, 2)); T = lat2(tex, tex.width, 400); ph = np.linspace(0, 2 * math.pi, v + 1)
    for i, t in enumerate(np.linspace(0, 1, n)):
        for j, a in enumerate(ph): R_ = r * (1 - .45 * t); P[i, j] = (x + nx * t ** 1.7 + R_ * math.sin(a), h * t, z + nz * t ** 1.7 + R_ * math.cos(a)); uv[i, j] = (abs(1 - 2 * ((j / v + .5) % 1)) * (tex.width - .1), 399 - h * t / U * .9 % 400)
    luoi(m, P, T, uv)
def bui_tre(k, seed, n=7, R=1.25, cao=10.5, la=5):
    m = M(at); r_ = np.random.default_rng(seed)
    for i in range(n):
        a = i / n * 2 * math.pi + r_.uniform(-.4, .4); d = R * r_.uniform(.35, 1); x, z = d * math.cos(a), d * math.sin(a) * .8; h = cao * r_.uniform(.8, 1.1); i0 = len(m.v); nx, nz = x * r_.uniform(.5, 1.3), z * .5; than_tre(m, x, z, h, r_.uniform(.12, .17), nx, nz, DOT if r_.random() < .6 else DOT2); vai_rung(m, i0, lambda p: .3 * (p[1] / cao) ** 2, 0)
        for j in range(2): im = NH[(i + j) % 2]; im = ImageOps.mirror(im) if (i + j) % 3 == 0 else im; y = h * r_.uniform(.35, .75); tl = r_.uniform(.9, 1.3); i0 = len(m.v); ww, hh = im.width * U * tl, im.height * U * DOC * tl; xx_ = x + nx * .3 + r_.uniform(-.5, .5); _qa(m, im, (xx_ - ww / 2, y - hh / 2, z + .25), (xx_ + ww / 2, y - hh / 2, z + .3), (xx_ + ww / 2, y + hh / 2, z + .2), (xx_ - ww / 2, y + hh / 2, z + .15), (0, .2, 1)); vai_rung(m, i0, lambda p: .5, 0)
    for i in range(la): la_cum(m, (LT, LT2, LT3)[i % 3], r_.uniform(-1.5, 1.5), cao * (.52 + .48 * i / la), r_.uniform(-.2, .9) - i * .12, 12, 9, r_.uniform(.25, .37), .9)
    MH[k] = m
bui_tre('tre_a', 1, la=12); bui_tre('tre_b', 2, 6, 1.1, 9.4, 10); bui_tre('tre_c', 3, 8, 1.4, 11.6, 12); bui_tre('tre_non', 4, 4, .7, 6.4, 6)

# ======================== cay bui ========================
khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .9)), 12, 4, .86, .3); khoi('cay_hong', a3('cay_hong2'), 22, 5, .84, .3); khoi('bui_vang', toi(a3('bui_vang'), (1., .95, .8)), 14, 4, 1.0, .35); DD = toi(a3('da_dung'), (.8, .8, .8)); khoi('da_dung', DD, 16, 4, .9); khoi('da_dung_nho', ImageOps.mirror(DD), 14, 4, .6); khoi('da_to', REU, 18, 4, 1.5); khoi('hoa_hong_to', bo_co(anh('hoa_hong'), 7), 16, 4, 1.3, .3); khoi('hu_dat', a2('hu'), 11, 4, .8)
khoi('gio_do', QUA[0], 12, 4, .64); khoi('gio_vang', QUA[2], 12, 4, .64); khoi('thung_la', THUNG[0], 9, 4, .72); khoi('thung_cu', THUNG[1], 9, 4, .72)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('nha_thuoc', 'mai_thuoc', 'tan_nho', 'tan_truoc'): add(k, 0, 0)
for k, t, (x, z, _) in (('ct_tay', 'tan_tay', CT[0]), ('ct_dong', 'tan_dong', CT[2])): add(k, x, z); add(t, x, z)
add('ct_nho', *CT[1][:2])
for loai, x, z, q, s in SAP: add('sap_' + loai, x, z, q=q)
add('gian_cao', -14.6, -12.0, q=3); add('gian_thap', -13.6, -9.4, q=3); add('nia_phoi', -7.3, -10.4, q=8); add('thung_cu', -8.4, -12.6); add('thung_la', -6.6, -13.2); add('hu_dat', -20.6, -10.2)
add('dong_go', 25.6, -10.6, q=34); add('day_chan', 25.2, -5.6); add('ban_gia', 11.6, -6.0, q=-6)
DEN = [(-6.6, 19.6), (6.6, 19.6), (-5.2, -17.4), (4.9, -17.4), (18.9, -8.4), (-26.2, 3.4)]
for x, z in DEN: add('tru_den', x, z)
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-12.5, 23, 2.3)):
        if s < 0 or z_ > -4: add(('duong_xi', 'bui_la_nho', 'hoa_trang', 'bui_la', 'duong_xi', 'da_reu', 'bui_hoa', 'hoa_hong')[(i * 3 + (s > 0) * 2) % 8], s * (30.6 + rng.uniform(-.7, .9)), z_ + rng.uniform(-.5, .5)); add(('bui_la', 'duong_xi', 'bui_la_nho')[i % 3], s * (34.2 + rng.uniform(-.8, .8)), z_ + 1.1)
for x_, z_, k in ((-9.6, -15.0, 'da_to'), (-12.6, -15.8, 'da_dung'), (-16.0, -14.9, 'da_reu'), (-7.4, -16.4, 'hoa_trang'), (-6.2, -19.0, 'hoa_hong'), (-11.4, -17.4, 'cay_hong'), (-14.4, -17.0, 'duong_xi'), (-19.4, -14.4, 'duong_xi'), (-23.0, -12.6, 'hoa_trang'), (-26.2, -11.4, 'da_reu'), (-27.6, -8.0, 'bui_la_nho'), (-27.4, -4.4, 'duong_xi'), (-28.4, -1.0, 'hoa_trang'), (-29.4, 2.2, 'bui_la'), (-24.6, -10.4, 'duong_xi_nho'), (-5.6, -21.6, 'duong_xi'),
                  (5.4, -14.6, 'hoa_hong'), (5.6, -12.4, 'hoa_trang'), (5.4, -19.4, 'duong_xi'), (4.9, -10.9, 'duong_xi_nho'), (20.6, -13.4, 'da_to'), (20.8, -10.6, 'duong_xi'), (19.9, -15.6, 'hoa_trang'), (20.9, -7.2, 'da_reu_nho'), (31.6, -8.6, 'duong_xi'), (32.2, -2.6, 'da_dung'), (30.9, -4.4, 'hoa_trang'), (30.9, .4, 'duong_xi'), (31.0, 3.6, 'da_reu'), (29.6, 7.2, 'bui_la'), (32.6, -5.6, 'hoa_hong'),
                  (27.9, 13.6, 'hoa_trang'), (28.8, 17.2, 'hoa_hong_to'), (-28.2, 8.2, 'hoa_trang'), (-28.8, 12.4, 'bui_la'), (-27.8, 16.2, 'duong_xi'), (19.9, -4.9, 'duong_xi_nho'), (-25.8, 6.0, 'duong_xi_nho'), (26.2, 5.6, 'duong_xi_nho'),
                  (-25.2, 19.0, 'hoa_hong_to'), (-21.6, 20.0, 'hoa_hong_to'), (-17.6, 19.0, 'duong_xi'), (-14.8, 19.8, 'hoa_trang'), (-12.0, 20.9, 'da_to'), (-9.0, 20.4, 'duong_xi'), (-8.2, 22.2, 'da_reu'), (-18.4, 22.0, 'da_dung'), (-24.8, 22.4, 'duong_xi'), (9.0, 20.4, 'hoa_trang'), (11.8, 20.2, 'duong_xi'), (14.6, 20.0, 'duong_xi_nho'), (18.0, 22.4, 'da_to'), (21.0, 20.8, 'da_reu'), (24.4, 19.6, 'hoa_hong_to'), (8.4, 22.4, 'da_reu_nho'), (11.6, 22.8, 'hoa_hong'), (14.4, 22.4, 'hoa_trang'), (-6.6, 17.9, 'duong_xi_nho'), (7.9, 18.4, 'duong_xi_nho'), (-7.6, 24.6, 'hoa_trang'), (7.6, 25.0, 'duong_xi'), (-7.2, 27.0, 'duong_xi'), (7.4, 27.6, 'hoa_hong')): add(k, x_, z_)
r_ = np.random.default_rng(21); DC = [(x, z) for k, x, _, z, _ in P]
for _ in range(400):                                                               # bui day hai goc nam, khong de len nhau
    x, z = r_.choice((-1, 1)) * r_.uniform(8.2, 32), r_.uniform(20.2, 34)
    if 11 < x < 19 and z < 21.6: continue
    if min(math.hypot((x - a) * .62, z - b) for a, b in DC) < 1.15 or abs(x) > 26 and z < 21: continue
    DC.append((x, z)); add(('duong_xi_nho', 'hoa_trang', 'bui_la_nho', 'duong_xi', 'bui_hoa', 'bui_vang', 'hoa_hong', 'da_reu_nho', 'duong_xi')[int(r_.integers(9))], x, z)
TR = ['tre_a', 'tre_b', 'tre_c']; r_ = np.random.default_rng(6)
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-41, -20.5, 2.5)):
        add(TR[(i + (s > 0)) % 3], s * (5.5 + r_.uniform(-.15, .5)), z_ + r_.uniform(-.4, .4)); add(TR[(i + 1) % 3], s * (8.0 + r_.uniform(-.4, .4)), z_ + 1.2 + r_.uniform(-.4, .4)) if s > 0 or z_ < -27.5 else None
        if z_ < -26.5: add(TR[(i + 2) % 3], s * (10.6 + r_.uniform(-.5, .5)), z_ + r_.uniform(-.4, .4))
for i, x_ in enumerate((-4.4, -2.1, .2, 2.5, 4.8)): add(TR[i % 3], x_, -42.4 + r_.uniform(-.4, .4)); add(TR[(i + 1) % 3], x_ + 1.1, -44.4)             # bit cuoi loi: rung sau hut
for x_, z_ in ((-5.3, -19.6), (5.2, -21.2), (4.9, -24.0), (-5.2, -25.0)): add('tre_non', x_, z_)
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_tang_to', 'cay_xanh_to']
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-30, 27, 5.6)):
        if z_ > -12: add(CAYS[(i * 2 + (s > 0)) % 6], s * ((38.6 if s > 0 and z_ < 12 else 33.0) + rng.uniform(-.5, .8)), z_)
        add(CAYS[(i + 3) % 6], s * ((43.6 if s > 0 and z_ < 12 else 38.6) + rng.uniform(-1, 1)), z_ + 2.0); add(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (45 + rng.uniform(-1, 1)), z_)
    for i, x_ in enumerate(np.arange(15, 46, 5.4)): add(CAYS[(i * 5) % 6], s * (x_ + rng.uniform(-.8, .8)), -31.4 + rng.uniform(-.8, .6)); add(CAYS[(i * 5 + 2) % 6], s * (x_ + 2.6 + rng.uniform(-.8, .8)), -36.6); add(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (x_ + rng.uniform(-.8, .8)), -42.)
for i, x_ in enumerate(np.arange(-40, 41, 3.1)):                                  # mep nam: bui thap, da, hoa
    if abs(x_) > 7.4: add(('duong_xi', 'hoa_trang', 'bui_la_nho', 'bui_hoa', 'da_reu', 'hoa_hong')[i % 6], x_ + rng.uniform(-.6, .6), 25.2 + rng.uniform(-.4, .6)); add(('bui_la_nho', 'bui_hoa', 'bui_la_nho', 'duong_xi', 'hoa_hong')[i % 5], x_ + 1.0 + rng.uniform(-.6, .6), 28.6 + rng.uniform(-.5, .6)); add(('bui_la_nho', 'bui_la', 'duong_xi')[i % 3], x_ + rng.uniform(-.6, .6), 31.8 + rng.uniform(-.4, .8)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x_ + rng.uniform(-.6, .6), 35.2 + rng.uniform(-.4, .8))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
def cth(t): return [tuple(round(float(v), 2) for v in b) for b in ((7.0 * t, 5.4 * t, 0, 0), (3.2 * t, 2.2 * t, 3.2 * t, 2.9 * t), (2.6 * t, 2.2 * t, -2.2 * t, 3.2 * t))]
HV = dict(ct_tay=cth(CT[0][2]), ct_nho=cth(CT[1][2]), ct_dong=cth(CT[2][2]), gian_cao=[(10.4, 1.0, 0, -.2)], gian_thap=[(9.2, 1.0, 0, -.2)], nia_phoi=[(4.2, 1.7, .1, .1)], dong_go=[(7.4, 5.8, 0, 0)], day_chan=[(11.8, .7, 0, 0)], ban_gia=[(4.0, 1.6, 0, 0), (1.3, .9, 2.6, .3)], tru_den=[(1.1, 1.1, 0, 0)], hu_dat=[(2.0, 1.0, 0, 0)], thung_la=[(1.9, 1.0, 0, 0)], thung_cu=[(1.9, 1.0, 0, 0)],
          cay_hong=[(1.6, 1.1, -.3, 0)], da_to=[(4.0, 1.8, 0, -.1)], da_dung=[(3.0, 1.4, 0, 0)], da_reu=[(3.0, 1.3, 0, -.1)], da_reu_nho=[(1.8, .9, 0, 0)], hoa_hong=[(2.2, 1.0, 0, 0)], hoa_hong_to=[(3.2, 1.4, 0, 0)], bui_la=[(4.0, 1.2, 0, 0)])
for loai, _, _, _, s in SAP: HV['sap_' + loai] = [(8.8, 7.0, 0, .4), (1.5, 3.2, 4.95 * s, 2.3)] + [(w_, 1.0, x_ * s, 4.4) for w_, x_ in ({'lo': (1.8, -2.4), 'nam': (3.9, -1.7), 'sam': (3.2, -2.15), 'hoa': (1.8, -1.6)}[loai],)]
SP = (0., 24.6); tan_ = ['tan_tay', 'tan_dong', 'tan_nho', 'tan_truoc', 'ct_tay', 'ct_nho', 'ct_dong'] + TR + ['tre_non']; mai_ = ['mai_thuoc']; nha_ = ['nha_thuoc']; cay_ = [k for k in MH if k in CAYS + ['cay_xanh', 'cay_tang']]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ + cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_tan': (RES + 'bang_mau.png', tan_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'ChoThaoDuoc', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-27.4, -30.6), gioi_max=(29.2, 28.6), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'cho_thao_duoc.tscn')

# ======================== canh ========================
TEP = OUT + 'cho_thao_duoc.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('tan_cay', 's_tan'), ('do_hoa_nhe', 's_nhe'), ('mat_cao', 's_cao'), ('hinh_dong', 's_dong')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la'); ext('Texture2D', RES + 'cho_tho.png', 't_cho')
Image.open(AI4 + 'cho_tho.png').save(OUT + 'cho_tho.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_vat")', '[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_tan")')
for k, bk in (('mat_cg', 3.0), ('mat_cay', 4.6), ('mat_mai', 3.2), ('mat_tan', 3.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + ('\nshader_parameter/cao_mo = 3.4' if k == 'mat_tan' else '') + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan"){NL}chi_trong = {r2(-60, 60, -60, -24)}')
N_.append(f'[node name="MatThem" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(NX - 6.6, NX + 6.6, -14.4, -11.2)}{NL}cao = {CAO:g}{NL}bac = Array[Rect2]([{r2(NX - 3.9, NX + 3.9, -11.2, -10.1)}]){NL}phia_thap = PackedStringArray("nam")')
# ---- ranh va cham ----
RANH = []; R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
def ranh_doan(a, b, day=.7, them=.4): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
for ds in ([(-4.3, -32), (-4.3, -19.6), (-9.2, -14.0), (-20, -13.6), (-27.8, -11.0), (-27.8, 17.6), (-9.2, 19.2), (-6.1, 20.4), (-6.1, 30)], [(4.2, -32), (4.2, -19.4), (6.1, -13.6)], [(6.1, 30), (6.1, 20.4), (9.2, 19.2), (27.8, 17.9), (27.8, 7.2), (29.6, 2.6), (29.6, -5.6)], [(19.2, -13), (19.4, -5.6)]):
    for a, b in zip(ds, ds[1:]): ranh_doan(a, b)
R_(5.6, 19.4, -23, -13.6); R_(5.5, 6.1, -14.4, -10.9); R_(18.9, 19.5, -14.4, -10.9); R_(5.5, NX - 3.95, -11.4, -10.8); R_(NX + 3.95, 19.5, -11.4, -10.8); [R_(NX + s * 4.1 - .2, NX + s * 4.1 + .2, -11.3, -10.0) for s in (-1, 1)]; R_(NX - 6.2, NX - 4.1, -13.6, -12.0); R_(NX + 4.2, NX + 6.2, -13.6, -12.0); R_(NX - 4.9, NX - 3.0, -14.2, -13.0); R_(NX + 3.1, NX + 4.9, -14.2, -13.0)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 1.5, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(15, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(240, 192)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
# ---- den ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenQuay', NX, CAO + 3.0, -14.8, 1.7, 5.6); den('DenHienT', NX - 3.6, CAO + 3.4, -11.6, .9, 4.6); den('DenHienP', NX + 3.6, CAO + 3.4, -11.6, .9, 4.6)
for i in range(4): x, z = loc(i, 1.4, 2.3); den(f'DenSap{i}', x, 3.3, z, 1.15, 5.0)
for i, (x, z) in enumerate(DEN): den(f'DenTru{i}', x, 2.5, z + .7, 1.0, 4.4, '1, 0.82, 0.48')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.22'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 19)')
for i, (x_, z_, q_) in enumerate(((-22, -11, 30), (-17, -8, 28), (-11.5, -11, 29), (-4, -2, 30), (0, -20, 28), (14, -6, 29), (21, 6, 27), (4, 12, 29))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
N_.append(f'[node name="ChoNgu" type="Node3D" parent="."]{NL}position = Vector3(14.9, 0, 17.5){NL}script = ExtResource("s_dong"){NL}anh = ExtResource("t_cho"){NL}so_khung = 8{NL}fps = 3.0{NL}bong = true{NL}ti = 0.72')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'; S_ = lambda i, x, z: (loc(i, x, z)[0], 0, loc(i, x, z)[1]); B_ = lambda i, x: (loc(i, x, 2.05)[0], .3, loc(i, x, 2.05)[1])
NGUOI = [('ChuThuoc', 'chu_thuoc', (NX, CAO, -15.3), f'rieng = 0.4\n{DX}\nnhip = 6.0'), ('BanLo', 'ban_nam', B_(0, .4), f'xa_them = 1.3{NL}rieng = 0.4\n{DX}'), ('BanNam', 'hai_thuoc', B_(1, 1.6), f'xa_them = 1.3{NL}rieng = 0.35\n{DX}\nnhip = 6.0'),
         ('LaoGiaThuoc', 'lao_gia_thuoc', B_(2, 1.6), f'xa_them = 1.3{NL}rieng = 0.7\n{DX}\nnhip = 7.0'), ('BanHoaKho', 'ban_nu', B_(3, 1.65), f'xa_them = 1.3{NL}rieng = 0.35\n{DX}'),
         ('ThoRenXinGo', 'tho_ren', (26.8, 0, -3.8), 'rieng = 0.0\nhuong_dung = "len"'), ('ThoRenBucMinh', 'tho_ren', (28.5, 0, -3.0), 'rieng = 0.0\nhuong_dung = "trai"'), ('GacGo', 'linh_gac', (25.1, 0, -4.1), 'rieng = 0.2\nhuong_dung = "phai"\nnhip = 6.0'),
         ('KhachMuaLo', 'thu_sinh', (-14.6, 0, 3.0), 'rieng = 0.0\nhuong_dung = "len"'), ('KhachSam', 'tieu_thu', (13.2, 0, 5.4), 'rieng = 0.0\nhuong_dung = "phai"'), ('KhachKhoai', 'ba_gia', (13.4, 0, 14.2), 'rieng = 0.0\nhuong_dung = "phai"'),
         ('HocTroThuoc', 'thi_sinh_nu', (10.8, 0, -8.0), f'rieng = 0.0\n{DX}'), ('GanhThuoc', 'phu_ganh', [(-3.0, 18.0, 0, ''), (-3.2, 2.0, 3, 'trai'), (-4.6, -8.0, 5, 'trai'), (-1.6, -16.0, 0, ''), (1.6, -16.0, 2, 'xuong'), (3.4, -2.0, 0, ''), (2.8, 18.0, 3, 'xuong')], 'toc = 1.2'),
         ('KhachDao', 'thi_sinh_nam', [(-8.0, 13.6, 4, 'trai'), (-12.4, 8.0, 5, 'trai'), (-10.0, 1.0, 0, ''), (4.0, 1.6, 0, ''), (8.6, 10.0, 4, 'phai'), (2.0, 14.6, 0, '')], 'toc = 1.25'), ('BeChoCho', 'tre_con', (12.6, 0, 17.0), 'rieng = 0.0\nhuong_dung = "phai"\nco = 0.78')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, z_, w, kh, them in (('Nam', 28.6, 10.6, 'toi = "res://canh/moc/cong_chinh/cong_chinh.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.2)\nhuong_vao = "len"'), ('Bac', -30.4, 7.6, 'toi = "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"\ncong_den = "Dong"', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, 1.2)'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3(0, 0, {z_}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-11.4, 2.4, -16.6), (5.4, 1.8, -13.4), (-22.6, 2.0, 19.6), (9.2, 1.6, 20.6), (24.2, 2.0, 19.4)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.25, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.62, 0.66, 0.42, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.88, 0.66, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 54.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 72.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "tre_", "cay_rung_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; noc', round(YN, 2), 'atlas', at.cur, 'ranh', len(RANH), 'tam giac', {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
