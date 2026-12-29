"""Ban do Moc 02 - Thanh Lam thanh: Dai Tuyen Nguoi (anh chot gen_ai/ban_do/moc/y_tuong/dai_tuyen_nguoi_chot.png,
   bo cuc user duyet 19/12: gen_ai/ban_do/moc/dai_tuyen_nguoi/ban_phac_bo_cuc.png). Do nghe chung: tools/moc_chung.py.
   py tools/moc_dai_tuyen.py <thu-muc-project>   ->  canh/moc/dai_tuyen_moc/  (ten khac ban Kim canh/kim/dai_tuyen_nguoi)
   Giua: san dau tron, vanh van nan quat, rao coc quan re. Bac: dai giam khao mai ngoc, buoc len duoc; lo da vong sau dai. Bon co thu,
   khan dai bac re. Tay nam: ban ghi danh. Dong: bia ten. Dong -> Cong Chinh. Khong co quai."""
from moc_chung import *
import moc_chung
from ban_do import _qa

AI2 = G + '/gen_ai/ban_do/moc/dai_tuyen_nguoi/ai/'
OUT = G + '/canh/moc/dai_tuyen_moc/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/moc/dai_tuyen_moc/'
rng = np.random.default_rng(202); moc_chung.rng = rng
CS_ = (0., 5.); R1, R2, RR = 10.6, 14.0, 14.35                                    # tam san, ban kinh dat, vanh van, rao
CT = [(-22.4, -14., 1.14), (22.4, -14., 1.14), (-14.8, -25., .86), (14.8, -25., .86)]
CAO = 1.3; DX_, DZ0, DZ1 = 7.6, -17.6, -10.6; BT = 2.2; BZ = -8.4                 # dai: nua rong, sau, truoc; bac thang
W0, D0 = 108., 92.
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = (xx + .5) * U - W0 / 2, (yy + .5) * U - D0 / 2
N = lambda s, chia=4: on(s, chia, (H_, W_))
san = co(H_, W_)
def mep(a, b, c_, e, k=.16): return np.maximum(np.maximum(a - XX, XX - b), np.maximum(c_ - ZZ, ZZ - e)) + N(1.6) * k + N(5) * k * .8
DA_V = [(12, 60, 2.6, 7.4), (-60, -12, 2.6, 7.4), (-3, 3, 17, 60), (-2.8, 2.8, -60, -18.4), (-11.6, 11.6, -21.2, -18.2), (8.6, 11.6, -21.2, -3.6), (-11.6, -8.6, -21.2, -3.6)]
DA_ = da(H_, W_) * (1 + .05 * N(7) + .03 * N(2))[..., None]
kd = np.full((H_, W_), 99.)
for v in DA_V: kd = np.minimum(kd, mep(*v))
s_ = kd < 0; san[s_] = DA_[s_]; v_ = (kd >= 0) & (kd < .12); san[v_] *= .62; v_ = (kd < 0) & (kd > -.14); san[v_] *= .86
reu = (kd < 0) & (N(4) * .6 + N(1) * .35 - np.clip(-kd, 0, 2) * .9 > .35); san[reu] = san[reu] * .35 + co(H_, W_)[reu] * .62
# --- dat mon quanh san, duoi goc cay, cho dong nguoi ---
MD = np.array(Image.open(G + '/gen_ai/ban_do/moc/y_tuong/dai_tuyen_nguoi_chot.png').convert('RGB').crop((207, 179, 339, 219))).astype(float)   # manh dat san dau cua chinh anh chot
MD /= np.stack([nd.gaussian_filter(MD[..., i], 9, mode='nearest') for i in range(3)], -1); MD = np.concatenate([MD, MD[:, ::-1]], 1); MD = np.concatenate([MD, MD[::-1]], 0)
def dat(h, w, mau):
    o = lat_so(MD, h, w)
    for dx, dy in ((61, 23), (143, 51)): b = lat_so(np.roll(MD, (dy, dx), (0, 1)), h, w); k_ = on(6, hw=(h, w)) > .25; o = np.where(k_[..., None], b, o)
    return (1 + (o - 1) * 1.15) * np.array(mau)
DAT = dat(H_, W_, (203., 148, 94)) * (1 + .035 * N(12) + .02 * N(3))[..., None]
rad = np.hypot(XX - CS_[0], ZZ - CS_[1]); goc = np.arctan2(ZZ - CS_[1], XX - CS_[0])
q = np.maximum.reduce([np.exp(-((rad - 15.2) / 1.7) ** 2) * 1.15, np.exp(-(((XX + 20) / 5.2) ** 2 + ((ZZ - 14.5) / 2.8) ** 2)) * 1.4, np.exp(-(((XX - 18.4) / 2.6) ** 2 + ((ZZ - 11.6) / 1.8) ** 2)) * 1.2, np.exp(-(((np.abs(XX) - 17.0) / 4.4) ** 2 + ((ZZ + 4.2) / 2.2) ** 2)) * 1.3] +
                      [np.exp(-(((XX - x) / (6.6 * t)) ** 2 + ((ZZ - z - 1.4) / (5.6 * t)) ** 2)) * 1.25 for x, z, t in CT]) + N(4) * .17 + N(1.2) * .13
s_ = (q > .74) & (kd > .05); san[s_] = (DAT * np.array([.84, .86, .84]))[s_]; v_ = (q > .64) & (q <= .74) & (kd > .05); san[v_] = san[v_] * .55 + (DAT * .72)[v_] * .45
# --- vanh van nan quat ---
NV = 92; ta = (goc / (2 * math.pi) * NV) % NV; iv = ta.astype(int) % NV; fr = ta - np.floor(ta); nw = 2 * math.pi * rad / NV / U                         # nw: be rong van (px)
hang_ = np.array([HANG[i] for i in rng.integers(0, len(HANG), NV)]); lv = rng.integers(0, 256, NV); sv = 1 + rng.uniform(-.09, .09, NV); mv = rng.uniform(-1, 1, NV)
a_, b_ = hang_[iv, 0], hang_[iv, 1]; g_v = vl[np.clip((a_ + fr * (b_ - a_)).astype(int), 0, 255), ((rad / U).astype(int) + lv[iv]) % 256] * sv[iv]
kh = fr * nw; g_v = np.where(kh < 1.1, g_v * .5, np.where(kh < 2.2, g_v * 1.1, g_v))
for r_ in (R1 + .62, R2 - .42):                                                    # hai hang dinh tre
    g_v = np.where((np.abs(rad - r_) < .05) & (np.abs(kh - nw / 2) < 1.2), g_v * .55, g_v)
VV = np.clip(g_v, .3, 1.4)[..., None] * np.array((166., 114., 80.)); VV += (mv[iv] * 5)[..., None] * np.array([1, .6, .2]); VV[..., 2] += (1 - np.clip(g_v, 0, 1)) * 22
w_ = (rad >= R1) & (rad < R2); san[w_] = VV[w_]
ngoai = (rad >= R2); san *= (1 - .46 * np.exp(-(rad - R2).clip(0) / .2) * ngoai)[..., None]; v_ = (rad < R2) & (rad > R2 - .09); san[v_] *= 1.16; v_ = (rad >= R2) & (rad < R2 + .14); san[v_] *= .55
# --- vien da + san dat ---
DL2 = da(H_, W_, .42); nd_ = 88; td = (goc / (2 * math.pi) * nd_) % 1; v_ = (rad >= R1 - .34) & (rad < R1 + .02); san[v_] = (DL2 * np.array([1.12, 1.1, 1.06]))[v_]; v_ = v_ & ((td < .055) | (rad > R1 - .02) | (rad < R1 - .30)); san[v_] *= .58
d_ = rad < R1 - .34; san[d_] = DAT[d_]; san *= (1 - .3 * np.exp(-(R1 - .34 - rad).clip(0) / .25) * d_)[..., None]
co_ria = (np.abs(rad - R1 + .2) < .55 + N(1) * .2) & (N(3) > 1.35) & (N(.7) > -.5); san[co_ria] = co(H_, W_)[co_ria] * .95                             # co moc o khe vien da
# --- bong la: bac dam nhat, nang xuyen tan ---
gan = np.zeros((H_, W_))
for x, z, t in CT: gan = np.maximum(gan, np.exp(-((XX - x) / (9.0 * t)) ** 2 - ((ZZ - z - 4.0) / (8.0 * t)) ** 2))
gan = np.maximum(gan, np.clip((np.abs(XX) - 25) / 8, 0, .85)); gan = np.maximum(gan, np.clip((-ZZ - 23) / 8, 0, .8)); gan = np.maximum(gan, np.clip((ZZ - 24) / 8, 0, .6))
gan = np.maximum(gan, np.exp(-((XX + 8) / 5.5) ** 2 - ((ZZ + 2.0) / 4.2) ** 2) * .78); gan = np.maximum(gan, np.exp(-((XX - 9.4) / 4.4) ** 2 - ((ZZ + 2.2) / 3.4) ** 2) * .66)
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 + gan * 1.55 - 1.05
for nguong, he in ((0, .80), (.5, .86)): s_ = q > nguong; san[s_] *= np.array([he * .96, he, he * 1.04])
nang = (q < -.55) & (gan > .15); san[nang] *= np.array([1.13, 1.09, .98])
# --- vet toi chan vat ---
VC = np.zeros((H_, W_), bool)
for x, z, t in CT: VC |= (((XX - x) / (4.2 * t)) ** 2 + ((ZZ - z) / (3.4 * t)) ** 2) < 1
VC |= (np.abs(XX) < DX_ + .1) & (ZZ > DZ0) & (ZZ < DZ1 + .1); VC |= (np.abs(XX + 21.1) < 2.2) & (np.abs(ZZ - 15.1) < .8)
for s in (-1, 1):
    for i in range(3): VC |= (np.abs(XX - s * (15.6 + 2 * i)) < 2.6) & (np.abs(ZZ + 5.8 + 2 * i) < .9)
san *= (1 - .38 * np.exp(-nd.distance_transform_edt(~VC) * U / .7))[..., None]
nen = Image.fromarray(san.clip(0, 255).astype(np.uint8))
def rai(n, f):
    for _ in range(n):
        x, z = f(); l = KL[rng.integers(len(KL))]; X, Y = px(x, z); bg = Image.new('RGBA', l.size, (30, 34, 20, 0)); bg.putalpha(l.getchannel('A').point(lambda v: v * 90 // 255)); nen.paste(bg, (X + 1, Y + 1), bg); nen.paste(l, (X, Y), l)
for x, z, t in CT: rai(round(170 * t), lambda: (x + rng.normal(0, 4.6), z + 5 + rng.normal(0, 4.0)))
rai(340, lambda: (rng.uniform(-36, 36), rng.uniform(-32, 30)))
nen.save(OUT + 'nen.png'); Image.fromarray(co(384, 384).clip(0, 255).astype(np.uint8)).save(OUT + 'co_ngoai.png'); la_rung(OUT + 'la_rung.png')

# ======================== hinh rieng cua map ========================
a2 = lambda k: anh(k, AI2)
DG_ = a2('den_go'); CO_LA = a2('co_la'); LC = a2('lan_can'); BGK = a2('ban_gk'); VX_ = a2('vai_xanh'); VX_ = VX_.crop((4, 4, VX_.width - 4, VX_.height - 4))
_d = a2('do_dk'); _c = np.array(_d)[..., 3].any(0).astype(int); _e = np.flatnonzero(np.diff(np.concatenate(([0], _c, [0])))); DO = [(lambda b: b.crop(b.getbbox()))(_d.crop((a, 0, b, _d.height))) for a, b in zip(_e[::2], _e[1::2]) if b - a > 8]
print('do ghi danh', [d.size for d in DO], 'lan can', LC.size, 'ban', BGK.size, 'co', CO_LA.size, 'vai', VX_.size)
DAY = toi(DG, (1.35, 1.2, .95)).crop((0, 4, 216, 10))                                # day thung

# ======================== co thu, tan la ========================
than('co_thu_p', 8, True, 1.14, [((-2.0, 2.2), (-4.4, 3.0), (-7.4, 5.0), .62), ((-.8, 2.6), (-1.6, 5.0), (-1.0, 7.4), .55)])          # cay dong: re lon chay ve phia san (-x)
than('co_thu_t', 3, False, 1.14, [((2.0, 2.2), (4.4, 3.0), (7.4, 5.0), .62), ((.8, 2.6), (1.6, 5.0), (1.0, 7.4), .55)])
than('co_thu_p2', 12, True, .86); than('co_thu_t2', 17, False, .86)
tan('tan_t', -1); tan('tan_p', 1)

# ======================== dai giam khao (goc mesh: tam dai, z that = z + -14.1) ========================
ZD_ = (DZ0 + DZ1) / 2; za, zb = DZ1 - ZD_, DZ0 - ZD_
m = M(at)
hop6(m, -DX_ - .12, DX_ + .12, 0, .28, za + .12, zb - .12, DA_K, DA_T); hop6(m, -DX_, DX_, .28, CAO - .16, za, zb, VAN_D); hop6(m, -DX_ - .18, DX_ + .18, CAO - .16, CAO, za + .18, zb - .18, GO_X, VAN_S)
for x_ in np.linspace(-DX_ + .1, DX_ - .1, 9):
    if abs(x_) > BT + .2: hop6(m, x_ - .15, x_ + .15, .2, CAO - .1, za + .1, za - .1, GO_S)
for s in (-1, 1):
    for z_ in np.linspace(zb + .1, za - .1, 5): hop6(m, s * DX_ - .1, s * DX_ + .1, .2, CAO - .1, z_ + .15, z_ - .15, GO_S)
    tl = (DX_ - BT - .35) / (LC.width * U); dun_khoi(m, LC, .16, s * (DX_ + BT + .35) / 2, CAO, za - .06, tl)                        # lan can truoc
    L2 = LC.crop((0, 0, round(LC.width * .68), LC.height)); i0 = len(m.v); tl2 = (za - zb) / (L2.width * U); dun_khoi(m, L2, .16, 0, CAO, 0, tl2)
    m.v[i0:] = [np.array((p[0], CAO + (p[1] - CAO) * tl / tl2, p[2])) for p in m.v[i0:]]; xoay_m(m, 90, s * (DX_ - .08), (za + zb) / 2, i0)
    for x_ in (BT + .2, DX_ - .1): hop6(m, s * x_ - .2, s * x_ + .2, CAO, CAO + 1.55, za + .1, za - .3, GO_S); hop6(m, s * x_ - .26, s * x_ + .26, CAO + 1.55, CAO + 1.7, za + .16, za - .36, DONG)
i0 = len(m.v); cau_thang(m, BT * 2 - .3, CAO, BZ - DZ1, VAN_S, GO_X, VAN_N, GO_X, w_ma=.34, h_ma=.3, h_bac=.22); xoay_m(m, 0, 0, BZ - ZD_, i0)
HC = CAO + 5.4; BUC = .42; ZT, ZS = 1.5, -3.1                                                   # cot truoc, cot sau
for x_ in (-6.0, -3.5, 3.5, 6.0): hop6(m, x_ - .22, x_ + .22, CAO, HC, ZT + .22, ZT - .22, GO_S); hop6(m, x_ - .32, x_ + .32, CAO, CAO + .34, ZT + .32, ZT - .32, DA_T); hop6(m, x_ - .27, x_ + .27, HC - .9, HC - .74, ZT + .27, ZT - .27, DONG)
for x_ in (-6.0, -2.4, 2.4, 6.0): hop6(m, x_ - .2, x_ + .2, CAO, HC, ZS + .2, ZS - .2, GO_S)
for s in (-1, 1): thanh(m, (s * 3.5, HC - 1.5, ZT), (s * 2.5, HC - .5, ZT), .16, .2, GO_X); thanh(m, (s * 6.0, HC - 1.4, ZT), (s * 6.9, HC - .2, ZT), .16, .2, GO_X)
hop6(m, -6.0, 6.0, CAO, HC - .3, ZS + .1, ZS - .1, VAN_N); hop6(m, -6.1, 6.1, CAO + 1.15, CAO + 1.35, ZS + .18, ZS - .1, GO_X)                         # vach sau
for s in (-1, 1): dun_khoi(m, CSN, .12, s * 4.2, CAO + 2.2, ZS + .22, .66)
hop6(m, -2.3, 2.3, CAO + 4.12, CAO + 4.26, ZS + .42, ZS + .28, GO_X); co_vai(m, 0, CAO + 4.15, ZS + .36, .92, .16, hai=False, im=VX_)
for z_ in (ZT, ZS): hop6(m, -6.7, 6.7, HC - .42, HC, z_ + .2, z_ - .2, GO_X)
tlc = 3.25 / (CHAM.width * U); hc_ = CHAM.height * U * DOC * tlc; [dun_khoi(m, CHAM, .14, s * 1.64, HC - .4 - hc_, ZT + .16, tlc) for s in (-1, 1)]
hop6(m, -3.4, 3.4, CAO, CAO + BUC, .42, ZS + .1, GO_X, VAN_S)                                          # buc cho giam khao
for x_ in np.linspace(-6.3, 6.3, 12): hop6(m, x_ - .13, x_ + .13, HC - .04, HC + .22, ZT + .7, ZT + .1, DAU)
hop6(m, -6.6, 6.6, HC, HC + .26, ZT + .05, ZS - .05, GO_T)
YN = mai_c(m, 1.16, HC + .38, (ZT + ZS) / 2, 3.0)
for x_ in (-4.75, 4.75): den_treo(m, x_, HC - .42, ZT + .42, .56, .25, .12, DG_)
dun_khoi(m, BGK, 1.0, 0, CAO, 1.5, .74)                                             # ban giam khao
MH['dai'] = m

# ======================== khan dai bac re ========================
def khan_dai(k, s, seed):
    """ba bac van tren goi re, cao dan ve phia goc cay; goc mesh (s*15.6, -5.6)"""
    r_ = np.random.default_rng(seed); m = M(at)
    for i in range(3):
        cx, cz, h = s * 2.0 * i, -2.0 * i, .42 + .52 * i; hop6(m, cx - 2.6, cx + 2.6, 0, h - .12, cz + .72, cz - 1.5, VAN_N); hop6(m, cx - 2.7, cx + 2.7, h - .12, h, cz + .82, cz - 1.5, GO_X, VAN_S)
        n = 12; X = np.linspace(cx - 3.0, cx + 3.0, n); D = np.stack([X, .16 + h * .34 + .1 * np.sin(X * 1.7 + i + seed), cz + .86 + .12 * np.sin(X * 1.1 + seed)], -1)
        ong(m, D, .2 + .06 * np.sin(np.linspace(0, math.pi, n)), VO_N, 7, int(r_.integers(0, 60)), .9)                                # re om mep truoc
    for (a, b, c_, r0) in (((2.9, -.4), (3.6, 1.0), (2.2, 2.0), .34), ((-2.9, .2), (-3.9, .8), (-4.6, 1.6), .26), ((6.4, -5.2), (7.6, -2.8), (6.6, -1.0), .42), ((4.8, -2.4), (5.6, -1.0), (4.4, .6), .34)):
        D = cong_muot([(a[0] * s, a[1] - 1.4), (a[0] * s, a[1]), (b[0] * s, b[1]), (c_[0] * s, c_[1])], .42); t = np.linspace(0, 1, len(D))
        ong(m, np.stack([D[:, 0], .5 * (1 - t) + .1 + .07 * np.sin(t * 8), D[:, 1]], -1), r0 * (1 - .75 * t ** 1.4), VO_N, 8, int(r_.integers(0, 60)), .9)
    MH[k] = m
khan_dai('khan_dai_p', 1, 4); khan_dai('khan_dai_t', -1, 9)

# ======================== rao coc quan re quanh san ========================
HO = ((0, 11), (90, 13), (180, 11), (270, 14), (314, 9), (226, 9)); hoho = lambda g: any(abs((g - h + 180) % 360 - 180) < t for h, t in HO)
P_R = lambda g, r=RR: (CS_[0] + r * math.cos(math.radians(g)), CS_[1] + r * math.sin(math.radians(g)))
DAUT = toi(GO_X.crop((30, 2, 42, 14)), (1.28, 1.62, 1.75))
def coc(m, x, z, h, r=.21, n=7):
    g = np.linspace(0, 2 * math.pi, n + 1); ax, ay = at.patch(GO_S); w = GO_S.width / n; bx, by = at.patch(DAUT)
    for a, b, j in zip(g, g[1:], range(n)):
        p, q_ = (x + r * math.sin(a), z + r * math.cos(a)), (x + r * math.sin(b), z + r * math.cos(b)); c_ = (a + b) / 2; hp = min(GO_S.height - 1, h / U / DOC)
        m.quad((p[0], 0, p[1]), (q_[0], 0, q_[1]), (q_[0], h, q_[1]), (p[0], h, p[1]), (ax + j * w + .02, ay + .5, ax + (j + 1) * w - .02, ay + hp), (math.sin(c_), 0, math.cos(c_)))
        m.quad((p[0], h, p[1]), (q_[0], h, q_[1]), (x, h + .02, z), (x, h + .02, z), (bx + 1, by + 1, bx + 10, by + 10), (0, 1, 0))
gs = [g for g in np.arange(0, 360, 7.5) if not hoho(g)]; m = M(at); r_ = np.random.default_rng(31); RANH = []; CUM = []
for g in gs:
    if CUM and abs(g - CUM[-1][-1] - 7.5) < .1: CUM[-1].append(g)
    else: CUM.append([g])
for cu in CUM:
    for j, g in enumerate(cu):
        dau = j in (0, len(cu) - 1); x, z = P_R(g); coc(m, x, z, (1.5 if dau else 1.02) + r_.uniform(-.08, .1), .27 if dau else .2)
    if len(cu) < 2: continue
    T_ = np.linspace(cu[0], cu[-1], max(4, (len(cu) - 1) * 5 + 1))
    for pha, y0, r0 in ((0, .62, .125), (math.pi, .5, .11), (1.7, .2, .15)):          # ba soi re xoan qua cac coc
        f = math.pi / 7.5; D = []
        for g in T_: a = (g - cu[0]) * f + pha; x, z = P_R(g, RR + .25 * math.cos(a) + .04 * math.sin(a * 2.3)); D.append((x, max(.08, y0 + .17 * math.sin(a * .97) + .05 * math.sin(a * 2.1)), z))
        ong(m, D, np.array([r0 * (1 + .25 * math.sin(i * 1.9)) for i in range(len(D))]), VO_N, 6, int(r_.integers(0, 60)))
    k_ = max(1, math.ceil((cu[-1] - cu[0]) / 15))
    for j in range(k_):                                                              # hop va cham: tung day cung
        g0, g1 = cu[0] + (cu[-1] - cu[0]) * j / k_, cu[0] + (cu[-1] - cu[0]) * (j + 1) / k_; gm = (g0 + g1) / 2; x, z = P_R(gm); RANH.append((2 * RR * math.sin(math.radians((g1 - g0) / 2)) + .4, .5, x, z, 90 - gm))
MH['rao_san'] = m

# ======================== den, day co, bia, gia, ban ghi danh, choi cay, re lon ========================
cot_den('cot_den_t', -1, DG_, .56); cot_den('cot_den_p', 1, DG_, .56)
def day_co(k, A, B, vong, ds, tl=.52, dens=()):
    """day thung tu A toi B treo co la xanh (ds) va long den (dens)"""
    m = M(at); A, B = np.array(A, float), np.array(B, float); n = 16; t = np.linspace(0, 1, n + 1); p = A + (B - A) * t[:, None]; p[:, 1] -= vong * 4 * t * (1 - t); i0 = len(m.v)
    for a, b in zip(p, p[1:]): thanh(m, a, b, .09, .09, DAY)
    vai_rung(m, i0, lambda q_: .06); at_ = lambda d: p[int(d * n)] + (p[min(n, int(d * n) + 1)] - p[int(d * n)]) * (d * n - int(d * n))
    for d in ds:
        u_ = at_(d); i0 = len(m.v); hop6(m, u_[0] - .62, u_[0] + .62, u_[1] - .2, u_[1] - .1, u_[2] + .06, u_[2] - .04, GO_X); vai_rung(m, i0, lambda q_: .06); co_vai(m, u_[0], u_[1] - .16, u_[2] + .02, tl, .46, im=CO_LA)
    for d in dens: u_ = at_(d); den_treo(m, u_[0], u_[1], u_[2], .46, .3, .2, DG_)
    MH[k] = m
for s, k in ((-1, 't'), (1, 'p')):
    day_co('day_' + k, (s * 19.5, 8.7, -11.0), (s * 7.4, CAO + 6.5, -12.4), .9, (.24, .56), dens=(.8,)); day_co('day2_' + k, (s * 12.9, 8.4, -23.4), (s * 7.0, CAO + 6.4, -17.0), .5, (.5,))
day_co('day_bac', (-12.6, 8.0, -23.2), (12.6, 8.0, -23.2), 1.2, (.22, .78), dens=(.36, .64))
def vat(k, im, day_, tl): m = M(at); dun_khoi(m, im, day_, 0, 0, 0, tl); MH[k] = m
vat('bia', a2('bia'), .3, .74); vat('gia_vk', a2('gia_vk'), .35, .74); vat('thung_ten', a2('thung_ten'), .6, .62); vat('hu', a2('hu'), .7, .7)
BX = toi(BAT, (.42, .78, .50)); SOC = Image.new('RGBA', BAT.size); [SOC.paste((BX if i % 2 else BAT).crop((i * 10, 0, i * 10 + 10, BAT.height)), (i * 10, 0)) for i in range(8)]
XANH = lat2(VX_.crop((2, 2, 20, 12)), 60, 8)
sap('ban_gd', [(DO[0], -1.35, .9, .95), (DO[1], -.45, .8, .95), (DO[2], .5, .9, .95), (DO[3], 1.45, .85, .95)], 4.8, 2.4, SOC, XANH)
co_vai(MH['ban_gd'], 0, 1.12, 1.3, .44, .1, hai=False, im=VX_)
m = M(at); hop6(m, -1.2, 1.2, .62, .78, .36, -.36, GO_X, VAN_S); [hop6(m, s * .95 - .1, s * .95 + .1, 0, .62, .28, -.28, GO_S) for s in (-1, 1)]; MH['ghe'] = m
def choi(k, s, h, tl):
    """choi tron tren than cay, co thang go"""
    m = M(at); ong(m, [(0, -.1, 0), (.1, h * .4, 0), (-.05, h * .8, 0), (0, h + 3.4, -.3)], [1.35, 1.0, .95, .8], VO_N, 11, 20); im = a2('nha_cay'); i0 = len(m.v); phong_m(m, im, 34, 5); m.v[i0:] = [np.asarray(p) * tl + np.array((0, h, .5)) for p in m.v[i0:]]
    for a in (-60, -20, 20, 60): x_, z_ = math.sin(math.radians(a)), math.cos(math.radians(a)); thanh(m, (x_ * .8, h - 1.7, z_ * .8), (x_ * 2.3, h + .1, z_ * 1.6 + .3), .2, .22, GO_X)
    for e in (-.36, .36): thanh(m, (s * 1.9 + e, 0, 2.9), (s * 1.0 + e, h + .2, 1.5), .11, .11, GO_X)
    for t in np.linspace(.08, .95, 9): hop6(m, s * (1.9 - .9 * t) - .36, s * (1.9 - .9 * t) + .36, (h + .2) * t, (h + .2) * t + .09, 2.95 - 1.4 * t, 2.83 - 1.4 * t, GO_X)
    for x, y, z, t in ((-2.6, h + 3.6, -1.2, .8), (2.4, h + 4.2, -1.6, .85), (0, h + 5.0, -2.4, 1.0)): la_cum(m, TL if s > 0 else ImageOps.mirror(TL), x, y, z, 20, 7, t)
    MH[k] = m
choi('choi_a', 1, 3.9, .92); choi('choi_b', -1, 5.0, .84)
def re_lon(k, s, seed):
    m = M(at); r_ = np.random.default_rng(seed)
    for ds, r0 in ((((-6.6, 1.8), (-3.2, -.6), (.6, -1.0), (4.0, .8), (6.2, .2)), .66), (((-6.2, 2.6), (-2.8, 1.5), (.8, 1.7), (3.6, 2.9)), .5), (((-4.0, -.2), (-2.6, -2.2), (-.4, -3.0), (1.6, -2.4)), .38), (((1.2, -.6), (2.4, -2.0), (4.2, -2.2)), .3)):
        D = cong_muot([(a * s, b) for a, b in ds], .45); t = np.linspace(0, 1, len(D)); ong(m, np.stack([D[:, 0], r0 * .45 + .5 * r0 * np.sin(t * 7 + seed) * (1 - t) + .12 - 2.6 * r0 * np.exp(-t / .07), D[:, 1]], -1), r0 * (1 - .8 * t ** 1.5), VO_N, 9, int(r_.integers(0, 60)), .9)
    MH[k] = m
re_lon('re_lon_t', 1, 2); re_lon('re_lon_p', -1, 5)

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for (x, z, t), k in zip(CT, ('co_thu_t', 'co_thu_p', 'co_thu_t2', 'co_thu_p2')): add(k, x, z); add('tan_' + k[7], x, z)
add('dai', 0, ZD_); add('rao_san', 0, 0); add('khan_dai_p', 15.6, -5.6); add('khan_dai_t', -15.6, -5.6)
for k in ('day_t', 'day_p', 'day2_t', 'day2_p', 'day_bac'): add(k, 0, 0)
for x_, z_, k in ((-3.8, -24, 'p'), (3.8, -24, 't'), (-12.8, -17, 'p'), (12.8, -17, 't'), (-12.6, -8.6, 'p'), (12.6, -8.6, 't'), (-17.6, 1.4, 'p'), (-17.6, 8.5, 'p'), (17.6, 8.5, 't'), (23.4, 1.4, 't'), (-4.2, 21.6, 'p'), (4.2, 21.6, 't'), (-28, 1.4, 'p'), (28, 8.5, 't')): add('cot_den_' + k, x_, z_)
for x_, z_ in ((17.4, -2.2), (18.8, -.2), (20.0, 1.2)): add('bia', x_, z_, 0, -48)
add('gia_vk', 18.2, 12.2, 0, -14); add('thung_ten', 15.7, 10.9); add('thung_ten', 21.2, 2.0); add('ban_gd', -21.1, 15.1, 0, 10); add('hu', -24.9, 15.6); add('ghe', -14.9, 17.0, 0, -12); add('ghe', -24.6, 18.4, 0, 8)
add('choi_a', -30.2, -23.6); add('choi_b', -25.6, -29.4); add('re_lon_t', -26.6, 24.4); add('re_lon_p', 26.0, 25.0)
for x_, z_ in ((-7.3, -9.4), (7.3, -9.4)): add('chau_hoa', x_, z_)
for x_, z_, k in ((-31.6, -13, 'cay_xanh'), (-31.8, -5, 'bui_la'), (31.6, -27, 'cay_rung'), (25, -28.6, 'cay_xanh_to'), (31.4, -20, 'cay_xoe'), (31.8, -8, 'cay_tang'), (-20.6, -30.6, 'cay_rung_to'), (8.6, -30.2, 'cay_xanh'), (-8.6, -30.2, 'cay_rung'), (-31.8, 12.6, 'bui_la'), (31.8, 13.4, 'bui_la'), (-31.4, 19.4, 'bui_la'), (31.4, 19.4, 'cay_xoe'),
                  (-27.6, -10.4, 'duong_xi'), (27.8, -10.8, 'duong_xi'), (-27.4, -3.4, 'hoa_hong'), (27.0, -4.2, 'hoa_hong'), (-29.0, -18.0, 'bui_la'), (28.6, -15.6, 'bui_la_nho'), (28.0, -23.6, 'hoa_hong'), (20.2, -22.4, 'bui_la_nho'), (-20.0, -22.2, 'duong_xi'),
                  (-6.6, -22.9, 'hoa_hong'), (6.6, -22.9, 'hoa_hong'), (-8.6, -23.4, 'bui_hoa'), (8.6, -23.6, 'bui_hoa'), (-4.4, -26.4, 'bui_hoa'), (4.6, -27.0, 'duong_xi'), (-15.4, -12.4, 'hoa_hong'), (15.4, -12.4, 'hoa_hong'), (-13.6, -14.4, 'duong_xi'), (13.6, -14.4, 'duong_xi'), (-15.2, -19.4, 'bui_hoa'), (15.4, -19.4, 'bui_hoa'),
                  (-12.6, -5.8, 'bui_hoa'), (12.6, -5.8, 'bui_hoa'), (-20.6, -1.0, 'bui_hoa'), (-23.6, -2.8, 'duong_xi'), (22.6, -3.8, 'duong_xi'), (25.0, -.6, 'bui_hoa'), (-25.2, .4, 'duong_xi_nho'), (30.4, -1.0, 'bui_la_nho'), (-30.2, -1.0, 'hoa_hong'),
                  (-27.6, 10.2, 'hoa_hong'), (-24.6, 10.0, 'bui_hoa'), (-27.2, 15.4, 'hoa_hong'), (-21.0, 9.8, 'duong_xi_nho'), (-22.6, 21.0, 'bui_hoa'), (-14.4, 19.8, 'duong_xi'), (-14.6, 22.2, 'da_reu'), (-11.6, 23.6, 'da_reu_nho'), (-10.2, 20.6, 'bui_hoa'), (-7.4, 22.6, 'hoa_hong'), (-6.0, 25.6, 'bui_hoa'), (-17.8, 25.0, 'hoa_hong'), (-20.4, 23.4, 'da_reu_nho'), (-13.0, 26.2, 'duong_xi'), (-9.6, 26.6, 'bui_la_nho'),
                  (7.4, 22.6, 'hoa_hong'), (10.2, 20.4, 'bui_hoa'), (6.0, 25.8, 'bui_hoa'), (12.4, 23.4, 'duong_xi'), (17.4, 20.2, 'da_reu'), (15.0, 18.2, 'duong_xi_nho'), (21.6, 17.6, 'da_reu'), (24.4, 19.6, 'bui_hoa'), (20.6, 21.4, 'hoa_hong'), (16.6, 24.8, 'bui_la_nho'), (10.2, 26.8, 'bui_la_nho'), (27.2, 15.6, 'hoa_hong'), (24.8, 10.4, 'bui_hoa'), (22.4, 13.8, 'duong_xi'), (29.6, 10.6, 'duong_xi_nho'), (28.6, 20.6, 'da_reu_nho')): add(k, x_, z_)
CAYS = ['cay_rung', 'cay_xanh', 'cay_xoe', 'cay_rung_to', 'cay_tang_to', 'cay_xanh_to']
for s in (-1, 1):
    for i, z_ in enumerate(np.arange(-31, 28, 5.2)):
        if not 0 < z_ < 12: add(CAYS[(i * 2 + (s > 0)) % 6], s * (37.6 + rng.uniform(-.6, .8)), z_); add(CAYS[(i + 3) % 6], s * (43.4 + rng.uniform(-1, 1)), z_ + 2.0)
        add(('cay_xanh_to', 'cay_rung_to')[i % 2], s * (50 + rng.uniform(-1, 1)), z_)
    for z_ in (-.4, 11.4): add('bui_la', s * 37.0, z_)
for i, x_ in enumerate(np.arange(-36, 37, 6.0)):
    if abs(x_) > 4: add(CAYS[(i * 5) % 6], x_ + rng.uniform(-.8, .8), -38.4 + rng.uniform(-.8, .6)); add(CAYS[(i * 5 + 2) % 6], x_ + 3 + rng.uniform(-.8, .8), -42.6)
for x_, z_, k in ((-12.2, -34.4, 'cay_xanh_to'), (-6.6, -35.4, 'cay_rung_to'), (6.8, -35.2, 'cay_xanh_to'), (12.6, -34.4, 'cay_rung_to'), (-3.4, -46.4, 'cay_xanh_to'), (3.2, -47.2, 'cay_rung_to'), (-.4, -49.6, 'cay_xanh_to'), (-1.6, -44.6, 'bui_la'), (1.8, -44.9, 'bui_la')): add(k, x_, z_)
for i, x_ in enumerate(np.arange(-40, 41, 3.1)):                                  # mep nam: bui thap, chua loi xuong Thung Lung Hoa
    if abs(x_) > 4.4: add(('bui_la_nho', 'duong_xi', 'bui_hoa', 'bui_la_nho', 'duong_xi', 'da_reu_nho')[i % 6], x_ + rng.uniform(-.6, .6), 30.6 + rng.uniform(-.3, .9))
    if abs(x_) > 6.6: add(('bui_la', 'hoa_hong', 'bui_la', 'bui_la', 'duong_xi')[i % 5], x_ + 1.0 + rng.uniform(-.6, .6), 33.4 + rng.uniform(-.5, .6)); add(('bui_la', 'bui_la', 'da_reu')[i % 3], x_ + rng.uniform(-.6, .6), 36.2 + rng.uniform(-.4, .8))
dung = {p[0] for p in P}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png')
mesh = {k: RES + f'{k}.obj' for k in MH}
def cth(sx, t): return [tuple(round(float(v), 2) for v in b) for b in ((7.0 * t, 5.4 * t, 0, 0), (3.0 * t, 1.6 * t, -3.4 * sx * t, 3.2 * t), (1.6 * t, 2.0 * t, 1.4 * sx * t, 3.6 * t), (2.4 * t, 2.4 * t, -4.6 * sx * t, -.4 * t))]
HV = dict(co_thu_p=cth(1, 1.14), co_thu_t=cth(-1, 1.14), co_thu_p2=cth(1, .86), co_thu_t2=cth(-1, .86),
          khan_dai_p=[(5.6, 2.4, 2.0 * i, -2.0 * i - .3) for i in range(3)], khan_dai_t=[(5.6, 2.4, -2.0 * i, -2.0 * i - .3) for i in range(3)],
          dai=[(15.4, .5, 0, zb + .1), (.5, 7.2, -DX_ + .1, 0), (.5, 7.2, DX_ - .1, 0), (5.4, .5, -4.95, za - .1), (5.4, .5, 4.95, za - .1), (.5, 2.3, -2.4, za + 1.1), (.5, 2.3, 2.4, za + 1.1), (5.4, 1.0, 0, 1.0), (.6, .6, -3.5, ZT), (.6, .6, 3.5, ZT), (.6, .6, -6., ZT), (.6, .6, 6., ZT)],
          cot_den_t=[(.8, .7, 0, 0)], cot_den_p=[(.8, .7, 0, 0)], bia=[(1.6, .9, 0, -.2)], gia_vk=[(3.0, .7, 0, -.1)], thung_ten=[(1.3, .8, 0, -.2)], ban_gd=[(5.1, 2.8, 0, 0)], hu=[(2.0, .9, 0, -.3)], ghe=[(2.5, .8, 0, 0)], choi_a=[(3.0, 2.2, 0, .2), (1.2, 1.4, 1.6, 2.2)], choi_b=[(3.0, 2.2, 0, .2), (1.2, 1.4, -1.6, 2.2)],
          re_lon_t=[(9.0, 2.2, -1.0, .6)], re_lon_p=[(9.0, 2.2, 1.0, .6)], chau_hoa=[(1.5, .9, 0, .1)], da_reu=[(3.0, 1.3, 0, -.1)], da_reu_nho=[(1.8, .9, 0, 0)], bui_la=[(4.0, 1.2, 0, 0)], hoa_hong=[(2.2, 1.0, 0, 0)],
          cay_rung=[(1.8, 1.1, 0, 0)], cay_rung_to=[(2.2, 1.3, 0, 0)], cay_xoe=[(1.6, 1.1, 1.0, 0)], cay_tang=[(2.2, 1.2, 0, 0)], cay_tang_to=[(2.8, 1.4, 0, 0)], cay_xanh=[(1.8, 1.1, 0, 0)], cay_xanh_to=[(2.3, 1.3, 0, 0)])
SP = (30.0, 5.0)
tan_ = [k for k in MH if k.startswith(('co_thu', 'tan_', 'day'))]; cay_ = [k for k in MH if k.startswith(('cay_', 'choi'))]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in tan_ + cay_ + ['dai']]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', ['dai']), 'mat_tan': (RES + 'bang_mau.png', tan_)}
n = viet_canh(G, 'DaiTuyenMoc', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-34.0, -31.6), gioi_max=(34.0, 29.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'dai_tuyen_moc.tscn')
c = open(OUT + 'dai_tuyen_moc.tscn', encoding='utf8').read()
ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('tan_cay', 's_tan'), ('do_hoa_nhe', 's_nhe'), ('mat_cao', 's_cao'), ('ten_bay', 's_ten')): ext('Script', f'res://canh/{s_}.gd', i_)
ext('Shader', 'res://canh/tan_cay.gdshader', 'sh_tan'); ext('Shader', 'res://canh/khong_khi/tia_nang.gdshader', 'sh_tia'); ext('Shader', 'res://canh/khong_khi/khoi_xa.gdshader', 'sh_khoi_xa'); ext('Texture2D', RES + 'co_ngoai.png', 't_co'); ext('Texture2D', RES + 'la_rung.png', 't_la')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_vat")', '[sub_resource type="ShaderMaterial" id="mat_tan"]\nshader = ExtResource("sh_tan")')
for k, bk in (('mat_cg', 3.2), ('mat_cay', 4.6)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
r2 = lambda x0, x1, z0, z1: f'Rect2({x0:g}, {z0:g}, {x1 - x0:g}, {z1 - z0:g})'
N_.append(f'[node name="TanCay" type="Node" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tan"){NL}muc_tieu = NodePath("../NhanVat"){NL}vat_lieu = SubResource("mat_tan"){NL}z_mo = -9.5{NL}bo_qua = {r2(-12.4, 12.4, -32, -7)}')
N_.append(f'[node name="MatBuc" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(-3.4, 3.4, ZD_ + ZS, ZD_ + .42)}{NL}cao = {CAO + BUC:g}')
N_.append(f'[node name="MatDai" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(-DX_, DX_, DZ0, DZ1)}{NL}cao = {CAO:g}{NL}bac = Array[Rect2]([{r2(-BT, BT, DZ1, BZ)}]){NL}phia_thap = PackedStringArray("nam")')
# ---- ranh va cham: rao quanh san ----
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 1.5, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_co"]{NL}albedo_texture = ExtResource("t_co"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(15, 12, 1)'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_co"]{NL}material = SubResource("m_co"){NL}size = Vector2(240, 192)')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.08, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_co")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenDaiT', -3.6, CAO + 3.4, -12.2, 1.0, 5.6); den('DenDaiP', 3.6, CAO + 3.4, -12.2, 1.0, 5.6); den('DenGhiDanh', -20.9, 2.6, 16.2, .9, 4.6)
for i, (x, z) in enumerate(((-2.8, -24), (2.8, -24), (-11.8, -8.6), (11.8, -8.6), (-16.6, 1.4), (-16.6, 8.5), (16.6, 8.5), (22.4, 1.4), (-3.2, 21.6), (3.2, 21.6))): den(f'DenCot{i}', x, 2.9, z + .5, 1.0, 4.6, '1, 0.86, 0.5')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_tia"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.2'); SR_.append(f'[sub_resource type="QuadMesh" id="q_tia"]{NL}material = SubResource("m_tia"){NL}size = Vector2(3.4, 19)')
for i, (x_, z_, q_) in enumerate(((-17.5, -8.0, 30), (-12.0, -3.0, 28), (-7.0, 1.5, 29), (13.0, -6.0, 31), (20.0, 6.0, 28), (-23.0, 9.0, 27), (6.0, 18.0, 29), (-4.0, -21.0, 28))):
    N_.append(f'[node name="TiaNang{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x_}, 6.2, {z_}){NL}rotation_degrees = Vector3(0, 0, {q_}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia")')
# ---- khoi mong o xa, sau rung dong bac ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_khoi_xa"]{NL}shader = ExtResource("sh_khoi_xa")'); SR_.append(f'[sub_resource type="QuadMesh" id="q_khoi_xa"]{NL}material = SubResource("m_khoi_xa"){NL}size = Vector2(7, 17)')
N_.append(f'[node name="KhoiXa" type="MeshInstance3D" parent="."]{NL}position = Vector3(27.5, 9.5, -40){NL}cast_shadow = 0{NL}mesh = SubResource("q_khoi_xa")')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'; KG = [f'rieng = {v}\n{DX}\nnhip = {n_}' for v, n_ in ((.45, 8.0), (.35, 7.0), (.5, 9.0))]
NGUOI = [('PhongCuuNuong', 'phong_cuu_nuong', (-2.05, CAO + BUC, -13.9), f'rieng = 0.35\n{DX}\nnhip = 7.0'), ('GhiSo', 'thu_sinh', (.05, CAO + BUC, -13.9), f'rieng = 0.2\n{DX}'), ('CoBach', 'co_bach', (2.15, CAO + BUC, -13.9), f'rieng = 0.3\n{DX}\nnhip = 5.0'),
         ('DauConNam', 'con_nam', (-5.9, 0, 1.6), 'huong_dung = "phai"\nnhip = 9.0\nchu_ky = 2.6'), ('DauConNu', 'con_nu', (-3.1, 0, 1.6), 'huong_dung = "trai"\nnhip = 9.0\nchu_ky = 2.6'),
         ('CungThu', 'cung_thu', (10.3, 0, -.2), 'huong_dung = "phai"\nnhip = 6.0\nchu_ky = 3.4'),
         ('CanhBac', 'linh_gac', (-3.5, 0, -19.4), f'rieng = 0.3\n{DX}\nnhip = 6.0'), ('CanhDong', 'linh_gac', (24.6, 0, 8.4), f'rieng = 0.3\n{DX}\nnhip = 6.0'),
         ('GhiDanh', 'ban_nu', (-17.7, 0, 15.2), f'rieng = 0.3\n{DX}'), ('XepHang1', 'thi_sinh_nu', (-19.4, 0, 18.4), 'rieng = 0.0\nhuong_dung = "len"'), ('XepHang2', 'thi_sinh_nam', (-17.6, 0, 20.4), f'rieng = 0.35\n{DX}\nnhip = 8.0'),
         ('XemDau', 'ban_nam', (6.6, 0, 16.6), 'rieng = 0.0\nhuong_dung = "len"'), ('XemDauCon', 'tre_con', (8.1, 0, 16.2), 'rieng = 0.0\nhuong_dung = "len"\nco = 0.78'), ('ThuaRoi', 'thi_sinh_nam', (15.8, 0, 14.6), f'rieng = 0.4\n{DX}\nnhip = 7.0'),
         ('HaiThuocDi', 'hai_thuoc', [(-31.8, 4.4, 3, 'trai'), (-16.4, 4.6, 0, ''), (-12.4, 8.6, 4, 'len'), (-8.0, 13.6, 0, ''), (.8, 16.6, 5, 'len'), (1.2, 26.6, 3, 'xuong'), (-.6, 16.8, 0, ''), (-12.0, 9.8, 0, '')], 'toc = 1.15'),
         ('ThiSinhDi', 'thi_sinh_nu', [(31.4, 4.2, 2, 'phai'), (16.6, 5.0, 0, ''), (12.8, 4.6, 5, 'trai'), (12.0, 9.6, 0, ''), (2.4, 12.6, 6, 'len'), (12.6, 7.4, 0, ''), (17.0, 6.0, 0, '')], 'toc = 1.3'),
         ('BeChay', 'tre_con', [(10.1, -5.6, 2, 'xuong'), (10.1, -19.6, 1, 'trai'), (-10.1, -19.6, 2, 'phai'), (-10.1, -5.4, 2, 'xuong'), (-10.1, -19.6, 0, ''), (10.1, -19.6, 0, '')], 'toc = 2.3\nco = 0.78')]
KGS = (['thu_sinh', 'ban_nam', 'tre_con', 'ban_nu', 'ba_gia', 'tieu_thu'], ['ba_gia', 'tre_con', 'ban_nam', 'tieu_thu', 'thu_sinh', 'ban_nu'])
for s in (-1, 1):                                                                # khan gia ngoi ba bac
    for j, (i, dx) in enumerate(((0, -1.5), (0, .2), (1, -1.1), (1, 1.2), (2, -.6), (2, 1.2)) if s > 0 else ((0, -1.2), (0, .9), (1, -1.6), (1, .3), (2, -.9), (2, 1.1))):
        a_ = KGS[s > 0][j]; NGUOI.append((f'KhanGia{"DT"[s < 0]}{j}', a_ + '_ngoi', (s * (15.6 + 2 * i) + dx, .42 + .52 * i, -5.75 - 2 * i), KG[j % 3] + ('\nxa_them = 1.2' if s > 0 and j == 4 else '\nxa_them = 0.6') + ('\nco = 0.8' if a_ == 'tre_con' else '')))
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="TenBay" type="Node3D" parent="." node_paths=PackedStringArray("nguoi")]{NL}script = ExtResource("s_ten"){NL}nguoi = NodePath("../CungThu"){NL}tu = Vector3(11.3, 1.95, -0.16){NL}den = Vector3(18.62, 1.72, -0.02){NL}chu_ky = 3.4{NL}nhip = 6.0')
# ---- cong ----
CONG = [('Dong', 33.6, 5.0, (1.4, 4.8), 'toi = "res://canh/moc/cong_chinh/cong_chinh.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3.6, 0, 0)\nhuong_vao = "trai"'), ('Tay', -33.6, 5.0, (1.4, 4.8), 'toi = "res://canh/moc/thu_oc/thu_oc.tscn"\ncong_den = "Dong"', 'vao = Vector3(3.6, 0, 0)\nhuong_vao = "phai"'),
        ('Bac', 0, -31.2, (5.6, 1.2), 'toi = "res://canh/moc/hoa_vien_cung/hoa_vien_cung.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3.6)\nhuong_vao = "xuong"'), ('Nam', 0, 28.6, (6.0, 1.2), 'toi = "res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3.6)\nhuong_vao = "len"')]
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, (w, d), kh_, them in CONG:
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:.2f}, 0, {z_:.2f}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh_}{NL}{them}')
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-13.4, 1.4, -12.4), (13.4, 1.3, -12.4), (-26.6, 1.4, 12.6), (7.6, 1.2, 23.4), (-7.0, 1.4, 23.6)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.17, 0.25, 0.15, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.62, 0.66, 0.42, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.88, 0.66, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 54.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 72.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nanh_hoa = ExtResource("t_la")\ncay_roi = PackedStringArray("tan_", "cay_rung_0", "cay_xoe", "cay_xanh_0")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
open(OUT + 'dai_tuyen_moc.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; noc dai', round(YN, 2), 'atlas', at.cur, 'ranh', len(RANH), 'tam giac', {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
