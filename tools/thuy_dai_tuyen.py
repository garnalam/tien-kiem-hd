"""Ban do Thuy 02 - Thuy Do: Dai Tuyen Nguoi (anh chot gen_ai/ban_do/thuy/y_tuong/dai_tuyen_chot.png,
   bo cuc user duyet 21/12/2026: gen_ai/ban_do/thuy/dai_tuyen_nguoi/ban_phac_bo_cuc.png). Do nghe: tools/thuy_chung.py.
   py -X utf8 tools/thuy_dai_tuyen.py <thu-muc-project>   ->  canh/thuy/dai_tuyen_thuy/
   Dai tron giua bien, hai cau da bac nam, hai nhanh vong da, hai khan dai cong mai ngoi, nha giam khao, ben do.
   Nuoc man: khong sen, khong beo. Moi mep di duoc tu tinh: cho nao sat vung khac thi ho, con lai co lan can va va cham.
   Dung xong nuong lai bong soi nuoc: tools/_nuong_phan_chieu.gd."""
from thuy_chung import *
import moc_mai, moc_chung
from ban_do import _qa
from PIL import ImageDraw

AI7 = G + '/gen_ai/ban_do/thuy/dai_tuyen_nguoi/ai/'; a7 = lambda k: anh(k, AI7)
OUT = G + '/canh/thuy/dai_tuyen_thuy/'; os.makedirs(OUT, exist_ok=True); RES = 'res://canh/thuy/dai_tuyen_thuy/'
rng = np.random.default_rng(602); moc_chung.rng = rng
W0, D0 = 128., 112.; NUOC = -1.5; TAM = (0., 4.); R1, RN, RV = 10.6, 17.2, 22.4
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
pol = lambda R, g: (TAM[0] + R * math.cos(math.radians(g)), TAM[1] + R * math.sin(math.radians(g)))      # 0 = dong, 90 = nam, 180 = tay

# ======================== cac vung di duoc ========================
VUNG = [dict(ten='ke', loai='cn', o=(-64., 14., -56., -23.), chat='ke'), dict(ten='nen_nha', loai='cn', o=(-27., -8.4, -23., -15.), chat='ke'),
        dict(ten='cau_bac', loai='cn', o=(-3.4, 3.4, -23., -5.4), chat='da'), dict(ten='cau_nam', loai='cn', o=(-3.4, 3.4, 13.4, 56.), chat='da'),
        dict(ten='dai', loai='tron', o=(0., R1, 0., 360.), chat='da'), dict(ten='vong_dong', loai='tron', o=(RN, RV, -38., 83.), chat='da'), dict(ten='vong_tay', loai='tron', o=(RN, RV, 97., 226.), chat='da'),
        dict(ten='san_go', loai='cn', o=(-21.4, -14.2, -15., -8.2), chat='go'), dict(ten='ben_do', loai='cn', o=(-31., -21.4, -14.6, -8.2), chat='go')]
KD = [(12., 'dong'), (168., 'tay')]; KD_R, KD_G = 17., 33.                         # khan dai: goc giua, nua goc
def trong(v, x, z):
    a, b, c_, d = v['o']
    if v['loai'] == 'cn': return (x > a) & (x < b) & (z > c_) & (z < d)
    r = np.hypot(x - TAM[0], z - TAM[1]); g = np.degrees(np.arctan2(z - TAM[1], x - TAM[0])); return (r >= a) & (r < b) & (((g - c_) % 360) <= d - c_)
def o_vung(x, z, bo=None): return any(bool(trong(v, x, z)) for v in VUNG if v is not bo)

# ======================== mat dat ========================
H_, W_ = round(D0 / U), round(W0 / U); yy, xx = np.mgrid[0:H_, 0:W_]; XX, ZZ = ((xx + .5) * U - W0 / 2).astype(np.float32), ((yy + .5) * U - D0 / 2).astype(np.float32)
RR_ = np.hypot(XX - TAM[0], ZZ - TAM[1]); GG = np.arctan2(ZZ - TAM[1], XX - TAM[0]); N = lambda s, chia=4: on(s, chia, (H_, W_))
m_da = np.zeros((H_, W_), bool)
for v in VUNG:
    if v['chat'] != 'go': m_da |= trong(v, XX, ZZ)
n1, n2 = N(6), N(2); L_ = np.array(a6('lat').convert('RGB')).astype(float); L_ = lum(L_); L_ = np.clip(L_ / np.median(L_), .45, 1.25); L_ = 1 + (L_ - 1) * .5
def lat_so2(u, v, mau, k=1.): i, j = np.floor(v).astype(int), np.floor(u).astype(int); r_ = np.random.default_rng(5).uniform(-.05, .05, (211, 197)); return np.array(mau) * (1 + (L_[i % L_.shape[0], j % L_.shape[1]] - 1) * k + r_[(i // 21) % 211, (j // 36) % 197] + .03 * np.round(n1 * 1.4) / 1.4 + .016 * np.round(n2))[..., None]
san = lat_so2(xx, yy, (190., 178, 161))
LN = da(H_, W_, .5); LN = lum(LN); LN = np.clip(LN / np.median(LN), .5, 1.2); LN = np.array((206., 194, 175)) * (1 + (LN - 1) * .5 + .03 * np.round(n1 * 1.4) / 1.4)[..., None]
s_ = (np.abs(XX) < 3.4) & m_da & ((ZZ < -5.4) | (ZZ > 13.4)); san[s_] = LN[s_]
VC_ = lat_so2(GG * 19.8 / U, RR_ / U, (203., 190, 170)); s_ = (RR_ > RN) & (RR_ < RV) & m_da & (np.abs(XX) > 3.4) & (ZZ > -14.9) & ~((ZZ < -15) & (XX > -27)); san[s_] = VC_[s_]      # vong ngoai: lat theo cung tron
VC_ = lat_so2(GG * 9.6 / U, RR_ / U + 9, (205., 193, 174)); s_ = RR_ < R1; san[s_] = VC_[s_]
def vach(d, mau, w=.42):                                                          # vien da doc mep, d: cach duong giua vien
    s_ = np.abs(d) < w; b_ = 1 - .26 * (np.abs(np.abs(d[s_]) - w) < .05); return s_, np.array(mau) * b_[:, None]
for d, dk in ((np.abs(np.abs(XX) - 2.75), ((ZZ < -6.2) | (ZZ > 14.2)) & m_da), (RR_ - RN - .62, m_da & (RR_ > 15) & (np.abs(XX) > 3.2) & (ZZ > -8.6)), (RV - .62 - RR_, m_da & (RR_ > 15) & (np.abs(XX) > 3.2) & (ZZ > -8.6)), (RR_ - R1 + .5, RR_ < R1)):
    s_, m_ = vach(np.where(dk, d, 9.), (216., 207, 191), .34); san[s_] = m_
for r_ in (9.0, 9.82): s_ = np.abs(RR_ - r_) < .06; san[s_] *= .74
s_ = (RR_ > 9.06) & (RR_ < 9.76); g_ = (GG * 9.4) % .84; san[s_ & (np.abs(g_ - .42) < .05)] *= .80
NS = np.array(Image.open(AI7 + 'nen_song_3.png').convert('RGB')).astype(float); q_ = 214; NS = NS[257 - q_:257 + q_, 262 - q_:262 + q_]; _l = lum(NS); _x = (NS[..., 0] - NS[..., 2])     # nen kham song: 1 px anh = 1 px dat
_be = np.clip((_x + 4) / 22, 0, 1)[..., None]; _tb = NS[_x > 14].mean(0); NS = np.where(_x[..., None] > 6, _tb + (NS - _tb) * .62, NS); NS = NS * (1 - _be) * np.array([1.12, 1.14, 1.2]) + (1 - _be) * 16 + _be * (NS * np.array([.95, .92, .94]) + 4); X0, Y0 = px(TAM[0], TAM[1]); X0 -= q_; Y0 -= q_; s_ = np.hypot(*(np.mgrid[0:2 * q_, 0:2 * q_] - q_ + .5)) < q_ - 1
_o = san[Y0:Y0 + 2 * q_, X0:X0 + 2 * q_]; _o[s_] = NS[s_]
HH = a6('huy_hieu')
def dat_huy_hieu(x, z, R):
    w = round(2 * R / U); a = np.array(toi(HH.resize((w, w), Image.LANCZOS), (1.22, 1.17, 1.08), .1)).astype(float); X, Y = px(x - R, z - R); al = (a[..., 3:] > 120) * .85; san[Y:Y + w, X:X + w] = san[Y:Y + w, X:X + w] * (1 - al) + a[..., :3] * al
for z in (-40, -29, -14, 21.4, 32): dat_huy_hieu(0, z, 2.3)
# --- bon cay tron tren ke ---
CAY = [(-37.4, -29.4, 2.5, 'cay_hong_to'), (-30.6, -32.4, 2.7, 'cay_hong_to'), (-23.4, -33.6, 2.2, 'cay_hong'), (-9.6, -32.8, 2.2, 'cay_hong'), (-45, -33.4, 2.6, 'cay_la_to'), (-52, -28.6, 2.6, 'cay_hong_to'), (8.6, -36.6, 2.0, 'cay_hong')]
CO_ = co(H_, W_) * np.array([1.06, 1.22, 1.06]); d_ = np.full((H_, W_), 9., np.float32)
for x, z, r_, _ in CAY: d_ = np.minimum(d_, np.hypot(XX - x, ZZ - z) - r_)
s_ = d_ < 0; san[s_] = CO_[s_]; s_ = (d_ > 0) & (d_ < .7); san[s_] *= (.70 + .30 * d_[s_] / .7)[:, None]
VC = np.zeros((H_, W_), bool); VC |= (XX > -24.8) & (XX < -11.2) & (ZZ > -23.8) & (ZZ < -16.6)
san *= (1 - .38 * np.exp(-nd.distance_transform_edt(~VC) * U / .8))[..., None]
d_ = np.abs(RR_ - (KD_R + 1.6)); _g = np.degrees(GG)
for goc, _ in KD: s_ = (np.abs((_g - goc + 180) % 360 - 180) < KD_G + 1) & (RR_ > KD_R + 1.4); san[s_] *= (1 - .36 * np.exp(-d_[s_] / .6))[:, None]
q = N(6.4, 2) * .5 + N(2.4, 2) * .42 + N(1.1, 2) * .14 - 1.75 + .9 * np.exp(-((XX + 30) / 12) ** 2 - ((ZZ + 31) / 4) ** 2)
for nguong, he in ((0, .88), (.5, .91)): san[(q > nguong) & (RR_ > 9)] *= he
nen = Image.fromarray(np.dstack([san.clip(0, 255), np.full((H_, W_), 255.)]).astype(np.uint8))
CANH_ = [Image.fromarray(np.dstack([np.full((h, w, 3), m_, np.uint8), np.full((h, w), 255, np.uint8)])) for m_ in ((240, 158, 186), (250, 198, 214)) for h, w in ((2, 2), (2, 3), (3, 2))]
def rai(n, f):
    for _ in range(n):
        X, Y = px(*f())
        if 4 < X < W_ - 8 and 4 < Y < H_ - 8 and m_da[Y, X]: nen.paste(CANH_[rng.integers(6)], (X, Y))
rai(330, lambda: (-30 + rng.normal(0, 9), -30 + rng.normal(0, 4))); rai(90, lambda: (-9 + rng.normal(0, 3), -31 + rng.normal(0, 3))); rai(110, lambda: pol(rng.uniform(0, 22), rng.uniform(150, 300))); rai(60, lambda: (rng.uniform(-3, 3), rng.uniform(-30, 34)))
_a = np.array(nen); _a[..., 3] = np.where(m_da, 255, 0); Image.fromarray(_a).save(OUT + 'nen.png')

# ======================== mep: da vien, tru da duoi nuoc, lan can, va cham ========================
def cac_mep():
    """moi vung -> cac doan mep nhin ra nuoc. Doan thang: giua, dai, goc (phap tuyen); doan cung: ban kinh, goc giua, dai, ra"""
    o = []
    for v in VUNG:
        a, b, c_, d = v['o']
        if v['loai'] == 'cn': CAC = [('t', (a, d), (b, d), 0.), ('t', (b, c_), (a, c_), 180.), ('t', (b, d), (b, c_), 90.), ('t', (a, c_), (a, d), -90.)]      # dau, cuoi theo chieu x dia phuong (nhin tu ngoai: trai -> phai), goc phap tuyen
        else:
            CAC = [('c', b, c_, d, 1)] + ([('c', a, c_, d, -1), ('t', pol(a, c_), pol(b, c_), None), ('t', pol(b, d), pol(a, d), None)] if a else [])
        for e in CAC:
            if e[0] == 't':
                p, q = np.array(e[1], float), np.array(e[2], float); L = np.hypot(*(q - p)); u = (q - p) / L; n = np.array((-u[1], u[0])) * 1.      # ra ngoai: ben phai quay -90
                n = np.array((-u[1], u[0])); k = max(2, round(L / .1)); t = (np.arange(k) + .5) * L / k; pt = p + u * t[:, None] + n * .15; ok = [not o_vung(*w, bo=v) and abs(w[1]) < 55.7 and w[0] > -63.7 for w in pt]
            else:
                _, R, g0, g1, ra = e; L = R * math.radians(g1 - g0); k = round(L / .1); t = (np.arange(k) + .5) * L / k; g = (g1 if ra > 0 else g0) - ra * np.degrees(t / R); ok = [not o_vung(*pol(R + ra * .15, w), bo=v) for w in g]
            f = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0])))); dt = L / k
            DO_ = [(f_ * dt, e_ * dt) for f_, e_ in zip(f[::2], f[1::2])]
            if e[0] == 'c' and not a and len(DO_) > 1 and DO_[0][0] == 0 and abs(DO_[-1][1] - L) < .01: DO_ = [(DO_[-1][0] - L, DO_[0][1])] + DO_[1:-1]      # dai tron: noi hai dau
            for s0, s1 in DO_:
                if s1 - s0 < .25: continue
                if e[0] == 't': mid = p + u * (s0 + s1) / 2; o.append(dict(v=v, k='t', tam=mid, L=s1 - s0, goc=math.degrees(math.atan2(n[0], n[1]))))
                else: o.append(dict(v=v, k='c', R=R, ra=ra, goc=(g1 if ra > 0 else g0) - ra * math.degrees((s0 + s1) / 2 / R), L=s1 - s0))
    return o
def vi_tri(e, x, z):
    """diem dia phuong (x doc mep, z ra ngoai) -> the gioi"""
    if e['k'] == 't': g = math.radians(e['goc']); return (e['tam'][0] + x * math.cos(g) + z * math.sin(g), e['tam'][1] - x * math.sin(g) + z * math.cos(g))
    th = math.radians(e['goc']) - e['ra'] * x / e['R']; r = e['R'] + e['ra'] * z; return (TAM[0] + r * math.cos(th), TAM[1] + r * math.sin(th))
def dat(m, i0, e): xoay_m(m, e['goc'], e['tam'][0], e['tam'][1], i0) if e['k'] == 't' else uon(m, i0, e['R'], e['goc'], TAM, e['ra'])
def huong_nam(e, x): a, b = vi_tri(e, x, 0), vi_tri(e, x, 1); return b[1] - a[1]
def o_khan_dai(x, z): r = math.hypot(x - TAM[0], z - TAM[1]); g = math.degrees(math.atan2(z - TAM[1], x - TAM[0])); return 16 < r < 20 and any(abs((g - k + 180) % 360 - 180) < KD_G + .8 for k, _ in KD)
def khong_rao(x, z): return o_khan_dai(x, z) or (x > 3.8 and z < -22)                                 # duoi khan dai; ben xep hang phia dong
MEP = cac_mep(); TRU, DINH_TRU, RANH = [], [], []; mk, ml, mg = M(at), M(at), M(at)
MAT_DA = gach(400, 18, (196., 187, 172), 18, 38, 5); TRU_T = gach(64, 80, (178., 170, 157), 16, 32, 6)
for e in MEP:
    L, chat = e['L'], e['v']['chat']
    if chat != 'go':
        n = max(1, round(L / 1.5)); X = np.linspace(-L / 2, L / 2, n + 1)
        for j, (u, w) in enumerate(zip(X, X[1:])):                                 # da vien tung phien
            i0 = len(mk.v); hop6(mk, u + .012, w - .012, -.16, .10 + .015 * (j % 3), .14, -.42, (DAB, DAN_, DAB)[j % 3])
            if chat == 'da': hop6(mk, u, w, -.56, -.16, .0, -.4, MAT_DA.crop((36 * (j % 8), 0, 36 * (j % 8) + 36, 11)))
            else: t = KE.crop((36 * (j % 8), 0, 36 * (j % 8) + 37, 64)); _qa(mk, t, (u, -64 * U * DOC, 0), (w, -64 * U * DOC, 0), (w, 0, 0), (u, 0, 0), (0, 0, 1))
            dat(mk, i0, e)
        if chat == 'da':
            n = max(1, round(L / 2.8)); d_ = L / n
            for j in range(n):
                x = -L / 2 + d_ * (j + .5)
                if huong_nam(e, x) < -.45: TRU.append(vi_tri(e, x, -.5)); continue
                i0 = len(mk.v); hop6(mk, x - .36, x + .36, -3.0, -.72, .02, -.7, TRU_T.crop((16, 0, 34, 55))); hop6(mk, x - .50, x + .50, -.78, -.54, .12, -.84, DAN_); dat(mk, i0, e); TRU.append(vi_tri(e, x, -.45))
        dt = .1; t = np.arange(-L / 2, L / 2, dt) + dt / 2; ok = [not khong_rao(*vi_tri(e, x, 0)) for x in t]; f = np.flatnonzero(np.diff(np.concatenate(([0], np.array(ok, int), [0]))))
        for a_, b_ in zip(f[::2], f[1::2]):
            u, w = -L / 2 + a_ * dt + .1, min(L / 2, -L / 2 + b_ * dt) - .1
            if w - u < .9: continue
            i0 = len(ml.v); lan_can(ml, (u, -.28), (w, -.28), 'x'); dat(ml, i0, e); n = max(1, round((w - u) / 2.5)); DINH_TRU += [(*vi_tri(e, u + (w - u) * j / n, -.28), e['v']['ten']) for j in range(n + 1)]
    else:
        i0 = len(mg.v); hop6(mg, -L / 2, L / 2, -.46, -.1, .06, -.22, GO_T); hop6(mg, -L / 2, L / 2, .05, .18, .04, -.18, GO_D); n = max(1, round(L / 3.)); X = np.linspace(-L / 2 + .1, L / 2 - .1, n + 1)
        ho_ = [e['v']['ten'] == 'ben_do' and math.hypot(vi_tri(e, x, 0)[0] + 26.4, vi_tri(e, x, 0)[1] + 8.2) < 3 for x in X]      # cho len thuyen: tru thap, khong chang day
        for x, h_ in zip(X, ho_): tru_go(mg, x, -.05, *((.42, .19) if h_ else ())); TRU.append(vi_tri(e, x, -.05))
        for a_, b_, h1, h2 in zip(X, X[1:], ho_, ho_[1:]): (h1 or h2) or day_vong(mg, (a_, .92, -.05), (b_, .92, -.05))
        dat(mg, i0, e)
    n = 1 if e['k'] == 't' else max(1, round(L / 1.8))                              # hop chan theo mep
    for j in range(n):
        a_, b_ = vi_tri(e, -L / 2 + L * j / n, -.3), vi_tri(e, -L / 2 + L * (j + 1) / n, -.3); d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, .9, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))
MH['mep_da'], MH['lan_can'] = mk, ml
def van_san(m, x0, x1, z0, z1, doc, seed):                                         # san van: doc = cac tam xep doc theo x
    r_ = np.random.default_rng(seed); a, b = (x0, x1) if doc else (z0, z1); i = 0
    while a < b - .05:
        c_ = min(b, a + r_.uniform(.36, .46)); t = (VG1, VG2, VG3, VG1)[r_.integers(4)]; y = .035 + r_.uniform(0, .02)
        if doc: hop6(m, a, c_ - .03, -.1, y, z1 + .04, z0 - .04, t.rotate(90, expand=True).crop((16 * (i % 8), 0, 16 * (i % 8) + 12, 200)), None, GO_D)
        else: hop6(m, x0 - .04, x1 + .04, -.1, y, c_ - .03, a, t.crop((0, 16 * (i % 8), 200, 16 * (i % 8) + 16)), None, DAU)
        a = c_; i += 1
van_san(mg, -31., -21.4, -14.6, -8.2, True, 8); van_san(mg, -21.4, -14.2, -15., -8.2, False, 9); MH['san_go'] = mg

# ======================== ban do nuoc, day bien ========================
THUYEN = [('thuyen_kem', 34.4, -23.6, 62, 5.2, 11.5), ('thuyen_lam', 21.4, -29.6, 118, 5.0, 10.6), ('do', -26.4, -6.0, -90, 2.2, 6.6)]
BX0, BZ0, BW, BD, BS = -64., -60., 128., 108., .25; bh, bw = round(BD / BS), round(BW / BS); by, bx = np.mgrid[0:bh, 0:bw]; bx, bz = (bx + .5) * BS + BX0, (by + .5) * BS + BZ0
vat_ = np.zeros((bh, bw), bool); che_ = np.zeros((bh, bw), bool)
for v in VUNG: t = trong(v, bx, bz); che_ |= t; vat_ |= t & (v['chat'] == 'ke')
for x, z in TRU: vat_ |= np.hypot(bx - x, bz - z) < .5
for goc, _ in KD:
    for g in np.linspace(goc - KD_G + 1, goc + KD_G - 1, 8): x, z = pol(13.5, g); vat_ |= np.hypot(bx - x, bz - z) < .42
for _, x, z, g, B, L in THUYEN: c_, s_ = math.cos(math.radians(g)), math.sin(math.radians(g)); u, w = (bx - x) * c_ - (bz - z) * s_, (bx - x) * s_ + (bz - z) * c_; vat_ |= (u / (B / 2)) ** 2 + (w / (L / 2)) ** 2 < .9
r_ = np.clip(1 - nd.distance_transform_edt(~vat_) * BS / 2.6, 0, 1)
b_ = np.clip(1 - (np.hypot(bx - TAM[0], bz - TAM[1]) - 12) / 9., 0, 1); b_ = np.maximum(b_, np.clip((-bx - 14) / 10, 0, 1) * (bz < 0) * .8); b_ = nd.gaussian_filter(b_.astype(float), 8, mode='nearest')      # vung lang: trong vong da va goc tay bac
_rg = np.random.default_rng(44); _n = nd.zoom(_rg.standard_normal((bh // 14 + 2, bw // 14 + 2)), 14, order=3)[:bh, :bw]; g_ = (.30 + .06 * _n) * b_ + (.15 + .05 * _n) * (1 - b_); g_ = np.clip(nd.gaussian_filter(np.clip(g_, 0, .5), 1.2), 0, 1)
def ve_day_bien():
    q = 14; h, w = round(BD * q), round(BW * q); r_ = np.random.default_rng(45); y, x = np.mgrid[0:h, 0:w] / q; n = nd.zoom(r_.standard_normal((h // 60 + 2, w // 60 + 2)), 60, order=1)[:h, :w]; n2_ = np.kron(r_.standard_normal((h // 2 + 1, w // 2 + 1)), np.ones((2, 2)))[:h, :w]
    k = 1 + .05 * np.round(n * 2) / 2 + .025 * n2_ - .07 * (np.sin(y * 5.2 + n * 2.2 + np.sin(x * .9) * .8) > .72); im = Image.fromarray((np.array((196., 182, 142)) * k[..., None]).clip(0, 255).astype(np.uint8)).convert('RGBA')
    R = a6('rong'); lb, c = nd.label(np.array(R)[..., 3] > 0); O = [np.array(R)[o] * (lb[o] == i + 1)[..., None].astype(np.uint8) for i, o in sorted(enumerate(nd.find_objects(lb)), key=lambda t: (t[1][0].start > R.height * .4, t[1][1].start)) if (o[0].stop - o[0].start) > 20]; O = [Image.fromarray(a) for a in O]; V = []
    for _ in range(2000):
        X, Y = r_.uniform(BX0 + 2, BX0 + BW - 2), r_.uniform(BZ0 + 2, BZ0 + BD - 2); i, j = int((Y - BZ0) / BS), int((X - BX0) / BS)
        if vat_[i, j] or che_[i, j] or r_.random() > .55: continue
        l = r_.choice(6, p=(.40, .24, .08, .06, .18, .04)); V.append((Y, X, l, r_.uniform(.5, .95)))
    for Y, X, l, t in sorted(V):
        o = O[l]; t *= .24 if l == 5 else .72 if l in (2, 3) else .9; w_, h_ = max(6, round(o.width * t * .52)), max(6, round(o.height * t * .52 * (1 if l == 5 else 1.5))); o = (ImageOps.mirror(o) if r_.random() < .5 else o).resize((w_, h_), Image.LANCZOS); a = np.array(o); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); o = Image.fromarray(a); im.paste(o, (round((X - BX0) * q) - w_ // 2, round((Y - BZ0) * q) - h_), o)
    im.convert('RGB').save(OUT + 'day_bien.png')
ve_day_bien()
Image.fromarray((np.dstack([nd.gaussian_filter(r_, .7), g_, b_]) * 255).clip(0, 255).astype(np.uint8)).save(OUT + 'ban_do_nuoc.png')

# ======================== khan dai cong (dung thang roi uon) ========================
CO_S = a7('co_song'); CO_S = CO_S.crop((0, 8, CO_S.width, CO_S.height)); CO_S = CO_S.crop(CO_S.getbbox()); VTR = phang((238, 240, 242)); VXD = phang((70, 108, 184)); SAN_N = toi(VAN_S, (1.16, 1.08, .96), .05)
def co_song(m, x, y, z, tl, g=.46, goc=0):
    i0 = len(m.v); w, h = CO_S.width * U * tl / 2, CO_S.height * U * DOC * tl; n = 7; H = CO_S.height
    for i in range(n):
        r0, r1 = H * i // n, H * (i + 1) // n; b = CO_S.crop((0, r0, CO_S.width, r1)); ya, yb = y - r1 * U * DOC * tl, y - r0 * U * DOC * tl
        _qa(m, b, (-w, ya, 0), (w, ya, 0), (w, yb, 0), (-w, yb, 0), (0, 0, 1))
    vai_rung(m, i0, lambda p: g * max(0, y - p[1]) / h); xoay_m(m, goc, x, z, i0)
def rem_vong(m, x0, x1, y, z, sau=.5, hh=.42, n=9):
    """vai trang vien lam vat vong giua hai cot"""
    i0 = len(m.v)
    for tex, a, b in ((VTR, 0., .74), (VXD, .74, 1.)):
        P = np.zeros((2, n, 3)); uv = np.zeros((2, n, 2))
        for j, t in enumerate(np.linspace(0, 1, n)):
            v = sau * 4 * t * (1 - t)
            for i, k in enumerate((b, a)): P[i, j] = (x0 + (x1 - x0) * t, y - v * (.45 + .55 * k) - hh * k * (.5 + 2 * t * (1 - t)), z + .05 * math.sin(t * 9)); uv[i, j] = (min(127, t * (x1 - x0) / U), 60 - 30 * i)
        luoi(m, P, tex, uv)
    vai_rung(m, i0, lambda p: .22 * min(1, max(0, (y - p[1])) / (sau + hh)))
LS = math.radians(2 * KD_G) * KD_R; h_ = LS / 2
def khan_dai(k, goc):
    m = M(at); X = np.linspace(-h_, h_, 17)
    for i, (a, b) in enumerate(zip(X, X[1:])):
        for y, z0, z1 in ((.42, -2.1, -3.8), (.86, -.5, -2.1), (1.3, 1.5, -.5)): hop6(m, a, b, -.12, y, z0, z1, VAN_N, SAN_N.rotate(90, expand=True).crop((10 * (i % 6), 0, 10 * (i % 6) + 30, 60)))
        hop6(m, a, b, -.34, .46, -3.76, -3.94, GO_D); hop6(m, a, b, 1.14, 1.28, -3.74, -3.92, GO_X); hop6(m, a, b, .84, .92, -3.78, -3.88, GO_S)
        for t in (.25, .75): x = a + (b - a) * t; hop6(m, x - .05, x + .05, .46, 1.14, -3.79, -3.87, GO_S)
        for y, z in ((.42, -2.5), (.86, -1.0)): hop6(m, a + .03, b - .03, y + .26, y + .36, z + .26, z - .26, VG1); hop6(m, a + .2, a + .32, y, y + .26, z + .2, z - .2, GO_S)      # ghe bang
        hop6(m, a, b, 1.3, 2.1, 1.56, 1.40, VAN_S); hop6(m, a, b, 2.1, 2.24, 1.60, 1.36, GO_X); hop6(m, a, b, 0., .16, 1.60, 1.44, GO_D); hop6(m, a, b, 1.22, 1.34, 1.60, 1.44, GO_D)
    XC = np.linspace(-h_ + .1, h_ - .1, 7)
    for x in XC:
        hop6(m, x - .15, x + .15, -2.8, 1.34, -3.68, -3.98, GO_S); hop6(m, x - .19, x + .19, 1.34, 1.46, -3.64, -4.02, DONG); hop6(m, x - .14, x + .14, -2.8, .3, -1.9, -2.2, GO_S)
        for z, y0, y1 in ((-1.42, .86, 4.3), (1.48, 0, 4.2)): hop6(m, x - .15, x + .15, y0, y1, z + .15, z - .15, GO_S); hop6(m, x - .19, x + .19, 3.5, 3.62, z + .19, z - .19, DONG)
        hop6(m, x - .08, x + .08, 3.86, 4.04, 1.48, -1.42, GO_X)
    for a, b in zip(X, X[1:]):
        for z in (-1.42, 1.48): hop6(m, a, b, 4.04, 4.34, z + .12, z - .12, GO_X); hop6(m, a, b, 3.82, 3.92, z + .08, z - .08, GO_T)
    for a, b in zip(XC, XC[1:]): rem_vong(m, a + .15, b - .15, 3.86, 1.56, .34, .34); rem_vong(m, a + .16, b - .16, 1.12, -3.97, .16, .36)
    for x in (XC[0], XC[2], XC[4], XC[6]): den_treo(m, x + (.5 if x < 0 else -.5), 3.84, -1.62, .56, .16, .12)
    for e in (-1, 1):                                                              # hai dau hoi: go chan, co song treo ngoai
        hop6(m, e * h_ - .08, e * h_ + .08, .9, 1.9, 1.4, -1.3, VAN_S); hop6(m, e * h_ - .1, e * h_ + .1, 1.9, 2.02, 1.5, -1.4, GO_X); hop6(m, e * h_ - .1, e * h_ + .1, 4.04, 4.34, 1.5, -1.5, GO_X); hop6(m, e * (h_ + .1) - .1, e * (h_ + .1) + .1, -.3, .46, 1.5, -3.9, GO_D)
    i1 = len(m.v); chia_x(m, 0, 1.3); uon(m, 0, KD_R, goc, TAM); MH[k] = m
    s = -1 if math.sin(math.radians(goc - KD_G)) > 0 else 1
    m2 = M(at); ye, RH, hz, zc = 4.62, 1.75, 1.95, .16; mai_lon(m2, -h_ - .7, h_ + .7, zc, hz, ye, RH, (1.5, 1.5), .85, kt=1.25); f = lambda s: .58 * s + .42 * s * s
    for s2 in (1, -1):                                                             # song doi giua mai: ngan hai doan mai nhu anh chot
        E = [(0., ye + RH * f(s) + .12, zc + s2 * hz * (1 - s)) for s in np.linspace(1, 0, 9)]; e_ = E[-1]; E += [(0, e_[1] + .3, e_[2] + s2 * .3), (0, e_[1] + .72, e_[2] + s2 * .42)]; ong(m2, E, [.15] * 9 + [.12, .05], DONG, 6)
    tien(m2, [(.3, ye + RH + .3), (.34, ye + RH + .5), (.16, ye + RH + .62), (.26, ye + RH + .86), (.1, ye + RH + 1.1), (0, ye + RH + 1.3)], DONG, 10, 46, 0, zc)
    chia_x(m2, 0, 1.3); uon(m2, 0, KD_R, goc, TAM); MH['mai_' + k] = m2
for goc, t in KD: khan_dai('kd_' + t, goc)
for goc, _ in KD:                                                                # chan: lung khan dai va hai dau
    for j in range(12): a_, b_ = pol(KD_R + 1.15, goc - KD_G + 2 * KD_G * j / 12), pol(KD_R + 1.15, goc - KD_G + 2 * KD_G * (j + 1) / 12); d_ = (b_[0] - a_[0], b_[1] - a_[1]); RANH.append((math.hypot(*d_) + .12, 1.1, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, -math.degrees(math.atan2(d_[1], d_[0]))))

# ======================== nha giam khao: thoang mat truoc ========================
XG0, XG1, ZG0, ZG1, YG = -24.4, -11.6, -23.4, -16.8, .9
def nha_giam_khao():
    m = M(at); xc = (XG0 + XG1) / 2; w = XG1 - XG0
    hop6(m, XG0, XG1, .0, YG - .12, ZG1 - .06, ZG0 - .2, DAB, DAM_); hop6(m, XG0 - .1, XG1 + .1, YG - .14, YG, ZG1 + .06, ZG0 - .3, DAN_, lat2(toi(SAN_N, (1.06, 1.04, 1.0)), 240, 160)); hop6(m, XG0 - .14, XG1 + .14, 0, .16, ZG1 + .12, ZG0 - .3, DAM_)
    i0 = len(m.v); cau_thang(m, 4.0, YG, 1.8, DAN_, DAB, DAB, DAN_, .42, .34); xoay_m(m, 0, xc, -15.0, i0)
    GC = toi(GO_S, (1.2, 1.0, .9)); XC = [XG0 + .6, XG0 + w * .30, XG1 - w * .30, XG1 - .6]; y1 = 5.5
    for x in XC:
        for z in (ZG1 - .55, ZG0 + .5): hop6(m, x - .19, x + .19, YG + .26, y1, z + .19, z - .19, GC); hop6(m, x - .31, x + .31, YG, YG + .26, z + .31, z - .31, DAN_); hop6(m, x - .24, x + .24, y1 - .72, y1 - .58, z + .24, z - .24, DONG)
        hop6(m, x - .1, x + .1, y1 - .34, y1 - .08, ZG1 - .55, ZG0 + .5, GO_X)
    hop6(m, XG0 + .2, XG1 - .2, y1 - .16, y1 + .18, ZG1 - .36, ZG1 - .74, GO_X); hop6(m, XG0 + .3, XG1 - .3, y1 - .50, y1 - .36, ZG1 - .44, ZG1 - .64, GO_T)
    T = TG.resize((round((w - .8) / U), round((y1 - YG) * .839 / U)), 0); _qa(m, T, (XG0 + .4, YG, ZG0 + .34), (XG1 - .4, YG, ZG0 + .34), (XG1 - .4, y1, ZG0 + .34), (XG0 + .4, y1, ZG0 + .34), (0, 0, 1)); hop6(m, XG0 + .4, XG1 - .4, YG, y1, ZG0 + .3, ZG0 + .1, VAN_S)
    for x, n in ((XG0 + .5, 1), (XG1 - .5, -1)):                                   # hai vach hoi: nua sau xay kin, nua truoc lan can go
        hop6(m, x - .12, x + .12, YG, y1, ZG0 + 2.8, ZG0 + .2, TB, None, lat2(TB, 70, T.height)); hop6(m, x - .08, x + .08, YG + .76, YG + .9, ZG1 - .6, ZG0 + 2.8, GO_X); hop6(m, x - .06, x + .06, YG + .2, YG + .3, ZG1 - .6, ZG0 + 2.8, GO_X)
        for z in np.arange(ZG0 + 3.1, ZG1 - .7, .5): hop6(m, x - .05, x + .05, YG, YG + .78, z + .05, z - .05, GO_S)
    BP = Image.open(AI7 + 'binh_phong.png').convert('RGBA'); tl = .78; bw_, bh_ = BP.width * U * tl / 2, BP.height * U * DOC * tl; z = ZG0 + .8; _qa(m, BP, (xc - bw_, YG + .34, z), (xc + bw_, YG + .34, z), (xc + bw_, YG + .34 + bh_, z), (xc - bw_, YG + .34 + bh_, z), (0, 0, 1)); hop6(m, xc - bw_ - .12, xc + bw_ + .12, YG + .2, YG + .36, z + .08, z - .14, GO_X); hop6(m, xc - bw_ - .12, xc + bw_ + .12, YG + .32 + bh_, YG + .48 + bh_, z + .08, z - .14, GO_X); hop6(m, xc - bw_ - .04, xc + bw_ + .04, YG + .3, YG + .4 + bh_, z - .04, z - .12, GO_S)
    for e in (-1, 1): hop6(m, xc + e * bw_ - .12, xc + e * bw_ + .12, YG, YG + .6 + bh_, z + .1, z - .16, GO_X)
    VB = Image.open(AI7 + 'vai_ban.png').convert('RGBA').crop((40, 18, 150, 47)); x0, x1, z0, z1 = xc - 3.3, xc + 3.3, -20.1, -21.2; _qa(m, lat2(VB, (x1 - x0) / U, 29) if (x1 - x0) / U <= 110 else Image.fromarray(np.concatenate([np.array(VB), np.array(ImageOps.mirror(VB))], 1)).crop((0, 0, 160, 29)), (x0, YG + .08, z0), (x1, YG + .08, z0), (x1, YG + 1.1, z0), (x0, YG + 1.1, z0), (0, 0, 1))      # ban dai giam khao
    hop6(m, x0 + .06, x1 - .06, YG, YG + 1.08, z0 - .04, z1, VXD); hop6(m, x0 - .08, x1 + .08, YG + 1.08, YG + 1.2, z0 + .08, z1 - .08, GO_X, toi(SAN_N, (.9, .84, .8)))
    for x in (-2.4, -1.5, 1.6, 2.5): hop6(m, xc + x - .3, xc + x + .3, YG + 1.2, YG + 1.24, z0 - .22, z0 - .72, VOI)                      # giay, nghien muc, ong but
    for x in (-.5, .6): hop6(m, xc + x - .18, xc + x + .18, YG + 1.2, YG + 1.32, z0 - .3, z0 - .62, phang((58, 60, 70))); tien(m, [(.13, YG + 1.2), (.15, YG + 1.52), (.12, YG + 1.54)], DONG, 8, 40, xc + x + .42, z0 - .5); [hop6(m, xc + x + .42 + o_ - .02, xc + x + .42 + o_ + .02, YG + 1.5, YG + 1.86, z0 - .48, z0 - .52, GO_S) for o_ in (-.06, .05)]
    for x in (-1.6, 1.6): hop6(m, xc + x - .5, xc + x + .5, YG, YG + .62, z1 - .12, z1 - .72, GO_X); hop6(m, xc + x - .5, xc + x + .5, YG + .62, YG + 1.9, z1 - .62, z1 - .74, GO_S); hop6(m, xc + x - .56, xc + x + .56, YG + 1.84, YG + 2.0, z1 - .58, z1 - .78, DONG)
    for a, b in zip(XC, XC[1:]): rem_vong(m, a + .2, b - .2, y1 - .40, ZG1 - .42, .40, .52)
    for x, e in ((XC[0], 1), (XC[3], -1), (XC[1], -1), (XC[2], 1)):               # rem trang buoc sat cot
        i0 = len(m.v)
        for j in range(4): a_ = x + e * (.2 + .13 * j); hop6(m, min(a_, a_ + e * .11), max(a_, a_ + e * .11), YG + 1.5 + .16 * j, y1 - .4, ZG1 - .44 + .05 * (j % 2), ZG1 - .58, VTR if j % 2 else phang((226, 230, 236)))
        hop6(m, min(x + e * .18, x + e * .74), max(x + e * .18, x + e * .74), YG + 2.3, YG + 2.46, ZG1 - .34, ZG1 - .6, VXD); vai_rung(m, i0, lambda p: .07 * max(0, y1 - p[1]) / 3)
    for x in (XC[1], XC[2]): den_treo(m, x, y1 - .2, ZG1 - .1, .6, .14, .12)
    MH['nha_gk'] = m; m = M(at); mai_lon(m, XG0 - 1.3, XG1 + 1.3, -20.0, 4.15, y1 + .34, 3.1, (3.2, 3.2), 1.0, kt=1.35)
    HV_ = a7('huy_vang'); dun_khoi(m, HV_, .16, xc, y1 - .02, ZG1 + 1.10, .62); MH['mai_nha_gk'] = m
nha_giam_khao()
dai_nha('nha_bac_t', -16.2, -42.4, -49.4, 11.0); dai_nha('nha_bac_d', 9.4, -42.4, -49.0, 7.6); dai_nha('nha_bac_x', -33.0, -42.8, -49.8, 11.4)
for k in ('mep_da', 'lan_can', 'san_go', 'nha_gk'): MH[k] = MH[k]

# ======================== thuyen ========================
for k, L, B, im, son, seed, bh_, g in (('thuyen_kem', 11.5, 5.2, BK, SON_D, 1, 6.6, 62), ('thuyen_lam', 10.6, 5.0, BL_, SON_L, 2, 6.2, 118)):
    m, z_, ym = thuyen_buom(k, L, B, im, son, seed, bh_); buom(m, im, 0, 2.9, bh_ * .80, bh_, z_(.52) - .3, 16 - g); buom(m, im, 0, 2.5, bh_ * .46, bh_ * .56, z_(.80) - .25, 20 - g)
    for s in (-1, 1): day_vong(m, (0, ym - .5, z_(.52)), (s * B * .42, 1.9, z_(.30)), .1, .035, 5); day_vong(m, (0, ym - .5, z_(.52)), (s * B * .40, 1.9, z_(.70)), .1, .035, 5)
    MH[k] = m
thuyen_nho('do', 6.6, 2.2, SON_D, False)

# ======================== do dac ========================
cot_den_co('cot_den', False)
m = M(at); hop6(m, -.46, .46, 0, .3, .46, -.46, DAB); hop6(m, -.34, .34, .3, .5, .34, -.34, DAN_); hop6(m, -.11, .11, .5, 4.5, .11, -.11, GO_S); hop6(m, -.82, .82, 4.1, 4.26, .09, -.09, GO_X); hop6(m, -.16, .16, 4.5, 4.64, .16, -.16, DONG); hop6(m, -.08, .08, 4.64, 4.86, .08, -.08, DONG)      # cot co song
for e in (-1, 1): hop6(m, e * .82 - .07, e * .82 + .07, 4.04, 4.36, .12, -.12, DONG)
co_song(m, 0, 4.08, .16, .50); MH['cot_co'] = m
m = M(at)                                                                         # trong tran tren gia, mat trong quay dong nam
DO_T = np.array(phang((176, 48, 42))).astype(float); DO_T[6:12, ::8] = (232, 190, 96, 255); DO_T[6:12, 1::8] = (232, 190, 96, 255); DO_T[50:56, ::8] = (232, 190, 96, 255); DO_T[50:56, 1::8] = (232, 190, 96, 255); DO_T = Image.fromarray(DO_T.astype(np.uint8))
tien(m, [(.86, -.72), (1.0, -.4), (1.05, 0), (1.0, .4), (.86, .72)], DO_T, 22, 127); tien(m, [(.90, .60), (.92, .74), (.84, .76)], DONG, 22, 46); tien(m, [(.86, .75), (.5, .78), (0, .785)], phang((236, 216, 176)), 22, 127); tien(m, [(.84, -.76), (.92, -.74), (.90, -.60)], DONG, 22, 46)
m.v = [np.array((p[1], 1.78 - p[0], p[2])) for p in m.v]; m.n = [(n[1], -n[0], n[2]) for n in m.n]
for x in (-.62, .62): thanh(m, (x, 0, -.95), (x, 2.5, -1.1), .16, .16, GO_S); thanh(m, (x, 0, .95), (x, 2.5, 1.1), .16, .16, GO_S); hop6(m, x - .08, x + .08, .62, .78, 1.0, -1.0, GO_X); hop6(m, x - .1, x + .1, 2.5, 2.64, 1.2, 1.0, DONG); hop6(m, x - .1, x + .1, 2.5, 2.64, -1.0, -1.2, DONG)
for z in (-.98, .98): hop6(m, -.9, .9, .2, .34, z + .08, z - .08, GO_X)
xoay_m(m, -28); MH['trong'] = m
m = M(at); QU = a7('quat')                                                        # gia truong, quat thi dau
for e in (-1, 1): hop6(m, e * 1.5 - .1, e * 1.5 + .1, 0, 2.3, .1, -.1, GO_S); hop6(m, e * 1.5 - .12, e * 1.5 + .12, 0, .14, .62, -.62, GO_X); hop6(m, e * 1.5 - .14, e * 1.5 + .14, 2.3, 2.42, .14, -.14, DONG)
for y in (.62, 1.9): hop6(m, -1.62, 1.62, y, y + .14, .07, -.07, GO_X)
for i, x in enumerate((-1.15, -.82, -.49)): thanh(m, (x - .05, .1, .34), (x + .05, 2.9 + .12 * (i % 2), .14), .075, .075, (GO_S, VG2, GO_D)[i]); hop6(m, x - .02 - .06, x - .02 + .14, 2.74 + .12 * (i % 2), 2.9 + .12 * (i % 2), .22, .06, DONG)
for x, y, tl in ((.12, 1.28, .40), (.92, 1.34, .40), (.52, .70, .42)): dun_khoi(m, QU, .05, x, y, .14, tl)
MH['gia_vk'] = m
m = M(at)                                                                         # den giay vuong tha noi
_d = np.array(phang((255, 214, 138))).astype(float); _y = np.arange(64)[:, None]; _k = 1.02 - .24 * np.abs(_y - 10) / 20; _d[..., :3] = (_d[..., :3] * _k[..., None] + np.array((8, 2, -10))).clip(0, 255); GIAY = Image.fromarray(_d.astype(np.uint8)).crop((0, 0, 18, 20)); GIAY.paste((255, 246, 206, 255), (6, 6, 12, 13))
hop6(m, -.52, .52, -.10, .10, .52, -.52, VG2); hop6(m, -.34, .34, .10, .96, .34, -.34, GIAY)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .36 - .05, a * .36 + .05, .1, 1.02, b * .36 + .05, b * .36 - .05, GO_S)
hop6(m, -.44, .44, .96, 1.06, .44, -.44, GO_X); hop6(m, -.28, .28, 1.06, 1.14, .28, -.28, GO_X); hop6(m, -.08, .08, 1.14, 1.26, .08, -.08, DONG); hop6(m, -.40, .40, .48, .53, .37, -.37, GO_S); MH['den_noi'] = m
for k, ds in (('thung_2', ((-.72, 0, 0, 1.3, 1, -3), (.72, 0, .05, 1.25, 2, 5), (-.1, 1.2, 0, 1.1, 0, 12))), ('thung_3', ((-1.3, 0, 0, 1.3, 1, 0), (.05, 0, -.1, 1.25, 2, 6), (1.36, 0, .05, 1.15, 0, -5), (-.7, 1.2, 0, 1.15, 2, 8), (.7, 1.16, -.05, 1.0, 1, -10))), ('thung_1', ((0, 0, 0, 1.35, 0, 4),))):
    m = M(at); [thung(m, *d) for d in ds]; MH[k] = m
cuon_day('cuon_day', .72, 6); khoi('chum', LDA[1], 16, 4, .60); khoi('dong_luoi', toi(LDA[2], (1., .98, .92)), 18, 4, .74)
m = M(at)                                                                         # coc neo
tien(m, [(.42, 0), (.42, .16), (.27, .24), (.25, .78), (.38, .88), (.38, 1.04), (.2, 1.14), (0, 1.16)], DAM_, 12, 60); ong(m, [(.31 * math.sin(a), .42 + .02 * a, .31 * math.cos(a)) for a in np.linspace(0, 12.5, 24)], [.055] * 24, DAY, 5); MH['coc_neo'] = m
m = M(at)                                                                         # vien da tron quanh bon cay
for x, z, r_, _ in CAY: tien(m, [(r_ + .22, 0), (r_ + .22, .34), (r_ - .08, .38), (r_ - .10, .1)], DAN_, 22, 120, x, z)
MH['bon_cay'] = m
CHG = a3('cay_hong2'); khoi('cay_hong', CHG, 24, 5, 1.5, .3); khoi('cay_hong_to', ImageOps.mirror(CHG), 26, 5, 1.9, .3)
CS_ = toi(Image.open(G + '/canh/cay_to.png').convert('RGBA'), (1.12, 1.08, .92)); CS_ = CS_.crop(CS_.getbbox()); khoi('cay_la_to', ImageOps.mirror(CS_), 22, 5, 1.7, .35)
BX_ = toi(bo_co(anh('bui_la'), 8), (.86, .98, .86), .1); khoi('bui', BX_, 18, 5, 1.0, .4); khoi('bui_nho', ImageOps.mirror(BX_), 16, 5, .66, .4); khoi('hoa_trang', toi(a4('hoa_trang'), (1.06, 1.0, .96)), 12, 4, .9, .3)
m = M(at)                                                                         # den tru: long den dat tren tru lan can hai cau
hop6(m, -.17, .17, 0, 1.5, .17, -.17, GO_S); hop6(m, -.25, .25, 0, .2, .25, -.25, DAM_); hop6(m, -.32, .32, 1.5, 1.64, .32, -.32, GO_X); hop6(m, -.24, .24, 1.64, 2.24, .24, -.24, GIAY)
for a in (-1, 1):
    for b in (-1, 1): hop6(m, a * .27 - .045, a * .27 + .045, 1.64, 2.28, b * .27 + .045, b * .27 - .045, GO_S)
hop6(m, -.46, .46, 2.26, 2.38, .46, -.46, DONG); hop6(m, -.34, .34, 2.38, 2.52, .34, -.34, GO_X); hop6(m, -.16, .16, 2.52, 2.68, .16, -.16, GO_X); hop6(m, -.07, .07, 2.68, 2.86, .07, -.07, DONG); MH['den_tru'] = m
DAO = toi(a6('dao'), (.95, .98, 1.02))
for k, im, tl in (('dao_a', DAO, 2.0), ('dao_b', ImageOps.mirror(DAO), 1.5)): m = M(at); phong_m(m, im, 20, 8); m.v = [np.asarray(p) * tl for p in m.v]; MH[k] = m

# ======================== dat vat ========================
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
for k in ('mep_da', 'lan_can', 'san_go', 'kd_dong', 'mai_kd_dong', 'kd_tay', 'mai_kd_tay', 'nha_gk', 'mai_nha_gk', 'nha_bac_t', 'mai_nha_bac_t', 'nha_bac_d', 'mai_nha_bac_d', 'nha_bac_x', 'mai_nha_bac_x', 'bon_cay'): add(k, 0, 0)
DEN_C = [(-4.5, -24.4), (4.5, -24.4), (-25.8, -16.2), (-9.6, -16.2), (-4.6, -38.4), (4.6, -38.4)]      # cot den hai tay tren ke
for x, z in DEN_C: add('cot_den', x, z)
CO_C = [pol(10.16, g) for g in (-62, -118, 28, 152, 62, 118)] + [pol(21.96, g) for g in (12, 60, 168, 120)] + [(-2.96, -17), (2.96, -17), (-2.96, 29.4), (2.96, 29.4)]
for x, z in CO_C: add('cot_co', x, z)
DEN_T = [(e * 3.08, z) for e in (-1, 1) for z in (-21.6, -8.6, 15.6, 32.4)]
for x, z in DEN_T: add('den_tru', x, z)
add('cot_co', -20.7, -14.3); den_ben()
for x in (-30.5, -21.9):
    for z in (-14.1, -8.7): add('den_ben', x, z)
add('trong', -7.3, -1.6); add('gia_vk', 7.1, -2.2, q=-8)
add('thung_3', 8.8, -27.0, q=3); add('thung_2', 11.2, -31.2, q=-6); add('chum', 13.0, -28.2); add('cuon_day', 11.6, -25.2); add('thung_1', -6.4, -26.6, q=8); add('dong_luoi', 7.4, -32.0)
for x in (5.4, 12.6): add('coc_neo', x, -23.7)
for x, z, r_, k in CAY: add(k, x, z - .2); add('bui', x - r_ * .55, z + r_ * .45); add('bui_nho', x + r_ * .55, z + r_ * .55); add('hoa_trang', x + .1, z + r_ * .72)
for x, z, k in ((-41, -39.6, 'bui'), (-47, -40.4, 'cay_la_to'), (-55, -38, 'cay_la_to'), (-25, -42.8, 'bui'), (-58, -32, 'bui')): add(k, x, z)
for x, z, k in ((30, -55, 'dao_a'), (52, -50, 'dao_b')): add(k, x, z, NUOC - .5)
dung = {p[0] for p in P} | {t[0] for t in THUYEN} | {'den_noi'}
for k in list(MH): MH[k].save(OUT + f'{k}.obj') if k in dung else MH.pop(k)
at.im.save(OUT + 'bang_mau.png'); mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(den_ben=[(.5, .5, 0, 0)], cot_den=[(1.1, 1.0, 0, 0)], cot_co=[(.8, .8, 0, 0)], trong=[(2.2, 2.0, 0, 0)], gia_vk=[(3.4, 1.0, 0, 0)], thung_1=[(1.45, 1.4, 0, 0)], thung_2=[(2.8, 1.4, 0, 0)], thung_3=[(4.0, 1.5, 0, 0)], chum=[(1.6, 1.0, 0, -.1)], dong_luoi=[(2.9, 1.3, 0, -.1)], cuon_day=[(1.5, 1.3, 0, 0)], coc_neo=[(.9, .9, 0, 0)])
SP = (0., -31.6); cay_ = [k for k in MH if k.startswith(('cay_', 'bui', 'hoa_'))]; mai_ = ['mai_kd_dong', 'mai_kd_tay', 'mai_nha_gk']; nha_ = [k for k in MH if 'nha_' in k and k not in mai_] + ['kd_dong', 'kd_tay']
MAT = {'mat_cc': (RES + 'bang_mau.png', [k for k in MH if k not in cay_ + mai_ + nha_]), 'mat_cay': (RES + 'bang_mau.png', cay_), 'mat_cg': (RES + 'bang_mau.png', nha_), 'mat_mai': (RES + 'bang_mau.png', mai_)}
n = viet_canh(G, 'DaiTuyenThuy', RES + 'nen.png', W0, D0, spawn=SP, gioi_min=(-40.6, -36.0), gioi_max=(22.4, 36.0), quai=False, cam_z=SP[1] + 30.2, vat=[p for p in P if p[0] != 'den_noi'], mesh=mesh, vat_lieu=MAT, hop_va_cham=HV, den=(), out=OUT + 'dai_tuyen_thuy.tscn')

# ======================== canh ========================
TEP = OUT + 'dai_tuyen_thuy.tscn'; c = open(TEP, encoding='utf8').read(); ER, SR_, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
for s_, i_ in (('nguoi_cho', 's_nguoi'), ('cong_canh', 's_cong'), ('do_hoa_nhe', 's_nhe'), ('loi_dan', 's_dan'), ('thuyen_nhap', 's_thuyen'), ('hai_au', 's_au'), ('mat_bien', 's_bien'), ('ca_bien', 's_ca'), ('toe_nuoc', 's_toe'), ('gio_bien', 's_gio'), ('mat_cao', 's_cao'), ('den_troi', 's_troi'), ('bot_sui', 's_sui'), ('chuong_nuoc', 's_chuong')): ext('Script', f'res://canh/{s_}.gd', i_)
SV = 'res://canh/thuy/sinh_vat/'; ext('Shader', 'res://canh/khong_khi/bien.gdshader', 'sh_bien'); ext('Texture2D', RES + 'ban_do_nuoc.png', 't_nuoc'); ext('Texture2D', 'res://canh/khong_khi/nhieu_bien.png', 't_nhieu'); ext('Texture2D', RES + 'day_bien.png', 't_day'); ext('Texture2D', RES + 'phan_chieu.png', 't_phan'); ext('Texture2D', SV + 'mong_dau.png', 't_au_dau'); ext('Texture2D', SV + 'mong_bien.png', 't_au'); ext('ArrayMesh', SV + 'mong_bien.obj', 'mb_au'); ext('ArrayMesh', RES + 'den_noi.obj', 'mb_den')
for k_ in ('hai_au', 'ca_bien', 'vong_nuoc', 'vet_gio', 'quang_den'): ext('Shader', f'res://canh/khong_khi/{k_}.gdshader', f'sh_{k_}')
if not os.path.exists(OUT + 'phan_chieu.png'): Image.new('RGBA', (64, 32)).save(OUT + 'phan_chieu.png')
def sua(a_, b_, n_=1):
    global c
    assert a_ in c, a_; c = c.replace(a_, b_, n_)
sua('res://canh/khong_khi/nen.gdshader', 'res://canh/khong_khi/nen_ke.gdshader')
for k, bk in (('mat_cg', 2.6), ('mat_cay', 4.2), ('mat_mai', 3.8)): i_ = c.index(f'id="{k}"'); j_ = c.index('ban_kinh = 1.9', i_); c = c[:j_] + f'ban_kinh = {bk}' + c[j_ + 14:]
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_bien"]{NL}shader = ExtResource("sh_bien"){NL}shader_parameter/ban_do = ExtResource("t_nuoc"){NL}shader_parameter/nhieu = ExtResource("t_nhieu"){NL}shader_parameter/day_bien = ExtResource("t_day"){NL}shader_parameter/phan_chieu = ExtResource("t_phan"){NL}shader_parameter/goc = Vector2({BX0:g}, {BZ0:g}){NL}shader_parameter/co = Vector2({BW:g}, {BD:g})'); SR_.append(f'[sub_resource type="PlaneMesh" id="q_bien"]{NL}material = SubResource("m_bien"){NL}size = Vector2(230, 180){NL}subdivide_width = 114{NL}subdivide_depth = 89')
N_.append(f'[node name="Bien" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, {NUOC}, -34){NL}cast_shadow = 0{NL}extra_cull_margin = 1.0{NL}mesh = SubResource("q_bien"){NL}script = ExtResource("s_bien")')
for i, (k, x, z, g, B, L) in enumerate(THUYEN):
    ext('ArrayMesh', mesh[k], f'mt_{k}'); N_.append(f'[node name="Thuyen_{k}" type="Node3D" parent="."]{NL}position = Vector3({x:g}, {NUOC}, {z:g}){NL}rotation_degrees = Vector3(0, {g:g}, 0){NL}script = ExtResource("s_thuyen"){NL}dai = {L:g}{NL}rong = {B:g}{NL}nghieng = {1.5 if k == "do" else .8}{NL}pha = {i * 1.7:g}')
    N_.append(f'[node name="Hinh" type="MeshInstance3D" parent="Thuyen_{k}"]{NL}material_override = SubResource("mat_cc"){NL}mesh = ExtResource("mt_{k}")')
# ---- den troi, bot sui ----
DN = [(-8.6, 17.6, .0), (-12.2, -3.4, 1.3), (9.4, 17.4, 2.1), (11.9, -5.4, .7), (12.1, 8.8, 3.3), (-12.0, 9.6, 4.2), (27, -14, 5.1), (30.6, -9.4, .4), (-29.6, 5.6, 1.9), (29.4, 29, 2.8), (-28.8, 30.4, 3.7), (-13.6, 33, 4.9), (15.6, 32, 1.1), (28.4, 12.6, 2.4), (-33.4, 18, .9)]
for x, z, _ in DN: assert not o_vung(x, z) and not o_khan_dai(x, z), (x, z)
V4 = lambda ds: 'Array[Vector4]([' + ', '.join('Vector4(' + ', '.join(f'{v:g}' for v in d) + ')' for d in ds) + '])'; V3 = lambda ds: 'PackedVector3Array(' + ', '.join(f'{v:g}' for d in ds for v in d) + ')'
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_quang"]{NL}shader = ExtResource("sh_quang_den")'); N_.append(f'[node name="DenTroi" type="Node3D" parent="."]{NL}script = ExtResource("s_troi"){NL}luoi = ExtResource("mb_den"){NL}chat = SubResource("mat_cc"){NL}quang = SubResource("m_quang"){NL}cho = {V3(DN)}')
# ---- ranh va cham ----
R_ = lambda x0, x1, z0, z1: RANH.append((x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2, 0.))
R_(XG0 - .3, XG1 + .3, ZG0 - .5, ZG0 + 1.3); R_(XG0 - .3, XG0 + .7, ZG0, ZG1); R_(XG1 - .7, XG1 + .3, ZG0, ZG1); R_(XG0 - .3, -20.0, ZG1 - .3, ZG1 + .12); R_(-16.0, XG1 + .3, ZG1 - .3, ZG1 + .12); R_(-21.5, -14.5, -22.2, -19.95)
for x, r_ in ((-20.2, .2), (-15.8, .12)): R_(x - r_, x + r_, ZG1, -15.0)
RANH[:] = [(w, .35, x_, z_, q_) if abs(x_ + 14.5) < .05 and abs(z_ + 12.75) < .1 else (w, d, x_, z_, q_) for w, d, x_, z_, q_ in RANH]      # lan can dong cua san go: tuong mong lai cho nguoi lot xuong tu dai nen canh bac them
for x, z, r_, _ in CAY: R_(x - r_ * .95, x + r_ * .95, z - r_ * .95, z + r_ * .95)
R_(-42, 14, -36.9, -36.2); R_(-4.4, 4.4, 35.2, 36.0); R_(-42.2, -41.2, -37, -23)
N_.append('[node name="Ranh" type="StaticBody3D" parent="."]')
for i, (w, d, x_, z_, q_) in enumerate(RANH): SR_.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 8, {d:.2f})'); N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="Ranh"]{NL}position = Vector3({x_:.2f}, 2, {z_:.2f}){NL}rotation_degrees = Vector3(0, {q_:.1f}, 0){NL}shape = SubResource("ranh_{i}")')
N_.append(f'[node name="MatNha" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = Rect2({XG0:g}, {ZG0:g}, {XG1 - XG0:g}, {ZG1 - ZG0:g}){NL}cao = {YG}{NL}bac = Array[Rect2]([Rect2(-20.1, {ZG1:g}, 4.2, 1.8)]){NL}phia_thap = PackedStringArray("nam")')
# ---- den ----
def den(ten, x, y, z, e, r, mau='1, 0.78, 0.45'): N_.append(f'[node name="{ten}" type="OmniLight3D" parent="."]{NL}position = Vector3({x:.2f}, {y:.2f}, {z:.2f}){NL}light_color = Color({mau}, 1){NL}light_energy = {e}{NL}omni_range = {r}')
den('DenNhaT', -20.4, 4.4, -17.2, 1.1, 6.4); den('DenNhaP', -15.6, 4.4, -17.2, 1.1, 6.4)
for i, (x, z) in enumerate(DEN_T): den(f'DenTru{i}', x * .86, 2.1, z + .2, .55, 3.6)
for t, g in (('T1', 196), ('T2', 170), ('D1', -16), ('D2', 10)): x, z = pol(14.9, g); den('DenKD' + t, x, 3.2, z, .9, 5.2)
# ---- mong bien, ca ----
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_au"]{NL}shader = ExtResource("sh_hai_au"){NL}shader_parameter/anh = ExtResource("t_au")')
AU = [(-4, 8.6, -12, 10), (18, 8.0, -20, 10), (26, 7.4, 8, 9), (-26, 7.6, 10, 9), (6, 9.0, 12, 11)]
def tru_gan(R, g): x0, z0 = pol(R, g); x, z, _ = min(DINH_TRU, key=lambda d: math.hypot(d[0] - x0, d[1] - z0)); return (round(x, 2), 1.36, round(z, 2))
DAU_ = [tru_gan(22.1, 54), tru_gan(22.1, -20), tru_gan(22.1, 140), tru_gan(22.1, 127), (12.6, 1.16, -23.7), (-27.8, 1.25, -14.65), (round(THUYEN[2][1], 2), .62, THUYEN[2][2])]
N_.append(f'[node name="HaiAu" type="Node3D" parent="."]{NL}script = ExtResource("s_au"){NL}luoi = ExtResource("mb_au"){NL}chat = SubResource("m_au"){NL}anh_dau = ExtResource("t_au_dau"){NL}vung = {V4(AU)}{NL}cho_dau = {V3(DAU_[:6])}')
CA = [('CaDoi', 'ca_doi', 'dan', 0, 8, 1.25, .42, 1.30, 6.0, .10, 3.6, [(29.4, 4, 3.4, 6), (-29.8, 12, 3.2, 6), (16, 32.6, 7, 2.8), (-17, 32.6, 6, 2.8)]),
      ('CaTrich', 'ca_trich', 'dan', 0, 20, 2.3, .46, .62, 0, .10, 4.4, [(27.4, -13.4, 5.0, 3.2), (31, 20, 3.6, 5), (-33, 25, 4, 4)]),
      ('CaThia', 'ca_thia', 'dan', 0, 8, .62, .30, .78, 0, .07, 4.2, [(-9.6, 13.8, 1.3, 1.2), (9.8, 13.8, 1.3, 1.2), (9.4, -6.4, 1.2, 1.1), (-31.4, -18.6, 2.2, 1.2), (7.6, -17, 1.6, 2.2)]),
      ('CaChuon', 'ca_chuon', 'chuon', 2, 3, 1., 0, 1.45, 0, .05, 5.0, [(38, 8, 6, 4), (36, -36, 8, 3)]),
      ('CaDuoi', 'ca_duoi', 'duoi', 1, 1, 1.15, .95, 3.4, 0, 0, 1., [(34, 33, 7, 3.0), (34, -8, 6, 2.6)])]
for ten, k, kieu, kd, so, toc, sau, co__, nhay, uon_, song_, vung_ in CA:
    if kieu != 'chuon':                                                          # ca khong duoc chui vao ke, tru
        for x, z, rx, rz in vung_:
            for a in np.linspace(0, 6.28, 40):
                p_ = (x + (rx + .9) * math.cos(a), z + (rz + .9) * math.sin(a))
                if any(v['chat'] == 'ke' and trong(v, *p_) for v in VUNG): print('CA CHUI KE', ten, x, z)
    ext('Texture2D', SV + k + '.png', f't_{k}'); ext('ArrayMesh', SV + k + '.obj', f'mb_{k}'); SR_.append(f'[sub_resource type="ShaderMaterial" id="m_{k}"]{NL}shader = ExtResource("sh_ca_bien"){NL}shader_parameter/anh = ExtResource("t_{k}"){NL}shader_parameter/kieu = {kd}{NL}shader_parameter/uon = {uon_}{NL}shader_parameter/song = {song_}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_ca"){NL}luoi = ExtResource("mb_{k}"){NL}chat = SubResource("m_{k}"){NL}kieu = "{kieu}"{NL}vung = {V4(vung_)}{NL}so_con = {so}{NL}toc = {toc}{NL}sau = {float(sau)}{NL}co = {co__}{NL}nhay = {float(nhay)}')
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vong"]{NL}shader = ExtResource("sh_vong_nuoc")'); SR_.append(f'[sub_resource type="StandardMaterial3D" id="m_giot"]{NL}shading_mode = 0{NL}albedo_color = Color(0.90, 0.98, 1, 1){NL}billboard_mode = 3{NL}billboard_keep_scale = true')
DAP = [(*[round(v, 2) for v in pol(RV + .25, g)], 1.2) for g in (-30, -8, 16, 40, 64, 116, 142, 170)] + [(14.3, -27, 1.2), (14.3, -33, 1.3), (3.7, -12, .7)]
N_.append(f'[node name="ToeNuoc" type="Node3D" parent="."]{NL}script = ExtResource("s_toe"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot"){NL}cho_dap = {V3(DAP)}')
N_.append(f'[node name="BotSui" type="Node3D" parent="."]{NL}position = Vector3(8.7, 0, -8.0){NL}script = ExtResource("s_sui"){NL}vat_vong = SubResource("m_vong"){NL}vat_giot = SubResource("m_giot")')
N_.append('[node name="ChuongDai" type="Node3D" parent="."]\nscript = ExtResource("s_chuong")\ntrai = Vector3(-2.33, 1.98, 2.45)\nhai_ben = false\ncho_vo = Vector3(0.75, 1.5, 2.5)\nchu_ky = 2.8\nnhip = 7.0\nkhung_tu = 2.0\nkhung_tha = 3.6\nco = 0.62\nvat_giot = SubResource("m_giot")')      # phai Truong danh xa: ban chuong nuoc, ben quat phay tan
SR_.append(f'[sub_resource type="ShaderMaterial" id="m_vet"]{NL}shader = ExtResource("sh_vet_gio")'); N_.append(f'[node name="GioBien" type="Node3D" parent="."]{NL}script = ExtResource("s_gio"){NL}chat = SubResource("m_vet")')
# ---- nguoi ----
DX = 'huong_dung = "xuong"'; RG = lambda v, n_, them='': f'rieng = {v}\n{DX}\nnhip = {n_}' + them; DUNG = lambda h: f'rieng = 0.0\nhuong_dung = "{h}"'; pv = lambda R, g: (round(pol(R, g)[0], 2), 0, round(pol(R, g)[1], 2))
NGUOI = [('TramUyen', 'tram_uyen', (-19.9, YG, -18.3), RG(.3, 5.0)), ('MacHaiDuong', 'mac_hai_duong', (-16.1, YG, -18.3), RG(.45, 5.5)), ('TrongTaiThuy', 'trong_tai', (0.2, 0, -2.4), RG(.35, 6.0)), ('DanhTrong', 'danh_trong', (-5.7, 0, -.9), 'huong_dung = "trai"\nnhip = 10.0\nchu_ky = 2.4'),
         ('ThiTruong', 'thi_truong', (-4.4, 0, 2.4), 'huong_dung = "phai"\nnhip = 7.0\nchu_ky = 2.8'), ('ThiQuat', 'thi_quat', (1.8, 0, 2.4), 'huong_dung = "trai"\nnhip = 7.0\nchu_ky = 2.8'), ('ChoLuot', 'thi_truong', (6.0, 0, .2), DUNG('trai')), ('ChoLuotQuat', 'thi_quat', (7.6, 0, .9), DUNG('trai')),
         ('LinhDaiBac', 'linh_ben', (-2.4, 0, -10.2), RG(.25, 6.0)), ('LinhDaiNam', 'linh_ben', (2.4, 0, 16.6), RG(.25, 6.0)), ('LinhThem', 'linh_ben', (-19.9, 0, -13.9), RG(.25, 6.0)), ('DeTuQuatDai', 'de_tu_thuy', (-13.2, 0, -15.9), RG(.5, 6.5)), ('LaiDoCung', 'ngu_dan', (-29.2, .05, -13.6), RG(.35, 6.5)),
         ('CoiHang', 'thuy_thu', (6.2, 0, -28.4), RG(.4, 6.5)), ('BaHoiDuong', 'ba_gia', (-7.6, 0, -24.6), DUNG('xuong')), ('NgamBien', 'lao_chai', pv(21.0, -33), 'rieng = 0.0\nhuong_dung = "phai"'), ('DoiDoi', 'tieu_thu', pv(20.9, 30), DUNG('phai')), ('DoiDoiBan', 'thu_sinh', pv(20.4, 35.4), DUNG('phai')),
         ('CaCuoc', 'ban_nam', pv(20.2, 112), RG(.3, 7.0)), ('CaCuocBan', 'phu_ganh', pv(20.6, 105.5), DUNG('trai')), ('NemBanh', 'tre_con', pv(19.9, -6), DUNG('trai') + '\nco = 0.78'),
         ('KhachQuaCau', 'ban_nu', [(1.6, -33, 2, 'xuong'), (1.4, -8, 0, ''), (4.6, 10.6, 5, 'len'), (1.6, 15, 0, ''), (1.6, 32, 2, 'xuong'), (1.8, 14.6, 0, ''), (5.6, 8.0, 4, 'trai'), (1.6, -7, 0, '')], 'toc = 1.25'),
         ('BeChayVong', 'tre_con', [(*pv(20.6, 100)[::2], 1, 'xuong'), (*pv(20.6, 118)[::2], 0, ''), (*pv(20.6, 136)[::2], 0, ''), (*pv(20.9, 172)[::2], 0, ''), (*pv(20.6, 206)[::2], 2, 'phai'), (*pv(20.9, 172)[::2], 0, ''), (*pv(20.6, 136)[::2], 0, ''), (*pv(20.6, 118)[::2], 0, '')], 'toc = 2.2\nco = 0.78'),
         ('NguoiXemDi', 'ban_nam', [(*pv(20.6, 76)[::2], 2, 'phai'), (*pv(20.6, 58)[::2], 0, ''), (*pv(20.8, 40)[::2], 0, ''), (*pv(20.9, 8)[::2], 0, ''), (*pv(20.8, -22)[::2], 5, 'phai'), (*pv(20.9, 8)[::2], 0, ''), (*pv(20.8, 40)[::2], 0, ''), (*pv(20.6, 58)[::2], 0, '')], 'toc = 1.15')]
KGN = {'D': [(-18, 'tieu_thu'), (-9, 'ban_nam'), (1, 'tre_con'), (11, 'ba_gia'), (21, 'thu_sinh'), (33, 'ban_nu')], 'T': [(198, 'ban_nu'), (189, 'thu_sinh'), (179, 'ba_gia'), (169, 'tre_con'), (159, 'ban_nam'), (147, 'tieu_thu')]}
for b, ds in KGN.items():
    for j, (g, a_) in enumerate(ds):
        x, z = pol(14.2, g); NGUOI.append((f'XemThuy{b}{j}', a_ + '_ngoi_tay', (round(x, 2), .42, round(z, 2)), f'rieng = {(.45, .35, .5)[j % 3]}\nhuong_dung = "{"trai" if b == "D" else "phai"}"\nlat_rieng = {"false" if b == "D" else "true"}\nnhip = {(7.0, 6.0, 8.0)[j % 3]}\nxa_them = 3.1' + ('\nco = 0.8' if a_ == 'tre_con' else '')))
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a_, cho, them in NGUOI:
    if not any(f'"n_{a_}"' in e for e in ER): ext('Texture2D', f'res://canh/nguoi/{a_}.png', f'n_{a_}'); ext('Texture2D', f'res://canh/nguoi/{a_}_khoi.png', f'k_{a_}')
    vt = (f'position = Vector3({cho[0]:g}, {cho[1]:g}, {cho[2]:g}){NL}' if isinstance(cho, tuple) else f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("n_{a_}"){NL}khoi = ExtResource("k_{a_}"){NL}{them}')
N_.append(f'[node name="LoiDan" type="Node" parent="."]{NL}script = ExtResource("s_dan"){NL}chu = "Phía đông bắc đài có một chỗ nước cứ sủi lên, như có thứ gì thở ở dưới."')
# ---- cong ----
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, w, d, kh, them in (('Bac', 0, -35.4, 6.8, 1.2, 'toi = "res://canh/thuy/ben_cang/ben_cang.tscn"\ncong_den = "Nam"', 'vao = Vector3(0, 0, 3)\nhuong_vao = "xuong"'), ('Nam', 0, 34.6, 6.2, 1.0, 'toi = "res://canh/thuy/pho_kenh/pho_kenh.tscn"\ncong_den = "Bac"', 'vao = Vector3(0, 0, -3)\nhuong_vao = "len"'),
                                  ('Tay', -30.4, -11.4, 1.0, 6.0, 'toi = "res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn"\ncong_den = "Dong"', 'vao = Vector3(3, 0, 0)\nhuong_vao = "phai"')):
    SR_.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 5, {d})'); N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}script = ExtResource("s_cong"){NL}{kh}{NL}{them}'); N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 0.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
N_.append(f'[node name="DoHoaNhe" type="Node" parent="."]{NL}script = ExtResource("s_nhe")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1); i_ = c.index('[node '); c = c[:i_] + (NL + NL).join(SR_) + NL + NL + c[i_:]; c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
BM = [(-30.6, 1.8, -29.0), (-37.0, 1.8, -26.2), (-9.6, 1.8, -29.8)]
for a_, b_ in (('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.45, 0.68, 0.80, 1)'), ('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.70, 0.86, 0.94, 1)'), ('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.94, 0.82, 1)'),
               ('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 66.0'), ('directional_shadow_max_distance = 70.0', 'directional_shadow_mode = 0' + NL + 'directional_shadow_max_distance = 80.0'), ('dof_blur_amount = 0.06', 'dof_blur_amount = 0.03'),
               ('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\ncay_roi = PackedStringArray("cay_hong")\ncho_buom = PackedVector3Array(' + ', '.join(f'{v:g}' for b_ in BM for v in b_) + ')\n\n[node name="ChienDau"')): sua(a_, b_)
for k_ in ('dao_a', 'dao_b'): sua(f'mesh = ExtResource("m_{k_}")', f'cast_shadow = 0{NL}mesh = ExtResource("m_{k_}")', -1)
open(TEP, 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat; atlas', at.cur, 'ranh', len(RANH), 'mep', len(MEP), 'nguoi', len(NGUOI), 'tam giac', sum(len(MH[p[0]].v) // 3 for p in P) + sum(len(MH[t[0]].v) // 3 for t in THUYEN), {k: len(m.v) // 3 for k, m in MH.items() if len(m.v) > 9000})
