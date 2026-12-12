"""Ban do 3 - Hau uyen (Trung Chau), theo phuong an 3B, bo cuc lai theo phuong an A (ho hat dau, vo truong bat giac).
   python tools/hau_uyen.py <thu-muc-project>
   Ho sen lon giua vuon; dao giua co thuy ta bat giac; cau vom phia tay, duong da phia dong va nam.
   Bac: tuong thanh + cong Thuy mon (ra Ben do).  Nam: loi ve Ngu Hanh Dien.  Tay bac: dai da co mieu rua.
   Nen ho: cat tu kho/ban_do/xxlyz3/050.png.  Do vat: kho (xxlyz3/050, tien-kiem-van-tam 1a00000c/d/e) -> PixelLab
   (gen_ai/ban_do/trung_chau/hau_uyen/ai)."""
import sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from ban_do import *

G = sys.argv[1]; NG = G + '/gen_ai/ban_do/trung_chau/'; VH = NG + 'hau_uyen/ai/'
OUT = G + '/canh/trung_chau/hau_uyen/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/trung_chau/hau_uyen/'
rng = np.random.default_rng(33)

W0, D0 = 48, 66; NW, ND = round(W0 / U), round(D0 / U); TW, TH = NW // T, ND // T
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- bo cuc (don vi) - phuong an A: ho hat dau, dao bat giac giua ----------------
ZT = -18.0                                    # tuong bac
TT = float(os.environ.get('TT', '1.8'))
TTK = os.environ.get('TTK', '1')               # 1: thuy ta dung khoi that thay tam anh       # co thuy ta giua ho
PA = os.environ.get('PA', '0')                # 0: phang nhu cu (user chon 12/12); A ha nuoc; B ha nuoc + lan can dung; C nuoc sau hon
HN = {'0': 0., 'A': -.6, 'B': -.6, 'C': -1.0}[PA]       # do cao mat nuoc (mat gach, cau, vo truong o y = 0)
DAO = (0.0, 1.5); RD = 7.2                    # vo truong bat giac: tam, ban kinh dinh
TT_Z = DAO[1] - RD * np.cos(np.radians(22.5)) + 1.6   # chan thuy ta o mom bac dao
BO = [(-19, -10), (-12, -13.2), (-5.5, -11.2), (2, -13.4), (9, -12.6), (13.4, -9.6), (14.6, -6.2), (19.6, -3.4), (19.2, 3.6),
      (15.6, 7.6), (17.8, 12.4), (11, 14.2), (5.2, 12.0), (-1.5, 15.0), (-9, 15.2), (-14.6, 11.6), (-16.6, 7.4), (-21.2, 3.4), (-20.4, -4.2)]   # bo ho, khong doi xung
CAU = {'bac': ((0, -11.9), (0, DAO[1] - RD * .92)), 'nam': ((0, DAO[1] + RD * .92), (0, 15.9)),
       'tay': ((-18.9, DAO[1]), (-RD * .92, DAO[1])), 'dong': ((RD * .92, DAO[1]), (18.9, DAO[1]))}

# ---------------- manh nen tu kho ----------------
K = Image.open(G + '/kho/ban_do/xxlyz3/050.png').convert('RGB')
AO = Image.open(NG + 'hau_uyen/goc/ao_ngoc_bich.png').convert('RGB')   # ao sen kho tien-kiem-van-tam/1c000009, nuoc doi sang ngoc bich
def bo_nuoc_ao(im):                                     # xoa mau nuoc ngoc bich, giu la sung/sen va bong cua chung
    a = np.array(im.convert('RGBA')).astype(int); w = np.array(AO.crop((112, 104, 128, 118))).reshape(-1, 3).astype(int).mean(0)
    a[np.abs(a[..., :3] - w).sum(-1) < 26, 3] = 0
    return Image.fromarray(a.astype(np.uint8))
def bo_hoa_bet(im):                                     # user 12/12: hoa sen ve nam bet tren nuoc -> xoa hoa hong, giu la; hoa dung rieng (SEN_DUNG)
    a = np.array(im).astype(int); a[(a[..., 0] > a[..., 1] + 45) & (a[..., 0] > 140), 3] = 0
    return Image.fromarray(a.astype(np.uint8))
SEN = [bo_hoa_bet(bo_nuoc_ao(AO.crop(b))) for b in ((80, 125, 180, 200), (25, 135, 100, 205), (60, 215, 180, 252), (170, 128, 232, 212))]
def duong_doc(n):                              # duong da doc co lan can (kho 050 x 500..580), n doan 40px
    o = Image.new('RGB', (80, 40 * n))
    for j in range(n): o.paste(K.crop((500, 80, 580, 120)), (0, 40 * j))
    return o
def duong_ngang(n):                            # duong da ngang co lan can (canh tay kho 050), n doan 38px
    o = Image.new('RGB', (38 * n, 80))
    for i in range(n): o.paste(K.crop((184, 228, 222, 308)), (38 * i, 0))
    return o
def lat(o, w, h):
    r = Image.new('RGB', (w, h)); tw, th = o.size
    for j in range(0, h, th):
        for i in range(0, w, tw): r.paste(o, (i, j))
    return r

# ---------------- mat dat: bo o Wang nuoc ngoc bich <-> co (PixelLab pro, mau tu ao kho 1c000009) ----------------
from PIL import ImageDraw, ImageFilter
from scipy import ndimage
def bat_giac(cx, cz, r): return [(cx + r * np.cos(np.radians(22.5 + 45 * i)), cz + r * np.sin(np.radians(22.5 + 45 * i))) for i in range(8)]
mk = Image.new('L', (NW, ND), 0); dr = ImageDraw.Draw(mk)
def bo_luon(pts, n=320, seed=5):                    # noi suy bo ho + nhieu theo goc: vinh, mui dat tu nhien
    q = np.array(pts + pts[:1], float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    t = np.linspace(0, L[-1], n, endpoint=False); x = np.interp(t, L, q[:, 0]); z = np.interp(t, L, q[:, 1])
    cx, cz = x.mean(), z.mean(); g = np.arctan2(z - cz, x - cx); r = np.random.default_rng(seed)
    nh = sum(r.uniform(.25, .9) / f * np.sin(f * g + r.uniform(0, 6.3)) for f in (3, 5, 7, 11, 17))
    return [(xi + (xi - cx) / np.hypot(xi - cx, zi - cz) * d, zi + (zi - cz) / np.hypot(xi - cx, zi - cz) * d) for xi, zi, d in zip(x, z, 2.4 * nh)]
HO = (-18, 18, -11, 15)                                    # ho hinh chu nhat nhu ban dau (user chon 12/12)
dr.rectangle([px(HO[0], HO[2]), px(HO[1], HO[3])], fill=255)
dr = ImageDraw.Draw(mk); dr.polygon([px(x, z) for x, z in bat_giac(DAO[0], DAO[1], RD + .5)], fill=0)
NUOC = np.array(mk) > 0                                    # mat na nuoc theo diem anh
V = np.ones((TH + 1, TW + 1), int)
for r in range(TH + 1):
    for c in range(TW + 1):
        x, z = c * T * U - W0 / 2, r * T * U - D0 / 2
        ngoai = HO[0] - 1.4 < x < HO[1] + 1.4 and HO[2] - 1.4 < z < HO[3] + 1.4; trong = HO[0] < x < HO[1] and HO[2] < z < HO[3]
        V[r, c] = 0 if ngoai and (not trong or NUOC[min(r * T, ND - 1), min(c * T, NW - 1)]) else 1   # nuoc tran qua mep chu nhat roi cat thang
nen = ghep_nen(V, {1: bo_o(NG + 'hau_uyen/o_nen/nuoc_co')}, rng)
import colorsys
A = np.array(nen).astype(float) / 255; hs = np.array([colorsys.rgb_to_hsv(*p) for p in A.reshape(-1, 3)]).reshape(A.shape)
co = (hs[..., 0] > .17) & (hs[..., 0] < .33) & (hs[..., 1] > .3)               # co vang chanh -> xanh diep dam, bot gat
hs[..., 0] = np.where(co, hs[..., 0] + .035, hs[..., 0]); hs[..., 1] = np.where(co, hs[..., 1] * .78, hs[..., 1]); hs[..., 2] = np.where(co, hs[..., 2] * .86, hs[..., 2])
nen = Image.fromarray((np.array([colorsys.hsv_to_rgb(*p) for p in hs.reshape(-1, 3)]).reshape(A.shape) * 255).astype(np.uint8))
# vanh gach lat o quanh ho nhu ban dau (bo o Wang da lat <-> co cua Quang truong, doi sac co) + loi bac ra cong, loi nam vao
VP = np.ones((TH + 1, TW + 1), int)
c2 = lambda x: int(round((x + W0 / 2) * .75)); r2 = lambda z: int(round((z + D0 / 2) * .75))
VP[r2(HO[2] - 3):r2(HO[3] + 3) + 1, c2(HO[0] - 3):c2(HO[1] + 3) + 1] = 0
VP[r2(ZT):r2(HO[2]) + 1, c2(-2.7):c2(2.7) + 1] = 0
VP[r2(HO[3]):TH + 1, c2(-2.7):c2(2.7) + 1] = 0
nen_p = ghep_nen(VP, {1: bo_o(NG + 'o_nen/co_xanh')}, rng)
(x0, z0), (x1, z1) = px(HO[0], HO[2]), px(HO[1], HO[3])
Q = np.array(nen_p).astype(float); L_ = np.array(nen).astype(float)          # dua mau co ngoai vanh ve cung tong co tren dao
def la_co(X): return (X[..., 1] > X[..., 0] + 20) & (X[..., 1] > X[..., 2] + 30)
mq, ml = la_co(Q), la_co(L_) & ~NUOC[:L_.shape[0], :L_.shape[1]]
for ch in range(3): Q[..., ch][mq] = (Q[..., ch][mq] - Q[..., ch][mq].mean()) / Q[..., ch][mq].std() * L_[..., ch][ml].std() + L_[..., ch][ml].mean()
nen_p = Image.fromarray(np.clip(Q, 0, 255).astype(np.uint8))
nen_p.paste(nen.crop((x0, z0, x1, z1)), (x0, z0)); nen = nen_p
A = np.array(nen).astype(float)                              # bong mep da: nuoc toi dan 7px sat thanh ho (gach cao hon mat nuoc)
for i in range(7):
    f = .58 + .06 * i
    for sl in ((slice(z0 + i, z0 + i + 1), slice(x0 + i, x1 - i)), (slice(z1 - 1 - i, z1 - i), slice(x0 + i, x1 - i)),
               (slice(z0 + i, z1 - i), slice(x0 + i, x0 + i + 1)), (slice(z0 + i, z1 - i), slice(x1 - 1 - i, x1 - i))):
        A[sl] *= f
nen = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))
A = np.array(nen).astype(float); r_, g_, b_ = A[..., 0], A[..., 1], A[..., 2]
la_nuoc = (g_ > r_ + 25) & (b_ > r_ + 15) & (g_ < 175)                     # diem anh nuoc ngoc bich
sau = ndimage.distance_transform_edt(la_nuoc); k = np.clip((sau - 10) / 110, 0, 1)[..., None]
A = np.where(la_nuoc[..., None], A * (1.08 - .42 * k) + np.array([0, 6, 4]) * (1 - k), A)   # nong sang o bo, sau toi o long ho
NM = os.environ.get('NM', 'E')                                                  # bang mau nuoc (nong, sau); user chon B 12/12
BANG_NUOC = {'A': ((92, 150, 152), (28, 72, 92)), 'B': ((112, 172, 178), (30, 84, 110)), 'C': ((98, 142, 112), (32, 72, 60)), 'D': ((116, 142, 142), (46, 66, 74))}
if NM == 'E':                                                                           # bang 5 mau user gui 12/12: ven bo -> nong -> chinh -> sau, phan sang
    _dn = ndimage.distance_transform_edt(NUOC)[:A.shape[0], :A.shape[1]]; _t = np.clip((_dn - 4) / 200, 0, 1) ** .75
    _st = np.array([0, .12, .42, 1.]); _mc = np.array([[0x86, 0xB9, 0xA2], [0x53, 0x9F, 0x98], [0x36, 0x7D, 0x7E], [0x28, 0x5E, 0x65]], float)
    _C = np.stack([np.interp(_t, _st, _mc[:, ch]) for ch in range(3)], -1)
    _l = A.mean(-1); _r = _l / (_l[la_nuoc].mean() + 1e-6)
    _B = _C * (1 + (_r[..., None] - 1) * .55)                                            # giu van song nhung diu lai
    _hl = np.clip((_r - 1.16) / .2, 0, 1)[..., None]; _B = _B * (1 - _hl) + np.array([0xC1, 0xDE, 0xD0], float) * _hl   # dinh song phan sang
elif NM == '0':
    _x = A.mean(-1, keepdims=True); _B = (_x + (A - _x) * .6) * .97 + np.array([-2., 0, 3])                # user 12/12: bot xanh ngoc
else:                                                                                   # gan lai mau theo do sau, giu van song bang do sang tuong doi
    _l = A.mean(-1, keepdims=True); _r = _l / (_l[la_nuoc].mean() + 1e-6)
    _dn = ndimage.distance_transform_edt(NUOC)[:A.shape[0], :A.shape[1]]; _k = (np.clip((_dn - 8) / 170, 0, 1) ** .7)[..., None]                      # sau dan rong hon: giua ho sam ro
    _n, _s = (np.array(c, float) for c in BANG_NUOC[NM]); _B = (_s + (_n - _s) * (1 - _k)) * _r
A = np.where(la_nuoc[..., None], _B, A)
nen = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))
# ---- bong phan chieu (user 12/12): cay dao bo bac, cot den bo bac, da Thai Ho; lat nguoc, keo 1.54 (doc/sau), gon song ngang ----
MAU_SAU = np.array([0x28, 0x5E, 0x65], float)
def phan_chieu(k, x, z, manh=.62):
    im = Image.open(VH + k + '.png').convert('RGBA'); im = im.crop(im.getbbox())
    im = im.transpose(Image.FLIP_TOP_BOTTOM).resize((im.width, round(im.height * 1.54)), Image.NEAREST)
    a = np.array(im).astype(float); H_, W_ = a.shape[:2]
    X0, Z0 = px(x, z); X0 -= W_ // 2
    for r in range(H_):                                         # gon song: moi hang lech ngang vai diem anh
        a[r] = np.roll(a[r], int(round(2 * np.sin(r / 3.2) * min(1, r / 20))), axis=0)
    a[..., 3] *= manh * np.clip((1 - np.arange(H_) / H_) / .45, 0, 1)[:, None]
    a[1::4, :, 3] *= .45                                        # vach nuoc ngang thua: kieu pixel, khong ban that
    B_ = np.array(nen).astype(float)
    for r in range(H_):
        Z_ = Z0 + r
        if not 0 <= Z_ < B_.shape[0]: continue
        for c_ in range(W_):
            X_ = X0 + c_
            if not 0 <= X_ < B_.shape[1] or not la_nuoc[Z_, X_] or a[r, c_, 3] < 8: continue
            t_ = a[r, c_, 3] / 255; mau = a[r, c_, :3] * .72 + MAU_SAU * .28
            B_[Z_, X_] = B_[Z_, X_] * (1 - t_) + mau * t_
    return Image.fromarray(B_.astype(np.uint8))
for x, z in ((-15.2, -12.4), (15.2, -12.4)): nen = phan_chieu('cay_dao', x, z - .2)
for s_ in (-2.0, 2.0): nen = phan_chieu('cot_den_da', s_, HO[2] - .3, .5)
for x, z in ((-12.0, 8.6), (11.6, -6.8), (12.8, 9.4), (-9.6, -7.6)): nen = phan_chieu('da_thai_ho', x, z, .5)
SEN_MASK = np.zeros(NUOC.shape, bool)
for i in range(16):                                         # cum sung/sen ven bo va quanh dao, tranh loi cau
    s = SEN[i % len(SEN)]; s = s.transpose(Image.FLIP_LEFT_RIGHT) if rng.random() < .5 else s
    for _ in range(60):
        X, Z = int(rng.integers(0, NW - s.width)), int(rng.integers(0, ND - s.height))
        cx, cz = (X + s.width / 2) * U - W0 / 2, (Z + s.height / 2) * U - D0 / 2
        if not NUOC[Z:Z + s.height, X:X + s.width].all() or abs(cx) < 3.4 or abs(cz - DAO[1]) < 3.4: continue
        if sau[Z + s.height // 2, X + s.width // 2] > 90: continue          # sen o vung nong
        nen.paste(s, (X, Z), s); SEN_MASK[Z:Z + s.height, X:X + s.width] |= np.array(s)[..., 3] > 0; break
SN = Image.open(VH + 'sen_no.png').convert('RGBA'); SN = SN.crop(SN.getbbox())
_t = np.array(SN).astype(float); _t[..., 0] = np.minimum(255, _t[..., 0] * 1.04 + 18); _t[..., 2] = np.minimum(255, _t[..., 2] * 1.02 + 14)
SNS = [SN, SN.transpose(Image.FLIP_LEFT_RIGHT), Image.fromarray(_t.astype(np.uint8))]     # sen hong, lat, hong phan nhat
n_sen = 0; SEN_DUNG = []
for _ in range(4000):                                       # sen no (user 12/12): bam quanh cum sung va vung nong
    if n_sen >= 26: break
    s = SNS[n_sen % 3]; X, Z = int(rng.integers(0, NW - s.width)), int(rng.integers(0, ND - s.height))
    cx, cz = (X + s.width / 2) * U - W0 / 2, (Z + s.height / 2) * U - D0 / 2
    if not NUOC[Z:Z + s.height, X:X + s.width].all() or abs(cx) < 3.0 or abs(cz - DAO[1]) < 2.6 or np.hypot(cx - DAO[0], cz - DAO[1]) < 8.6: continue
    if sau[Z + s.height // 2, X + s.width // 2] > 110 and not SEN_MASK[max(0, Z - 30):Z + s.height + 30, max(0, X - 30):X + s.width + 30].any(): continue
    la_ = s.crop((0, 21, s.width, s.height)); nen.paste(la_, (X, Z + 21), la_)     # chi la nam tren nuoc
    SEN_MASK[Z:Z + s.height, X:X + s.width] |= np.array(s)[..., 3] > 0; n_sen += 1
    SEN_DUNG.append((n_sen % 3, (X + s.width / 2) * U - W0 / 2, (Z + 24) * U - D0 / 2))   # hoa + cuong dung thang tai giua la
_o = (NUOC & ~SEN_MASK)[:ND // 12 * 12, :NW // 12 * 12].reshape(ND // 12, 12, NW // 12, 12).mean((1, 3)) > .85
DI = np.zeros((ND // 12, NW // 12), bool)                   # luoi di duoc 0.5 don vi (cau)
def dan(im, x, z, goc_tren_trai=False):
    X, Z = px(x, z)
    if not goc_tren_trai: X -= im.width // 2; Z -= im.height // 2
    nen.paste(im, (X, Z), im if im.mode == 'RGBA' else None); DI[max(0, Z // 12):(Z + im.height) // 12, max(0, X // 12):(X + im.width) // 12] = True
    return X, Z
# vo truong bat giac B (gach lat bat giac kho 1a00000d + dia bat quai PixelLab), user chon 12/12
san = Image.open(VH + 'vo_truong_B.png').convert('RGBA'); dan(san, *DAO)
RV = (san.width / 2 - 2) * U * np.cos(np.radians(22.5))     # khoang cach tam -> canh phang cua vo truong
def keo(im, L, doc):
    """cau tu anh PixelLab: giu 40px bac them hai dau, lap doan giua cho du chieu dai L (px)"""
    if doc:
        dau, giua, cuoi = im.crop((0, 0, im.width, 40)), im.crop((0, 40, im.width, im.height - 40)), im.crop((0, im.height - 40, im.width, im.height))
        o = Image.new('RGBA', (im.width, L)); y = 40
        while y < L - 40: o.paste(giua, (0, y)); y += giua.height
        o.paste(dau, (0, 0)); o.paste(cuoi, (0, L - 40)); return o
    return keo(im.rotate(90, expand=True), L, True).rotate(-90, expand=True)
# 4 duong da co lan can (kho xxlyz3/050) nhu ban truoc - user bo cau PixelLab 12/12; phia tay co cau vom
cat_ = lambda im, w, doc=False: im.crop((0, 0, im.width, w) if doc else (0, 0, w, im.height))
def duong_bn(z0, z1):
    L = round((z1 - z0) / U); d = cat_(duong_doc(L // 40 + 1), L, True); dan(d, -d.width * U / 2, z0, True)
duong_bn(HO[2] - .3, DAO[1] - RV + .6)                                               # duong bac
duong_bn(DAO[1] + RV - .6, HO[3] + .3)                                               # duong nam
L = round((HO[1] + .3 - (RV - .6)) / U); dd = cat_(duong_ngang(L // 38 + 1), L); dan(dd, RV - .6, DAO[1] - dd.height * U / 2, True)   # duong dong
cau = Image.open(VH + 'cau_vom.png').convert('RGBA')
_c = np.array(cau).astype(float); _m = _c[..., 3] > 0; _d = np.array(duong_doc(1)).astype(float).reshape(-1, 3)
for ch in range(3):                                         # dua tong da xam cua cau vom ve tong kem cua duong da kho 050
    v = _c[..., ch][_m]; _c[..., ch][_m] = np.clip((v - v.mean()) / (v.std() + 1e-6) * _d[:, ch].std() + _d[:, ch].mean(), 0, 255)
cau = Image.fromarray(_c.astype(np.uint8))
CX = -RV + .6 - cau.width * U / 2                                                    # cau vom sat vo truong
L = round((CX - cau.width * U / 2 + .2 - (HO[0] - .3)) / U); dt = cat_(duong_ngang(L // 38 + 1), L); dan(dt, HO[0] - .3, DAO[1] - dt.height * U / 2, True)  # duong tay
X, Z = px(CX, DAO[1] - .1); X -= cau.width // 2; Z -= cau.height // 2
nen.paste(cau, (X, Z), cau); DI[Z // 12 + 2:(Z + cau.height) // 12 - 2, X // 12:(X + cau.width) // 12] = True
_X, _Z = px(DAO[0], DAO[1] + 1.5 - 30 * U * TT)                       # bong tiep dat duoi thuy ta: elip toi, mep mem
_yy, _xx = np.mgrid[0:nen.height, 0:nen.width]
_e = ((_xx - _X) / (66. * TT)) ** 2 + ((_yy - _Z) / (40. * TT)) ** 2
_k = np.clip((1.15 - _e) / .5, 0, 1) * (0 if TTK == '1' else .42)   # thuy ta khoi: bong that tu mat troi
_N = np.array(nen).astype(float); _N[..., :3] *= (1 - _k[..., None]); nen = Image.fromarray(_N.astype(np.uint8))
nen.save(OUT + 'nen.png')
Image.fromarray((ndimage.binary_erosion(_o[:DI.shape[0], :DI.shape[1]] & ~DI, iterations=2) * 255).astype(np.uint8)).save(OUT + 'nuoc_o.png')   # luoi 0.5 don vi: nuoc trong (khong sen, cau, duong) cho ca va gon song

# ---------------- mo hinh ----------------
at = Atlas(); MH = {}
def anh(k): im = Image.open(VH + k + '.png').convert('RGBA'); return im.crop(im.getbbox())
for k, goc in (('da_thai_ho', 80), ('mieu_rua', 84), ('cot_den_da', 88), ('cay_dao', 86), ('tung', 88), ('truc', 88), ('dao_co_thu', 86), ('da_reu', 82)):
    m = M(at); im = anh(k); dai(m, im, 0, im.height, 0, 0, goc); MH[k] = m
tt = anh('thuy_ta_hu');                        # user chon thuy ta B 12/12
m = M(at); y, z = dai(m, tt, 70, tt.height, 0, 0, 40); dai(m, tt, 0, 70, y, z, 58); m.v = [np.asarray(q_) * TT for q_ in m.v]; MH['thuy_ta'] = m   # TT: co thuy ta (user 12/12 che be)
HV_TT = None
for j_, im_ in enumerate(SNS):                  # hoa sen dung (cat phan hoa + cuong, bo la)
    m = M(at); dai(m, im_, 0, 23, 0, 0, 90); MH[f'sen_dung{j_}'] = m
if TTK == '1':                                  # user 12/12: thuy ta khoi that (cot, lan can, mai 8 mat), to ~1.8
    from ban_do import thuy_ta_khoi
    CG_ = anh('cong_hu'); TLD = Image.open(NG + 'thien_co_cac/ai/thu_lau_D.png').convert('RGBA')
    KV_ = Image.open(G + '/kho/ban_do/tien-kiem-van-tam/1a00000d.png').convert('RGBA')
    RTT = 3.4 * TT / 1.8; X_, Z_ = px(*DAO); r_ = round(RTT / U) + 2
    m = M(at)
    HV_TT = thuy_ta_khoi(m, RTT, 3.0 * TT / 1.8, CG_.crop((17, 40, 33, 85)), TLD.crop((40, 140, 290, 165)),
                         Image.open(VH + 'tuong_A.png').convert('RGBA').crop((0, 20, 120, 30)), CG_.crop((40, 13, 72, 27)),
                         KV_.crop((240, 178, 312, 190)), nen.crop((X_ - r_, Z_ - r_, X_ + r_, Z_ + r_)).convert('RGBA'),
                         CG_.crop((40, 13, 72, 27)), hb=12 * U / .839)   # lan can = song go do nhu dau hoi cong
    MH['thuy_ta'] = m   # than nga 40 do cho san dinh nam sat dat (user 12/12: het lo lung)
cg = anh('cong_hu');                           # cong A, da xoa chu gia
m = M(at); y, z = dai(m, cg, 40, cg.height, 0, 0); dai(m, cg, 0, 40, y, z, 62); MH['cong_thuy'] = m
m = M(at); TW = Image.open(VH + 'tuong_A.png').convert('RGBA').crop((0, 8, 360, 80))   # tuong A: ngoi xanh den, vua sang
for x0, x1 in ((-24., -6.6), (6.6, 24.)):                                       # cung hinh hoc tuong Quang truong
    x = x0
    while x < x1 - .01:
        w = min(15., x1 - x); c1 = round(w * 24); xc = x + 7.5
        y, z = dai(m, TW, 22, 72, 0, 0, 90, 0, c1, xc); dai(m, TW, 0, 22, y, z, 30, 0, c1, xc); x += w
MH['tuong_hu'] = m
# ---- khoi: mat nuoc ha xuong HN, thanh gach dung quanh ho / dao / cau; lan can dung tren cau dong-tay ----
KV = Image.open(G + '/kho/ban_do/tien-kiem-van-tam/1a00000d.png').convert('RGB')
TUONG = KV.crop((240, 180, 320, 180 + max(8, round(-HN * .839 * 24))))       # mat tuong gach duoi lan can ho kho 1a00000d
O = (NUOC[6::12, 6::12][:DI.shape[0], :DI.shape[1]] & ~DI)                     # o nuoc 0.5 don vi
m = M(at); ax_, ay_ = at.patch(TUONG); th_ = TUONG.height; k_ = 0
X_ = lambda j: -W0 / 2 + j * .5; Z_ = lambda i: -D0 / 2 + i * .5
def tg(bl, br, tr, tl, n):
    global k_
    u0 = ax_ + (k_ * 12) % 68; k_ += 1; m.quad(bl, br, tr, tl, (u0 + .02, ay_ + .02, u0 + 12 - .02, ay_ + th_ - .02), n)
for i in range(O.shape[0]):
    for j in range(O.shape[1]):
        if not O[i, j]: continue
        x, z = X_(j), Z_(i)
        if i > 0 and not O[i - 1, j]: tg((x, HN, z), (x + .5, HN, z), (x + .5, 0, z), (x, 0, z), (0, 0, 1))
        if j > 0 and not O[i, j - 1]: tg((x, HN, z + .5), (x, HN, z), (x, 0, z), (x, 0, z + .5), (1, 0, 0))
        if j + 1 < O.shape[1] and not O[i, j + 1]: tg((x + .5, HN, z), (x + .5, HN, z + .5), (x + .5, 0, z + .5), (x + .5, 0, z), (-1, 0, 0))
MH['thanh_da'] = m
if PA in 'BC':
    BAL = KV.crop((240, 148, 320, 180)); m = M(at)
    for x0_, x1_ in ((HO[0] - .9 + 40 * U, -RV + .5 - 40 * U), (RV - .5 + 40 * U, HO[1] + .9 - 40 * U)):
        for zb in (DAO[1] - 56 * U + .05, DAO[1] + 56 * U - .05): dai_lap(m, BAL, x0_, x1_, 0, zb)
    MH['lan_can_dt'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png'); print('atlas dung', at.cur[1] + at.cur[2], 'px')

# ---------------- xep vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('cong_thuy', 0, ZT + .3)
for s in (-1, 1): add('tuong_hu', s * 27.9, ZT)                                     # tuong chua khoang cong |x| < 3.9
add('thuy_ta', DAO[0], DAO[1] + (0 if TTK == '1' else 1.5))
for j_, x_, z_ in SEN_DUNG: add(f'sen_dung{(j_ - 1) % 3}', x_, z_)                                            # user 12/12: thuy ta vao giua dao
if PA != '0': add('thanh_da', 0, 0)
if PA in 'BC': add('lan_can_dt', 0, 0)                                                 # thuy ta o mom bac dao, chua san danh phia nam
RUA = (-5.4, -15.2)                                                             # user 12/12 chon B: canh cong bac, ben trai loi vao
add('mieu_rua', *RUA); add('mieu_rua', -RUA[0], RUA[1])   # doi rua hai ben cong bac (user 12/12)
add('cay_dao', -15.2, 17.0); add('cay_dao', 15.2, 17.0)   # 4 dao thanh 4 goc, thang hang voi cap bo bac (user 12/12)
for x, z in ((-15.2, -12.4), (15.2, -12.4)): add('cay_dao', x, z)   # dao bo bac, soi bong xuong ho; lech khoi da Thai Ho (user 12/12)
for x, z in ((-12.0, 8.6), (11.6, -6.8), (12.8, 9.4), (-9.6, -7.6)): add('da_thai_ho', x, z, y=HN)  # da Thai Ho trong ho
for s_ in (-2.0, 2.0):                                                         # cot den da hai ben dau loi, doi xung qua truc loi
    add('cot_den_da', s_, HO[3] + 1.5)                                           # loi nam: cach mep ho 1.5, cach truc loi 2.0
    add('cot_den_da', s_, HO[2] - .3)                                            # loi bac: dung ngay cho loi gap bo, nhin nhu loi nam
for x_ in (HO[0] - .5, HO[1] + .5):                                              # loi tay, dong: hai ben dau cau, ngay cho cau gap bo
    add('cot_den_da', x_, DAO[1] - 1.5); add('cot_den_da', x_, DAO[1] + 1.9)
# ---- cum cay tu nhien (user duyet 12/12: tung, truc, dao co thu, da reu) ----
def cum(cx, cz, loai, r=1.6):
    """mot cum: cay dau tien o tam, cac cay sau rai quanh tam, lech ngau nhien; cay sau (z nho) ve truoc"""
    for i, k in enumerate(loai):
        g = rng.uniform(0, 6.3); d = 0 if i == 0 else rng.uniform(.6, r)
        add(k, cx + d * np.cos(g), cz + d * np.sin(g) * .6)
for z, n in ((ZT - 1.6, 0), (ZT - 3.0, 1)):                                     # rung sau tuong: tung, dao, cay cu xen ke, chua khung cong
    x = -23 + n * 1.5
    while x < 23.5:
        if abs(x) > 5.0:
            k = ['tung', 'dao_co_thu', 'thong', 'tung', 'cay_co', 'phong'][int(rng.integers(6))]
            add(k, x + rng.uniform(-.5, .5), z + rng.uniform(-.5, .5), q=0 if k in ('tung', 'dao_co_thu') else rng.uniform(-25, 25))
        x += rng.uniform(2.4, 3.8)
for s_ in (-1, 1):                                                              # rung hai ben ngoai bien (user 12/12: het vung trang)
    for n, xb in enumerate((25.6, 28.2, 30.8)):
        z = ZT - 4 + n * 1.2
        while z < 24:
            k = ['tung', 'thong', 'cay_co', 'phong', 'thong', 'dao_co_thu'][int(rng.integers(6))]
            add(k, s_ * (xb + rng.uniform(-.6, .6)), z, q=0 if k in ('tung', 'dao_co_thu') else rng.uniform(-25, 25))
            z += rng.uniform(2.2, 3.4)
cum(-22.4, -15.6, ['dao_co_thu', 'truc', 'truc', 'da_reu'], 1.8)                  # goc tay bac: dao co thu + khom truc sat tuong
cum(22.6, -15.4, ['tung', 'truc', 'truc', 'truc'], 1.5)                          # goc dong bac: tung + khom truc
cum(-22.9, -7.0, ['truc', 'truc', 'truc'], 1.4)                                  # bo tay: khom truc
cum(-22.8, 1.0, ['tung', 'da_reu'], 1.2)
cum(-22.7, 9.0, ['dao_co_thu', 'cay_dao'], 1.5)
cum(22.8, -6.0, ['dao_co_thu', 'da_reu'], 1.3)                                   # bo dong
cum(22.9, 4.6, ['truc', 'truc', 'tung'], 1.5)
cum(22.6, 12.4, ['tung', 'cay_dao'], 1.4)
cum(-20.0, 20.6, ['dao_co_thu', 'bui', 'hoa_do'], 1.8)                           # goc nam
cum(19.8, 20.8, ['tung', 'da_reu', 'bui'], 1.6)
x = -22.0                                                                      # mep nam: bui thanh cum, chua loi ve Ngu Hanh Dien
while x < 22:
    for i in range(int(rng.integers(1, 4))):
        if abs(x) > 3.6:
            add(['bui', 'hoa_do', 'bui'][int(rng.integers(3))], x + rng.uniform(-.2, .2), 20.4 + rng.uniform(-.4, .8), q=rng.uniform(-30, 30))
            if rng.random() < .45: add(['bui', 'hoa_do'][int(rng.integers(2))], x + rng.uniform(-.6, .6), 21.8 + rng.uniform(-.3, .5), q=rng.uniform(-30, 30))
        x += rng.uniform(.9, 1.5)
    x += rng.uniform(1.4, 3.6)

# chan nuoc: o 0.5 don vi ma ca o la nuoc (chua mep bo) va khong phai cau -> gop thanh hop theo hang
hop = []; NUOC_O = ndimage.binary_erosion(NUOC, iterations=6)[::12, ::12][:DI.shape[0], :DI.shape[1]] & ~DI
for i in range(NUOC_O.shape[0]):
    j = 0
    while j < NUOC_O.shape[1]:
        if not NUOC_O[i, j]: j += 1; continue
        k = j
        while k < NUOC_O.shape[1] and NUOC_O[i, k]: k += 1
        w = (k - j) * .5; hop.append((round(w, 2), .5, round(-W0 / 2 + j * .5 + w / 2, 2), round(-D0 / 2 + i * .5 + .25, 2))); j = k
P.append(('chan_nuoc', 0, 0, 0, 0)); open(OUT + 'trong.obj', 'w', newline='\n').write('v 0 0 0\nv 0 0 0\nv 0 0 0\nf 1 2 3\n')

MOI = list(MH)
mesh = {k: RES + f'{k}.obj' for k in MOI}; mesh['chan_nuoc'] = RES + 'trong.obj'
mesh.update({k: f'res://canh/mo_hinh/{k}.obj' for k in ('thong', 'phong', 'cay_co', 'bui', 'hoa_do')})
HV = dict(thuy_ta=HV_TT or [(.8 * TT, .8 * TT, -1.8 * TT, -.6 * TT), (.8 * TT, .8 * TT, 1.8 * TT, -.6 * TT)], mieu_rua=[(1.6, 1.0, 0, -.2)], da_thai_ho=[(2.2, 1.2, 0, -.2)], cot_den_da=[(.7, .6, 0, -.1)], cay_dao=[(.9, .8, 0, -.1)], tung=[(.8, .8, 0, -.1)], truc=[(1.0, .6, 0, -.1)], dao_co_thu=[(1.2, .9, 0, -.1)], da_reu=[(1.6, .9, 0, -.2)],
          cong_thuy=[(.9, .9, -3.4, -.2), (.9, .9, 3.4, -.2)], thong=[(.8, .8, 0, 0)], phong=[(.8, .8, 0, 0)], cay_co=[(1.4, 1.4, 0, 0)],
          bui=[(1.1, .9, 0, 0)], hoa_do=[(1.5, .9, 0, 0)], chan_nuoc=hop)
n = viet_canh(G, 'HauUyen', RES + 'nen.png', W0, D0, spawn=(0, 18.6), gioi_min=(-21.5, ZT + 1.4), gioi_max=(21.5, 19.4),
              quai=False, cam_z=48.8, vat=P, mesh=mesh,
              vat_lieu={'mat_hu': (RES + 'bang_mau.png', MOI)},
              hop_va_cham=HV, den=('cot_den_da', 'thuy_ta', 'cong_thuy'), out=OUT + 'hau_uyen.tscn')
# mat dat: thay PlaneMesh bang luoi co o nuoc ha thap (uv giu nhu PlaneMesh cu)
with open(OUT + 'mat_dat.obj', 'w', newline='\n') as f_:
    V_, T_ = [], []
    for i in range(O.shape[0]):
        j = 0
        while j < O.shape[1]:
            k = j
            while k < O.shape[1] and O[i, k] == O[i, j]: k += 1
            y = HN if O[i, j] else 0.; x0, x1, z0, z1 = X_(j), X_(k), Z_(i), Z_(i + 1)
            q = [(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)]
            for a_ in (0, 1, 2, 0, 2, 3): V_.append(q[a_]); T_.append(((q[a_][0] + W0 / 2) / W0, 1 - (q[a_][2] + D0 / 2) / D0))
            j = k
    for v in V_: f_.write('v %.3f %.3f %.3f\n' % v)
    for t in T_: f_.write('vt %.5f %.5f\n' % t)
    f_.write('vn 0 1 0\n')
    for i in range(1, len(V_) + 1, 3): f_.write('f ' + ' '.join(f'{a_}/{a_}/1' for a_ in (i, i + 1, i + 2)) + '\n')
c = open(OUT + 'hau_uyen.tscn', encoding='utf8').read(); NL = chr(10)
c = c.replace('[sub_resource type="PlaneMesh" id="mesh_nen"]' + NL + 'material = SubResource("mat_nen")' + NL + f'size = Vector2({W0:g}, {D0:g})' + NL, '')
c = c.replace('[ext_resource type="Shader" path="res://canh/khong_khi/nen.gdshader" id="sh_nen"]',
              '[ext_resource type="Shader" path="res://canh/khong_khi/nen.gdshader" id="sh_nen"]' + NL + f'[ext_resource type="ArrayMesh" path="{RES}mat_dat.obj" id="mesh_dat"]')
c = c.replace('mesh = SubResource("mesh_nen")', 'mesh = ExtResource("mesh_dat")' + NL + 'material_override = SubResource("mat_nen")')
assert 'mesh_nen' not in c
# ---- chieu sau (user 12/12): nui xa + nui gan sau rung bac, suong troi, tia nang xuyen cay; bot bloom/mo rieng ban do 3 ----
# nui thuy mac (user 12/12): tranh bia kho xxlyz2 -> PixelLab, tach nen xam, ghep A + lat(A) cho lap khong lo vet noi
_n = np.array(Image.open(VH + 'nui_thuy_mac_B.png').convert('RGB')).astype(float)
_bg = np.median(np.concatenate([_n[:4].reshape(-1, 3), _n[:, :3].reshape(-1, 3)]), 0)
_al = np.clip((np.abs(_n - _bg).sum(-1) - 10) / 34, 0, 1) * 255
_A = np.dstack([_n, _al]); _A = np.concatenate([_A, _A[:, ::-1]], 1)                 # 768 x 128, tuan hoan
Image.fromarray(np.roll(_A, 300, 1).astype(np.uint8)).save(OUT + 'nui_gan.png')
_X = _A.copy(); _X[..., :3] = _X[..., :3] * .62 + np.array([196, 212, 218]) * .38; _X[..., 3] *= .9   # lop xa: nhat, nga khi troi
Image.fromarray(_X.astype(np.uint8)).save(OUT + 'nui_xa.png')
Image.open(VH[:-3] + 'goc/suong_kho.png').convert('RGBA').save(OUT + 'suong.png')
ER = NL.join(f'[ext_resource type="Texture2D" path="{RES}{t_}.png" id="t_{t_}"]' for t_ in ('nui_xa', 'nui_gan', 'suong')) + NL + \
     '[ext_resource type="Shader" path="res://canh/khong_khi/suong.gdshader" id="sh_suong"]' + NL + '[ext_resource type="Shader" path="res://canh/khong_khi/tia_nang.gdshader" id="sh_tia"]' + NL
c = c.replace('[sub_resource', ER + NL + '[sub_resource', 1)
SR = []
for t_, ly in (('nui_xa', 3), ('nui_gan', 4)):
    SR.append(f'[sub_resource type="StandardMaterial3D" id="m_{t_}"]{NL}transparency = 1{NL}shading_mode = 0{NL}albedo_texture = ExtResource("t_{t_}"){NL}texture_filter = 0{NL}uv1_scale = Vector3({ly}, 1, 1)')
for i, (l_, toc, mh) in enumerate(((5, .006, .08), (3, -.004, .3))):
    SR.append(f'[sub_resource type="ShaderMaterial" id="m_suong{i}"]{NL}render_priority = 1{NL}shader = ExtResource("sh_suong"){NL}shader_parameter/anh = ExtResource("t_suong"){NL}shader_parameter/lap = Vector2({l_}, 1){NL}shader_parameter/toc = {toc}{NL}shader_parameter/manh = {mh}')
SR.append(f'[sub_resource type="ShaderMaterial" id="m_tia_hu"]{NL}shader = ExtResource("sh_tia"){NL}shader_parameter/manh = 0.13')
SR.append(f'[sub_resource type="QuadMesh" id="q_tia_hu"]{NL}material = SubResource("m_tia_hu"){NL}size = Vector2(2.4, 14)')
N_ = []
def tam(ten, sr, x, y, z, w, h, rx):
    cr, sn = np.cos(np.radians(rx)), np.sin(np.radians(rx))
    N_.append(f'[node name="{ten}" type="MeshInstance3D" parent="."]{NL}transform = Transform3D(1, 0, 0, 0, {cr:.4f}, {sn:.4f}, 0, {-sn:.4f}, {cr:.4f}, {x:.3f}, {y:.3f}, {z:.3f}){NL}cast_shadow = 0{NL}mesh = SubResource("{ten}_q")')
    SR.append(f'[sub_resource type="QuadMesh" id="{ten}_q"]{NL}material = SubResource("{sr}"){NL}size = Vector2({w:.3f}, {h:.3f})')
U5 = 2.4 / 24                                                                # nui: diem anh to 2.4 lan (user 12/12: nui lon hon)
def nui(ten, sr, h_px, z0, cao, lap):                                         # nui dung sat sau rung: lap khe cong / giua cay, dinh cham mep tren man hinh
    h = cao; w = 768 * h / h_px * lap
    tam(ten, sr, 0, h / 2, z0, w, h, 0)
nui('NuiXa', 'm_nui_xa', 128, -25.6, 7.4, 3)
nui('NuiGan', 'm_nui_gan', 128, -23.7, 5.4, 4)
tam('SuongBac', 'm_suong0', 0, 1.2, -22.6, 70, 3.2, -33)
Image.open(OUT + 'nen.png').convert('RGB').crop((0, 1472, 96, 1568)).save(OUT + 'co_ngoai.png')   # co ngoai bien, lat ra 200 x 200
c = c.replace('[sub_resource', f'[ext_resource type="Texture2D" path="{RES}co_ngoai.png" id="t_co_ngoai"]' + NL + NL + '[sub_resource', 1)
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_co_ngoai"]{NL}albedo_texture = ExtResource("t_co_ngoai"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(50, 50, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_co_ngoai"]{NL}material = SubResource("m_co_ngoai"){NL}size = Vector2(200, 122)')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_troi"]{NL}shading_mode = 0{NL}albedo_color = Color(0.85, 0.9, 0.91, 1)')
SR.append(f'[sub_resource type="QuadMesh" id="q_troi"]{NL}material = SubResource("m_troi"){NL}size = Vector2(220, 30)')
N_.append(f'[node name="TroiBac" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, 13, -28.5){NL}cast_shadow = 0{NL}mesh = SubResource("q_troi")')   # troi nhat sau nui: khe giua cac dinh nui khong lo co
N_.append(f'[node name="CoNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 39){NL}cast_shadow = 0{NL}mesh = SubResource("q_co_ngoai")')                       # dai suong chan nui / sau tuong
for i, (x, z, q) in enumerate(((-20.5, -13.5, -26), (-16.5, -16.0, -24), (17.5, -15.5, -27), (21.5, -4.5, -25), (-21.5, 5.5, -24))):
    N_.append(f'[node name="TiaCay{i}" type="MeshInstance3D" parent="."]{NL}position = Vector3({x}, 5.2, {z}){NL}rotation_degrees = Vector3(0, 0, {q}){NL}cast_shadow = 0{NL}mesh = SubResource("q_tia_hu")')
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0')   # nui xa khong bi mo khi choi
c = c.replace('glow_intensity = 0.3', 'glow_intensity = 0.18').replace('dof_blur_amount = 0.06', 'dof_blur_amount = 0.035')
c = c.replace('[sub_resource', '[ext_resource type="Script" path="res://canh/trung_chau/hau_uyen/ho_song.gd" id="s_ho"]' + NL + NL + '[sub_resource', 1)
N_.append(f'[node name="HoSong" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_ho"){NL}muc_tieu = NodePath("../NhanVat")')
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
c = c.replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')   # 70 la bong o bac/dong/tay bi cat khi nhin toan canh (user 12/12)
c = c.replace('rotation_degrees = Vector3(-48, -35, 0)', 'rotation_degrees = Vector3(-36, -35, 0)')   # bong dai, dam hon (user 12/12)
c = c.replace('light_energy = 0.8' + NL + 'shadow_enabled', 'light_energy = 0.95' + NL + 'shadow_enabled').replace('ambient_light_energy = 0.42', 'ambient_light_energy = 0.34')
open(OUT + 'hau_uyen.tscn', 'w', encoding='utf8', newline='\n').write(c)
print(n, 'vat the,', len(hop), 'hop chan nuoc, phuong an', PA)
import noi_ban_do; noi_ban_do.them('hau_uyen', OUT + 'hau_uyen.tscn')   # cong chuyen canh (13/12)
