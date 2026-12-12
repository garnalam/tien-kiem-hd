"""Ban do 4 - Thien Co Cac (Trung Chau), theo phuong an 4A (user chon 12/12).
   python tools/thien_co_cac.py <thu-muc-project>
   Bac: thu lau 2 tang tren nen cao, rung ngan hanh vang hai ben.  Giua: san da vuong, bang cao thi nhan nhiem vu, ke sach.
   Dong: ho vuong vien da (user thich ho chu nhat o Hau uyen).  Tay nam: bia da.  Nam: sap hang.
   Loi ra: tay (Ngu Hanh Dien), nam (Cho Dong).
   Buoc 1: bo cuc + mat dat (o Wang co/duong dung chung, nuoc lay tu bo o nuoc Hau uyen + bang mau ngoc user)."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VT = NG + 'thien_co_cac/'
OUT = G + '/canh/trung_chau/thien_co_cac/'; os.makedirs(OUT, exist_ok=True); os.makedirs(VT, exist_ok=True)
RES = 'res://canh/trung_chau/thien_co_cac/'
rng = np.random.default_rng(44)

TW, TH = 36, 36; W0, D0 = TW * T * U, TH * T * U            # 48 x 48 don vi
NW, ND = TW * T, TH * T
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))
cot = lambda x: round((x + W0 / 2) / (T * U)); hang = lambda z: round((z + D0 / 2) / (T * U))

# ---------------- bo cuc (don vi) ----------------
ZT = -20.0                                   # tuong bac
NEN_LAU = (-9.5, 9.5, -19.0, -11.5)          # nen cao thu lau (x0, x1, z0, z1)
SAN = (-12.5, 10.5, -11.5, 12.5)             # san da vuong giua
HO = (12.2, 21.2, -6.0, 8.3)                 # ho vuong phia dong (user 12/12: rong them; cu 13..20.5 x -5..7.5)
DUONG_TAY = (0.5, 3.2)                       # duong ra tay (z0, z1) -> Ngu Hanh Dien
DUONG_NAM = (-1.6, 1.6)                      # duong ra nam (x0, x1) -> Cho Dong

# ---------------- mat dat: 0 da lat, 1 co, 2 duong da toi ----------------
V = np.ones((TH + 1, TW + 1), int)
def vung(x0, x1, z0, z1, k): V[hang(z0):hang(z1) + 1, cot(x0):cot(x1) + 1] = k
vung(NEN_LAU[0], NEN_LAU[1], NEN_LAU[2], NEN_LAU[3], 0)
vung(*SAN, 0)
vung(-W0 / 2, SAN[0], DUONG_TAY[0] - 1.4, DUONG_TAY[1] + 1.4, 0); vung(DUONG_NAM[0] - 1.4, DUONG_NAM[1] + 1.4, SAN[3], D0 / 2, 0)   # le da: co va duong toi khong ke nhau
vung(-W0 / 2, SAN[0] - 1.4, *DUONG_TAY, 2)
vung(DUONG_NAM[0], DUONG_NAM[1], SAN[3] + 1.4, D0 / 2, 2)
# ho nam tren co, vien da cuoi sat mep nhu ban mau 4A (user 12/12); khong con vanh gach
vung(SAN[1], HO[0] + .4, -1.0, 1.6, 0)                                   # loi da tu san sang ho
nen = ghep_nen(V, {1: bo_o(NG + 'o_nen/' + os.environ.get('CO', 'co_xanh')), 2: bo_o(NG + 'o_nen/duong')}, rng)

# ---------------- ho vuong: o nuoc Hau uyen + bang mau ngoc user (E) ----------------
NC = bo_o(NG + 'hau_uyen/o_nen/nuoc_co')[(0, 0, 0, 0)]               # o toan nuoc
x0, z0 = px(HO[0], HO[2]); x1, z1 = px(HO[1], HO[3])
nuoc = Image.new('RGB', (x1 - x0, z1 - z0))
for j in range(0, nuoc.height, T):
    for i in range(0, nuoc.width, T): nuoc.paste(NC[rng.integers(len(NC))], (i, j))
a = np.array(nuoc).astype(float); l = a.mean(-1); r_ = l / (l.mean() + 1e-6)
from scipy import ndimage
RB = 30                                                             # bo tron goc ho (user 12/12)
_mk = Image.new('L', nuoc.size, 0); ImageDraw.Draw(_mk).rounded_rectangle([0, 0, nuoc.width - 1, nuoc.height - 1], RB, fill=255)
m_ = np.array(_mk) > 0
t = np.clip((ndimage.distance_transform_edt(m_) - 3) / 60, 0, 1) ** .75
st = np.array([0, .12, .42, 1.]); mc = np.array([[0x88, 0xBE, 0xBA], [0x4E, 0xA0, 0xAA], [0x30, 0x7E, 0x8E], [0x24, 0x5D, 0x72]], float)   # xanh hon (user 12/12)
C = np.stack([np.interp(t, st, mc[:, ch]) for ch in range(3)], -1) * (1 + (r_[..., None] - 1) * .55)
hl = np.clip((r_ - 1.16) / .2, 0, 1)[..., None]; C = C * (1 - hl) + np.array([0xC4, 0xE2, 0xE2], float) * hl
_b = m_ & ~np.roll(m_, 3, 0); _b2 = m_ & ~np.roll(m_, 3, 1)       # bong thanh da phia bac / tay, theo duong bo tron
for _ in range(2): _b |= m_ & np.roll(_b, 1, 0); _b2 |= m_ & np.roll(_b2, 1, 1)
C[_b] *= .62; C[_b2] *= .75
nen.paste(Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)), (x0, z0), _mk)
VIEN = VT + 'ai/vien_ho_q.png'                                                  # 1/4 vien da cuoi (PixelLab inpaint tren nen that), lat ra 4 goc
_ngoai = ndimage.distance_transform_edt(~np.pad(m_, 40)); _trong = ndimage.distance_transform_edt(np.pad(m_, 40))
BANG = ((_ngoai <= 13) & (_trong <= 3))                                         # dai vien: 3 px trong nuoc -> 13 px ra bo
QW, QH = (x1 - x0) // 2 + 16, (z1 - z0) // 2 + 16                               # goc phan tu tren-trai: tu mep vien toi giua ho
Q0 = (x0 - 16, z0 - 16)
if os.path.exists(VIEN):                                                         # user 12/12: mot loai da duy nhat, xep deu theo mep bo tron
    # user 12/12: cuoi so le to nho, cung mau gach san (PixelLab ai/cuoi.png -> chuan hoa mau theo gach lat)
    _c = np.array(Image.open(VT + 'ai/cuoi2.png').convert('RGBA')).astype(float); _lb, _n = ndimage.label(_c[..., 3] > 40)
    _g = np.array(nen)[500:700, 450:650].reshape(-1, 3).astype(float); DAS = []
    for _k in sorted(range(1, _n + 1), key=lambda k: ndimage.find_objects(_lb)[k - 1][1].start):
        sl = ndimage.find_objects(_lb)[_k - 1]; v = _c[sl].copy(); mm = (_lb[sl] == _k) & (v[..., 3] > 0); v[~mm, 3] = 0
        q = v[..., :3][mm]; v[..., :3][mm] = np.clip((q - q.mean(0)) / (q.std(0) + 1e-6) * _g.std(0) * 1.9 + _g.mean(0) + 4, 0, 255)
        DAS.append(Image.fromarray(v.astype(np.uint8)))
    e_ = 6;                                                                      # user 12/12: vien to + noi hon (cuoi2: co net vien dam)
    W_, H_ = x1 - x0 + 2 * e_, z1 - z0 + 2 * e_; R_ = RB + e_
    def diem(t):                                                                   # chu vi hinh chu nhat bo tron, tham so theo do dai cung
        segs = [('l', W_ - 2 * R_), ('c', np.pi / 2 * R_)] * 4; k_ = 0
        for typ, L in segs:
            if t <= L: break
            t -= L; k_ += 1
        c_ = k_ // 2; tam = [(W_ - R_, R_), (W_ - R_, H_ - R_), (R_, H_ - R_), (R_, R_)]
        if k_ % 2 == 0:                                                            # canh thang: tren, phai, duoi, trai (chieu kim dong ho)
            return [(R_ + t, 0), (W_, R_ + t * (H_ - 2 * R_) / (W_ - 2 * R_)), (W_ - R_ - t, H_), (0, H_ - R_ - t * (H_ - 2 * R_) / (W_ - 2 * R_))][c_] if c_ in (0, 2) else \
                   [(R_ + t, 0), (W_, R_ + t), (W_ - R_ - t, H_), (0, H_ - R_ - t)][c_]
        g = -np.pi / 2 + c_ * np.pi / 2 + t / R_; cx_, cz_ = tam[c_]
        return (cx_ + R_ * np.cos(g), cz_ + R_ * np.sin(g))
    def L_(k_): return (W_ - 2 * R_) if k_ in (0, 4) else (H_ - 2 * R_) if k_ in (2, 6) else np.pi / 2 * R_
    def diem2(t):
        k_ = 0
        while t > L_(k_) and k_ < 7: t -= L_(k_); k_ += 1
        c_ = k_ // 2; tam = [(W_ - R_, R_), (W_ - R_, H_ - R_), (R_, H_ - R_), (R_, R_)]
        if k_ % 2 == 0: return [(R_ + t, 0), (W_, R_ + t), (W_ - R_ - t, H_), (0, H_ - R_ - t)][c_], k_
        g = -np.pi / 2 + c_ * np.pi / 2 + t / R_; cx_, cz_ = tam[c_]
        return (cx_ + R_ * np.cos(g), cz_ + R_ * np.sin(g)), k_
    tong = sum(L_(k_) for k_ in range(8)); t = 0.; pts = []; i_ = 0
    while t < tong - 4:
        st = DAS[i_ % 4]; (u, v), k_ = diem2(t); pts.append((u, v, st)); d1, _ = diem2(min(t + 1, tong)); tx, tz = d1[0] - u, d1[1] - v
        nx_ = DAS[(i_ + 1) % 4]; nl = np.hypot(tx, tz) + 1e-6
        t += (abs(tx) / nl) * (st.width + nx_.width) / 2 * .86 + (abs(tz) / nl) * (st.height + nx_.height) / 2 * .8; i_ += 1   # so le to nho, xit nhau
    _N = np.array(nen).astype(float)
    for u, v, st in pts:                                                           # bong do xuong phai-duoi cua tung vien
        X, Z = int(round(x0 - e_ + u - st.width / 2)) + 2, int(round(z0 - e_ + v - st.height / 2)) + 3
        a_ = np.array(st)[..., 3] > 0; sub = _N[Z:Z + st.height, X:X + st.width]; sub[a_[:sub.shape[0], :sub.shape[1]]] *= .62
    nen = Image.fromarray(_N.astype(np.uint8))
    for u, v, st in sorted(pts, key=lambda q: q[1]):                               # vien phia nam de len vien phia bac
        X, Z = int(round(x0 - e_ + u - st.width / 2)), int(round(z0 - e_ + v - st.height / 2))
        nen.paste(st, (X, Z), st)
# ---- sung + sen no tren mat ho (user 12/12): cum sung ao kho tien-kiem-van-tam/1c000009 (nhu Hau uyen) + sen_no PixelLab ----
AO = Image.open(NG + 'hau_uyen/goc/ao_ngoc_bich.png').convert('RGB')
def bo_nuoc_ao(im):
    a = np.array(im.convert('RGBA')).astype(int); w = np.array(AO.crop((112, 104, 128, 118))).reshape(-1, 3).astype(int).mean(0)
    a[np.abs(a[..., :3] - w).sum(-1) < 26, 3] = 0
    return Image.fromarray(a.astype(np.uint8))
SEN = [bo_nuoc_ao(AO.crop(b)) for b in ((25, 135, 100, 205), (170, 128, 232, 212), (80, 125, 180, 200))]
NUOC = np.zeros((ND, NW), bool); NUOC[z0:z1, x0:x1] = m_
SEN_MASK = np.zeros_like(NUOC)
def dat(im, X, Z):
    global nen
    if not NUOC[Z:Z + im.height, X:X + im.width].all(): return False
    nen.paste(im, (X, Z), im); SEN_MASK[Z:Z + im.height, X:X + im.width] |= np.array(im)[..., 3] > 0; return True
for (xs, zs), i in zip(((12.7, -5.5), (17.7, 4.7), (12.8, 3.4)), range(3)):       # 3 cum sung sat bo bac, dong nam, tay nam; giua ho de trong cho ca
    s = SEN[i]; s = s.transpose(Image.FLIP_LEFT_RIGHT) if i == 1 else s
    for _ in range(80):
        X, Z = px(xs + rng.uniform(0, .8), zs + rng.uniform(0, .8))
        if dat(s, X, Z): break
SN = Image.open(NG + 'hau_uyen/ai/sen_no.png').convert('RGBA'); SN = SN.crop(SN.getbbox())
SNS = [SN, SN.transpose(Image.FLIP_LEFT_RIGHT)]; n_ = 0
for _ in range(3000):                                       # sen no bam quanh cum sung
    if n_ >= 9: break
    s = SNS[n_ % 2]; X, Z = int(rng.integers(x0, x1 - s.width)), int(rng.integers(z0, z1 - s.height))
    if not SEN_MASK[max(0, Z - 24):Z + s.height + 24, max(0, X - 24):X + s.width + 24].any() or SEN_MASK[Z:Z + s.height, X:X + s.width].any(): continue
    n_ += dat(s, X, Z)
_o = (NUOC & ~SEN_MASK).reshape(ND // 12, 12, NW // 12, 12).mean((1, 3)) > .85
Image.fromarray((ndimage.binary_erosion(_o, iterations=1) * 255).astype(np.uint8)).save(OUT + 'nuoc_o.png')   # luoi 0.5 don vi cho ca + gon song
nen.save(VT + 'nen_buoc1.png'); nen.save(OUT + 'nen.png')

# ---------------- buoc 2: thu lau D + ngan hanh C (user chon 12/12), tuong bac, rung, nui ----------------
VH = NG + 'hau_uyen/ai/'; VA = VT + 'ai/'; HU = G + '/canh/trung_chau/hau_uyen/'
NH = [(s_ * x_, z_) for s_ in (-1, 1) for x_, z_ in ((11.9, -14.6), (14.2, -17.4), (15.4, -11.2))] + [(-19.4, 11.4), (-14.8, 15.6), (6.6, 16.4), (18.6, 13.8)]
CAY = os.environ.get('CAY', 'D')                                                 # user 12/12: 4 goc map dang trong -> 3 phuong an
GOC_THEM = []                                                                    # (loai, x, z) cay/bui them o 4 goc
if CAY == 'A':                                                                   # A: chi ngan hanh, dan deu ra 4 goc
    NH += [(-19.6, -7.4), (-15.4, -4.0), (19.8, -8.2), (15.0, -8.6), (-21.0, 19.6), (14.2, 19.8), (20.6, 19.0)]
elif CAY == 'B':                                                                 # B: moi goc 1-2 ngan hanh + bui, hoa, da, truc duoi goc
    NH += [(-18.8, -6.8), (18.8, -8.2), (-20.6, 19.4), (15.0, 20.0)]
    GOC_THEM = [('bui', -16.4, -5.2), ('hoa_do', -20.8, -4.4), ('da_reu', -14.6, -8.6), ('truc', -21.8, -9.6),
                ('bui', 16.2, -7.0), ('hoa_do', 21.2, -6.4), ('truc', 21.8, -10.0), ('da_reu', 12.4, -8.8),
                ('bui', -18.0, 18.0), ('hoa_do', -16.4, 20.8), ('truc', -21.8, 16.2), ('bui', -13.6, 19.6),
                ('hoa_do', 17.6, 18.0), ('bui', 12.0, 18.4), ('truc', 21.8, 17.2), ('bui', 20.4, 21.4)]
elif CAY in 'DE':                                                                # user 12/12: cay moc tu sat goc tuong roi toa dan ra (hinh quat)
    for sx, sz, cz in ((-1, -1, -19.4), (1, -1, -19.4), (-1, 1, 22.2), (1, 1, 22.2)):
        DAY_ = os.environ.get('DAY', '2')                                          # user 12/12: hoi nhieu cay -> 1 vua, 2 thua
        GOC_ = {'0': ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2), (3, 0), (0, 3)), '1': ((0, 0), (1, 0), (0, 1), (2, 0), (0, 2)), '2': ((0, 0), (1, 0), (0, 1))}[DAY_]
        for i, j in GOC_:                                                          # goc -> ra ngoai, thua dan
            x_, z_ = sx * (22.4 - i * 2.8) + rng.uniform(-.3, .3), cz - sz * j * 2.6 + rng.uniform(-.3, .3)
            if CAY == 'E' and (i + j) % 2 == 1: GOC_THEM.append((['tung', 'phong', 'cay_co'][(i + 2 * j + (sx > 0)) % 3], x_, z_))
            else: NH.append((x_, z_))
        for i, j in {'0': ((4, 0), (3, 1), (2, 2), (1, 3), (0, 4)), '1': ((3, 0), (1, 2), (0, 3)), '2': ((2, 0), (0, 2))}[DAY_]:   # vien ngoai cung: bui, hoa thap
            GOC_THEM.append((['bui', 'hoa_do'][(i + j + (sx > 0)) % 2], sx * (22.4 - i * 2.8) + rng.uniform(-.4, .4), cz - sz * j * 2.6 + rng.uniform(-.4, .4)))
        if os.environ.get('TRUC', '1') == '1':                                                   # user 12/12: moi goc 3 cay + xen truc
            for i, j in ((.5, 0), (0, .6), (1, 1)):                                  # user 12/12: van nhieu cay -> 3 khom truc/goc
                GOC_THEM.append(('truc', sx * (22.4 - i * 2.8) + rng.uniform(-.25, .25), cz - sz * j * 2.6 + rng.uniform(-.25, .25)))
    for (ax, az, sx, sz, ni, nj) in (((-22.4, -10.6, 1, 1, 4, 3), (22.4, -10.4, -1, 1, 4, 2), (-22.4, 9.6, 1, -1, 4, 2), (22.4, 12.4, -1, -1, 4, 2)) if DAY_ in '01' else ()):   # muc 2: bo cum cay bai co hai ben
        for i in range(ni):                                                        # bai co hai ben san: cay moc tu sat tuong roi toa vao trong
            for j in range(nj):
                if i + j > max(ni, nj) - 1 - int(DAY_): continue
                x_, z_ = ax + sx * i * 2.8 + rng.uniform(-.3, .3), az + sz * j * 2.6 + rng.uniform(-.3, .3)
                if any(np.hypot(x_ - q[0], z_ - q[1]) < 2.0 for q in NH + [(g[1], g[2]) for g in GOC_THEM]): continue
                if CAY == 'E' and (i + j) % 2 == 1: GOC_THEM.append((['tung', 'phong', 'cay_co'][(i + j + (sx > 0)) % 3], x_, z_))
                else: NH.append((x_, z_))
    NH = [q for q in NH if not (-1.0 < q[1] < 4.7 and q[0] < -17)]                   # chua loi cong tay
elif CAY == 'C':                                                                 # C: cum xanh - vang xen ke nhu ban mau (ngan hanh + tung/phong/truc)
    NH += [(-18.6, -7.2), (19.0, -8.0), (-20.4, 19.2), (14.6, 19.8)]
    GOC_THEM = [('tung', -15.2, -4.4), ('truc', -21.8, -10.2), ('truc', -22.2, -9.0), ('cay_co', 15.4, -8.8), ('tung', 21.8, -5.2),
                ('phong', -16.4, 19.8), ('truc', -21.8, 15.6), ('tung', 19.8, 17.2), ('cay_co', 10.8, 19.6), ('truc', 22.0, 21.0)]
# ---- la ngan hanh rung (user 12/12): rai khung la nam tu la_ngan_hanh.png (cung anh la roi), day duoi tan, thua tren san ----
LA = Image.open(OUT + 'la_ngan_hanh.png').convert('RGBA')
LAS = [LA.crop((c * 8, r * 8, c * 8 + 8, r * 8 + 8)) for r in range(3) for c in (0, 1, 3)]
LAS = [l.crop(l.getbbox()) for l in LAS] + [l.crop(l.getbbox()).transpose(Image.FLIP_LEFT_RIGHT) for l in LAS]
HO_O = np.zeros((ND, NW), bool); HO_O[z0 - 3:z1 + 3, x0 - 3:x1 + 3] = True
rl = np.random.default_rng(12); dem = 0
for (tx, tz), n_ in [(t_, 70) for t_ in NH] + [((0, 0), 260)]:
    for _ in range(n_):
        if (tx, tz) == (0, 0): x_, z_ = rl.uniform(-21, 21), rl.uniform(-12, 22)
        else: g_ = rl.uniform(0, 6.3); d_ = abs(rl.normal(0, 1.7)); x_, z_ = tx + d_ * np.cos(g_), tz + .6 + d_ * np.sin(g_) * .7
        X, Z = px(x_, z_)
        if not (0 <= X < NW - 8 and 0 <= Z < ND - 8) or HO_O[Z, X]: continue
        l_ = LAS[int(rl.integers(len(LAS)))]; nen.paste(l_, (X, Z), l_); dem += 1
nen.save(OUT + 'nen.png'); print(dem, 'la rung')
at = Atlas(2048); MH = {}
# ---- nen cao + bac them truoc thu lau (user 12/12) ----
NC = .8; NX = 10.4                                                               # cao, nua rong nen
QT = NG + 'quang_truong/'
bac = Image.open(QT + 'bac_them.png').convert('RGBA'); rb = round(NC / (U * .428))
m = M(at); yb, zb = dai(m, bac, 100 - rb, 100, 0, 0, 20, 30, 210, x=(30 + 90 - 120) * U); MH['bac_them'] = m; DZB = -zb   # do sau bac
ZF = -11.4 - DZB                                                                 # mat truoc nen cao
TN = Image.open(QT + 'tuong_nen_a.png').convert('RGBA').crop((0, 0, 384, round(NC / U / DOC)))
m = M(at); dai_lap(m, TN, -NX, NX, 0, 0)
ax_, ay_ = at.patch(TN.crop((0, 0, 96, TN.height))); h_ = TN.height * U * DOC; d_ = ZF - ZT
for sx in (-1, 1):                                                               # hai mat ben
    m.quad((sx * NX, 0, 0 if sx > 0 else -d_), (sx * NX, 0, -d_ if sx > 0 else 0), (sx * NX, h_, -d_ if sx > 0 else 0), (sx * NX, h_, 0 if sx > 0 else -d_), (ax_ + .02, ay_ + .02, ax_ + 95.98, ay_ + TN.height - .02), (sx, 0, 0))
X0, Z0 = px(-NX, ZT); X1, Z1 = px(NX, ZF); ax_, ay_ = at.patch(nen.crop((X0, Z0, X1, Z1)))   # mat tren: chinh nen da lat
m.quad((-NX, NC, 0), (NX, NC, 0), (NX, NC, -d_), (-NX, NC, -d_), (ax_ + .02, ay_ + .02, ax_ + X1 - X0 - .02, ay_ + Z1 - Z0 - .02), (0, 1, 0))
MH['nen_cao'] = m
def anh(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
lau = anh(VA + 'thu_lau_cua.png')                                                # user 12/12: them tang tret co cua (inpaint PixelLab tu thu_lau_D)
def cat_hang(im, bo):                                                             # bo cac dai hang ngang (dong nhat theo chieu ngang) de ha thap tang tret
    rows = [r for r in range(im.height) if not any(r0 <= r < r1 for r0, r1 in bo)]; o = Image.new('RGBA', (im.width, len(rows)))
    for i, r in enumerate(rows): o.paste(im.crop((0, r, im.width, r + 1)), (0, i))
    return o
lau = cat_hang(lau, ((207 - 2, 211 - 2), (247 - 2, 253 - 2)))                    # user 12/12: cua thap lai vua nguoi di vao (-10 hang); -2 vi anh() cat bbox tu hang 2
m = M(at); y, z = dai(m, lau, lau.height - 94, lau.height, 0, 0, 90); dai(m, lau, 0, lau.height - 94, y, z, 70)
m.v = [np.asarray(q_) * 1.25 for q_ in m.v]; MH['thu_lau'] = m                   # user 12/12: nha to hon   # tang duoi dung, mai nga nhe
m = M(at); im = anh(VA + 'ngan_hanh_C.png'); dai(m, im, 0, im.height, 0, 0, 86); MH['ngan_hanh'] = m
for k, goc in (('da_thai_ho', 80),):
    m = M(at); im = anh(VH + k + '.png'); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
for k, f_, goc in (('ke_sach', 'ke_sach_A', 88), ('ban_doc', 'ban_doc', 70), ('bang_cao_thi', 'bang_cao_thi', 88), ('bia', 'bia_B', 88)):   # user chon ke A, bia B (12/12)
    m = M(at); im = anh(VA + f_ + '.png')
    if k == 'bia':                                                                 # user 12/12: tam bia dai qua so voi rua -> cat bot khuc giua than bia
        im2 = Image.new('RGBA', (im.width, im.height - 14)); im2.paste(im.crop((0, 0, im.width, 14)), (0, 0)); im2.paste(im.crop((0, 28, im.width, im.height)), (0, 14)); im = im2
    dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
    if k == 'bia': m.v = [np.asarray(q_) * 1.3 for q_ in m.v]                    # user 12/12: bia rua to hon
for k, goc in (('tung', 88), ('truc', 88), ('da_reu', 82), ('dao_co_thu', 86)):
    m = M(at); im = anh(VH + k + '.png'); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
m = M(at); TWL = Image.open(VH + 'tuong_A.png').convert('RGBA').crop((0, 8, 360, 80))   # tuong ngoi xanh den nhu Hau uyen
TWLH = Image.new('RGBA', (360, 87)); TWLH.paste(TWL.crop((0, 0, 360, 69)), (0, 0)); TWLH.paste(TWL.crop((0, 54, 360, 72)), (0, 69))   # user 12/12: tuong cao them ~1.3 lan (noi them khuc mat tuong, giu ty le pixel)
x = -W0 / 2
while x < W0 / 2 - .01:
    w = min(15., W0 / 2 - x); c1 = round(w * 24); xc = x + 7.5
    y, z = dai(m, TWLH, 22, TWLH.height, 0, 0, 90, 0, c1, xc); dai(m, TWLH, 0, 22, y, z, 30, 0, c1, xc); x += w
MH['tuong'] = m
# ---- tuong bao tay/dong + cong tay, cong nam (user 12/12: nhu ban mau 4A) ----
HT = (TWLH.height - 22) * U / .839                                                               # cao mat tuong = tuong bac
MAT = TWLH.crop((0, 30, 360, TWLH.height)); NGOI = TWL.crop((0, 0, 360, 30)).rotate(90, expand=True)   # mat tuong trat, ngoi (xoay doc)
def quad_anh(m, im, bl, br, tr, tl, n):
    ax, ay = m.at.patch(im); m.quad(bl, br, tr, tl, (ax + .02, ay + .02, ax + im.width - .02, ay + im.height - .02), n)
def tuong_doc(m, xw, z0, z1, s_):                                                # s_: +1 tuong tay (mat trong nhin +x), -1 tuong dong
    xi = xw + s_ * .3; z = z0
    while z < z1 - .01:
        w = min(360 * U, z1 - z); im = MAT.crop((0, 0, round(w / U), MAT.height))
        a_, b_ = (z + w, z) if s_ > 0 else (z, z + w)
        quad_anh(m, im, (xi, 0, a_), (xi, 0, b_), (xi, HT, b_), (xi, HT, a_), (s_, 0, 0))
        ng = NGOI.crop((0, 0, NGOI.width, round(w / U)))                            # mai ngoi tren dinh, doc theo z
        quad_anh(m, ng, (xw - .55, HT, z + w), (xw + .55, HT, z + w), (xw + .55, HT + .55, z), (xw - .55, HT + .55, z), (0, .7, .7))
        z += w
    ec = TWLH.crop((0, 0, 26, TWLH.height))                                                  # dau tuong phia nam
    quad_anh(m, ec, (xw - .55, 0, z1), (xw + .55, 0, z1), (xw + .55, HT, z1), (xw - .55, HT, z1), (0, 0, 1))
CG = anh(VH + 'cong_hu.png')
COT = CG.crop((14, 30, 44, CG.height)); DAU = CG.crop((9, 26, 79, 66))                # cot do de da, dau mai cong
def cot(m, x, z, h):                                                             # cot vuong: mat nam + mat trong
    for (dx, dz, n) in ((0, .3, (0, 0, 1)), (.3, 0, (1, 0, 0)), (-.3, 0, (-1, 0, 0))):
        if n[2]: quad_anh(m, COT, (x - .3, 0, z + .3), (x + .3, 0, z + .3), (x + .3, h, z + .3), (x - .3, h, z + .3), n)
        else: quad_anh(m, COT, (x + dx, 0, z + .3 if dx < 0 else z - .3), (x + dx, 0, z - .3 if dx < 0 else z + .3), (x + dx, h, z - .3 if dx < 0 else z + .3), (x + dx, h, z + .3 if dx < 0 else z - .3), n)
GT = (DUONG_TAY[0] - .5, DUONG_TAY[1] + .5)                                       # khoang ho cong tay
m = M(at); XW = -23.3
ZN = 23.2                                                                       # tuong nam (user 12/12)
tuong_doc(m, XW, ZT, GT[0] - .3, 1); tuong_doc(m, XW, GT[1] + .3, ZN, 1)
tuong_doc(m, -XW, ZT, ZN, -1)
# user 12/12: cong tay xau (mai la tam phang, cot det) -> cong khoi that dung chung ban_do.cong_doc: 2 cot vuong, xa, mai 2 doc cong co noc, dau hoi
NGOI_TL = Image.open(VA + 'thu_lau_D.png').convert('RGBA').crop((40, 140, 290, 165))   # ngoi that cat tu mai thu lau
CG0 = anh(VH + 'cong_hu.png')
cong_doc(m, XW, GT[0] - .3, GT[1] + .3, HT + 1.5, CG0.crop((15, 38, 35, CG0.height)), NGOI_TL, TWL.crop((0, 12, 120, 22)), CG0.crop((40, 13, 72, 27)), CG0.crop((19, 45, 30, 60)))
MH['tuong_bao'] = m
CONG = os.environ.get('CONG', 'B')                                               # user 12/12: cho noi cong nam - tuong sat qua -> A: chua khe + dau tuong, B: tru da dau tuong
m = M(at); XC = 3.9 if CONG == 'A' else 4.15                                     # tuong nam: 2 doan tu goc toi canh cong nam
HTN = (TWLH.height - 22) * U / .839
if CONG == 'A':
    for s_ in (-1, 1):                                                           # dau tuong: mat ben nhin vao loi cong
        quad_anh(m, TWLH.crop((0, 22, 26, TWLH.height)), (s_ * XC, 0, -.89), (s_ * XC, 0, 0), (s_ * XC, HTN, 0), (s_ * XC, HTN, -.89), (-s_, 0, 0))
else:
    TNA = Image.open(QT + 'tuong_nen_a.png').convert('RGBA'); wpx = round((XC - 3.35) / U)
    DA_ = TNA.crop((0, 20, wpx, 40)); CAP = TNA.crop((2, 0, 2 + wpx, 20)); th_ = DA_.height * U / .839   # tru gach da (cung bo voi nen thu lau), lat tung khuc 1px = 1px
    for s_ in (-1, 1):
        x0_, x1_ = s_ * 3.35, s_ * XC; y_ = 0; ht_ = HTN + .45
        while y_ < ht_ - .01:
            h_ = min(th_, ht_ - y_); src_ = CAP if ht_ - y_ <= th_ + .01 else DA_; im_ = src_.crop((0, src_.height - round(h_ / th_ * src_.height), src_.width, src_.height))
            quad_anh(m, im_, (min(x0_, x1_), y_, .2), (max(x0_, x1_), y_, .2), (max(x0_, x1_), y_ + h_, .2), (min(x0_, x1_), y_ + h_, .2), (0, 0, 1)); y_ += h_
        quad_anh(m, NGOI.crop((0, 0, NGOI.width, 24)).rotate(90, expand=True), (min(x0_, x1_) - .12, ht_, .32), (max(x0_, x1_) + .12, ht_, .32), (max(x0_, x1_) + .12, ht_ + .35, -.7), (min(x0_, x1_) - .12, ht_ + .35, -.7), (0, .7, .7))
for s_ in (-1, 1):
    x = XC
    while x < -XW - .01:
        w = min(15., -XW + .55 - x); c1 = round(w * 24); xc = (x if s_ > 0 else -(x + w)) + 7.5   # dai(): x = tam anh 360px, khong phai tam doan
        y, z = dai(m, TWLH, 22, TWLH.height, 0, 0, 90, 0, c1, xc); dai(m, TWLH, 0, 22, y, z, 30, 0, c1, xc); x += w
MH['tuong_nam'] = m
m = M(at); y, z = dai(m, CG, 40, CG.height, 0, 0); dai(m, CG, 0, 40, y, z, 62); MH['cong_nam'] = m   # cong nam (mau cong Hau uyen)
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')

P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('tuong', 0, ZT); add('tuong_bao', 0, 0); add('tuong_nam', 0, ZN); add('cong_nam', 0, 22.9)
add('nen_cao', 0, ZF); add('bac_them', 0, ZF + DZB + .02)
LZ = -14.2; add('thu_lau', 0, LZ, y=NC)                                               # thu lau giua nen bac, mat tien nhin ve san
for k_, x_, z_ in GOC_THEM: add(k_, x_, z_, q=0 if k_ in ('tung', 'truc', 'da_reu') else float(rng.uniform(-25, 25)))
for x_, z_ in NH: add('ngan_hanh', x_, z_)                                     # ngan hanh: 6 cay quanh lau doi xung + 4 cay mep san
add('bang_cao_thi', 0, -3.0)                                                    # bang nhan nhiem vu giua san, tren truc lau
for s_ in (-1, 1):                                                              # ke sach + ban doc hai ben truoc lau
    for x_ in (7.2, 9.0): add('ke_sach', s_ * x_, -8.8)
    add('ban_doc', s_ * 8.1, -6.0)
for x_, z_ in ((-11.0, 8.4), (-9.0, 9.0), (-7.0, 8.4)): add('bia', x_, z_)        # hang bia rua phia tay nam
add('sap_hang', 4.6, 9.4); add('sap_hang', 8.4, 9.4, q=-6)                     # sap hang phia nam (dung chung Cho Dong)
DA = os.environ.get('DA', '0')                                                  # da quanh ho (user 12/12): A goc ho, B vien kin 3 mat
if DA == '0': pass                                                              # user 12/12: bo da to, chi giu vien da cuoi
elif DA == 'A':
    for x_, z_, k in ((13.0, -5.7, 'da_reu'), (20.6, -5.8, 'da_thai_ho'), (21.6, -3.4, 'da_reu'), (21.7, 5.4, 'da_reu'), (20.8, 8.4, 'da_reu'), (12.6, 8.6, 'da_reu')): add(k, x_, z_)
else:
    for i in range(5): add('da_reu', HO[0] + .4 + i * 1.75, HO[2] - .7)                 # bo bac
    for i in range(5): add('da_reu' if i % 2 else 'da_thai_ho', HO[1] + 1.0, HO[2] + .6 + i * 2.6)   # bo dong
    if DA == 'B':
        for i in range(5): add('da_reu', HO[0] + .4 + i * 1.75, HO[3] + 1.0)             # bo nam (C: bo trong de nhin thay mat ho)
rng2 = np.random.default_rng(7)
for z, n in ((ZT - 1.6, 0), (ZT - 3.0, 1)):                                    # rung sau tuong
    x = -23 + n * 1.5
    while x < 23.5:
        k = ['tung', 'ngan_hanh', 'thong', 'tung', 'cay_co', 'ngan_hanh'][int(rng2.integers(6))]
        add(k, x + rng2.uniform(-.5, .5), z + rng2.uniform(-.5, .5), q=0 if k in ('tung', 'ngan_hanh') else rng2.uniform(-25, 25)); x += rng2.uniform(2.4, 3.8)
for s_ in (-1, 1):                                                              # rung hai ben ngoai bien
    for n, xb in enumerate((25.6, 28.2, 30.8)):
        z = ZT - 4 + n * 1.2
        while z < 25:
            k = ['tung', 'thong', 'ngan_hanh', 'phong', 'thong', 'cay_co'][int(rng2.integers(6))]
            if not (s_ < 0 and DUONG_TAY[0] - 1.6 < z < DUONG_TAY[1] + 1.6):  # chua loi ra tay
                add(k, s_ * (xb + rng2.uniform(-.6, .6)), z, q=0 if k in ('tung', 'ngan_hanh') else rng2.uniform(-25, 25))
            z += rng2.uniform(2.2, 3.4)
for x_, z_, k in ((-21.6, -6.4, 'truc'), (-22.4, -5.4, 'truc'), (-21.4, 12.4, 'da_reu'), (21.8, 9.8, 'truc'), (22.4, 10.8, 'truc'), (12.6, 20.2, 'tung')):
    add(k, x_, z_)

mesh = {k: RES + f'{k}.obj' for k in MH}
mesh.update({k: f'res://canh/mo_hinh/{k}.obj' for k in ('thong', 'phong', 'cay_co', 'bui', 'hoa_do', 'sap_hang')})
HV = dict(da_thai_ho=[(2.2, 1.2, 0, -.2)], nen_cao=[(2 * NX, ZF - ZT, 0, -(ZF - ZT) / 2)], bac_them=[(7.5, DZB, 0, -DZB / 2)], ke_sach=[(1.6, .6, 0, -.1)], ban_doc=[(2.0, .9, 0, -.3)], bang_cao_thi=[(.5, .5, -1.25, -.1), (.5, .5, 1.25, -.1)], bia=[(1.6, .9, 0, -.2)], sap_hang=[(3.4, 1.6, 0, -.6)],
          thu_lau=[(16.6, 1.6, 0, -.4)], ngan_hanh=[(1.1, .9, 0, -.1)], tung=[(.8, .8, 0, -.1)], truc=[(1.0, .6, 0, -.1)], da_reu=[(1.6, .9, 0, -.2)],
          dao_co_thu=[(1.2, .9, 0, -.1)], thong=[(.8, .8, 0, 0)], phong=[(.8, .8, 0, 0)], cay_co=[(1.4, 1.4, 0, 0)], tuong=[(48, .6, 0, 0)], cong_nam=[(.9, .9, -2.46, -.2), (.9, .9, 2.46, -.2)],
          tuong_bao=[(.6, GT[0] - .3 - ZT, XW, (ZT + GT[0] - .3) / 2), (.6, ZN - GT[1] - .3, XW, (GT[1] + .3 + ZN) / 2), (.6, ZN - ZT, -XW, (ZT + ZN) / 2),
                     (HO[1] - HO[0] + .5, HO[3] - HO[2] + .5, (HO[0] + HO[1]) / 2, (HO[2] + HO[3]) / 2)],   # user 12/12: chan khong cho di vao ho (gan vao tuong_bao dat o goc 0,0)
          tuong_nam=[(-XW - 3.3, .6, -(3.3 - XW) / 2, 0), (-XW - 3.3, .6, (3.3 - XW) / 2, 0)])
n = viet_canh(G, 'ThienCoCac', RES + 'nen.png', W0, D0, spawn=(0, 16.0), gioi_min=(-22.5, -12.6), gioi_max=(22.5, 22.5),
              quai=False, cam_z=46.2, vat=P, mesh=mesh, vat_lieu={'mat_tcc': (RES + 'bang_mau.png', list(MH))},
              hop_va_cham=HV, den=(), out=OUT + 'thien_co_cac.tscn')
# ---- chieu sau nhu Hau uyen: nui thuy mac, troi, co ngoai bien, bong xa ----
import shutil
for t_ in ('nui_xa', 'nui_gan'): shutil.copy(HU + t_ + '.png', OUT + t_ + '.png')
c = open(OUT + 'thien_co_cac.tscn', encoding='utf8').read(); NL = chr(10)
c = c.replace('[sub_resource', NL.join(f'[ext_resource type="Texture2D" path="{RES}{t_}.png" id="t_{t_}"]' for t_ in ('nui_xa', 'nui_gan', 'co_ngoai')) + NL + NL + '[sub_resource', 1)
SR, N_ = [], []
for t_, ly in (('nui_xa', 3), ('nui_gan', 4)):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{t_}"]{NL}transparency = 1{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_{t_}"){NL}texture_filter = 0{NL}uv1_scale = Vector3({ly}, 1, 1)')
def tam(ten, sr, x, y, z, w, h):
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x:.3f}, {y:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
    SR.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w:.3f}, {h:.3f})')
tam('NuiXa', 'm_nui_xa', 0, 3.7, ZT - 7.6, 768 * 7.4 / 128 * 3, 7.4)
tam('NuiGan', 'm_nui_gan', 0, 2.7, ZT - 5.7, 768 * 5.4 / 128 * 4, 5.4)
nen.crop((0, ND - 96, 96, ND)).save(OUT + 'co_ngoai.png')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]{NL}albedo_texture = ExtResource("t_co_ngoai"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(50, 50, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_co_ngoai"]{NL}material = SubResource("m_co_ngoai"){NL}size = Vector2(200, 122)')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_troi"]{NL}shading_mode = 0{NL}albedo_color = Color(0.85, 0.9, 0.91, 1)')
SR.append(f'[sub_resource type="QuadMesh" id="q_troi"]{NL}material = SubResource("m_troi"){NL}size = Vector2(220, 30)')
N_.append(f'[node name="TroiBac" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, {ZT - 10.5}){NL}cast_shadow = 0{NL}mesh = SubResource("q_troi")')
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, {ZT + 57}){NL}cast_shadow = 0{NL}mesh = SubResource("q_co_ngoai")')
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
c = c.replace('[sub_resource', f'[ext_resource type="Texture2D" path="{RES}la_ngan_hanh.png" id="t_la"]' + NL + NL + '[sub_resource', 1)   # la ngan hanh roi thay canh dao
# user 12/12: dan koi dong hon, to nho, 1 con Kohaku to han; [tam x, tam z, rx, rz, toc do goc, pha, hang giong (tools/koi.py), co]
# hang giong: 0 Kohaku, 1 Sanke, 2 Showa, 3 Tancho, 4 Yamabuki, 5 Ogon bach kim, 6 Asagi, 7 Chagoi
DAN = [[17.0, 0.2, 1.3, 2.4, .16, 1.0, 0, 2.0], [17.0, 0.2, 1.3, 2.4, .16, -.9, 4, 2.0],   # cap koi to: Kohaku + Ogon vang boi noi duoi nhau, nuoc trong tranh la sen
       [16.2, -2.6, 1.4, 1.1, .42, .3, 1, 1.0], [17.4, -2.2, 1.2, 1.3, -.5, 1.7, 2, .9], [16.8, .4, 2.0, 1.6, .36, 2.6, 3, .8],
       [15.6, 1.8, 1.1, 1.8, -.4, 3.4, 4, .95], [18.0, 2.4, 1.2, 1.6, .48, 4.1, 5, .75], [16.6, 4.4, 1.8, 1.2, -.38, 5.0, 6, 1.05],
       [17.2, 5.2, 1.3, 1.0, .55, .9, 7, 1.15], [15.4, -1.0, .9, 1.2, .6, 2.2, 0, .65], [18.4, -.6, .9, 1.4, -.58, 3.9, 1, .6],
       [16.0, 5.6, 1.0, .8, .62, 5.6, 4, .6], [17.8, 4.0, .8, 1.0, -.66, 1.2, 2, .55], [15.8, -3.2, .8, .7, .7, 4.6, 3, .55],
       [17.0, -.2, 2.2, 2.6, -.3, 0., 5, .7]]
DAN = [[round(16.7 + (d[0] - 16.75) * 1.2, 2), round(1.15 + (d[1] - 1.25) * 1.14, 2), round(d[2] * 1.2, 2), round(d[3] * 1.14, 2)] + d[4:] for d in DAN]   # gian dan ca theo ho moi
c = c.replace('[sub_resource', f'[ext_resource type="Script" path="res://canh/trung_chau/hau_uyen/ho_song.gd" id="s_ho"]' + NL + f'[ext_resource type="Texture2D" path="{RES}nuoc_o.png" id="t_nuoc_o"]' + NL + f'[ext_resource type="Texture2D" path="{RES}koi.png" id="t_koi"]' + NL + NL + '[sub_resource', 1)
c = c.rstrip() + NL + NL + f'[node name="HoSong" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_ho"){NL}muc_tieu = NodePath("../NhanVat"){NL}anh_mask = ExtResource("t_nuoc_o"){NL}sau_ban_do = {D0:g}{NL}dan = {DAN}{NL}anh_koi = ExtResource("t_koi"){NL}lan_noi = true{NL}co_koi = 1.3' + NL
c = c.replace('muc_tieu = NodePath("../NhanVat")' + NL + NL + '[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")' + NL + 'anh_hoa = ExtResource("t_la")' + NL + NL + '[node name="ChienDau"')
assert 'anh_hoa' in c
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.18').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
open(OUT + 'thien_co_cac.tscn', 'w', encoding='utf8', newline='\n').write(c)
print(n, 'vat the')

# so do bo cuc de duyet: nen + nhan vung
so = nen.resize((NW // 2, ND // 2)); d = ImageDraw.Draw(so)
def nhan(x, z, s):
    X, Z = px(x, z); d.text((X // 2 - 3 * len(s), Z // 2 - 6), s, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
nhan(0, -15, 'Thu lau 2 tang (nen cao)'); nhan(-16, -15, 'Ngan hanh'); nhan(16, -15, 'Ngan hanh')
nhan(-1, -2, 'Bang cao thi'); nhan(-9, -5, 'Ke sach'); nhan(-9, 8, 'Bia da'); nhan(4, 9, 'Sap hang')
nhan(16.7, 1, 'Ho vuong'); nhan(-19, 4.6, '<- Ngu Hanh Dien'); nhan(0, 21, 'v Cho Dong'); nhan(0, -21.5, 'Tuong bac + rung + nui')
so.save(VT + 'so_do_buoc1.png')
print('buoc 1 xong', nen.size)
import noi_ban_do; noi_ban_do.them('thien_co_cac', OUT + 'thien_co_cac.tscn')   # cong chuyen canh (13/12)
