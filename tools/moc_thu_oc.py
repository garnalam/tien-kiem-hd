"""Ban do Moc 05 - Truy Phong Trai: Thu Oc (anh chot gen_ai/ban_do/moc/y_tuong/thu_oc_chot.png,
   bo cuc user duyet 20/12: gen_ai/ban_do/moc/thu_oc/ban_phac_bo_cuc.png). Do nghe chung: tools/moc_mai.py (keo theo moc_chung.py).
   py tools/moc_thu_oc.py <thu-muc-project>   ->  canh/moc/thu_oc/
   Tay: hai cay song co nha tren cao, san go, thang leo len duoc, cau treo sang cay hai roi sang mat Goc 1; bai tap cung phia nam.
   Dong: dat dang trong lai, ba goc to buoc khan xanh, sau cay con, xe cay, go do. Duong dat ngang giua. Khong co quai."""
from moc_mai import *
import moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI5 = G + '/gen_ai/ban_do/moc/thu_oc/ai/'; AI4 = G + '/gen_ai/ban_do/moc/cho_thao_duoc/ai/'; a5 = lambda k: anh(k, AI5); a4 = lambda k: anh(k, AI4)
OUT = G + '/canh/moc/thu_oc/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/thu_oc/'
rng = np.random.default_rng(505); moc_chung.rng = rng
W0, D0 = 120., 88.
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== bo cuc ========================
H1, H2, H3 = 4.2, 4.9, 3.0                                                        # cao san 1, san 2, mat goc 1
C1, C2 = (-22., -15.2), (-5., -20.2)                                             # tam hai cay song
def bau(x, z, rx, rz, n=14, q=0): return [(round(x + rx * math.cos(a), 2), round(z + rz * math.sin(a), 2)) for a in (np.arange(n) + .5) * 2 * math.pi / n + q]
SAN1 = bau(-22., -12.4, 7.9, 4.9); SAN2 = bau(-5., -17.6, 5.6, 4.0, 12)
GOC = [(14., -21.5, 3.5, H3, 1), (17.6, -8.6, 4.2, 2.7, 1), (20., 14.8, 5.0, 2.9, 1), (33.2, -4.6, 2.1, 1.7, 1), (34.2, 21.4, 2.3, 1.8, 1), (8.4, -15.4, 1.5, 1.1, 0), (6.6, 23.8, 1.7, 1.2, 0), (25.4, -16.2, 1.4, 1.0, 0)]        # x, z, r, cao, khan
THANG = (-19.4, 2.2, -8.1, -3.0)                                                  # x giua, rong, z dinh, z chan
CAU1 = ((-15.2, H1, -14.0), (-9.9, H2, -16.6)); CAU2 = ((.3, H2, -17.6), (11.4, H3, -20.9))
CON = [(7.2, -4.4), (25.4, -4.4), (29.6, 9.8), (9.6, 14.6), (14.6, 22.8), (27.8, 22.0)]       # cay con moi trong

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2
N = lambda s, chia=4: on(s, chia, (H_, W_))
san = co(H_, W_); CO_2 = co(H_, W_); LUM = lum(CO_2)
n1, n2, n3 = N(6), N(2), N(.7)
DN = np.array(Image.open(AI5 + 'dat_nau.png').convert('RGB')).astype(float); MAU_DAT = np.median(DN.reshape(-1, 3), 0)      # mau dat lay tu anh PixelLab
hat = np.random.default_rng(3).random((H_ // 2 + 1, W_ // 2 + 1)); hat = np.kron(hat, np.ones((2, 2)))[:H_, :W_]
def dat(mau, gon=.08): b = 1 + gon * np.round(n1 * 1.5) / 1.5 + gon * .7 * np.round(n2 * 1.4) / 1.4 + np.where(hat > .985, .16, 0) - np.where(hat < .02, .17, 0) - np.where((n3 > 1.5), .10, 0); return np.array(mau) * b[..., None]
DAT_N, DAT_D = dat((138., 103, 72)), dat((186., 146, 104), .055)
# --- bien dat trong / co ---
BX_ = np.interp(ZZ[:, 0], [-44, -29, -20, -12, -6, 0, 7, 13, 20, 28, 44], [-1, 3, 4.4, 2.6, 4.6, .8, 2.6, .2, 3.4, 1.4, 1])[:, None]
d_n = XX - BX_ + n1 * .9 + n2 * .55                                               # > 0: dat nau
d_d = 2.75 + n1 * .42 + n2 * .3 - np.abs(ZZ - 4. - .5 * np.sin(XX / 9.))           # > 0: duong
for x, z, r in ((-19.4, -1.6, 2.4), (-19, .8, 2.6)): d_d = np.maximum(d_d, r - np.hypot(XX - x, (ZZ - z) * 1.2) + n2 * .3)
cum = np.maximum.reduce([np.exp(-(((XX - x) / a) ** 2 + ((ZZ - z) / b) ** 2)) for x, z, a, b in ((8.6, -11.6, 3.6, 2.4), (24.6, -13.2, 3.2, 2.2), (27.2, 6.8, 3.4, 1.6), (9.4, 20.2, 4.2, 2.6), (33.6, 13.6, 3., 2.4), (13.6, 8.8, 2.6, 1.6), (36, -9.6, 2.6, 2.2), (14, -17.2, 4.6, 2.2), (17.8, -3.9, 4.8, 1.5), (20.4, 20.6, 5.6, 1.8), (34, 24.4, 3.6, 2.), (4.4, 10, 2, 2))])   # mang co moi moc lai
gan_goc = np.minimum.reduce([np.hypot(XX - x, (ZZ - z) * 1.08) / r for x, z, r, *_ in GOC])
m_dat = (d_n > 0) & ~(cum + n2 * .16 + n3 * .06 > .62) & ~((gan_goc < 1.95) & (n2 * .4 + n3 * .3 > .35)) & ~((d_n < 2.2) & (n2 * .5 + n3 * .35 + (1.1 - d_n) * .4 > .6))
san[m_dat] = DAT_N[m_dat]; v_ = m_dat & ~nd.binary_erosion(m_dat, iterations=2); san[v_] *= .74
m_duong = d_d > 0; san[m_duong] = DAT_D[m_duong]; v_ = m_duong & ~nd.binary_erosion(m_duong, iterations=2); san[v_] *= .84
v_ = m_duong & (np.abs(np.abs(ZZ - 4. - .5 * np.sin(XX / 9.)) - 1.05) < .16 + .05 * n2) & (n2 > -.5); san[v_] *= .88                  # vet banh xe
# --- tro o ria tay ---
d_t = -33.6 - XX + n1 * 1.1 + n2 * .6 + .10 * np.abs(ZZ - 2); TRO = dat((84., 78, 80), .09); m_tro = d_t > 0; san[m_tro] = san[m_tro] * .18 + TRO[m_tro] * .82; v_ = (d_t > -1.6) & ~m_tro & (n2 * .5 + n3 * .4 > .2); san[v_] = san[v_] * .6 + TRO[v_] * .4
v_ = m_tro & (hat > .993); san[v_] = np.array([206., 112, 58])
# --- dat toi goc cay song ---
q = np.maximum.reduce([np.exp(-(((XX - x) / a) ** 2 + ((ZZ - z - 1.2) / b) ** 2)) * 1.25 for (x, z), a, b in ((C1, 9.6, 7.4), (C2, 7.4, 5.6))]) + N(4) * .17 + N(1.2) * .13
s_ = (q > .8) & ~m_duong & ~(d_n > 0); san[s_] = san[s_] * .35 + dat((112., 86, 56))[s_] * .65
# --- bong la ---
gan = np.zeros((H_, W_))
for x, z, rx, rz, k in ((-22, -9.6, 12, 7.5, 1.), (-5, -14.6, 9.5, 6.5, .95), (-34, 17, 7, 6, .8), (-12, -26, 34, 6, .95), (38, 0, 4, 30, .5), (-30, -18, 9, 9, .8), (33, 25, 9, 4, .5)): gan = np.maximum(gan, k * np.exp(-((XX - x) / rx) ** 2 - ((ZZ - z) / rz) ** 2))
BONG = np.ones((H_, W_)); q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 + gan * 1.5 - 1.1
for nguong, he in ((0, .80), (.5, .85)): BONG[q > nguong] *= he
san *= BONG[..., None] * np.array([.98, 1, 1.03]); nang = (q < -.5) & (gan > .12); san[nang] *= np.array([1.07, 1.05, .98])
# --- vet toi chan vat ---
VC = np.zeros((H_, W_), bool)
for x, z, r, *_ in GOC: VC |= ((XX - x) / (r * 1.45)) ** 2 + ((ZZ - z) / (r * 1.35)) ** 2 < 1
for (x, z), r in ((C1, 6.4), (C2, 4.8)): VC |= ((XX - x) / r) ** 2 + ((ZZ - z) / (r * .85)) ** 2 < 1
VC |= (np.abs(XX - 5.6) < 2.0) & (np.abs(ZZ - 9.9) < .7)
san *= (1 - .42 * np.exp(-nd.distance_transform_edt(~VC) * U / .75))[..., None]
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
# --- soi, canh, dam go cat tu anh dat ---
_d = np.abs(DN - MAU_DAT).sum(-1); lb, n_ = nd.label(nd.binary_closing(_d > 40, iterations=1)); SOI = []
for i, s in enumerate(nd.find_objects(lb), 1):
    h, w = s[0].stop - s[0].start, s[1].stop - s[1].start; k_ = nd.binary_fill_holes(lb[s] == i)
    if k_.sum() >= 26 and h < 40 and w < 60 and DN[s][k_].mean() > 78: SOI.append(Image.fromarray(np.dstack([DN[s], k_ * 255]).astype(np.uint8)))
DAM = [p for p in SOI if np.array(p)[..., :3][np.array(p)[..., 3] > 0].mean() > 128]; print('soi', len(SOI), 'dam go', len(DAM))
def rai(n, f, ds):
    for _ in range(n):
        x, z = f(); X, Y = px(x, z)
        if not (4 < X < W_ - 64 and 4 < Y < H_ - 44): continue
        l = ds[rng.integers(len(ds))]; tl = rng.uniform(.5, .9) if ds is SOI or ds is DAM else 1; l = l.resize((max(3, round(l.width * tl)), max(3, round(l.height * tl))), 0) if tl < 1 else l; l = ImageOps.mirror(l) if rng.random() < .5 else l; bg = Image.new('RGBA', l.size, (30, 24, 18, 0)); bg.putalpha(l.getchannel('A').point(lambda v: v * 90 // 255)); nen.paste(Image.alpha_composite(nen.crop((X + 1, Y + 1, X + 1 + l.width, Y + 1 + l.height)), bg), (X + 1, Y + 1)); nen.paste(l, (X, Y), l)
XANH = [toi(l, (.62, 1.06, .7)) for l in KL]
rai(120, lambda: (rng.uniform(3, 46), rng.uniform(-30, 30)), SOI); rai(26, lambda: (rng.uniform(-44, 44), 4 + rng.choice((-1, 1)) * rng.uniform(1.8, 3)), SOI)
for x, z, r, *_ in GOC: rai(round(r * 5), lambda: (lambda a, d: (x + d * math.cos(a), z + d * math.sin(a)))(rng.uniform(0, 6.28), r * rng.uniform(1.15, 2.1)), DAM)
rai(18, lambda: (30.6 + rng.normal(0, 2.6), -10.6 + rng.normal(0, 1.4)), DAM)
rai(190, lambda: (rng.uniform(-32, 2), rng.uniform(-9, 26)), XANH); rai(170, lambda: (-20 + rng.normal(0, 8), -4 + rng.normal(0, 5)), KL); rai(260, lambda: (-14 + rng.normal(0, 11), -6 + rng.normal(0, 5)), KL); rai(60, lambda: (rng.uniform(4, 36), rng.uniform(-26, 26)), KL)
nen.save(OUT + 'nen.png'); Image.fromarray(co(384, 384).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); la_rung(OUT + 'la_rung.png')

# ======================== chat lieu rieng ========================
def tach(im):
    a = np.array(im.convert('RGBA')); c_ = (a[..., 3] > 100).any(0).astype(int); e = np.flatnonzero(np.diff(np.concatenate(([0], c_, [0])))); o = []
    for x0, x1 in zip(e[::2], e[1::2]):
        if x1 - x0 > 8: b = im.crop((int(x0), 0, int(x1), im.height)); o.append(b.crop(b.getbbox()))
    return o
XO, XENG, BINH = tach(a5('dung_cu')); THUNG = tach(a4('thung'))
MG = a5('mat_goc'); MGS = toi(MG, (1.0, .96, .90)); R_MG = min(MG.size) / 2; VO_GO = toi(VO_N, (1.34, 1.06, .9), .3); VO_GOC = toi(VO_, (1.22, 1.04, .88), .22); VO_GN = VO_GOC.rotate(90, expand=True); RIA = toi(VO_GN.crop((0, 0, 256, 12)), (1.3, 1.25, 1.1))
GO_S2 = toi(GO_S, (1.34, 1.5, 1.42), .28); GO_X2 = toi(GO_X, (1.3, 1.46, 1.36), .28); BAN = toi(VAN_S, (1.2, 1.22, 1.04), .05); BAN_M = toi(VAN_N, (1.16, 1.2, 1.1), .05); VAN_SAN = toi(VAN_S, (1.14, 1.16, 1.0), .08); VAN_CU = toi(VAN_N, (1.25, 1.3, 1.16), .25)
_t = a4('day_thung'); THUNG_D = lat2(toi(_t.crop((4, 0, _t.width - 4, _t.height)), (1.06, 1.0, .84)), 512, 64); THUNG_N = THUNG_D.crop((0, 0, 40, 9))
KHAN = toi(lat2(LUA, 512, 34), (.62, .86, .82)); KHAN_T = toi(KHAN, (.78, .84, .84))
VA = Image.open(AI5 + 'vach.png').convert('RGBA'); VA = toi(VA.crop((14, 12, 210, 92)), (1.5, 1.42, 1.28), .12); VB = VA.crop((0, 4, 24, 76)); VB = lat2(VB, 120, 72)
_c = tho('cum_tre', AI4).crop((75, 96, 82, 156)); TRE = lat2(toi(_c, (1.3, 1.3, .9)), 7, 400)
TRE_N = toi(TRE.rotate(90, expand=True), (1.1, .92, .8)); SOI_DA = toi(DA_G, (1.06, 1.06, 1.08)); DAT_T = Image.fromarray(np.dstack([np.kron(np.clip(np.array([112., 80, 54]) * (1 + .1 * np.random.default_rng(8).standard_normal((32, 64, 1))), 0, 255), np.ones((2, 2, 1))), np.full((64, 128), 255)]).astype(np.uint8))
def muot(a, b, t): t = min(1, max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t)
tam_giac_ = lambda t, n: n * abs(1 - 2 * ((t + .25) % 1))                          # soi guong quanh than, mat nam o giua hinh
DG2 = a2('den_go')

# ======================== cay song, goc cay ========================
def re_quanh(m, R, n, seed, tex, dai=(1.5, 2.1), r0=(.16, .24), tranh=(), k_z=1.):
    """re noi quanh goc: n re toa tron, luon song, thuon dan vao dat"""
    r_ = np.random.default_rng(seed)
    for i in range(n):
        a = 2 * math.pi * (i + r_.uniform(-.25, .25)) / n
        if any(abs(math.remainder(a - b, 2 * math.pi)) < w for b, w in tranh): continue
        L = R * r_.uniform(*dai); cg = r_.uniform(-.35, .35); R0 = R * r_.uniform(*r0); D = cong_muot([(R * .72 * math.sin(a), R * .72 * k_z * math.cos(a)), (R * 1.15 * math.sin(a + cg * .25), R * 1.15 * k_z * math.cos(a + cg * .25)), (L * .82 * math.sin(a + cg * .7), L * .82 * k_z * math.cos(a + cg * .7)), (L * math.sin(a + cg), L * k_z * math.cos(a + cg))], .34); t = np.linspace(0, 1, len(D))
        ong(m, np.stack([D[:, 0], R0 * .9 * (1 - t) ** 1.3 + .06 + .07 * np.sin(t * 8 + i) * (1 - t), D[:, 1]], -1), R0 * (1 - .84 * t ** 1.2), tex, 8, int(r_.integers(0, 60)), .85)
def than_oc(k, seed, R, HS, RT_, lui, HT=14.5, re=9, canh=()):
    """cay song: than phinh duoi san (ban kinh R), len qua san HS thi thon con RT_ va ngả ve sau 'lui' de nhuong cho nha"""
    r_ = np.random.default_rng(seed); m = M(at); A = 64; ys = np.concatenate([np.linspace(0, 2.4, 8), np.linspace(2.9, HS, 4), np.linspace(HS + .5, HT, 14)]); th = np.linspace(0, 2 * math.pi, A + 1); kh = 1 + .045 * np.sin(3 * th + seed) + .03 * np.sin(7 * th + 2 * seed)
    goc_ = np.linspace(0, 2 * math.pi, re, endpoint=False) + .2; mui = sum(np.exp(-((np.angle(np.exp(1j * (th - g)))) / .19) ** 2) for g in goc_); P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2))
    for i, y in enumerate(ys):
        s = muot(HS - .6, HS + 1.6, y); Rb = R * (1 - s) + RT_ * s; ph = .55 * math.exp(-y / 1.2) * (1 - s); zc = -lui * s
        for j in range(A + 1):
            uu = tam_giac_(j / A, 510.); vv = 500 - y / DOC / U; R_ = Rb * kh[j] * (1 + ph * (.3 + .7 * mui[j])) + .16 * VO_L[int(vv) % 512, int(uu) % 512]; P[i, j] = (R_ * math.sin(th[j]), y - .05, zc + R_ * .86 * math.cos(th[j])); uv[i, j] = (uu, vv)
    luoi(m, P, VO_, uv); re_quanh(m, R, re, seed, VO_N, (1.55, 2.15), (.13, .19), k_z=.86)
    for (x1, y1, z1), (x2, y2, z2), r0 in canh:
        D = cong_muot([(0, -lui), (x1, z1), (x2, z2)], .5); yy_ = np.interp(np.linspace(0, 1, len(D)), [0, .45, 1], [y1 - 1.4, y1, y2]); ong(m, np.stack([D[:, 0], yy_, D[:, 1]], -1), np.linspace(r0, r0 * .3, len(D)), VO_N, 9, int(r_.integers(0, 60)))
    i0 = len(m.v)
    for a, y, tl in ((-.5, HS - .5, .8), (.62, HS - .7, .8)): j0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (-w / 2, y - h, R * .86 + .32), (w / 2, y - h, R * .86 + .32), (w / 2, y, R * .86 + .28), (-w / 2, y, R * .86 + .28), (0, 0, 1)); xoay_m(m, math.degrees(a), 0, 0, j0)
    vai_rung(m, i0, lambda p: .12); MH[k] = m
def goc(k, R, H, seed, khan, re=8, goc_khan=0.):
    """goc cay da don: vo xu xi loe chan, mat cua thay van tron, re noi; khan xanh buoc quanh, dau khan phat gio"""
    r_ = np.random.default_rng(seed); m = M(at); A = 56; th = np.linspace(0, 2 * math.pi, A + 1); ph_ = r_.uniform(0, 6, 3); kh = 1 + .05 * np.sin(2 * th + ph_[0]) + .04 * np.sin(5 * th + ph_[1]) + .02 * np.sin(11 * th + ph_[2]); nc = .10 * np.sin(4 * th + ph_[1]) + .07 * np.sin(9 * th + ph_[0])
    gr = np.linspace(0, 2 * math.pi, re, endpoint=False); mui = sum(np.exp(-((np.angle(np.exp(1j * (th - g)))) / .24) ** 2) for g in gr)
    def bk(y, j): return R * kh[j] * (1 + .62 * math.exp(-y / (.33 * H)) * (.28 + .72 * mui[j]))
    ys = np.concatenate([np.linspace(0, .6, 5), np.linspace(.75, 1, 4)]) * H; P = np.zeros((len(ys), A + 1, 3)); uv = np.zeros((len(ys), A + 1, 2)); vong_ = min(510., max(120., math.pi * R / U))
    for i, y in enumerate(ys):
        for j in range(A + 1): uu = tam_giac_(j / A, vong_); vv = 500 - y / DOC / U; R_ = bk(y, j) + .1 * VO_L[int(vv) % 512, int(uu) % 512] * (y < H); P[i, j] = (R_ * math.sin(th[j]), y + nc[j] * (y / H) ** 3 - .04, R_ * math.cos(th[j])); uv[i, j] = (uu, vv)
    luoi(m, P, VO_GOC, uv); E = P[-1]; F = np.array([0, .34, .7, 1.]); Q = np.zeros((4, A + 1, 3)); ur = np.zeros((4, A + 1, 2)); tl = min(1., R * 2 / (2 * R_MG * U)); tex = MGS if tl > .95 else MGS.resize((round(MGS.width * max(.4, tl)),) * 2, Image.LANCZOS); rr = tex.width / 2 - 1.5      # mat cua
    for i, f in enumerate(F[::-1]):
        for j in range(A + 1): g = max(f, .004); Q[i, j] = (E[j, 0] * g, E[j, 1] * f + (H + .02) * (1 - f), E[j, 2] * g); ur[i, j] = (tex.width / 2 + rr * g * math.sin(th[j]), tex.height / 2 + rr * g * math.cos(th[j]))
    luoi(m, Q, tex, ur); re_quanh(m, R, re, seed + 1, VO_GN, (1.5, 2.0), (.13, .19))
    if khan:
        yk = H * .70; bd = .16 + .022 * R; P = np.zeros((3, A + 1, 3)); uv = np.zeros((3, A + 1, 2)); jk = int(round((goc_khan % (2 * math.pi)) / (2 * math.pi) * A))
        for i, (dy, d_) in enumerate(((-bd, .10), (0, .15), (bd, .10))):
            for j in range(A + 1): y = yk + dy + .09 * math.sin(3 * th[j] + 1) - .16 * math.exp(-(math.remainder(th[j] - goc_khan, 2 * math.pi) / .5) ** 2); R_ = bk(max(0, y), j) + d_ + .06; P[i, j] = (R_ * math.sin(th[j]), y, R_ * math.cos(th[j])); uv[i, j] = (abs(1 - 2 * ((j / A * 3) % 1)) * 500, 1 + i * 15.5)
        luoi(m, P, KHAN, uv); i0 = len(m.v); R_ = bk(yk, jk) + .3; s = .5 + .1 * R
        luoi(m, np.array([[(.24 * s * math.cos(v) * math.sin(u) * 1.1, yk - .14 + .26 * s * math.sin(v), R_ + .2 * s * math.cos(v) * math.cos(u)) for u in np.linspace(-2.2, 2.2, 7)] for v in np.linspace(-1.5, 1.5, 6)]), KHAN, np.array([[(40 + u * 6, 2 + v * 6) for u in range(7)] for v in range(6)], float))          # nut that
        for sd, dai_, ng in ((-1, 1.25, .34), (1, 1.05, .42)):                      # hai dau khan
            j0 = len(m.v); n = 6; P = np.zeros((n, 4, 3)); uv = np.zeros((n, 4, 2))
            for i, t in enumerate(np.linspace(0, 1, n)):
                for j, u in enumerate(np.linspace(-1, 1, 4)): w_ = (.13 + .2 * t) * s; P[i, j] = (sd * (ng * t * s * 1.6 + .04) + u * w_, yk - .16 - dai_ * s * 1.5 * t - (.14 * s if i == n - 1 and abs(u) < .5 else 0) * -1, R_ + .12 + .16 * math.sin(t * 3) + .07 * math.cos(u * 3) + .12 * t); uv[i, j] = (10 + i * 12, 2 + j * 9)
            luoi(m, P[::-1], (KHAN if sd < 0 else KHAN_T), uv[::-1]); yt = yk - .16; vai_rung(m, j0, lambda p: .42 * max(0, yt - p[1]), 1)
        if goc_khan: xoay_m(m, math.degrees(goc_khan), 0, 0, i0)
    MH[k] = m
than_oc('ct_nha', 3, 4.5, H1, 2.5, 2.4, canh=(((3.6, 9.4, -1.6), (9.0, 10.8, -.6), .9), ((-3.4, 9.0, -1.8), (-8.6, 10.4, -1.2), .9), ((-2.0, 11.4, -3.4), (-5.0, 13.4, -4.4), .7), ((2.2, 11.8, -3.8), (5.2, 13.8, -5.0), .7)))
than_oc('ct_hai', 6, 3.3, H2, 1.9, 1.9, 13.5, 8, (((2.8, 9.6, -1.6), (6.4, 11.0, -1.2), .7), ((-2.8, 9.8, -1.8), (-6.2, 11.4, -1.4), .7)))
for i, (x, z, R, H, kh_) in enumerate(GOC): goc(f'goc_{i}', R, H, 20 + i, kh_, 9 if R > 3 else 7, (.0, -.25, -.28, -.2, -.35, 0, 0, 0)[i])
khoi('goc_nho', toi(a5('goc_nho'), (.9, .98, .86), .12), 16, 4, .95); khoi('goc_nho_b', ImageOps.mirror(toi(a5('goc_nho'), (.84, .94, .84), .16)), 16, 4, .74)

# ======================== san go, nha tren cay ========================
def lan_can(m, a, b, y, r_, vong_=True):
    """mot doan lan can go tho: hai coc, tay vin cay tron, day thung giua"""
    a, b = np.array((a[0], y, a[1])), np.array((b[0], y, b[1])); L = np.linalg.norm(b - a); n = max(1, round(L / 1.6))
    for i in range(n + 1): p = a + (b - a) * i / n; hop6(m, p[0] - .1, p[0] + .1, y - .35, y + 1.12, p[2] + .1, p[2] - .1, GO_S2); hop6(m, p[0] - .13, p[0] + .13, y + 1.12, y + 1.2, p[2] + .13, p[2] - .13, GO_X)
    u = np.array((0, 1., 0)); thanh(m, a + u * .98, b + u * .98, .13, .13, GO_X2)
    for i in range(n): p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; ong(m, [p + u * .55, (p + q) / 2 + u * .42, q + u * .55], [.05, .05, .05], THUNG_D, 5)
def san_go(k, ds, y, ho, tru, seed, den_=()):
    """san go da giac quanh than; ho: cac khoang trong lan can [(i, t0, t1)] theo canh; tru: tam + ban kinh than de chong xien"""
    m = M(at); r_ = np.random.default_rng(seed); D = np.array(ds, float); c_ = D.mean(0); n = len(D); x0, z0 = D.min(0); x1, z1 = D.max(0); T = lat2(VAN_SAN, (x1 - x0) / U + 2, (z1 - z0) / U + 2); D2 = np.vstack([D, D[:1]])
    P = np.zeros((4, n + 1, 3)); uv = np.zeros((4, n + 1, 2))
    for i, f in enumerate((1, .66, .33, .01)): q = c_ + (D2[::-1] - c_) * f; P[i, :, 0], P[i, :, 1], P[i, :, 2] = q[:, 0], y, q[:, 1]; uv[i] = np.stack([(q[:, 0] - x0) / U, (q[:, 1] - z0) / U], -1)
    luoi(m, P, T, uv)
    for i in range(n):
        a, b = D[i], D[(i + 1) % n]; e = b - a; nn = np.array((e[1], -e[0])); nn = nn / np.linalg.norm(nn); nn = nn if nn @ (a - c_) > 0 else -nn
        if nn[1] < -.35: pass
        A, B = (a, b) if np.cross(np.array((*e, 0)), np.array((*nn, 0)))[2] < 0 else (b, a)
        for tex, ya, yb, ra in ((VAN_CU, -.20, .01, .16), (GO_T, -.52, -.18, .04)):         # dau van nho ra + dam vien
            p, q = A + nn * ra, B + nn * ra; w = np.linalg.norm(q - p) / U; _qa(m, lat2(tex, w, (yb - ya) / U), (p[0], y + ya, p[1]), (q[0], y + ya, q[1]), (q[0], y + yb, q[1]), (p[0], y + yb, p[1]), (nn[0], .1, nn[1]))
        p, q = A + nn * .16, B + nn * .16; _qa(m, lat2(VAN_CU, np.linalg.norm(q - p) / U, 5), (p[0], y + .012, p[1]), (q[0], y + .012, q[1]), (B[0], y + .012, B[1]), (A[0], y + .012, A[1]), (0, 1, 0))
        h_ = [(t0, t1) for j, t0, t1 in ho if j == i]; doan = [(0., 1.)]
        for t0, t1 in h_: doan = [(u0, u1) for v0, v1 in doan for u0, u1 in ((v0, min(v1, t0)), (max(v0, t1), v1)) if u1 - u0 > .08]
        for t0, t1 in doan: lan_can(m, a + e * t0, a + e * t1, y, r_)
        (tx, tz), tr = tru; g = math.atan2(a[0] - tx, a[1] - tz)
        if a[1] > tz - 1: thanh(m, (tx + tr * math.sin(g), y - 2.5, tz + tr * .86 * math.cos(g)), (a[0] - .4 * math.sin(g), y - .42, a[1] - .4 * math.cos(g)), .26, .28, GO_X)
    for x, z, t, dy in den_: den_treo(m, x, y - .45, z, t, dy, .12)
    MH[k] = m
def canh_gan(ds, p): D = np.array(ds); n = len(D); r = []; [r.append((np.linalg.norm(D[i] + (D[(i + 1) % n] - D[i]) * t - p), i, t)) for i in range(n) for t in np.linspace(0, 1, 41)]; return min(r)
def ho_lan(ds, p, rong):                                                           # mo lan can quanh diem p
    D = np.array(ds); n = len(D); o = []
    for i in range(n):
        t = np.linspace(0, 1, 81); q = D[i] + (D[(i + 1) % n] - D[i]) * t[:, None]; v = np.hypot(*(q - np.array(p)).T) < rong / 2
        if v.any(): o.append((i, float(t[v].min()) if t[v].min() > .02 else 0., float(t[v].max()) if t[v].max() < .98 else 1.))
    return o
TX, TW, TZ0, TZ1 = THANG; HO1 = ho_lan(SAN1, (TX, -7.75), TW + .3) + ho_lan(SAN1, (CAU1[0][0] + .3, CAU1[0][2] + .1), 2.5); HO2 = ho_lan(SAN2, (CAU1[1][0], CAU1[1][2]), 2.5) + ho_lan(SAN2, (CAU2[0][0], CAU2[0][2]), 2.5)
san_go('san_1', SAN1, H1, HO1, (C1, 4.4), 1, ((-27.4, -9.2, .62, .5), (-23.4, -7.6, .55, .25), (-16.2, -9.6, .62, .5))); san_go('san_2', SAN2, H2, HO2, (C2, 3.2), 2, ((-8.4, -14.8, .6, .5), (-3.2, -13.8, .6, .7)))
m = MH['san_1']; co_vai(m, -25.5, H1 - .25, -7.55, .74, .3); co_vai(MH['san_2'], -5.6, H2 - .25, -13.45, .6, .3)
for e in (-TW / 2, TW / 2): thanh(m, (TX + e, -.1, TZ1), (TX + e, H1 - .05, TZ0 + .1), .16, .22, GO_X2); ong(m, [(TX + e, 1.0, TZ1 - .1), (TX + e, 1.0 + H1 / 2 - .1, (TZ0 + TZ1) / 2), (TX + e, H1 + 1.0, TZ0)], [.055] * 3, THUNG_D, 6); [hop6(m, TX + e - .08, TX + e + .08, H1 * t - .1, H1 * t + 1.1, TZ1 + (TZ0 - TZ1) * t + .08, TZ1 + (TZ0 - TZ1) * t - .08, GO_S2) for t in (.02, .5)]
for t in np.linspace(.06, .97, 12): z = TZ1 + (TZ0 - TZ1) * t; hop6(m, TX - TW / 2, TX + TW / 2, H1 * t - .06, H1 * t + .06, z + .22, z - .2, GO_X2, VAN_SAN)
def nha(k, x, zf, zb, w, y, hw, hz, hoi, RH, cua=True, ra=1.25):
    """nha go tren san: vach go cua so sang (PixelLab), cot goc, dam, mai ngoc cong"""
    m = M(at); x0, x1 = x - w / 2, x + w / 2; a = VA if cua else VA.crop((0, 0, 98, VA.height)); _qa(m, a.resize((round(w / U), round(hw * .839 / U)), 0), (x0, y, zf), (x1, y, zf), (x1, y + hw, zf), (x0, y + hw, zf), (0, 0, 1)); tb = VB.resize((round((zf - zb) / U), round(hw * .839 / U)), 0)
    _qa(m, tb, (x1, y, zf), (x1, y, zb), (x1, y + hw, zb), (x1, y + hw, zf), (1, 0, 0)); _qa(m, tb, (x0, y, zb), (x0, y, zf), (x0, y + hw, zf), (x0, y + hw, zb), (-1, 0, 0)); _qa(m, tb, (x1, y, zb), (x0, y, zb), (x0, y + hw, zb), (x1, y + hw, zb), (0, 0, -1))
    for xx_ in (x0, x1): [hop6(m, xx_ - .17, xx_ + .17, y, y + hw + .15, z + .17, z - .17, GO_S2) for z in (zf, zb)]
    hop6(m, x0 - .1, x1 + .1, y, y + .22, zf + .14, zf - .05, GO_X); hop6(m, x0 - .5, x1 + .5, y + hw - .16, y + hw + .14, zf + .2, zf - .2, GO_X2); hop6(m, x0 - .3, x1 + .3, y + hw - .28, y + hw - .16, zf + .17, zf - .1, DONG)
    for s in (-1, 1): thanh(m, (x + s * (w / 2 - .05), y + hw - 1.1, zf + .1), (x + s * (w / 2 + .75), y + hw - .05, zf + .5), .13, .15, GO_X); den_treo(m, x + s * (w / 2 + .62), y + hw - .05, zf + .55, .44, .12, .12, DG2)
    MH[k] = m; m = M(at); zc = (zf + zb) / 2; mai_lon(m, x0 - ra, x1 + ra, zc, (zf - zb) / 2 + hz, y + hw + .18, RH, hoi, .75, kt=1.35); MH['mai_' + k] = m
nha('nha_lon', -22.4, -10.5, -14.4, 8.0, H1, 3.1, .95, (2.1, 2.1), 2.2); nha('nha_nho', -5.2, -17.0, -20.2, 5.8, H2, 2.8, .85, (1.7, 1.7), 1.9, ra=1.0)

# ======================== cau treo ========================
def cau_treo(k, A, B, w, vong_, la=.16, cot_a=True, cot_b=True):
    m = M(at); A, B = np.array(A, float), np.array(B, float); d = B - A; L = math.hypot(d[0], d[2]); s = np.array((-d[2], 0, d[0])) / L * w / 2; i0 = len(m.v); f = lambda t, h=0.: A + d * t + np.array((0, h - vong_ * 4 * t * (1 - t), 0)); n = round(L / .36)
    for i in range(n):                                                           # van cau, moi tam lech mot chut
        t = (i + .5) / n; du = .07 * math.sin(i * 2.3); p = f(t); thanh(m, p - s * 1.04 + d / L * du - (0, .05, 0), p + s * 1.04 + d / L * du * .4 - (0, .05, 0), .30, .07, (VAN_SAN, BAN_M, VAN_CU)[i * 5 % 3].crop((0, 0, 60, 8)))
    T = np.linspace(0, 1, max(7, round(L / .9)))
    for sd in (-1, 1):
        ong(m, [f(t, -.1) + s * sd for t in T], [.07] * len(T), THUNG_D, 6); ong(m, [f(t, 1.02 - .16 * 4 * t * (1 - t)) + s * sd * 1.06 for t in T], [.075] * len(T), THUNG_D, 6)
        for t in T[1:-1]: ong(m, [f(t, -.1) + s * sd, f(t, .45) + s * sd * 1.06, f(t, 1.0 - .16 * 4 * t * (1 - t)) + s * sd * 1.06], [.035] * 3, THUNG_D, 5)
    vai_rung(m, i0, lambda p: la * (lambda t: 4 * t * (1 - t) if 0 < t < 1 else 0)(float(((np.asarray(p) - A) @ d) / (d @ d))), 0)
    for P_, co_ in ((A, cot_a), (B, cot_b)):
        if co_: [hop6(m, q[0] - .14, q[0] + .14, q[1] - .4, q[1] + 1.35, q[2] + .14, q[2] - .14, GO_S2) or hop6(m, q[0] - .19, q[0] + .19, q[1] + .86, q[1] + 1.1, q[2] + .19, q[2] - .19, THUNG_N) for q in (P_ + s * 1.06, P_ - s * 1.06)]
    MH[k] = m
cau_treo('cau_1', *CAU1, 1.9, .32, .10); cau_treo('cau_2', *CAU2, 1.9, .75)
den_treo(MH['cau_2'], 4.0, 5.0, -17.9, .5, .3, .2); den_treo(MH['cau_2'], 8.0, 4.4, -18.9, .5, .3, .2)
m = M(at); A = np.array((-.9, H2, -14.8)); D_ = np.array((.80, 0, .60)); s = np.array((-.60, 0, .80)) * .85                   # cau dut: van rủ xuong, day thong xuong dat
def ru(t): return A + D_ * (3.6 * math.sin(min(1, t) * 1.45)) + np.array((0, -4.3 * t ** 1.7, 0))
for i in range(11):
    if i in (6, 9): continue
    t = (i + .3) / 11; p = ru(t); thanh(m, p - s * (1 if i % 4 else .6), p + s * (1 if i % 3 else .7) + np.array((0, .1 * math.sin(i * 3), 0)), .28, .07, VAN_CU.crop((0, 0, 60, 8)))
for sd in (-1, 1): ong(m, [ru(t) + s * sd for t in np.linspace(0, 1.06 if sd > 0 else .92, 11)], [.065] * 11, THUNG_D, 6); ong(m, [ru(t) + s * sd + np.array((0, 1.0 * (1 - t) ** 1.5 + .12, 0)) for t in np.linspace(0, .72, 9)], [.06] * 9, THUNG_D, 6); q = A + s * sd; hop6(m, q[0] - .14, q[0] + .14, H2 - .4, H2 + 1.35, q[2] + .14, q[2] - .14, GO_S2)
vai_rung(m, 0, lambda p: .5 * min(1, max(0, (H2 - .3 - p[1]) / 3.5)), 0); MH['cau_dut'] = m

# ======================== tan la ========================
def tan_(k, ds, hat=0):
    m = M(at)
    for i, (im, x, y, z, tl) in enumerate(ds): la_cum(m, im if (i + hat) % 2 else ImageOps.mirror(im), x, y, z, 22, 7, tl)
    MH[k] = m
CLV, TLV = toi(CL, (1.0, 1.06, .84)), toi(TL, (1.22, 1.10, .86))
tan_('tan_nha', [(TL, -30.6, 7.2, -11.6, 1.05), (CLV, -33.2, 5.4, -12.6, 1.0), (TLV, -30.0, 9.6, -13.8, 1.15), (TL, -14.2, 8.6, -14.6, 1.0), (CLV, -27.0, 10.4, -14.4, 1.05), (TLV, -17.6, 10.6, -14.8, 1.05), (CL, -22.4, 11.0, -15.4, 1.15), (TL, -33.6, 9.4, -16.4, 1.35), (TLV, -24.8, 13.0, -17.2, 1.3), (TL, -18.0, 13.2, -17.4, 1.3), (CL, -12.6, 11.2, -17.8, 1.15), (TL, -29.0, 13.8, -18.4, 1.35)])
tan_('tan_hai', [(TLV, -10.6, 9.8, -20.0, 1.0), (CLV, .4, 9.0, -20.4, .95), (TL, -5.0, 11.0, -20.8, 1.1), (TL, 2.8, 10.6, -22.4, 1.1), (CL, -8.6, 12.4, -22.4, 1.15), (TLV, -1.4, 12.8, -23.0, 1.2)], 1)
m = M(at)                                                                         # day leo rủ tu tan
for x, y, z, tl in ((-31.4, 8.0, -10.6, .9), (-13.6, 9.2, -13.6, .85), (-27.4, 10.8, -13.2, .7), (1.2, 9.6, -19.4, .85), (-10.4, 10.0, -19.0, .8)): i0 = len(m.v); w, h = LEO.width * U * tl, LEO.height * U * DOC * tl; _qa(m, LEO, (x - w / 2, y - h, z), (x + w / 2, y - h, z), (x + w / 2, y, z), (x - w / 2, y, z), (0, 0, 1)); vai_rung(m, i0, lambda p: .3 * max(0, (y - p[1]) / h))
MH['tan_leo'] = m

# ======================== go do, van xe, xe cay, do lat vat ========================
_g = VO_N.resize((384, 192), Image.LANCZOS); _g = np.array(toi(_g, (1.12, 1.06, .98), .3)).astype(float); _a = np.arange(192) / 192 * 2 * math.pi - math.pi / 2; _s = np.sin(_a)[:, None, None]       # vo than do: tren sang, duoi toi, lung phu reu
_r = nd.gaussian_filter(np.random.default_rng(9).standard_normal((96, 192)), 2.2, mode='wrap'); _r = np.kron(_r / _r.std(), np.ones((2, 2))); _L = (lum(_g) / 110)[..., None]; _m = (_s[..., 0] * 1.5 + _r * .55) > 1.2; _g[..., :3] = np.where(_m[..., None], np.array([118., 136, 48]) * np.clip(_L, .5, 1.3), _g[..., :3]) * (.80 + .34 * _s); VO_DO = Image.fromarray(_g.clip(0, 255).astype(np.uint8))
LEO_N = LEO.crop((0, 0, LEO.width, 34))
def than_do(k, A, B, R, seed):
    """than cay lon da do: vo xu xi, tren sang duoi toi, lung phu reu, hai mat cua thay van, day leo vat"""
    m = M(at); A, B = np.array(A, float), np.array(B, float); d = (B - A); L = np.linalg.norm(d); d /= L; r_ = np.random.default_rng(seed); n = round(L / .7); T = np.linspace(0, 1, n + 1); V = 24; s = np.array((-d[2], 0, d[0])); s = s if s[2] > 0 else -s; w = np.cross(s, d); w = w if w[1] > 0 else -w; u = np.array((0, 1., 0))
    on_ = nd.gaussian_filter(r_.standard_normal((V, n + 1)), (1.4, 1.6), mode=('wrap', 'nearest')); on_ /= on_.std(); P = np.zeros((V + 1, n + 1, 3)); uv = np.zeros((V + 1, n + 1, 2)); tex = lat2(VO_DO, L / U + 2, 192)
    for i in range(V + 1):
        a = i / V * 2 * math.pi - math.pi / 2
        for j, t in enumerate(T): R_ = R * (1 - .10 * t) * (1 + .035 * on_[i % V, j] + .03 * math.sin(a * 5 + t * 6)); P[i, j] = A + d * L * t + s * math.cos(a) * R_ + w * math.sin(a) * R_; uv[i, j] = (L * t / U, i / V * 191)
    luoi(m, P, tex, uv, dao=np.dot(np.cross(d, s), w) > 0)
    for P_, sd, j in ((A, -1, 0), (B, 1, -1)):
        E = P[:, j][::-1 if sd * np.dot(np.cross(s, w), d) < 0 else 1]; Q = np.zeros((4, V + 1, 3)); ur = np.zeros((4, V + 1, 2)); rr = MGS.width / 2 - 1.5
        for i, f in enumerate((1, .7, .34, .004)):
            for q in range(V + 1): v = E[q] - P_; Q[i, q] = P_ + v * f + d * sd * .02; ur[i, q] = (MGS.width / 2 + rr * f * (v @ s) / R, MGS.height / 2 - rr * f * (v @ w) / R)
        luoi(m, Q, MGS, ur)
    for t, a, l, r0 in ((.35, .7, 1.3, .36), (.62, 1.3, .9, .3), (.82, .3, 1.1, .26)): p = A + d * L * t; e = s * math.cos(a) + w * math.sin(a); ong(m, [p + e * R * .8, p + e * (R + l * .6), p + e * (R + l) + d * .3], [r0, r0 * .85, r0 * .7], VO_N, 8, 60)
    for t, tl in ((.22, .9), (.55, .8), (.8, .9)): i0 = len(m.v); p = A + d * L * t + s * (R * .74) + w * (R * .72); w_, h = LEO_N.width * U * tl / 2, LEO_N.height * U * DOC * tl; e = d if d[0] > 0 else -d; _qa(m, LEO_N, tuple(p - e * w_ - u * h + s * R * .34), tuple(p + e * w_ - u * h + s * R * .34), tuple(p + e * w_), tuple(p - e * w_), (0, .3, 1)); vai_rung(m, i0, lambda q: .1)
    MH[k] = m
DO1, DO2 = ((23.4, 2.0, -24.4), (37.6, 1.8, -33.0), 2.1), ((30.6, 1.8, -17.6), (45.6, 1.6, -26.4), 1.9); than_do('cay_do_1', *DO1, 1); than_do('cay_do_2', *DO2, 2)
m = M(at); r_ = np.random.default_rng(4)                                          # van xe xep gon, co thanh ke
for x in (-2.4, 0, 2.4): hop6(m, x - .16, x + .16, 0, .22, 1.35, -1.35, GO_S2)
for h in range(5):
    for i in range(5 - (h > 2)): du = r_.uniform(-.22, .22); z = (i - (4 - (h > 2)) / 2) * .54; hop6(m, -3.2 + du, 3.2 + du, .24 + h * .27, .24 + h * .27 + .19, z + .25, z - .25, toi(VAN_SAN, (1 + .05 * ((h + i) % 3),) * 3), VAN_SAN, toi(DAU.resize((14, 6)), (1.2, 1.15, 1.)))
    if h < 4: [hop6(m, x - .07, x + .07, .43 + h * .27, .51 + h * .27, 1.2, -1.2, GO_X) for x in (-2.2, 2.2)]
MH['van_xe'] = m
def cuoi(m, x, y, z, r, seed, tex=None):                                          # hon cuoi 3D
    r_ = np.random.default_rng(seed); kx, ky, kz = r * r_.uniform(.85, 1.25), r * r_.uniform(.6, .85), r * r_.uniform(.75, 1.05); f = r_.uniform(.86, 1.1, (5, 8)); f[:, -1] = f[:, 0]; P = np.zeros((5, 8, 3)); uv = np.zeros((5, 8, 2)); o = r_.integers(0, 120)
    for i, v in enumerate(np.linspace(-.4, math.pi / 2, 5)):
        for j, a in enumerate(np.linspace(0, 2 * math.pi, 8)): P[i, j] = (x + kx * math.cos(v) * math.sin(a) * f[i, j], y + ky * math.sin(v) * (f[i, j] if i < 4 else 1), z + kz * math.cos(v) * math.cos(a) * f[i, j]); uv[i, j] = (o + j * 4, 4 + i * 4)
    luoi(m, P, tex or SOI_DA, uv)
CNON = toi(a5('cay_non2'), (1.04, .98, .80))
def cay_con(k, seed, tl):
    """cay con moi trong: mo dat, vong da, hai coc tre buoc khan xanh"""
    m = M(at); r_ = np.random.default_rng(seed); im = ImageOps.mirror(CNON) if seed % 2 else CNON; phong_m(m, im, 20, 4); h = im.height * U * DOC * tl; m.v = [np.asarray(p) * tl + (0, .16, 0) for p in m.v]; vai_rung(m, 0, lambda p: .42 * max(0, min(1, (p[1] - h * .45) / (h * .4))), 0)
    P = np.array([[(1.08 * f * math.sin(a), .34 * (1 - f * f) ** .7 + .01, .95 * f * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)] for f in (1, .8, .5, .02)]); luoi(m, P, DAT_T, np.array([[(64 + 60 * p[0], 32 + 30 * p[2]) for p in r] for r in P]))
    n = 11; [cuoi(m, 1.16 * math.sin(a), .04, 1.02 * math.cos(a), r_.uniform(.2, .28), seed * 20 + i, (SOI_DA, DA_S, DA_O)[i % 5 % 3]) for i, a in enumerate(np.linspace(0, 2 * math.pi, n, endpoint=False))]
    for x in (-.40, .40): ong(m, [(x, 0, .16), (x * .92, h * .24, .14), (x * .86, h * .47, .12)], [.075, .07, .066], TRE_N, 6)
    y = h * .36; ong(m, [(-.5, y, .24), (0, y + .03, .26), (.5, y, .24)], [.05] * 3, TRE_N, 6)
    for x in (-.37, .02, .37): hop6(m, x - .11, x + .11, y - .10, y + .13, .34, .05, KHAN.crop((20, 4, 28, 12)))
    i0 = len(m.v); _qa(m, KHAN.crop((90, 2, 98, 16)), (.06, y - .62, .38), (.24, y - .56, .40), (.16, y, .35), (0, y, .35), (0, 0, 1)); _qa(m, KHAN_T.crop((120, 2, 128, 16)), (-.2, y - .46, .37), (-.04, y - .52, .37), (.06, y, .345), (-.08, y, .345), (0, 0, 1)); vai_rung(m, i0, lambda p: .5 * max(0, y - p[1])); MH[k] = m
for i, tl in enumerate((.70, .76, .66)): cay_con(f'con_{i}', i + 1, tl)
def vat(k, im, R, st, tl, la=None):
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(p) * tl for p in m.v]
    if la: y0, y1, v = la; vai_rung(m, 0, lambda p: v * max(0, min(1, (p[1] - y0) / (y1 - y0))), 0)
    MH[k] = m
vat('xe_cay', toi(a5('xe_cay2'), (1.0, .98, .86)), 26, 4, .74, (1.9, 3.8, .3)); vat('xo', XO, 11, 3, 1.0); vat('xeng', XENG, 8, 3, .86); vat('binh', BINH, 10, 3, .95); TN = toi(a5('thung_nuoc'), (.92, .9, .86)); vat('thung_go', TN, 14, 4, .84); vat('thung_go_b', ImageOps.mirror(TN), 14, 4, .74)
CH = a5('cay_chay'); vat('chay_a', CH, 12, 4, 1.0); vat('chay_b', ImageOps.mirror(CH), 12, 4, .8); vat('chay_c', toi(CH.crop((0, 66, CH.width, CH.height)).crop(CH.crop((0, 66, CH.width, CH.height)).getbbox()), (1.1, 1.06, 1.06)), 12, 4, .8)
m = M(at); dun_khoi(m, toi(a2('bia'), (1.06, 1., .96)), .3, 0, 0, 0, .86); MH['bia'] = m; m = M(at); dun_khoi(m, toi(a2('gia_vk'), (1.3, 1.5, 1.3), .25), .35, 0, 0, 0, .8); MH['gia_cung'] = m; m = M(at); dun_khoi(m, a2('thung_ten'), .6, 0, 0, 0, .66); MH['thung_ten'] = m
_b = a2('bia'); VB_ = _b.crop((6, 0, 62, 56)); VB_ = VB_.crop(VB_.getbbox()); m = M(at); dun_khoi(m, VB_, .22, 0, 0, 0, .8); MH['bia_than'] = m
m = M(at); hop6(m, -1.5, 1.5, .62, .78, .36, -.36, GO_X, VAN_SAN); [hop6(m, s * 1.15 - .12, s * 1.15 + .12, 0, .62, .28, -.28, GO_S2) for s in (-1, 1)]; MH['ghe'] = m
m = M(at); hop6(m, -1.2, 1.2, 1.0, 1.16, .7, -.7, GO_X, VAN_SAN); [hop6(m, s * 1.0 - .12, s * 1.0 + .12, 0, 1.0, z + .12, z - .12, GO_S2) for s in (-1, 1) for z in (-.5, .5)]; hop6(m, -1.0, 1.0, .3, .4, .06, -.06, GO_T); i0 = len(m.v); dun_khoi(m, a2('thung_ten'), .3, .6, 1.16, .05, .36); [thanh(m, (-1.0 + .16 * i, 1.2, -.4), (-.5 + .16 * i, 1.2, .5), .05, .05, GO_X2) for i in range(3)]; MH['ban_ten'] = m
khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .9)), 12, 4, .86, .3); khoi('cay_hong', a3('cay_hong2'), 22, 5, .84, .3); khoi('bui_vang', toi(a3('bui_vang'), (1., .95, .8)), 14, 4, 1.0, .35); DD = toi(a3('da_dung'), (.8, .8, .8)); khoi('da_dung', DD, 16, 4, .9); khoi('da_dung_nho', ImageOps.mirror(DD), 14, 4, .6); khoi('da_to', REU, 18, 4, 1.5); khoi('hoa_hong_to', bo_co(anh('hoa_hong'), 7), 16, 4, 1.3, .3)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('san_1', 'san_2', 'nha_lon', 'mai_nha_lon', 'nha_nho', 'mai_nha_nho', 'cau_1', 'cau_2', 'cau_dut', 'tan_nha', 'tan_hai', 'tan_leo', 'cay_do_1', 'cay_do_2'): add(k, 0, 0)
add('ct_nha', *C1); add('ct_hai', *C2)
for i, (x, z, *_) in enumerate(GOC): add(f'goc_{i}', x, z)
for i, (x, z) in enumerate(CON): add(f'con_{i % 3}', x, z)
add('xe_cay', 5.6, 9.9); add('van_xe', 30.8, -11.2, q=-4)
add('xo', 23.0, -3.4); add('xeng', 21.8, -2.6); add('xo', 12.2, 24.0); add('xeng', 5.2, -5.2); add('binh', 31.2, 9.0); add('thung_go', 26.2, -11.0); add('thung_go_b', 2.8, 10.6); add('xo', 3.0, 8.4); add('xeng', 30.2, 21.6); add('thung_go', 24.4, 21.0)
add('bia', -12.2, 10.8, q=-48); add('bia', -11.0, 13.2, q=-48); add('gia_cung', -9.2, -5.8, q=-8); add('thung_go', -6.2, -5.6); add('thung_ten', -11.8, -5.4); add('gia_cung', -28.0, 17.8, q=12); add('thung_ten', -30.2, 16.8); add('thung_go_b', -20.6, 15.6); add('ban_ten', -23.2, 16.0, q=-6); add('ghe', -23.2, 14.6, q=-6); add('ghe', -19.6, 22.4, q=4); add('thung_ten', -22.8, 10.4)
add('bia_than', -25.4, -10.35, .75); add('bia_than', -16.9, -10.9, .55, 34)
for x, z, k in ((-35.4, -6.2, 'chay_a'), (-37.6, -1.6, 'chay_b'), (-36.4, 10.6, 'chay_b'), (-34.8, 13.6, 'chay_c'), (-39.8, 8.6, 'chay_a'), (-41.0, -5.0, 'chay_a'), (-42.6, 2.8, 'chay_b'), (-44.4, 12.6, 'chay_a'), (-45.6, -2.6, 'chay_b'), (-39.4, 15.6, 'chay_b'), (-38.6, -10.8, 'chay_b'), (-47.6, 6.4, 'chay_a'), (-34.4, -2.4, 'chay_c'), (-43.6, -11.6, 'chay_a'), (-48.8, 12, 'chay_b'), (-49, -8, 'chay_a')): add(k, x, z)
for x, z, k in ((1.6, -10.6, 'goc_nho_b'), (13.0, 8.0, 'goc_nho_b'), (32.4, 3.2 - 4.6 + 1.0, 'goc_nho_b'), (36.4, -14.6, 'goc_nho'), (3.6, 17.6, 'goc_nho'), (21.6, -27.6, 'goc_nho'), (18.8, -17.2, 'goc_nho_b'), (36.6, 12.4, 'goc_nho'), (25.2, 25.6, 'goc_nho_b'), (6.6, -27.4, 'goc_nho')): add(k, x, z)
for x, z, k in ((30.6, -28.4, 'bui_la'), (34.4, -28.0, 'da_to'), (37.0, -25.4, 'bui_la'), (39.0, -14.4, 'bui_la'), (33.6, -25.2, 'duong_xi'), (28.8, -20.6, 'duong_xi')): add(k, x, z)
# --- bui, hoa, da ---
for x_, z_, k in ((-30.2, -8.2, 'duong_xi'), (-31.6, -5.6, 'hoa_hong'), (-29.2, -6.4, 'hoa_trang'), (-27.0, -6.3, 'duong_xi_nho'), (-33.0, -9.0, 'bui_la'), (-23.8, -6.9, 'duong_xi_nho'), (-22.0, -7.2, 'duong_xi'), (-16.4, -7.4, 'duong_xi'), (-14.6, -8.6, 'hoa_trang'), (-13.2, -10.4, 'hoa_trang'), (-12.4, -7.4, 'duong_xi_nho'), (-10.6, -11.6, 'bui_hoa'), (-8.4, -11.4, 'duong_xi'), (-3.4, -11.0, 'hoa_trang'), (-1.0, -11.2, 'duong_xi'), (-5.6, -11.6, 'da_reu'), (.6, -9.4, 'hoa_hong'), (-31.8, -2.6, 'da_reu_nho'), (-3.4, -4.6, 'bui_hoa'), (-1.6, -6.6, 'duong_xi_nho'),
                  (-8.6, 13.0, 'bui_la'), (-7.2, 14.4, 'hoa_hong_to'), (-7.4, 10.8, 'hoa_trang'), (-5.6, 16.6, 'duong_xi'), (-25.4, 9.6, 'hoa_trang'), (-29.0, 10.2, 'duong_xi'), (-31.4, 13.2, 'duong_xi_nho'), (-2.4, 10.4, 'hoa_trang'), (-1.6, 13.4, 'duong_xi_nho'), (-14.6, 18.6, 'hoa_trang'), (-12.6, 19.4, 'duong_xi_nho'), (-9.8, 20.8, 'hoa_hong_to'), (-26.4, 21.4, 'hoa_hong'), (-29.0, 22.2, 'bui_la'), (-31.6, 20.4, 'duong_xi'), (-15.6, 24.4, 'da_dung_nho'), (-6.0, 22.0, 'da_to'), (-3.4, 23.4, 'da_dung'), (-.4, 22.6, 'duong_xi'), (-1.6, 18.8, 'hoa_hong'),
                  (12.6, -13.0, 'duong_xi_nho'), (9.0, -11.8, 'hoa_trang'), (7.0, -12.6, 'duong_xi_nho'), (23.6, -13.2, 'hoa_trang'), (24.6, -12.0, 'duong_xi_nho'), (12.4, -4.9, 'duong_xi_nho'), (17.0, -3.5, 'hoa_trang'), (22.6, -6.6, 'duong_xi_nho'), (27.0, 6.8, 'duong_xi_nho'), (25.6, 8.4, 'hoa_trang'), (33.4, 14.2, 'duong_xi'), (35.2, 15.8, 'da_dung_nho'), (34.6, 12.0, 'hoa_trang'), (14.0, 9.0, 'duong_xi_nho'), (8.8, 19.8, 'hoa_trang'), (10.6, 20.4, 'duong_xi_nho'), (16.8, 21.2, 'duong_xi_nho'), (23.4, 21.0 - .6, 'duong_xi_nho'), (36.0, -8.4, 'da_reu'), (35.8, -11.6, 'hoa_trang'), (30.6, 24.6, 'duong_xi'), (3.2, 20.6, 'da_dung_nho'), (3.4, 13.4, 'duong_xi_nho'), (10.0, -18.0, 'duong_xi'), (18.2, -18.6, 'hoa_trang'), (17.4, -25.2, 'duong_xi')): add(k, x_, z_)
r_ = np.random.default_rng(22); DC = [(x, z) for k, x, _, z, _ in P]
for _ in range(700):                                                               # bui day vien tay nam va mep nam
    x, z = r_.uniform(-33, 38), r_.uniform(21, 37)
    if z < 25.8 and x > -32.4: continue
    if min(math.hypot((x - a) * .62, z - b) for a, b in DC) < 1.12: continue
    if z < 28.2: DC.append((x, z)); add(('duong_xi_nho', 'da_reu_nho', 'duong_xi_nho', 'bui_la_nho')[int(r_.integers(4))], x, z); continue
    DC.append((x, z)); add(('duong_xi_nho', 'hoa_trang', 'bui_la_nho', 'duong_xi', 'bui_hoa', 'bui_vang', 'hoa_hong', 'da_reu_nho', 'bui_la_nho')[int(r_.integers(9))], x, z)
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_xanh', 'cay_xanh_to']
for x, z, k in ((-37.6, 20.8, 'chay_b'), (-38.6, 28.4, 'cay_rung'), (-34.2, 25.4, 'chay_c'), (-41.6, 18.0, 'chay_a'), (-43.4, 27.4, 'cay_xanh')): add(k, x, z)
for i, x_ in enumerate(np.arange(-46, 47, 4.4)):                                  # rung bac
    z0 = -27.6 if x_ < 3 else -32.4; add(CAYS[(i * 5) % 6], x_ + rng.uniform(-.8, .8), z0 + rng.uniform(-.8, .6)); add(CAYS[(i * 5 + 2) % 6], x_ + 2.2 + rng.uniform(-.8, .8), z0 - 4.6); add(('cay_xanh_to', 'cay_rung_to')[i % 2], x_ + rng.uniform(-.8, .8), z0 - 9.4)
for i, (x, z) in enumerate(((-35.6, -18.6), (-40.2, -16.0), (-44.6, -20.4), (-37.6, -23.4), (-14.2, -23.4), (-11.6, -25.0), (2.4, -25.4), (-30.4, -22.2))): add(CAYS[(i * 3) % 6], x, z)
for i, z_ in enumerate(np.arange(-26, 28, 5.4)):                                  # rung dong: chua duong vao
    if not -2.5 < z_ < 9: add(CAYS[(i * 2) % 6], 42.4 + rng.uniform(-.6, .9), z_)
    add(CAYS[(i + 3) % 6], 47.4 + rng.uniform(-1, 1), z_ + 2.0) if not -2 < z_ + 2 < 9 else None
for z in (-.4, 9.2): add('cay_xanh', 41.4, z); add('bui_la', 38.6, z)
for x, z in ((38.2, -6.6), (38.8, 11.6), (38.4, 16.8), (38.6, 19.6), (38.0, -11.8)): add(('bui_la', 'duong_xi', 'bui_hoa')[int(abs(z)) % 3], x, z)
for i, x_ in enumerate(np.arange(-46, 46, 3.1)): add(('bui_la_nho', 'bui_la', 'duong_xi')[i % 3], x_ + rng.uniform(-.6, .6), 31.8 + rng.uniform(-.4, .8)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x_ + rng.uniform(-.6, .6), 35.2 + rng.uniform(-.4, .8))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = {f'goc_{i}': [(R * 2.0, R * 1.3, 0, 0), (R * 1.3, R * 2.0, 0, 0), (R * 1.72, R * 1.72, 0, 0)] for i, (x, z, R, H, _) in enumerate(GOC) if i}
HV.update({f'con_{i}': [(2.3, 1.9, 0, 0)] for i in range(3)}, xe_cay=[(4.6, 1.5, 0, -.1)], van_xe=[(7.0, 2.9, 0, 0)], xo=[(1.0, .8, 0, 0)], xeng=[(1.0, .7, 0, 0)], binh=[(1.0, .7, 0, 0)], thung_go=[(1.5, .9, 0, -.1)], thung_go_b=[(1.4, .8, 0, -.1)], bia=[(1.7, .9, 0, -.2)], gia_cung=[(3.2, .8, 0, -.1)], thung_ten=[(1.3, .8, 0, -.2)], ban_ten=[(2.6, 1.5, 0, 0)], ghe=[(3.0, .8, 0, 0)],
          goc_nho=[(2.6, 1.5, 0, -.1)], goc_nho_b=[(2.0, 1.2, 0, -.1)], da_to=[(4.0, 1.8, 0, -.1)], da_dung=[(3.0, 1.4, 0, 0)], da_dung_nho=[(2.0, 1.0, 0, 0)], da_reu=[(3.0, 1.3, 0, -.1)], da_reu_nho=[(1.8, .9, 0, 0)], hoa_hong=[(2.2, 1.0, 0, 0)], hoa_hong_to=[(3.2, 1.4, 0, 0)], bui_la=[(4.0, 1.2, 0, 0)])
SP = (32.4, 4.2); tan_ds = ['tan_nha', 'tan_hai', 'tan_leo', 'ct_nha', 'ct_hai']; mai_ = ['mai_nha_lon', 'mai_nha_nho']; nha_ = ['nha_lon', 'nha_nho', 'san_1', 'san_2', 'cau_1', 'cau_2', 'cau_dut']; cay_ = [k for k in MH if k in CAYS + ['cay_xoe2', 'cay_tang', 'chay_a', 'chay_b']]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ds + cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_tan': (RES + 'bang_mau.png', tan_ds), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'ThuOc', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-34.6, -27.0), gioi_max=(35.4, 24.8), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'thu_oc.tscn')

# ======================== canh ========================
TEP = OUT + 'thu_oc.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('tan_cay', 's_tan'), ('do_hoa_nhe', 's_nhe'), ('mat_cao', 's_cao'), ('ten_bay', 's_ten'), ('loi_dan', 's_dan')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia'); ext('Shader', 'res://canh/khong_khi/khoi_xa.gdshader', 'sh_khoi_xa'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_vat")', '[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_tan")')
for k, bk in (('mat_cg', 2.2), ('mat_cay', 4.6), ('mat_mai', 3.0), ('mat_tan', 3.4)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + ('\nshader_parameter/cao_mo = 7.8' if k == 'mat_tan' else '') + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'; pv2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:g}' for p in ds for v in p) + ')'
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan"){NL}chi_trong = {r2(-32, 1.4, -26, -7.4)}')
MC3 = bau(GOC[0][0], GOC[0][1], 3.45, 3.45, 16)
N_.append(f'[node name="MatCaoSan1" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {H1}{NL}da_giac = {pv2(SAN1)}{NL}bac = Array[Rect2]([{r2(TX - TW / 2 - .1, TX + TW / 2 + .1, TZ0 + .1, TZ1)}]){NL}phia_thap = PackedStringArray("nam")')
N_.append(f'[node name="MatCaoSan2" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {H2}{NL}da_giac = {pv2(SAN2)}'); N_.append(f'[node name="MatCaoGoc1" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cao = {H3 + .04:g}{NL}da_giac = {pv2(MC3)}')
def noi_dai(A, B, e=.25): A, B = np.array(A), np.array(B); d = (B - A) / np.linalg.norm((B - A)[[0, 2]]) * e; return [A - d * [1, 0, 1], B + d * [1, 0, 1]]
for i, (q, v) in enumerate(((CAU1, .32), (CAU2, .75)), 1): e = noi_dai(*q); N_.append(f'[node name="MatCaoCau{i}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}cau = PackedVector3Array({", ".join(f"{a:g}" for p in e for a in p)}){NL}cau_rong = 2.1{NL}cau_vong = {v}')
# ---- ranh va cham ----
RANH = []; R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
def ranh_doan(a, b, day=.4, them=.3): a, b = np.array(a, float), np.array(b, float); c_ = (a + b) / 2; d_ = b - a; RANH.append((float(np.hypot(*d_)) + them, day, float(c_[0]), float(c_[1]), -math.degrees(math.atan2(d_[1], d_[0]))))
def ranh_vong(ds, ho):
    n = len(ds)
    for i in range(n):
        a, b = np.array(ds[i]), np.array(ds[(i + 1) % n]); e = b - a; doan = [(0., 1.)]
        for t0, t1 in [(t0, t1) for j, t0, t1 in ho if j == i]: doan = [(u0, u1) for v0, v1 in doan for u0, u1 in ((v0, min(v1, t0)), (max(v0, t1), v1)) if u1 - u0 > .04]
        for t0, t1 in doan: ranh_doan(a + e * t0, a + e * t1, .3, .1)
ranh_vong(SAN1, HO1); ranh_vong(SAN2, HO2); ranh_vong(MC3, ho_lan(MC3, (CAU2[1][0], CAU2[1][2]), 2.6))
for A, B in (CAU1, CAU2):                                                          # hai ben cau
    A, B = np.array(A)[[0, 2]], np.array(B)[[0, 2]]; d = (B - A) / np.linalg.norm(B - A); s = np.array((-d[1], d[0])) * 1.22; [ranh_doan(A + s * q + d * .65, B + s * q - d * .65, .3, 0) for q in (-1, 1)]
for e in (-1, 1): ranh_doan((TX + e * (TW / 2 + .2), TZ0 - .1), (TX + e * (TW / 2 + .2), TZ1 - .1), .25, 0)
R_(-26.5, -18.3, -16, -10.2); R_(-8.3, -2.1, -22, -16.7)                           # hai nha
for ds in ([(-34.2, -14.0), (-29.6, -12.6)], [(-14.4, -13.0), (-10.2, -14.2)], [(.6, -16.4), (2.0, -15.8), (10.4, -18.0)], [(17.6, -23.0), (19.6, -26.8), (22.6, -27.2)]):
    for a, b in zip(ds, ds[1:]): ranh_doan(a, b, .6)
for A, B, R in (DO1, DO2): ranh_doan((A[0], A[2]), (B[0], B[2]), R * 1.9, -.2)
ranh_doan((30.2, -27.4), (38, -24.6), .6); R_(-36, -32.6, 15.6, 28); R_(-36.5, -33.6, -14, -.4); R_(-36.5, -33.6, 7.8, 16); R_(36, 38, -30, .6); R_(36, 38, 7.8, 28)
ranh_doan((2.9, -11.8), (.4, -13.6), .8)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 16, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 4, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(15, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(240, 192)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
# ---- den ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
NG = '0.86, 1, 0.5'
den('DenNha1T', -26.6, H1 + 2.2, -9.0, 1.3, 5.2); den('DenNha1P', -18.0, H1 + 2.2, -9.0, 1.3, 5.2); den('DenNha2T', -8.4, H2 + 2.0, -15.4, 1.1, 4.6); den('DenNha2P', -2.0, H2 + 2.0, -15.4, 1.1, 4.6)
den('DenSan1T', -27.2, 2.2, -8.0, 1.5, 5.4, NG); den('DenSan1P', -16.0, 2.2, -8.4, 1.5, 5.4, NG); den('DenSan2', -5.4, 2.4, -12.6, 1.5, 5.6, NG); den('DenCau', 5.6, 3.4, -17.6, 1.1, 5.0, NG)
den('ThanHong1', -36.2, .5, -4.0, .7, 4.0, '1, 0.42, 0.16'); den('ThanHong2', -36.4, .5, 11.4, .7, 4.0, '1, 0.42, 0.16')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.22'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 19)')
for i, (x_, z_, q_) in enumerate(((-29, -1, 30), (-12, 6, 28), (-25, 12, 30), (3, 10, 28), (25, -17, 29), (24, 2, 27), (10, 18, 29))): N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_khoi_xa"]{NL}shader = ExtResource("sh_khoi_xa"){NL}shader_parameter/mau = Color(0.56, 0.54, 0.52, 1){NL}shader_parameter/manh = 0.16'); SR_.append(f'[sub_resource type="QuadMesh" id="q_khoi_xa"]{NL}material = SubResource("m_khoi_xa"){NL}size = Vector2(9, 18)')
for i, (x_, z_) in enumerate(((-41.0, -9.0), (-44.0, 10.0), (-46.0, 0.0))): N_.append(f'[node name="KhoiTro{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 9, {z_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_khoi_xa")')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them
NGUOI = [('CuocDat', 'trong_cay', (4.6, 0, -2.6), RG(.6, 7.0)), ('TuoiCay', 'tuoi_cay', (9.5, 0, -4.2), 'rieng = 0.6\nhuong_dung = "trai"\nnhip = 6.0'), ('LamVuonTrai', 'lam_vuon', (28.2, 0, -3.8), RG(.4, 7.0)),
         ('TuoiCayDong', 'tuoi_cay', (31.8, 0, 10.6), 'rieng = 0.6\nhuong_dung = "trai"\nnhip = 6.0'), ('DapDat', 'trong_cay', (11.8, 0, 16.4), RG(.6, 7.0)), ('GoiRe', 'hai_thuoc', (25.2, 0, 23.0), RG(.4, 6.0)), ('DayXe', 'ban_nam', (2.4, 0, 12.4 - .6 + .8), RG(.3, 7.0)),
         ('CungThuTrai', 'cung_thu', (-20.2, 0, 11.0), 'huong_dung = "phai"\nnhip = 6.0\nchu_ky = 3.4'), ('VotTen', 'ban_nam_ngoi', (-23.6, .16, 14.7), RG(.3, 7.0)), ('BeNgoi', 'tre_con_ngoi', (-19.2, .16, 22.5), RG(.5, 9.0, '\nco = 0.8')),
         ('TanBinh', 'thi_sinh_nu', (-8.4, 0, -3.8), 'rieng = 0.0\nhuong_dung = "len"'), ('GacThang', 'linh_gac', (-16.6, 0, -2.6), RG(.3, 6.0)), ('BaGiuNha', 'ba_gia', (-24.8, H1, -8.9), RG(.3, 6.0)), ('CanhGac', 'thi_sinh_nam', (-3.6, H2, -15.0), RG(.2, 7.0)),
         ('BeTrenGoc', 'be_tren_goc', (15.2, H3 + .04, -20.4), RG(.4, 8.0, '\nco = 0.78')), ('ChepTen', 'thu_sinh', (21.4, 0, 22.0), 'rieng = 0.0\nhuong_dung = "len"'),
         ('KheoVan', 'phu_ganh', [(32.6, 3.4, 2, 'trai'), (14.0, 3.4, 0, ''), (-2.0, 3.6, 4, 'len'), (-17.0, 1.2, 5, 'len'), (-2.0, 5.0, 0, ''), (14.0, 5.0, 3, 'xuong')], 'toc = 1.2'),
         ('BeChayTrai', 'tre_con', [(-14.6, 7.8, 1, 'xuong'), (-26.6, 7.8, 2, 'phai'), (-28.8, 1.8, 0, ''), (-11.0, .6, 2, 'trai'), (-4.4, 8.4, 1, 'xuong')], 'toc = 2.3\nco = 0.78')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="TenBay" type="Node3D" parent="." node_paths=PackedStringArray("nguoi")]{NL}script = ExtResource("s_ten"){NL}nguoi = NodePath("../CungThuTrai"){NL}tu = Vector3(-19.2, 1.95, 11.04){NL}den = Vector3(-12.4, 1.98, 11.0){NL}chu_ky = 3.4{NL}nhip = 6.0')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Ít lâu sau trận cháy rừng, Truy Phong Trại đã trồng cây trở lại."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, kh, them in (('Dong', 35.2, 'toi = "res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.4, 0, 0)\nhuong_vao = "trai"'), ('Tay', -34.2, 'toi = "res://canh/moc/rung_tro/rung_tro.tscn"\ncong_den = "Dong"', 'vao = Vector3(3.6, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3(1.2, 5, 7.4)'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_}, 0, 4.2){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-28.6, 1.8, -5.6), (-9.8, 1.8, 14.0), (-25.0, 1.6, 10.0), (14.6, 1.6, 9.2), (24.4, 1.6, -12.4)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.25, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.66, 0.66, 0.46, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.88, 0.66, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 62.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('script = ExtResource("mq")\n', 'script = ExtResource("mq")\nvung_lui = ' + r2(-33, 16, -27, -1.2) + '\n'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_rung_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
