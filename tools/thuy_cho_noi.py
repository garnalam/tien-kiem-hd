"""Ban do Thuy 04 - Thuy Do: Cho Noi (anh chot gen_ai/ban_do/thuy/y_tuong/cho_noi_chot.png,
   bo cuc user duyet 21/12/2026: gen_ai/ban_do/thuy/cho_noi/ban_phac_bo_cuc.png). Do nghe: tools/thuy_chung.py.
   py -X utf8 tools/thuy_cho_noi.py <thu-muc-project>   ->  canh/thuy/cho_noi/
   San bat giac giua ho, cau go bon phia, tra lau hai tang tren coc, sau thuyen hang nhap nho, thuyen mui kin, co ban sen di vong.
   Nuoc ngot: sen, ca chep, vit, chuon chuon. Moi mep san tu tinh: cho sat vung khac thi ho, con lai co dam, coc, day va va cham.
   Dung xong nuong lai bong soi nuoc: tools/_nuong_phan_chieu.gd."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

TH_ = G + '/gen_ai/ban_do/thuy/'; AI9 = TH_ + 'cho_noi/ai/'; a9 = lambda k: anh(k, AI9); AI8 = TH_ + 'pho_kenh/ai/'; a8 = lambda k: anh(k, AI8); AI7 = TH_ + 'dai_tuyen_nguoi/ai/'; a7 = lambda k: anh(k, AI7)
OUT = G + '/canh/thuy/cho_noi/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/cho_noi/'
rng = np.random.default_rng(804); moc_chung.rng = rng
W0, D0 = 128., 104.; NUOC = -1.5; OC = (0., -.5)
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ======================== cac vung di duoc ========================
cn4 = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
BG = [(-13, -4.8), (-6.8, -10), (6.8, -10), (13, -4.8), (13, 3.8), (6.8, 9), (-6.8, 9), (-13, 3.8)]
VUNG = [dict(ten='oct', q=BG, loai='oct'), dict(ten='tay', q=cn4(-66, -12.4, -4.4, 2.2), loai='x'), dict(ten='dong', q=cn4(12.4, 66, -4.4, 2.2), loai='x'), dict(ten='bac', q=cn4(-3.5, 3.5, -17.4, -9.4), loai='z'),
        dict(ten='nam', q=cn4(-3.3, 3.3, 8.4, 21.2), loai='z'), dict(ten='ben', q=cn4(-6, 6, 20.8, 25), loai='x'), dict(ten='pt1', q=cn4(-33.4, -30.6, 1.8, 14.8), loai='zp'), dict(ten='pt2', q=cn4(-33.4, -17, 12.2, 14.8), loai='xp'),
        dict(ten='pd1', q=cn4(30.6, 33.4, 1.8, 14.8), loai='zp'), dict(ten='pd2', q=cn4(17, 33.4, 12.2, 14.8), loai='xp'), dict(ten='pn1', q=cn4(-17.4, -3, 19.2, 21.8), loai='xp'), dict(ten='pn2', q=cn4(3, 17.4, 19.2, 21.8), loai='xp'),
        dict(ten='tra', q=cn4(-14, 14.6, -28, -17.2), loai='cao'), dict(ten='bo', q=cn4(-66, 66, -54, -30), loai='da'), dict(ten='ke_tb', q=cn4(-66, -31.4, -31, -20.4), loai='da')]
def canh_cua(q): return zip(q, q[1:] + q[:1])
def trong(v, x, z, t=0.):
    """nam trong vung v, noi ra them t"""
    o = np.ones_like(np.asarray(x, float), bool)
    for (a, b), (c_, d) in canh_cua(v['q']): L = math.hypot(c_ - a, d - b); o = o & (((c_ - a) * (z - b) - (d - b) * (x - a)) / L > -t)
    return o
def o_vung(x, z, bo=None, t=0.): return any(bool(trong(v, x, z, t)) for v in VUNG if v is not bo)

# ======================== mat dat: san go ve theo tung huong, bo da co ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32); N = lambda s, chia=4: on(s, chia, (H_, W_)); n1, n2 = N(6), N(2)
SG_ = np.array(Image.open(AI9 + 'san_go.png').convert('RGB').resize((128, 128), Image.LANCZOS)).astype(float); SG_ = lum(SG_); SG_ = np.clip(SG_ / np.median(SG_), .3, 1.3); HV_ = 128 / 7
def van_go(u, v, mau, k=.78, seed=5):
    """van go: u doc tam van, v ngang tam van"""
    u, v = u / U, v / U; hg = np.floor(v / HV_).astype(int); r_ = np.random.default_rng(seed); tr = r_.uniform(-.07, .07, 211)[hg % 211]; dl = r_.integers(0, 128, 211)[hg % 211]; s = SG_[np.floor(v).astype(int) % 128, (np.floor(u).astype(int) + dl) % 128]
    return np.array(mau) * (1 + (s - 1) * k + tr + .03 * np.round(n1 * 1.4) / 1.4 + .012 * np.round(n2))[..., None]
L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .42
def lat_so2(mau): r_ = np.random.default_rng(5).uniform(-.045, .045, (211, 197)); return np.array(mau) * (1 + (L_[yy % L_.shape[0], xx % L_.shape[1]] - 1) + r_[(yy // 21) % 211, (xx // 36) % 197] + .03 * np.round(n1 * 1.4) / 1.4 + .016 * np.round(n2))[..., None]
san = np.zeros((H_, W_, 3), np.float32); m_go, m_da = np.zeros((H_, W_), bool), np.zeros((H_, W_), bool); M_V = {v['ten']: trong(v, XX, ZZ) for v in VUNG}
GO_M = dict(x=(216., 158, 106), z=(216., 158, 106), xp=(220., 184, 134), zp=(220., 184, 134))
for v in VUNG:
    l, s_ = v['loai'], M_V[v['ten']]
    if l in GO_M: a = van_go(ZZ if l[0] == 'x' else XX, XX if l[0] == 'x' else ZZ, GO_M[l], seed=len(v['ten']) + 3); san[s_] = a[s_]; m_go |= s_       # van nam ngang duong di
    elif l == 'da': m_da |= s_
s_ = M_V['oct']; dm = np.full((H_, W_), 99., np.float32); um = np.zeros((H_, W_), np.float32)
for (a, b), (c_, d) in canh_cua(BG): L = math.hypot(c_ - a, d - b); e_ = ((c_ - a) * (ZZ - b) - (d - b) * (XX - a)) / L; t = ((XX - a) * (c_ - a) + (ZZ - b) * (d - b)) / L; k = e_ < dm; dm[k] = e_[k]; um[k] = t[k]
VB = 3.05; a, b = van_go(um, dm, (204., 146, 96), seed=11), van_go(XX, ZZ, (226., 170, 116), seed=12); san[s_] = np.where((dm < VB)[..., None], a, b)[s_]; m_go |= s_      # vien ngoai ghep theo canh, long san ghep ngang
for d_, w, h_ in ((.16, .16, .70), (VB, .07, .52), (VB + .26, .19, 1.10), (VB + .50, .05, .60), (1.6, .035, .62)): t = s_ & (np.abs(dm - d_) < w); san[t] *= h_
HS = Image.open(AI9 + 'huy_sen.png').convert('RGBA').resize((202, 202), Image.LANCZOS); a = np.array(toi(HS, (1.16, 1.08, 1.0))).astype(float); X, Y = px(*OC); X -= 101; Y -= 101; al = (a[..., 3:] > 120) * .86; san[Y:Y + 202, X:X + 202] = san[Y:Y + 202, X:X + 202] * (1 - al) + a[..., :3] * al; san[np.abs(np.hypot(XX - OC[0], ZZ - OC[1]) - 4.28) < .05] *= .6
for v in VUNG:                                                                          # nep go doc hai ben cau
    if v['loai'] in GO_M: (x0, z0), _, (x1, z1), _ = v['q']; d_ = np.minimum(ZZ - z0, z1 - ZZ) if v['loai'][0] == 'x' else np.minimum(XX - x0, x1 - XX); t = M_V[v['ten']] & (np.abs(d_ - .52) < .035) & ~M_V['oct']; san[t] *= .6
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.7
for nguong, he in ((0, .90), (.5, .92)): san[(q > nguong) & m_go] *= he
CO_ = co(H_, W_) * np.array([1.10, 1.28, 1.02]); DA2 = lat_so2((206., 193, 174)); lat_ = m_da & ((ZZ > -33.2) | ((XX < -30) & (ZZ > -32))); san[m_da] = CO_[m_da]; san[lat_] = DA2[lat_]; s_ = m_da & ~lat_ & (ZZ > -33.7); san[s_] *= .8; s_ = m_da & ~lat_ & (np.abs(ZZ + 33.35) < .18); san[s_] = (222, 214, 198); del CO_, DA2
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8)); m_di = (m_go | m_da) & ~M_V['tra']
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214)) for h, w in ((2, 2), (2, 3), (3, 2))]
def rai(n, f):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and m_di[Y, X]: nen.paste(CANH_[rng.integers(6)], (X, Y))
CAY = [(-30.6, -35.2, 'cay_hong_to'), (-23.2, -33.0, 'cay_hong'), (-17.4, -33.6, 'lieu_to'), (19.4, -33.2, 'lieu_to'), (25.6, -34.6, 'cay_hong_to'), (41.6, -33.4, 'cay_hong'), (47, -35, 'lieu_to'), (54, -33.6, 'cay_hong_to'), (-49, -34, 'cay_hong_to'), (-57, -32.6, 'lieu_to'), (-8.6, -36.4, 'cay_hong_to'), (10.4, -37, 'cay_hong_to')]
for x, z, k in CAY:
    if 'hong' in k: rai(90, lambda: (x + rng.normal(0, 3.2), z + 1.4 + rng.normal(0, 2)))
rai(170, lambda: (rng.normal(0, 14), rng.uniform(-15, 24)))
_a = np.array(nen); _a[..., 3] = np.where(m_di, 255, 0); Image.fromarray(_a).save(OUT + 'nen.png'); del san, _a

# ======================== mep san: dau van, dam, coc, day thung, va cham ========================
RANH, TRU = [], []; mg, mk, ml = M(at), M(at), M(at); KE2 = toi(KE, (1.10, 1.06, 1.0)); GV = [toi(VG1, (1.06, 1.0, .9)), toi(VG2, (1.0, .92, .82)), toi(VG3, (1.0, .95, .86))]
def ranh(a_, b_, day=.9): d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, day, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))
HO = [(-20.6, -4.4, 5.6), (20.6, -4.4, 5.6), (-23.4, 12.2, 5.6), (23.4, 12.2, 5.6), (-10.6, 19.2, 5.8), (10.6, 19.2, 5.8), (34.8, -4.4, 4.6), (-34.8, -4.4, 4.6), (0, 25, 2.6), (-27, 14.8, 2.2)]      # cho mua hang, len do: khong chang day
def mep(v):
    """cac doan mep nhin ra nuoc: (dau, cuoi, phap tuyen ngoai)"""
    o = []
    for p, r in canh_cua(v['q']):
        p, r = np.array(p, float), np.array(r, float); L = np.hypot(*(r - p)); u = (r - p) / L; n = np.array((u[1], -u[0])); t = np.arange(.05, L, .1); ok = [not o_vung(*(p + u * s + n * .15), bo=v) and abs((p + u * s)[0]) < 60 for s in t]; f = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0]))))
        for a_, b_ in zip(f[::2], f[1::2]):
            if (b_ - a_) * .1 > .3: o.append((p + u * a_ * .1, p + u * min(L, b_ * .1), n))
    return o
for v in VUNG:
    if v['loai'] == 'cao': continue
    for a_, b_, n in mep(v):
        L = np.hypot(*(b_ - a_)); goc = math.degrees(math.atan2(n[0], n[1])); c_ = (a_ + b_) / 2; cg, sg = math.cos(math.radians(goc)), math.sin(math.radians(goc)); at_ = lambda x, z: (c_[0] + x * cg + z * sg, c_[1] - x * sg + z * cg)
        if v['loai'] == 'da':
            i0 = len(mk.v); k = max(1, round(L / 1.5)); X = np.linspace(-L / 2, L / 2, k + 1)
            for j, (u, w) in enumerate(zip(X, X[1:])): hop6(mk, u + .012, w - .012, -.16, .10 + .015 * (j % 3), .14, -.42, (DAB, DAN_, DAB)[j % 3]); t = KE2.crop((36 * (j % 8), 0, 36 * (j % 8) + 37, 64)); _qa(mk, t, (u, -64 * U * DOC, 0), (w, -64 * U * DOC, 0), (w, 0, 0), (u, 0, 0), (0, 0, 1))
            xoay_m(mk, goc, *c_, i0)
            if L > 4: i0 = len(ml.v); lan_can(ml, (-L / 2 + .3, -.28), (L / 2 - .3, -.28), 'x'); xoay_m(ml, goc, *c_, i0)
            continue
        phao = v['loai'][1:] == 'p'; i0 = len(mg.v); x = -L / 2; j = 0; doc = abs(n[1]) > .5 if v['loai'][0] == 'x' else abs(n[0]) > .5 if v['loai'][0] == 'z' else False
        while doc and x < L / 2 - .05:                                                   # dau van tho thut
            w = min(L / 2, x + .76); ra = rng.uniform(.04, .16); t = GV[rng.integers(3)]; hop6(mg, x + .02, w - .02, -.10, .045 + rng.uniform(0, .02), ra, -.20, t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 6)), t.crop((16 * (j % 6), 0, 16 * (j % 6) + 18, 12)), GO_D); x = w; j += 1
        if not doc: hop6(mg, -L / 2, L / 2, -.12, .07, .10, -.24, GV[0], GV[2])
        hop6(mg, -L / 2, L / 2, -.48, -.10, .0, -.30, GO_T); hop6(mg, -L / 2, L / 2, -1.02, -.84, -.06, -.24, GO_T)
        k = max(1, round(L / 2.9)); X = np.linspace(-L / 2 + .12, L / 2 - .12, k + 1); ho = [any(math.hypot(at_(x, 0)[0] - hx, (at_(x, 0)[1] - hz) * 2.2) < hr for hx, hz, hr in HO) for x in X]
        for x, h in zip(X, ho):
            if any(math.hypot(at_(x, -.05)[0] - a, at_(x, -.05)[1] - b) < .42 for a, b in TRU): continue      # goc san da co coc cua canh ben: khong long hai coc vao nhau
            if phao: tien(mg, [(.17, -2.8), (.17, .5 if h else .95), (.14, .52 if h else .97), (0, .52 if h else .97)], COT, 8, 40, x, .02); hop6(mg, x - .2, x + .2, .30, .40, .22, -.18, DAY)
            else: tru_go(mg, x, -.02, .42 if h else 1.1, .19)
            TRU.append(at_(x, -.05))
        for a1, b1, h1, h2 in zip(X, X[1:], ho, ho[1:]):
            if not (h1 or h2): day_vong(mg, (a1, .90, 0), (b1, .90, 0), .26)
            if n[1] > .3 and b1 - a1 > 1.6: thanh(mg, (a1 + .1, -.5, -.1), (b1 - .1, -1.5, -.1), .1, .12, GO_T); thanh(mg, (b1 - .1, -.5, -.16), (a1 + .1, -1.5, -.16), .1, .12, GO_T)
        if phao and n[1] > .5:                                                           # phao tre duoi cau phu
            for z in (-.4, -.75): ong(mg, [(x, -1.34, z) for x in np.linspace(-L / 2, L / 2, 6)], [.17] * 6, COT, 7)
        xoay_m(mg, goc, *c_, i0); ranh(at_(-L / 2, 0 if phao else -.3), at_(L / 2, 0 if phao else -.3), .7 if phao else .9)
MH['mep_go'], MH['bo_da'], MH['lan_can'] = mg, mk, ml

# ======================== chat lieu, do hang ========================
SAN_N = toi(VAN_S, (1.16, 1.08, .96), .05); GC = toi(GO_S, (1.2, 1.0, .9))
def soc(a, b, w=16): o = Image.new('RGBA', (256, 60)); d_ = ImageDraw.Draw(o); d_.rectangle([0, 0, 255, 59], fill=(*b, 255)); [d_.rectangle([x, 0, x + w // 2 - 1, 59], fill=(*a, 255)) for x in range(0, 256, w)]; return o
def tach(k, cot_, hang_): a = Image.open(AI9 + k + '.png').convert('RGBA'); w, h = a.width / cot_, a.height / hang_; return [cat(a, (round(i * w), round(j * h), round(i * w + w), round(j * h + h))) for j in range(hang_) for i in range(cot_)]
QUA = tach('trai_cay', 3, 2)[:5]; GV_ = tach('gia_vi', 3, 2); CAK = tach('ca_khay', 2, 2); GOM = tach('gom', 3, 2); VTREO = tach('vai_treo', 4, 1); VCUON = a9('vai_cuon'); CHAU = a9('chau_hoa'); QUAT = a7('quat')
DL_ = Image.open(AI8 + 'den_long.png').convert('RGBA'); DLG = [(lambda b: b.crop(b.getbbox()))(DL_.crop((64 * i, 80 * j, 64 * i + 64, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]
def mui(k, he): im = Image.open(AI9 + k + '.png').convert('RGBA').resize((170, 85), Image.LANCZOS); return toi(im, he)
MUI = dict(lam=mui('mui_lam', (1.06, 1.16, 1.42)), hong=mui('mui_hong', (1.42, 1.24, 1.22)), kem=soc((214, 112, 74), (246, 234, 208), 34).resize((170, 85), 0))
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox())
def co_song(m, x, y, z, tl, g=.46, goc=0):
    i0 = len(m.v); w, h = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl; n = 7; H = CO_S.height
    for i in range(n): r0, r1 = H * i // n, H * (i + 1) // n; b = CO_S.crop((0, r0, CO_S.width, r1)); ya, yb = y - r1 * U * DOC * tl, y - r0 * U * DOC * tl; _qa(m, b, (-w, ya, 0), (w, ya, 0), (w, yb, 0), (-w, yb, 0), (0, 0, 1))
    vai_rung(m, i0, lambda p: g * max(0, y - p[1]) / h); xoay_m(m, goc, x, z, i0)
def treo(m, im, x, y, z, tl, day=.05, g=.14):
    """vat treo: dinh o y, dung dua theo gio"""
    i0 = len(m.v); hh = im.height * U * DOC * tl; dun_khoi(m, im, day, x, y - hh, z, tl, sau=True); vai_rung(m, i0, lambda p: g * max(0, y - p[1]))

# ======================== thuyen hang ========================
def thuyen_hang(k, s, mai, son, L=12., B=4.8):
    """thuyen dai nam ngang (x); s = 1: mui ve phia tay. Y tinh tu mat nuoc. Nguoi ban dung o (xc, .95, -.1), hang bay phia truoc (z duong)"""
    m = M(at); be = lambda t: B / 2 * (.64 + .36 * math.sin(min(1, t / .26) * math.pi / 2) if t < .26 else max(.09, 1 - ((t - .26) / .74) ** 4)); cao = lambda t: 1.02 + .55 * max(0, (.20 - t) / .20) ** 1.6 + 1.3 * max(0, (t - .74) / .26) ** 1.9
    vo_thuyen(m, L, B, be, cao, THAN_T, son, -.5, 26, .32); xoay_m(m, 90 * s, 0, 0, 0); xc = .5 * s
    hop6(m, xc - 3.0, xc + 3.0, .68, .95, .55, -1.9, GO_X, SAN_N)                          # san nguoi ban dung
    for x in (xc - 3.15, xc + 3.15):
        hop6(m, x - .1, x + .1, .6, 4.78, .62, .42, GO_S); hop6(m, x - .1, x + .1, .6, 5.04, -1.82, -2.02, GO_S); hop6(m, x - .07, x + .07, 4.5, 4.64, .5, -1.9, GO_X); hop6(m, x - .15, x + .15, 1.5, 1.62, .67, .37, DONG)
    hop6(m, xc - 3.5, xc + 3.5, 4.66, 4.8, .60, .46, GO_X); hop6(m, xc - 3.5, xc + 3.5, 4.90, 5.04, -1.86, -2.0, GO_X)
    C, R_ = 17, 7; im = MUI[mai]; P = np.zeros((R_, C, 3)); uv = np.zeros((R_, C, 2)); i0 = len(m.v)      # mui vai: vong nhe giua hai cot
    for r in range(R_):
        t = r / (R_ - 1)
        for j in range(C): u = j / (C - 1); P[r, j] = (xc - 3.65 + 7.3 * u, 4.92 + .44 * t - .24 * math.sin(math.pi * t) * (.35 + .65 * math.sin(math.pi * u)) + .035 * math.sin(u * 22), .74 - 2.98 * t); uv[r, j] = (1 + u * (im.width - 3), im.height - 12 - t * (im.height - 14))
    luoi(m, P, im, uv); luoi(m, P[:, ::-1] - np.array((0, .05, 0)), toi(im, (.62, .62, .70)), uv[:, ::-1]); Q = np.zeros((2, C, 3)); uq = np.zeros((2, C, 2))
    for j in range(C): Q[1, j] = P[0, j]; Q[0, j] = P[0, j] - np.array((0, .30 + .10 * (j % 2), -.03)); uq[1, j] = (uv[0, j][0], im.height - 12); uq[0, j] = (uv[0, j][0], im.height - 2)
    luoi(m, Q, im, uq); vai_rung(m, i0, lambda p: .05 + .20 * max(0, (p[2] + 2) / 2.8) ** 2)
    hop6(m, xc - 3.1, xc + 3.1, .6, 1.28, 1.92, 1.28, VG1, SAN_N); hop6(m, xc - 3.2, xc + 3.2, 1.22, 1.36, 1.98, 1.24, GO_X, SAN_N)      # hai bac bay hang
    hop6(m, xc - 3.1, xc + 3.1, .6, 1.70, 1.28, .70, VG1, SAN_N); hop6(m, xc - 3.2, xc + 3.2, 1.64, 1.78, 1.32, .66, GO_X, SAN_N)
    hop6(m, xc - 2.7, xc + 2.7, .9, 1.9, -1.2, -1.8, VAN_S, SAN_N); hop6(m, xc - 2.8, xc + 2.8, 1.86, 1.98, -1.14, -1.84, GO_X, SAN_N)    # ke sau lung
    for e in (-1, 1): den_treo(m, xc + e * 3.45, 4.66, .78, .62, .14, .16)
    xm = -s * (L / 2 - 1.1); hop6(m, xm - .08, xm + .08, 1.1, 5.0, .08, -.08, GO_S); hop6(m, xm - .62, xm + .62, 4.66, 4.78, .07, -.07, GO_X); hop6(m, xm - .12, xm + .12, 5.0, 5.12, .12, -.12, DONG); co_song(m, xm, 4.64, .12, .42, .5)
    thung(m, s * (L / 2 - 1.2), .72, -.4, .95 if L > 11 else .7, 1, 8); L > 11 and ong(m, [(-s * 3.9 + .42 * math.cos(a), .78 + .05 * a / 6, .5 + .34 * math.sin(a)) for a in np.linspace(0, 16, 30)], [.06] * 30, DAY, 5); thanh(m, (s * (L / 2 - .8), 1.5, 1.0), (s * 1.2, 1.25, 2.12), .1, .1, GO_X)
    MH[k] = m; return m, xc
def bay(y, z):
    """bay mot hang do: mon ke nhau so le truoc sau de hai mat khong trung nhau (trung la nhap nhay khi thuyen lac)"""
    def f(m, im, x, tl, d=.14): m.bay = getattr(m, 'bay', 0) + 1; dun_khoi(m, im, d, x, y, z + (0, .09, .045)[m.bay % 3], tl)
    return f
T1, T2, T3 = bay(1.36, 1.78), bay(1.78, 1.14), bay(1.98, -1.34)
TH = []
m, xc = thuyen_hang('hang_qua', 1, 'lam', SON_L); TH.append(('hang_qua', -20.6, -7.0))
for j, i in enumerate((0, 2, 4, 1)): T1(m, QUA[i], xc - 2.35 + 1.57 * j, .50)
for x, i in ((-2.5, 3), (-1.35, 1), (1.35, 0), (2.5, 2)): T2(m, QUA[i], xc + x, .44)
for x, i in ((-2.1, 4), (-1.0, 0), (1.0, 3), (2.1, 1)): T3(m, QUA[i], xc + x, .42)
m, xc = thuyen_hang('hang_ca', -1, 'kem', SON_D); TH.append(('hang_ca', 20.6, -7.0))
for j, i in enumerate((0, 1, 0, 2)): T1(m, CAK[i], xc - 2.3 + 1.54 * j, .42)
for x, i in ((-2.4, 3), (2.4, 0)): T2(m, CAK[i], xc + x, .42)
T2(m, LDA[0], xc - 1.2, .22); T2(m, LDA[0], xc + 1.3, .22)
for x in (-1.6, 1.5): T3(m, LDA[0], xc + x, .30)
_c = Image.open(G + '/canh/thuy/sinh_vat/ca_chep.png').convert('RGBA'); _c = _c.crop(_c.getbbox()).rotate(90, expand=True)
for j in range(5): treo(m, _c, xc - 2.5 + 1.25 * j, 4.5, .50, .24)                      # ca kho treo duoi mui
m, xc = thuyen_hang('hang_gom', -1, 'lam', SON_L); TH.append(('hang_gom', -23.4, 9.6))
for x, i, tl in ((-2.55, 3, .50), (-1.3, 0, .50), (-.05, 4, .52), (1.25, 5, .46), (2.55, 3, .46)): T1(m, GOM[i], xc + x, tl)
for x, i in ((-2.65, 1), (-1.45, 2), (1.35, 0), (2.65, 1)): T2(m, GOM[i], xc + x, .50)
for x, i in ((-2.15, 2), (-1.05, 0), (1.05, 2), (2.15, 0)): T3(m, GOM[i], xc + x, .44)
m, xc = thuyen_hang('hang_vai', 1, 'hong', SON_D); TH.append(('hang_vai', 23.4, 9.6))
T1(m, VCUON, xc - 1.5, .40); T1(m, ImageOps.mirror(VCUON), xc + 1.5, .40); T3(m, VCUON, xc, .52)
for x, i in ((-2.75, 0), (-2.05, 1), (2.05, 2), (2.75, 3)): treo(m, VTREO[i], xc + x, 4.56, .30, .46, .05, .20)
for j, x in enumerate((-1.3, 0, 1.3)): treo(m, QUAT, xc + x, 4.62 - .05 * (j % 2), .86, .40, .05, .30)      # quat giay treo tren mui
m, xc = thuyen_hang('hang_gia_vi', 1, 'kem', SON_D); TH.append(('hang_gia_vi', -10.6, 16.6))
for j, i in enumerate((0, 1, 2, 3)): T1(m, GV_[i], xc - 2.35 + 1.57 * j, .50)
for x, i in ((-2.5, 4), (-1.35, 5), (1.35, 1), (2.5, 0)): T2(m, GV_[i], xc + x, .44)
for x, i in ((-2.2, 2), (-1.1, 0), (1.1, 5), (2.2, 4)): T3(m, GV_[i] if i != 2 else GOM[2], xc + x, .46)
m, xc = thuyen_hang('hang_den', -1, 'hong', SON_L); TH.append(('hang_den', 10.6, 16.6))
for j, i in enumerate((0, 3, 1, 4, 5)): T1(m, DLG[i], xc - 2.4 + 1.2 * j, .44)
for x, i in ((-2.4, 2), (2.4, 2)): T2(m, DLG[i], xc + x, .44)
for j, i in enumerate((1, 0, 5, 3, 4, 1)): treo(m, DLG[i], xc - 2.75 + 1.1 * j, 4.56 - .08 * (j % 2), .70, .40 if i != 4 else .36, .22, .14)
for x, i in ((-1.8, 1), (-.6, 5), (.6, 0), (1.8, 4)): T3(m, DLG[i], xc + x, .46)
MON, RAU = tach('mon_an', 3, 2), tach('rau_hoa', 3, 2)
m, xc = thuyen_hang('hang_mi', 1, 'kem', SON_L, 10.); TH.append(('hang_mi', 34.8, -7.0))      # mi, banh bao: noi dat ben trai, long hap ben phai (khoi boc o hai cho ay)
for x, i, tl in ((-2.35, 1, .44), (-.8, 3, .44), (.8, 4, .42), (2.4, 1, .44)): T1(m, MON[i], xc + x, tl)
for x, i, tl in ((-2.2, 2, .56), (2.2, 0, .56), (1.15, 5, .40)): T2(m, MON[i], xc + x, tl)
for x, i, tl in ((-2.0, 0, .46), (-.9, 5, .40), (.9, 0, .46), (2.0, 0, .46)): T3(m, MON[i], xc + x, tl)
m, xc = thuyen_hang('hang_rau', -1, 'lam', SON_D, 10.); TH.append(('hang_rau', -34.8, -7.0))
for j, i in enumerate((3, 0, 1, 5)): T1(m, RAU[i], xc - 2.35 + 1.57 * j, .46)
for x, i in ((-2.4, 2), (-1.25, 4), (1.25, 3), (2.4, 0)): T2(m, RAU[i], xc + x, .42)
for x, i in ((-2.1, 5), (-1.0, 3), (1.0, 2), (2.1, 5)): T3(m, RAU[i], xc + x, .42)
D_TH = {k: 10. if k in ('hang_mi', 'hang_rau') else 12. for k, _, _ in TH}
THUYEN = []                                                                              # thuyen thuong: ten, x, z, goc, rong, dai
for k, x, z, g_, B, L, son in (('do_dau', .4, 27.0, 90, 2.1, 6.8, SON_L), ('do_lau', 18.9, -19.6, -90, 2.5, 7.8, phang((70, 66, 72)))): thuyen_nho(k, L, B, son, False); THUYEN.append((k, x, z, g_, B, L))
m = MH['do_lau']; [thung(m, x, .34, z, s, 2, q_) for x, z, s, q_ in ((.3, -2.7, .7, 12), (-.45, -2.2, .55, -8))]; hop6(m, -.7, .7, .40, 1.06, .75, .62, phang((62, 58, 66)))      # rem che cua mui
thung(MH['do_dau'], .1, .32, -1.7, .6, 1, 10)
LS_ = a3('la_sen2'); lb, n_ = nd.label(np.array(LS_)[..., 3] > 0); LA = []
for i, o in enumerate(nd.find_objects(lb)):
    a = np.array(LS_)[o].copy(); a[lb[o] != i + 1] = 0
    if a.shape[0] > 9: LA.append(Image.fromarray(a))
LA = [toi(l, k_) for l in LA for k_ in ((1.0, 1.02, .9), (1.3, 1.16, .8))]; SN = a9('sen_cat'); SN = SN.crop((0, 0, 64, 96)); SN = SN.crop(SN.getbbox()); SN = np.array(SN.resize((30, round(30 * SN.height / SN.width)), Image.LANCZOS)); SN[..., 3] = np.where(SN[..., 3] > 120, 255, 0); SN = Image.fromarray(SN); SNT = toi(SN, (1.04, 1.28, 1.16))
m = M(at); L, B = 7.2, 2.3; be = lambda t: B / 2 * (.60 + .40 * math.sin(min(1, t / .42) * math.pi / 2) if t < .42 else max(.04, 1 - ((t - .42) / .58) ** 2.1)); cao = lambda t: .62 + .34 * max(0, (.25 - t) / .25) ** 1.6 + 1.0 * max(0, (t - .55) / .45) ** 2.0; vo_thuyen(m, L, B, be, cao, THAN_T, SON_L, -.5, 22, .3)      # thuyen ban sen: hoa chat day khoang
def SANG_(m, i0): assert len(m.n) == len(m.v); m.n[i0:] = [(0, 1, 0)] * (len(m.v) - i0)
r_ = np.random.default_rng(8)
for x, z in ((-.12, -2.2), (.42, -1.65), (-.45, -1.35), (.1, -.85), (.6, -.35), (-.5, -.25), (.05, .25), (.55, .75), (-.5, .8)):      # moi bong hai tam cat nhau nhu sen duoi ho; phap tuyen huong len de sang deu du thuyen quay huong nao
    h_, t_, k_ = r_.uniform(.40, .58), r_.uniform(.60, .72), SN if r_.random() < .72 else SNT
    for q_ in (20, 110): i0 = len(m.v); dun_khoi(m, k_, .04, 0, h_, 0, t_, sau=True); xoay_m(m, q_, x, z, i0); vai_rung(m, i0, lambda p: .1 * max(0, p[1] - .6)); SANG_(m, i0)
for x, z in ((-.62, .9), (.66, .5), (-.6, -.6), (.62, -1.0)): l = LA[r_.integers(len(LA))]; i0 = len(m.v); w = .42; _qa(m, l, (-w, .62, w), (w, .62, w), (w, .78, -w), (-w, .78, -w), (0, 1, 0)); xoay_m(m, r_.uniform(0, 360), x, z, i0)
MH['do_chay'] = m

# ======================== tra lau hai tang ========================
YS, XA, XB, ZF, ZB, YL = .5, -5.4, 13.8, -21.4, -27.6, 4.6; Y2 = YL + .12; YM = 8.2
_w1, _w2 = Image.open(AI9 + 'tuong_1.png').convert('RGBA'), Image.open(AI9 + 'tuong_2.png').convert('RGBA'); CS1 = toi(_w1.crop((17, 18, 65, 74)), (1.16, 1.06, 1.0)); DC2 = toi(_w2.crop((23, 7, 143, 72)), (1.08, 1.06, 1.04))
KEH = Image.open(AI8 + 'tuong_tiem.png').convert('RGBA').crop((132, 20, 226, 77))
def rao_go(m, a, b, y, cao_=.95):
    (x0, z0), (x1, z1) = a, b; L = abs(x1 - x0) + abs(z1 - z0); n = max(1, round(L / 1.9)); g = 0 if z0 == z1 else 90; i0 = len(m.v)
    for i in range(n + 1): x = -L / 2 + L * i / n; hop6(m, x - .1, x + .1, y, y + cao_ + .08, .1, -.1, GC); hop6(m, x - .14, x + .14, y + cao_ + .08, y + cao_ + .18, .14, -.14, DONG)
    hop6(m, -L / 2, L / 2, y + cao_ - .12, y + cao_, .08, -.08, GO_X); hop6(m, -L / 2, L / 2, y + .16, y + .26, .06, -.06, GO_X); hop6(m, -L / 2, L / 2, y + .52, y + .60, .05, -.05, GO_X)
    for x in np.arange(-L / 2 + .3, L / 2 - .1, .38): hop6(m, x - .035, x + .035, y + .26, y + cao_ - .12, .04, -.04, GO_S)
    xoay_m(m, g, (x0 + x1) / 2, (z0 + z1) / 2, i0)
DU1, DU2 = soc((244, 170, 190), (250, 244, 232), 32), soc((104, 148, 214), (248, 244, 234), 32)
def du_vai(m, x, y, z, R, tex): hop6(m, x - .06, x + .06, y, y + 3.5, z + .06, z - .06, GO_S); tien(m, [(R, y + 2.80), (R * .98, y + 2.92), (R * .5, y + 3.32), (.06, y + 3.6), (0, y + 3.6)], tex, 16, 254, x, z); hop6(m, x - .1, x + .1, y + 3.58, y + 3.8, z + .1, z - .1, DONG)
m = M(at); i = 0; x = -14.                                                              # san go nang tren coc
while x < 14.55: w = min(14.6, x + .5); hop6(m, x, w - .03, YS - .12, YS + rng.uniform(0, .015), -17.2 + rng.uniform(.02, .12), -28, GV[rng.integers(3)].rotate(90, expand=True).crop((12 * (i % 4), 0, 12 * (i % 4) + 14, 120)), None, GO_D); x = w; i += 1
hop6(m, -14, 14.6, YS - .5, YS - .12, -17.22, -17.5, GO_T); hop6(m, -13.9, 14.5, -1.0, -.8, -17.3, -17.5, GO_T)
for x in (-14., 14.6): hop6(m, x - .06, x + .06, YS - .5, YS + .06, -17.2, -28, GO_T)
XCOC = np.linspace(-13.7, 14.3, 11)
for x in XCOC:
    for z in (-17.5, -22.5): hop6(m, x - .24, x + .24, -3, YS - .12, z + .24, z - .24, GO_S); TRU.append((x, z))
for x0, x1 in zip(XCOC, XCOC[1:]):
    if abs((x0 + x1) / 2) > 3.6: thanh(m, (x0, .2, -17.45), (x1, -1.3, -17.45), .12, .13, GO_T); thanh(m, (x1, .2, -17.5), (x0, -1.3, -17.5), .12, .13, GO_T)
i0 = len(m.v); cau_thang(m, 6.0, YS, .95, DAN_, DAB, DAB, DAN_, .42, .34); xoay_m(m, 0, 0, -16.25, i0)
for a_, b_ in (((-13.8, -17.45), (-3.6, -17.45)), ((3.6, -17.45), (14.4, -17.45)), ((-13.8, -27.6), (-13.8, -17.45)), ((14.4, -22.6), (14.4, -20.9))): rao_go(m, a_, b_, YS)
hw1 = YL - YS; hop6(m, XA, XB, YS, YS + .12, ZF + .12, ZF - .1, DAN_); XC1 = [XA, -2.3, 2.9, 6.5, 10.1, XB]; h1 = round(hw1 * .839 / U)      # tang duoi
for a_, b_ in ((XA, -2.3), (2.9, 6.5), (6.5, 10.1), (10.1, XB)): _qa(m, CS1.resize((round((b_ - a_) / U), h1), 0), (a_, YS, ZF), (b_, YS, ZF), (b_, YL, ZF), (a_, YL, ZF), (0, 0, 1))
zr = ZF - 2.6; _qa(m, KEH.resize((round(5.2 / U), h1), 0), (-2.3, YS, zr), (2.9, YS, zr), (2.9, YL, zr), (-2.3, YL, zr), (0, 0, 1))      # gian giua mo, ke am tra ben trong
for x, n, A, B in ((-2.3, 1, ZF, zr), (2.9, -1, zr, ZF)): _qa(m, lat2(VAN_S, 2.6 / U, h1), (x, YS, A), (x, YS, B), (x, YL, B), (x, YL, A), (n, 0, 0))
hop6(m, -2.3, 2.9, YL - .1, YL, ZF, zr, GO_D); hop6(m, -1.5, 2.1, YS, YS + 1.0, ZF - 1.1, ZF - 1.6, VAN_S); hop6(m, -1.6, 2.2, YS + 1.0, YS + 1.12, ZF - 1.0, ZF - 1.7, GO_X, toi(SAN_N, (.95, .9, .86)))
for x, am in ((-1.1, 0), (-.2, 1), (.7, 0), (1.6, 1)): dun_khoi(m, GOM[4] if am else LDA[1], .28, x, YS + 1.12, ZF - 1.15, .32 if am else .16)
for x, n in ((XA, -1), (XB, 1)): A, B = (ZB, ZF) if n < 0 else (ZF, ZB); _qa(m, lat2(VAN_S, (ZF - ZB) / U, h1), (x, YS, A), (x, YS, B), (x, YL, B), (x, YL, A), (n, 0, 0)); [hop6(m, x + n * .06 - .08, x + n * .06 + .08, YS, YM, z + .15, z - .15, GC) for z in (ZB + .2, (ZF + ZB) / 2, ZF - .2)]
for x in XC1: hop6(m, x - .18, x + .18, YS + .24, YL, ZF + .18, ZF - .18, GC); hop6(m, x - .28, x + .28, YS, YS + .24, ZF + .28, ZF - .28, DAN_); hop6(m, x - .22, x + .22, YL - .7, YL - .57, ZF + .22, ZF - .22, DONG)
hop6(m, XA - .4, XB + .6, YL - .14, YL + .12, ZF + .3, ZB - .2, GO_X, SAN_N); hop6(m, XA - .2, XB + .2, YL - .46, YL - .32, ZF + .16, ZF - .1, GO_T)
z2 = ZF - .9; hop6(m, XA + .1, XB - .1, Y2, Y2 + .14, z2 + .1, z2 - .1, GO_X); h2 = round((YM - Y2) * .839 / U); t2 = Image.new('RGBA', (480, 65)); [t2.paste(DC2, (120 * i, 0)) for i in range(4)]; _qa(m, t2.resize((round((XB - XA) / U), h2), 0), (XA, Y2, z2), (XB, Y2, z2), (XB, YM, z2), (XA, YM, z2), (0, 0, 1))      # tang tren
for x, n in ((XA, -1), (XB, 1)): A, B = (ZB, z2) if n < 0 else (z2, ZB); _qa(m, lat2(VAN_S, (z2 - ZB) / U, h2), (x, Y2, A), (x, Y2, B), (x, YM, B), (x, YM, A), (n, 0, 0)); hop6(m, x + n * .06 - .07, x + n * .06 + .07, Y2 + 1.3, Y2 + 1.46, z2, ZB, GO_X)
for x in np.linspace(XA + .1, XB - .1, 7): hop6(m, x - .16, x + .16, Y2, YM, z2 + .2, z2 - .12, GC); hop6(m, x - .2, x + .2, YM - .62, YM - .5, z2 + .24, z2 - .14, DONG); hop6(m, x - .09, x + .09, YM - .3, YM - .08, z2 + 1.4, z2, GO_X)
hop6(m, XA - .2, XB + .2, YM - .16, YM + .16, z2 + .3, z2 - .2, GO_X)
for x in (XA + 1.7, -1.0, 2.0, 4.6): den_treo(m, x, YM - .1, z2 + 1.2, .62, .2, .12)
rao_go(m, (XA + .1, ZF + .16), (5.6, ZF + .16), Y2, .8)
BCX, BCZ = (5.6, 14.5), -17.9; hop6(m, *BCX, YL - .16, Y2, BCZ, ZF, GO_X, SAN_N); hop6(m, BCX[0] - .05, BCX[1] + .05, YL - .42, YL - .16, BCZ - .1, BCZ - .4, GO_T)      # ban cong phia dong, co du
for x in (5.9, 10.05, 14.2): hop6(m, x - .17, x + .17, YS + .24, YL - .16, BCZ - .12, BCZ - .46, GC); hop6(m, x - .27, x + .27, YS, YS + .24, BCZ - .02, BCZ - .56, DAN_); hop6(m, x - .08, x + .08, YL - .42, YL - .2, BCZ - .3, ZF, GO_X); [thanh(m, (x, YL - 1.2, BCZ - .29), (x + e * .9, YL - .3, BCZ - .29), .1, .11, GO_X) for e in (-1, 1) if 5.6 < x + e * .9 < 14.5]
rao_go(m, (5.7, BCZ - .12), (14.4, BCZ - .12), Y2, .85); rao_go(m, (14.4, ZF), (14.4, BCZ - .2), Y2, .85); rao_go(m, (5.7, ZF), (5.7, BCZ - .2), Y2, .85)
for x in (7.6, 12.4): den_treo(m, x, YL - .3, BCZ, .6, .14, .14)
def bo_ban(m, x, y, z): tien(m, [(.62, y + .66), (.66, y + .72), (.66, y + .80), (0, y + .82)], VG1, 14, 120, x, z); tien(m, [(.3, y), (.1, y + .1), (.09, y + .66)], GO_S, 8, 20, x, z); dun_khoi(m, GOM[4], .2, x, y + .82, z + .05, .25); [tien(m, [(.07, y + .82), (.1, y + .95), (.085, y + .95)], phang((236, 240, 246)), 7, 20, x + a, z + b) for a, b in ((-.34, .2), (.36, .12))]
for x, t in ((8.2, DU1), (12.0, DU2)): bo_ban(m, x, Y2, -19.2); du_vai(m, x, Y2, -20.3, 1.7, t)
bo_ban(m, -10.6, YS, -20.4); du_vai(m, -10.6, YS, -21.8, 1.9, DU2)
for x, y, z in [(x, YS, -20.3) for x in (-12.0, -9.2)] + [(x, Y2, -19.1) for x in (6.8, 9.6, 10.7, 13.4)]: tien(m, [(.28, y), (.36, y + .2), (.30, y + .40), (.36, y + .44), (0, y + .46)], VG2, 12, 70, x, z)
for x in (-3.4, 4.0): hop6(m, x - .18, x + .18, YS + .24, 4.0, -18.72, -19.08, GC); hop6(m, x - .28, x + .28, YS, YS + .24, -18.62, -19.18, DAN_); hop6(m, x - .22, x + .22, 3.3, 3.42, -18.68, -19.12, DONG); hop6(m, x - .09, x + .09, 3.74, 3.96, -18.9, ZF, GO_X)      # hien cua giua
hop6(m, -3.8, 4.4, 3.9, 4.16, -18.74, -19.06, GO_X); hop6(m, -3.2, 3.8, 3.5, 3.62, -18.82, -18.98, GO_T)
for x in (-2.5, 3.1): co_song(m, x, 3.84, -18.66, .44)
for x in (-1.0, 1.6): den_treo(m, x, 3.9, -18.8, .62, .12, .12)
_bx, _bz = .5, z2 + .22                                                                   # bien hieu quan tra: tam go vien vang, giua ve mot am, treo sat mat tien tang hai (khong dat tren mai hien)
hop6(m, _bx - .86, _bx + .86, 5.50, 6.86, _bz + .10, _bz, GO_D); [hop6(m, _bx - .94, _bx + .94, y, y + .10, _bz + .15, _bz - .02, DONG) for y in (5.42, 6.82)]; [hop6(m, _bx + e * .90 - .05, _bx + e * .90 + .05, 5.52, 6.82, _bz + .15, _bz - .02, DONG) for e in (-1, 1)]
[hop6(m, _bx + e * .62 - .04, _bx + e * .62 + .04, 6.92, YM - .16, _bz + .09, _bz + .02, GO_S) for e in (-1, 1)]; dun_khoi(m, GOM[4], .05, _bx, 5.60, _bz + .16, .50)
MH['tra_lau'] = m; m = M(at); mai_lon(m, -5.0, 5.6, -20.0, 2.0, 4.28, 1.45, (1.9, 1.9), .7, kt=1.2); MH['mai_hien'] = m
m = M(at); mai_lon(m, XA - 1.9, XB + 1.9, (z2 + 1.4 + ZB) / 2, (z2 + 1.4 - ZB) / 2 + 1.3, YM + .34, 3.4, (3.6, 3.6), 1.15, kt=1.35); MH['mai_lau'] = m
for a_, b_ in (((-14, -17.5), (-3.1, -17.5)), ((3.1, -17.5), (14.6, -17.5)), ((-13.7, -28), (-13.7, -17.5)), ((14.2, -28), (14.2, -17.5)), ((-3.2, -17.6), (-3.2, -16.2)), ((3.2, -17.6), (3.2, -16.2)), ((XA - .1, ZF + .25), (XB + .2, ZF + .25)), ((XA - .1, ZB), (XA - .1, ZF + .3)), ((-14, -25.4), (XA, -25.4))): ranh(a_, b_, .5)
for x, z, w, d_ in ((-3.4, -18.9, .6, .6), (4.0, -18.9, .6, .6), (5.9, -18.2, .6, .6), (10.05, -18.2, .6, .6), (14.2, -18.2, .6, .6), (-10.6, -20.4, 3.8, 1.0)): RANH.append((w, d_, x, z, 0.))
MATC = [('TraLau', (-14., -28., 28.6, 10.8), (-3., -17.2, 6., .95), YS)]
def cao_d(x, z): return YS if -14 < x < 14.6 and -28 < z < -17.2 else 0.
dai_nha('nha_thuyen', -39.6, -26.0, -32.0, 11.0); dai_nha('nha_dong', 33.0, -36.6, -42.6, 11.)
m = M(at); VB_ = phang((236, 232, 222))                                                  # tuong vuon sau bo
for XT in range(-62, 60, 6): hop6(m, XT, XT + 6, 0, 2.5, -38.9, -39.3, VB_); hop6(m, XT, XT + 6, 0, .5, -38.8, -39.4, DAB); hop6(m, XT - .1, XT + 6.1, 2.5, 2.8, -38.6, -39.6, moc_mai.NOC); hop6(m, XT - .1, XT + 6.1, 2.8, 3.0, -38.9, -39.3, moc_mai.NOC); hop6(m, XT - .25, XT + .25, 0, 2.9, -38.75, -39.45, DAN_)
MH['tuong_vuon'] = m

# ======================== duong thuyen ban sen, ban do nuoc, day ho, sen ========================
def duong(q, n=30):                                                                     # duong cong Catmull khep kin
    q = [q[-2]] + q + [q[1]]; o = []
    for i in range(1, len(q) - 2):
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * q[i][k] + (q[i + 1][k] - q[i - 1][k]) * t + (2 * q[i - 1][k] - 5 * q[i][k] + 4 * q[i + 1][k] - q[i + 2][k]) * t * t + (3 * q[i][k] - q[i - 1][k] - 3 * q[i + 1][k] + q[i + 2][k]) * t ** 3) for k in (0, 1)))
    return np.array(o + [q[-2]])
DUONG_DO = duong([(0, 30.6), (-11, 28.2), (-19, 24.6), (-27, 17.2), (-34.6, 18.4), (-34, 25), (-24, 28.4), (-12, 32.4), (0, 33.6), (12, 32.4), (24, 28.4), (34, 25), (34.6, 18.4), (27, 17.2), (19, 24.6), (11, 28.2), (0, 30.6)], 24)
_s = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(DUONG_DO, axis=0).T)))); DD = np.stack([np.interp(np.linspace(0, _s[-1], round(_s[-1] / .5) + 1), _s, DUONG_DO[:, k]) for k in (0, 1)], 1); S_DUNG = float(np.argmin(np.hypot(DD[:, 0] + 27, DD[:, 1] - 17.2)) * .5); print('vong thuyen sen', round(_s[-1], 1))
BS = .125; bh, bw = round(D0 / BS), round(W0 / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS - W0 / 2, (by + .5) * BS - D0 / 2; vat_ = np.zeros((bh, bw), bool); che_ = np.zeros((bh, bw), bool); bo_ = np.zeros((bh, bw), bool)
for v in VUNG: t = trong(v, bx, bz); che_ |= t; bo_ |= t & (v['loai'] == 'da')
vat_ |= bo_
for x, z in TRU: vat_ |= np.hypot(bx - x, bz - z) < .28
def bau(x, z, g, B, L): c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, w = (bx - x) * c_ - (bz - z) * s_, (bx - x) * s_ + (bz - z) * c_; return (np.abs(u) / (B / 2)) ** 2.4 + (np.abs(w) / (L / 2)) ** 2.4 < .92
for x, z, g, B, L in [t[1:] for t in THUYEN] + [(x, z, 90, 4.8, D_TH[k]) for k, x, z in TH]: vat_ |= bau(x, z, g, B, L)
dv = nd.distance_transform_edt(~(vat_ | che_)) * BS; dn_ = nd.distance_transform_edt(~vat_) * BS; tra_dv = lambda x, z: float(dv[int((z + D0 / 2) / BS), int((x + W0 / 2) / BS)])
for p in DD:
    if tra_dv(*p) < 1.35: print('DO SAT VAT', p.round(1), round(tra_dv(*p), 2))
r_ = np.clip(1 - dn_ / 1.7, 0, 1); _rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 24 + 2, bw // 24 + 2)), 24, order=3)[:bh, :bw]; g_ = np.clip(.13 + .06 * _n + .34 * np.exp(-nd.distance_transform_edt(~bo_) * BS / 2.2), 0, .52)
Image.fromarray((np.dstack([nd.gaussian_filter(r_, 1.2), nd.gaussian_filter(g_, 2), np.ones_like(r_)]) * 255).clip(0, 255).astype(np.uint8)).resize((bw // 2, bh // 2), Image.BOX).save(OUT + 'ban_do_nuoc.png')
def ve_day():
    q = 12; h, w = round(D0 * q), round(W0 * q); r_ = np.random.default_rng(45); n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2_ = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .07 * np.round(n * 2) / 2 + .04 * n2_; im = Image.fromarray((np.array((140., 140, 110)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA'); D = Image.open(AI8 + 'day_kenh.png').convert('RGBA'); O = [(lambda b: b.crop(b.getbbox()))(D.crop((80 * i, 80 * j, 80 * i + 80, 80 * j + 80))) for j in (0, 1) for i in (0, 1, 2)]; V = []
    for _ in range(7600):
        X, Y = r_.uniform(-62, 62), r_.uniform(-30, 44)
        if not bo_[int((Y + D0 / 2) / BS), int((X + W0 / 2) / BS)]: V.append((Y, X, r_.choice(6, p=(.28, .20, .06, .24, .17, .05)), r_.uniform(.22, .5)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .45 if l == 5 else .8 if l > 2 else 1.; w_, h_ = max(5, round(o.width * t)), max(5, round(o.height * t * (1.2 if l < 3 else .7))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X + W0 / 2) * q) - w_ // 2, round((Y + D0 / 2) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_ho.png')
ve_day()
m = M(at); r_ = np.random.default_rng(9); DAT = []; SEN = []
CUM_S = [(-38.6, 7.6, 2.0), (-38.4, 26.5, 2.0), (-27.4, 22.6, 2.3), (-16.6, 26.6, 1.7), (38.4, 8.0, 2.0), (27.4, 22.6, 2.3), (16.6, 26.8, 1.7), (38.4, 26.2, 2.0), (-27.6, -18.2, 2.2), (-18.6, -15.4, 1.8), (29.6, -24.0, 2.4), (36.6, -17.2, 2.0), (-36.8, -11.6, 1.8), (16.4, 6.6, 1.2), (-16.4, 6.6, 1.2), (-9.4, -14.4, 1.2), (9.2, -14.2, 1.2), (43.5, -24.6, 2.2), (-6, 37.6, 2.4), (8, 37.4, 2.0), (-46, 14, 2.4), (46, 16, 2.4)]
for cx, cz, r in CUM_S:
    for _ in range(round(r * 16)):
        x, z = cx + r_.normal(0, r * .7), cz + r_.normal(0, r * .45); tl = r_.uniform(.5, 1.05); R_ = .36 * tl
        if tra_dv(x, z) < R_ + .25 or np.hypot(DD[:, 0] - x, DD[:, 1] - z).min() < 1.7 or any(math.hypot(x - a, z - b) < (R_ + c) * .9 for a, b, c in DAT): continue
        DAT.append((x, z, R_)); l = LA[r_.integers(len(LA))]; w = l.width * U * tl / 2; y_ = r_.uniform(0, .03); i0 = len(m.v); _qa(m, l, (-w, y_, w), (w, y_, w), (w, y_, -w), (-w, y_, -w), (0, 1, 0)); xoay_m(m, int(r_.integers(0, 4)) * 90, x, z, i0)
        if r_.random() < .28: SEN.append((x, z, r_.uniform(.65, .95), r_.random() < .75))
for x, z, tl, hong in SEN:
    for q_ in (0, 90): i0 = len(m.v); dun_khoi(m, SN if hong else SNT, .05, 0, 0, 0, tl, sau=True); xoay_m(m, q_ * .999 + 20, x, z, i0); vai_rung(m, i0, lambda p: .35 * max(0, p[1]))
MH['sen'] = m; print('sen', len(DAT), len(SEN))

# ======================== do dac, cay ========================
m = M(at); hop6(m, -.40, .40, 0, .26, .40, -.40, GO_T); hop6(m, -.12, .12, .26, 4.7, .12, -.12, GO_S); hop6(m, -.82, .82, 4.3, 4.46, .09, -.09, GO_X); hop6(m, -.17, .17, 4.7, 4.84, .17, -.17, DONG); hop6(m, -.08, .08, 4.84, 5.06, .08, -.08, DONG)
for e in (-1, 1): hop6(m, e * .82 - .07, e * .82 + .07, 4.24, 4.56, .12, -.12, DONG)
co_song(m, 0, 4.28, .16, .52); MH['cot_co'] = m
m = M(at); hop6(m, -.24, .24, 0, .2, .24, -.24, GO_T); hop6(m, -.13, .13, .2, 3.7, .13, -.13, GO_S); hop6(m, -.16, 1.0, 3.3, 3.46, .08, -.08, GO_X); thanh(m, (0, 2.7, 0), (.6, 3.32, 0), .1, .11, GO_X); hop6(m, -.2, .2, 3.7, 3.82, .2, -.2, DONG); den_treo(m, .78, 3.34, 0, .66, .12, .14); MH['den_go'] = m      # cot den go treo long den giay
khoi('chau_hoa', CHAU, 20, 5, .56, .3); khoi('chum', LDA[1], 16, 4, .56); khoi('chum_gom', GOM[2], 14, 4, .80)
m = M(at); [thung(m, *d) for d in ((-.72, 0, 0, 1.2, 1, -3), (.66, 0, .05, 1.15, 2, 5), (-.1, 1.1, 0, 1.0, 0, 12))]; MH['thung_2'] = m
m = M(at); dun_khoi(m, QUA[0], .5, -.55, 0, .3, .52); dun_khoi(m, QUA[1], .5, .62, 0, .0, .52); MH['ro_qua'] = m
m = M(at); dun_khoi(m, LDA[0], .5, -.4, 0, .2, .34); dun_khoi(m, LDA[0], .5, .6, 0, -.1, .30); MH['ro_ca'] = m
cuon_day('cuon_day', .62, 5)
m = M(at); hop6(m, -1.1, 1.1, 0, .62, .42, -.42, VG1); hop6(m, -1.2, 1.2, .62, .74, .5, -.5, GO_X, SAN_N); dun_khoi(m, VCUON, .4, 0, .74, .3, .34); MH['ban_vai'] = m
CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.5, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 5, 1.9, .3); LIEU = toi(a8('lieu'), (.74, .98, .92)); khoi('lieu', LIEU, 26, 5, .92, .4); khoi('lieu_to', ImageOps.mirror(LIEU), 26, 5, 1.08, .4)
BXI = toi(bo_co(anh('bui_la'), 8), (.70, .86, .74), .0); khoi('bui', BXI, 18, 5, 1.0, .4); DQ = a8('do_quyen'); khoi('hoa_do', DQ, 18, 5, .92, .3); DV = bo_co(a8('da_vuon'), 12); khoi('da_vuon', DV, 18, 4, .95)
m = M(at); tien(m, [(1.15, 0), (1.3, .2), (1.3, .62), (1.38, .7), (1.2, .7), (1.15, .5), (0, .5)], VG2, 16, 110); tien(m, [(1.31, .3), (1.32, .38)], DONG, 16, 40); MH['bon_lieu'] = m

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mep_go', 'bo_da', 'lan_can', 'tra_lau', 'mai_hien', 'mai_lau', 'nha_thuyen', 'mai_nha_thuyen', 'nha_dong', 'mai_nha_dong', 'tuong_vuon'): add(k, 0, 0)
add('sen', 0, 0, NUOC + .07); add('bon_lieu', -11.8, -26.6, YS); add('lieu', -11.8, -26.6, YS + .4)
DEN_G = [(-2.95, -11.2, 180), (2.95, -11.2, 0), (-2.95, -15.6, 180), (2.95, -15.6, 0), (-12.6, -4.0, 180), (12.6, -4.0, 0), (-12.6, 3.0, 180), (12.6, 3.0, 0), (-2.8, 11.4, 180), (2.8, 11.4, 0), (-2.8, 18.4, 180), (2.8, 18.4, 0), (-28.6, -3.9, 180), (28.6, -3.9, 0), (-28.4, 1.7, 180), (28.4, 1.7, 0), (-32.9, 14.3, 180), (32.9, 14.3, 0), (-16.9, 21.3, 180), (16.9, 21.3, 0)]
for x, z, q_ in DEN_G: add('den_go', x, z, q=q_)
for x, z in ((-6.4, -9.2), (6.4, -9.2), (-5.5, 24.4), (5.5, 24.4), (-39.9, -3.9), (39.9, -3.9), (-6.2, 8.2), (6.2, 8.2)): add('cot_co', x, z)
for k, x, z, y in (('chau_hoa', -3.9, -18.0, YS), ('chau_hoa', 4.9, -18.0, YS), ('chau_hoa', -9.6, -7.0, 0), ('chau_hoa', 9.6, -7.0, 0), ('chau_hoa', -12.4, 1.2, 0), ('chau_hoa', 12.4, 1.2, 0), ('chau_hoa', -9.4, 6.2, 0), ('chau_hoa', 9.4, 6.2, 0), ('chau_hoa', -13.0, -18.2, YS), ('thung_2', -27.0, 1.3, 0), ('thung_2', 15.8, 1.3, 0), ('chum', 26.0, 1.5, 0), ('chum_gom', -18.6, 14.2, 0), ('chum_gom', -17.8, 13.0, 0),
                 ('ro_qua', -15.4, -3.7, 0), ('ro_ca', 26.4, -3.7, 0), ('cuon_day', -4.8, 23.2, 0), ('thung_2', 4.0, 24.2, 0), ('ban_vai', 18.6, 14.1, 0), ('chum', 5.2, 22.9, 0), ('chum', -8.0, -18.2, YS)): add(k, x, z, y)
for x, z, k in CAY: add(k, x, z)
r_ = np.random.default_rng(77); VG_ = []
for _ in range(2600):
    x, z = r_.uniform(-58, 58), r_.uniform(-38, -34.2)
    if (x < -31 and x > -48) or abs(x - 33) < 7.4 or any(math.hypot(x - a, (z - b) * 1.2) < 1.6 for a, b, _ in CAY) or any(math.hypot(x - a, (z - b) * 1.35) < 2.3 for a, b, _ in VG_): continue
    u = r_.random(); VG_.append((x, z, 'da_vuon' if u < .14 else 'hoa_do' if u < .5 else 'bui'))
for x, z, k in VG_: add(k, x, z)
for x, k in ((-45, 'lieu_to'), (-24, 'cay_hong_to'), (-3, 'lieu_to'), (17, 'cay_hong_to'), (45, 'cay_hong_to')): add(k, x, -41.8)
dung = {p[0] for p in P} | {t[0] for t in THUYEN} | {t[0] for t in TH} | {'do_chay'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(den_go=[(.5, .5, 0, 0)], cot_co=[(.7, .7, 0, 0)], chau_hoa=[(1.3, 1.0, 0, 0)], chum=[(1.4, 1.0, 0, -.1)], chum_gom=[(1.2, .9, 0, -.1)], thung_2=[(2.6, 1.3, 0, 0)], ro_qua=[(2.4, 1.1, 0, 0)], ro_ca=[(2.0, 1.0, 0, 0)], cuon_day=[(1.3, 1.2, 0, 0)], ban_vai=[(2.4, 1.1, 0, 0)])
SP = (36., -1.0); cay_ = [k for k in MH if k.startswith(('cay_', 'bui', 'hoa_', 'lieu', 'da_vuon', 'chau_hoa'))]; mai_ = ['mai_lau', 'mai_hien']; nha_ = ['tra_lau'] + [k for k in MH if 'nha_' in k]
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'ChoNoi', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-41.0, -21.0), gioi_max=(41.0, 25.0), quai=False, cam_z=SP[1] + 30.2, vat=P, mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'cho_noi.tscn')

# ======================== canh ========================
TEP = OUT + 'cho_noi.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('mat_cao', 's_cao'), ('do_chay', 's_do'), ('vit_boi', 's_vit'), ('chuon_chuon', 's_chuon'), ('hoi_nong', 's_hoi')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'day_ho.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan')
for k_ in ('ca_bien', 'vong_nuoc'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 4.2), ('mat_mai', 3.8)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({-W0 / 2:g}, {-D0 / 2:g}){NL}shader_parameter/co = Vector2({W0:g}, {D0:g}){NL}shader_parameter/sau = Color(0.03, 0.24, 0.42, 1){NL}shader_parameter/vua = Color(0.05, 0.40, 0.57, 1){NL}shader_parameter/nong = Color(0.20, 0.60, 0.64, 1)')
SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(140, 80){NL}subdivide_width = 69{NL}subdivide_depth = 39')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, 10){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien"){NL}he_song = 0.42')
TP = {}
for i, (k, x, z, g, B, L) in enumerate([(k, x, z, 0, D_TH[k], 4.8) for k, x, z in TH] + THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); TP[k] = (x, z); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = {"0.55" if B > 9 else "1.1"}{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'; V2 = lambda ds: 'PackedVector2Array(' + ', '.join(f'{v:.2f}' for d in ds for v in d) + ')'
ext('ArrayMesh', mesh['do_chay'], 'mt_do_chay')
N_.append(f'[node name="DoChay" type="Node3D" parent="."]{NL}position = Vector3({DD[0][0]:.2f}, {NUOC}, {DD[0][1]:.2f}){NL}script = ExtResource("s_do"){NL}diem = {V2(DD)}{NL}vong = true{NL}toc = 1.35{NL}dung_o = {S_DUNG:.1f}{NL}qua_o = {S_DUNG + 5:.1f}{NL}bat_dau = {S_DUNG - 12:.1f}{NL}soat = 7.0{NL}nguoi = NodePath("../CoBanSen")'); N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="DoChay"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_do_chay")')
for x in (-41.9, 41.9): RANH.append((1., 10., x, -1., 0.))
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
for ten, w, vg, cao in MATC: N_.append(f'[node name="Mat{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2({", ".join(f"{v:g}" for v in w)}){NL}cao = {cao}{NL}bac = Array[Rect2]([Rect2({", ".join(f"{v:g}" for v in vg)})]){NL}phia_thap = PackedStringArray("nam")')
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenTraLau', .3, 3.2, -19.6, 1.5, 6.5); den('DenBanCong', 10, 7.4, -19.4, 1.0, 6.0)
for k, (x, z) in TP.items():
    if k.startswith('hang_'): den('Den_' + k, x, 2.6, z + 1.2, 1.0, 5.2)
for i, (x, z, q_) in enumerate(DEN_G[:12]): den(f'DenGo{i}', x + (.8 if q_ == 0 else -.8), 2.6, z + .2, .45, 3.4)
# ---- ca, vit, chuon chuon ----
CA = [('CaChep', 'ca_chep', 'dan', 5, .85, .44, 1.25, 11.0, .10, 3.8, [(-25, -14.6, 4.6, 2.8), (25.0, -14.6, 4.6, 2.8), (-12, 31, 5, 2.4)]), ('CaKoi', 'ca_koi', 'dan', 5, .75, .36, 1.1, 14.0, .10, 3.8, [(-38, 18.4, 2.0, 4.0), (-8.4, -13.4, 3.0, 1.9), (8.4, -13.4, 3.0, 1.9), (24, 18.6, 4.2, 1.6)])]
for ten, k, kieu, so, toc, sau, co__, nhay, uon_, song_, vung_ in CA:
    for x, z, rx, rz in vung_:
        for a in np.linspace(0, 6.28, 40):
            p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
            if o_vung(*p_): print('CA CHUI SAN', ten, x, z, [round(v, 1) for v in p_]); break
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = 0{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}{NL}shader_parameter/mau_nuoc = Color(0.06, 0.34, 0.48, 1)')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
for k in ('vit_duc', 'vit_cai', 'chuon'): ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_{k}"]{NL}transparency = 2{NL}alpha_scissor_threshold = 0.4{NL}cull_mode = 2{NL}albedo_texture = ExtResource("t_{k}"){NL}texture_filter = 0{NL}roughness = 1.0{NL}specular_mode = 2')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
VIT = [(-22, -13.0, 4.4, 1.6), (22.6, -12.8, 4.4, 1.5), (-38.2, 16.6, 1.7, 2.4), (39, 14.4, 1.7, 2.6)]
for x, z, rx, rz in VIT:
    for a in np.linspace(0, 6.28, 40):
        p_ = (x + (rx + .4) * math.cos(a), z + (rz + .4) * math.sin(a))
        if tra_dv(*p_) < .5: print('VIT SAT VAT', x, z, [round(v, 1) for v in p_]); break
N_.append(f'[node name="VitBoi" type="Node3D" parent="."]{NL}script = ExtResource("s_vit"){NL}luoi_duc = ExtResource("mb_vit_duc"){NL}luoi_cai = ExtResource("mb_vit_cai"){NL}chat_duc = SubResource("m_vit_duc"){NL}chat_cai = SubResource("m_vit_cai"){NL}vat_vong = SubResource("m_vong"){NL}vung = {V4(VIT)}')
CC = [(CUM_S[i][0], CUM_S[i][1], j * 1.3) for j, i in enumerate((2, 5, 9, 13, 14, 15, 16, 11))]; N_.append(f'[node name="ChuonChuon" type="Node3D" parent="."]{NL}script = ExtResource("s_chuon"){NL}luoi = ExtResource("mb_chuon"){NL}chat = SubResource("m_chuon"){NL}cho = {V3(CC)}')
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
# ---- nguoi ----
def RG(v, n_, them=''): return f'rieng = {v}\nhuong_dung = "xuong"\nnhip = {n_}' + them
def DUNG(h, t=''): return f'rieng = 0.0\nhuong_dung = "{h}"' + t
def v_(x, z, y=None): return (round(float(x), 2), cao_d(x, z) if y is None else round(y, 2), round(float(z), 2))
def tr(k, s): return ('Thuyen_' + k, .5 * s, .95, -.1)                                   # nguoi ban dung tren thuyen, nhap nho theo
def NGOI_(h, v=.3, n_=6.0, xa=.6): return f'rieng = {v}\nhuong_dung = "{h}"\nnhip = {n_}\nxa_them = {xa}' + ('\nlat_rieng = true' if h == 'phai' else '')
XT_ = '\nxa_them = 2.2'; YN, YB = YS + .05, Y2 + .05
NGUOI = [('BanTraiCay', 'ban_qua', tr('hang_qua', 1), RG(.5, 6.5, XT_)), ('BanCaTuoi', 'ban_ca', tr('hang_ca', -1), RG(.45, 6.5, XT_)), ('BanGomSu', 'ban_gom', tr('hang_gom', -1), RG(.5, 5.5, XT_)), ('BaLaoBanVai', 'ba_vai', tr('hang_vai', 1), RG(.6, 7.0, XT_)), ('BanGiaVi', 'ban_gia_vi', tr('hang_gia_vi', 1), RG(.5, 5.5, XT_)), ('BanDenNoi', 'ban_den', tr('hang_den', -1), RG(.45, 6.0, XT_)),
         ('BanMiThuyen', 'dau_bep', tr('hang_mi', 1), RG(.7, 4.5, XT_)), ('BanRauHoa', 'lam_vuon', tr('hang_rau', -1), RG(.45, 6.0, XT_)), ('KhachAnMi', 'ban_nam', v_(32.7, -3.2), DUNG('len')), ('BeDoiBanhBao', 'tre_con', v_(37.7, -3.1), DUNG('len', '\nco = 0.78')), ('KhachMuaHoa', 'ban_nu', v_(-37.3, -3.2), DUNG('len')), ('KhachMuaRau', 'ba_gia', v_(-32.3, -3.2), DUNG('phai')),
         ('BuonHangLau', 'buon_lau', ('Thuyen_do_lau', 0, .36, 2.5), RG(.6, 4.5, '\nxa_them = 3.6')), ('CoBanSen', 'co_sen', (DD[0][0].round(2), -1.1, DD[0][1].round(2)), 'rieng = 1.0\nhuong_dung = "phai"\nnhip = 6.0\nchu_ky = 1.35\nxa_them = 2.4'), ('LaoLaiDo', 'lao_cheo', v_(-1.9, 24.0), RG(.45, 5.0)),
         ('KhachTraiCay', 'tieu_thu', v_(-23.9, -3.3), DUNG('len')), ('ChiMuaQua', 'ban_nu', v_(-17.3, -3.2), DUNG('len')), ('QuanGiaMuaCa', 'quan_gia', v_(23.4, -3.2), DUNG('len')), ('PhuGanhCa', 'phu_ganh', v_(17.0, -3.0), DUNG('trai')),
         ('KhachXemGom', 'thu_sinh', v_(-26.8, 13.3), DUNG('len')), ('KhachMuaVai', 'tieu_thu', v_(21.2, 13.3), DUNG('len')), ('ThoMayMuaVai', 'ban_nu', v_(27.4, 13.4), DUNG('len')), ('KhachMuaGiaVi', 'ban_nam', v_(-13.8, 20.3), DUNG('len')), ('BeXemDen', 'tre_con', v_(7.6, 20.2), DUNG('len', '\nco = 0.78')), ('MeBeXemDen', 'ban_nu', v_(6.2, 20.6), DUNG('phai')),
         ('ChuTraLau', 'ban_tra', v_(.3, -20.1), RG(.45, 6.0)), ('KhachHienTay', 'ba_gia_ngoi_tay', v_(-12.0, -20.3, YN), NGOI_('phai')), ('KhachHienTayB', 'ban_nam_ngoi_tay', v_(-9.2, -20.3, YN), NGOI_('trai', .25)),
         ('KhachLauA', 'tieu_thu_ngoi_tay', v_(6.8, -19.1, YB), NGOI_('phai', .3, 6.0, 1.2)), ('KhachLauB', 'thu_sinh_ngoi_tay', v_(9.6, -19.1, YB), NGOI_('trai', .35, 6.0, 1.2)), ('KhachLauC', 'ban_nam_ngoi_tay', v_(13.4, -19.1, YB), NGOI_('trai', .25, 5.0, 1.2)),
         ('LinhGacDong', 'linh_ben', v_(38.9, 1.0), RG(.25, 6.0)), ('LinhGacTay', 'linh_ben', v_(-38.9, 1.0), RG(.25, 6.0)), ('QuanPhienCho', 'quan_ben', v_(-5.2, -7.6), RG(.4, 5.5)), ('XiecChoNoi', 'lam_xiec', v_(8.6, -4.6), RG(.8, 8.0)), ('XemXiecA', 'tre_con', v_(6.4, -3.4), DUNG('phai', '\nco = 0.78')), ('XemXiecB', 'ba_gia', v_(10.9, -3.6), DUNG('trai')), ('CauCaCho', 'lao_chai', v_(-32.7, 10.4), 'rieng = 0.4\nhuong_dung = "trai"\nnhip = 6.0'),
         ('DeTuTuanCho', 'de_tu_thuy', [(-9.4, 2.4, 2, 'xuong'), (-22, .6, 2, 'len'), (-31.8, .4, 0, ''), (-31.6, 8, 0, ''), (-31.8, 13.6, 2, 'phai'), (-31.6, 8, 0, ''), (-31.8, .4, 0, ''), (-22, 1.0, 0, '')], 'toc = 1.2'),
         ('KhachDaoCho', 'ban_nam', [(22, .4, 2, 'len'), (10.2, 2.6, 0, ''), (4.6, 5.6, 3, 'len'), (1.2, 12, 0, ''), (1.2, 20.6, 0, ''), (9.8, 20.9, 3, 'len'), (1.6, 20.6, 0, ''), (1.2, 12, 0, ''), (10.2, 2.6, 0, '')], 'toc = 1.2'),
         ('ThuyThuKhuan', 'thuy_thu', [(27.4, -.6, 2, 'len'), (31.8, .6, 0, ''), (32, 8, 0, ''), (31.6, 13.6, 0, ''), (25, 13.9, 3, 'len'), (31.6, 13.6, 0, ''), (32, 8, 0, ''), (31.8, .6, 0, '')], 'toc = 1.25'),
         ('BeChayCho', 'tre_con', [(-4.6, -5.0, 1, 'xuong'), (-8.6, .4, 0, ''), (-4.4, 5.6, 1, 'phai'), (4.4, 6.2, 0, ''), (8.0, 1.6, 2, 'trai'), (3.6, -1.6, 0, '')], 'toc = 2.3\nco = 0.78'),
         ('CoLenLau', 'tieu_thu', [(1.2, -8, 2, 'len'), (1.3, -14.8, 0, ''), (1.3, -17.9, 0, ''), (-5.6, -18.8, 4, 'trai'), (1.3, -17.9, 0, ''), (1.3, -14.8, 0, '')], 'toc = 1.15')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    cha = '.'
    if isinstance(cho, tuple) and isinstance(cho[0], str): cha, cho = cho[0], cho[1:]
    elif a_ != 'co_sen':
        for p_ in ([cho[::2]] if isinstance(cho, tuple) else [d[:2] for d in cho]):
            if not any(bool(trong(v, *p_, -.5)) for v in VUNG if v['loai'] != 'da'): print('NGUOI SAT MEP', ten, p_)
            for k, x, y, z, q_ in P:
                if k in HV and abs(p_[0] - x) < HV[k][0][0] / 2 + .4 and abs(p_[1] - z) < HV[k][0][1] / 2 + .35: print('NGUOI DUNG TREN VAT', ten, p_, k)
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    if cha == 'Thuyen_do_lau': vt += f'rotation_degrees = Vector3(0, 90, 0){NL}'
    N_.append(f'[node name="{ten}" type="Node3D" parent="{cha}"]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Hàng năm vùng đều trôi qua mặt hồ này. Hàng không ai nhận cũng vậy."')
for i, (x, y, z) in enumerate(((-1.7, 2.75, 1.3), (2.7, 2.6, 1.3))): N_.append(f'[node name="HoiNong{i}" type="Node3D" parent="Thuyen_hang_mi"]{NL}position = Vector3({x}, {y}, {z}){NL}script = ExtResource("s_hoi"){NL}co = 1.0')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Dong', 40.6, -1.1, 1.0, 6.0, 'toi = "res://canh/thuy/pho_kenh/pho_kenh.tscn"\ncong_den = "Tay"', 'vao = Vector3(-3, 0, 0)\nhuong_vao = "trai"'), ('Tay', -40.6, -1.1, 1.0, 6.0, 'toi = "res://canh/thuy/lien_hoa_trach/lien_hoa_trach.tscn"\ncong_den = "Dong"', 'vao = Vector3(3, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-9.6, 1.6, -7.0), (9.6, 1.6, -7.0), (-9.4, 1.6, 6.2), (4.9, 2.0, -18.0)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.86, 0.92, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
i_ = c.index('script = ExtResource("', c.index('type="Camera3D"')); j_ = c.index('\n', i_); c = c[:j_] + '\nvung_lui = Rect2(-15, -22, 31, 9)\nlui_them = 1.3' + c[j_:]      # gan tra lau thi may quay lui ra de thay tron hai tang
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN + TH), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
