"""Ban do Kim 01 - Bach Ngoc thanh: Dai Tuyen Nguoi (theo anh chot gen_ai/ban_do/kim/y_tuong/dai_tuyen_nguoi_chot.png).
   py tools/kim_dai_tuyen.py <thu-muc-project> [so_do]
   Bac: tuong thanh trang + cong mai vang (len Kim Dien).  Giua: dai dau vuong da trang vien vang, bac 4 phia,
   4 chau lua o 4 goc, cot co giua.  Tay/Dong: khan dai go phu tuyet.  Goc tay bac: lo ren; goc dong bac: lieu hang.
   Tay -> Pho Ren Kiem, Dong -> Cho Tuyet, Nam: cong 2 lau den -> Dong Tuyet Trang.  Goc nam: thong tuyet + da."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

G = sys.argv[1]; VT = G + '/gen_ai/ban_do/kim/dai_tuyen_nguoi/'; os.makedirs(VT, exist_ok=True)

# ---------------- bo cuc (don vi, x sang dong, z xuong nam) ----------------
W0, D0 = 48, 44
ZT = -19.0                                  # tuong thanh bac (mat truoc)
CONG_BAC = (-3.0, 3.0)                      # cong mai vang len Kim Dien
DAI = (-8.0, 8.0, -11.0, 1.0, 1.0)          # dai dau: x0, x1, z0, z1, cao
BAC_DAI = [(-2.0, 2.0, 1.0, 3.4, 'nam'), (-2.0, 2.0, -13.4, -11.0, 'bac'),     # bac len dai 4 phia
           (-10.4, -8.0, -7.0, -3.0, 'tay'), (8.0, 10.4, -7.0, -3.0, 'dong')]
CHAU_LUA = [(-7.0, -10.0), (7.0, -10.0), (-7.0, 0.0), (7.0, 0.0)]               # 4 chau lua tren dai
COT_CO = (0.0, -5.0)
KHAN_DAI = [(-19.0, -12.5, -12.0, -1.0), (12.5, 19.0, -12.0, -1.0)]              # khan dai go tay / dong
LO_REN = (-23.5, -17.5, -17.0, -12.0)                                           # goc tay bac
LIEU_HANG = (17.5, 23.5, -17.0, -12.0)                                          # goc dong bac
DUONG_TD = (1.5, 5.5)                                                         # duong tay-dong (z0, z1)
TUONG_NAM = 13.0                                                                # tuong thap phia nam
CONG_NAM = (-4.0, 4.0)
LAU_DEN = [(-5.0, 13.0), (5.0, 13.0)]
COT_CO_NAM = [(-20, 9), (-14, 10), (-9, 11), (9, 11), (14, 10), (20, 9)]
THONG = [(-21, 17), (-16, 19), (-11, 18), (11, 18), (16, 19), (21, 17), (-22, 13), (22, 13)]
CONG = [('Bac', 0, ZT + .8, 'Kim Điện'), ('Tay', -W0 / 2 + .8, sum(DUONG_TD) / 2, 'Phố Rèn Kiếm'),
        ('Dong', W0 / 2 - .8, sum(DUONG_TD) / 2, 'Chợ Tuyết'), ('Nam', 0, D0 / 2 - .8, 'Đồng Tuyết Trắng')]


def so_do():
    S = 14; im = Image.new('RGB', (W0 * S, D0 * S), (205, 210, 218)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 15); f2 = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 12)
    P = lambda x, z: ((x + W0 / 2) * S, (z + D0 / 2) * S)
    def hcn(x0, x1, z0, z1, mau, vien=(40, 40, 50)): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=mau, outline=vien, width=2)
    def chu(x, z, s, ft=f, mau=(20, 20, 30)):
        X, Z = P(x, z); w = d.textlength(s, font=ft); d.text((X - w / 2, Z - 9), s, font=ft, fill=mau, stroke_width=3, stroke_fill=(255, 255, 255))
    for x in range(-24, 25, 4): d.line([*P(x, -22), *P(x, 22)], fill=(190, 195, 205))
    for z in range(-22, 23, 4): d.line([*P(-24, z), *P(24, z)], fill=(190, 195, 205))
    hcn(-24, 24, -22, ZT, (235, 240, 248)); hcn(-24, 24, TUONG_NAM + 1.5, 22, (235, 240, 248))   # tuyet ngoai tuong
    hcn(-24, CONG_BAC[0], ZT - 1, ZT, (150, 150, 160)); hcn(CONG_BAC[1], 24, ZT - 1, ZT, (150, 150, 160))
    hcn(CONG_BAC[0] - 1, CONG_BAC[1] + 1, ZT - 2.5, ZT, (220, 175, 60)); chu(0, ZT - 1.2, 'Cổng mái vàng')
    hcn(-24, -18, DUONG_TD[0], DUONG_TD[1], (180, 180, 190)); hcn(18, 24, DUONG_TD[0], DUONG_TD[1], (180, 180, 190))
    x0, x1, z0, z1, _ = DAI; hcn(x0, x1, z0, z1, (245, 245, 238), (200, 160, 40))
    for a, b, c, e, _ in BAC_DAI: hcn(a, b, c, e, (225, 225, 215), (200, 160, 40))
    chu(0, -7.5, 'ĐÀI ĐẤU (cao, đi lên được)'); chu(0, -3, 'cột cờ', f2)
    for x, z in CHAU_LUA: d.ellipse([*P(x - .7, z - .7), *P(x + .7, z + .7)], fill=(240, 120, 30), outline=(90, 40, 10), width=2)
    for x0, x1, z0, z1 in KHAN_DAI: hcn(x0, x1, z0, z1, (150, 105, 65)); chu((x0 + x1) / 2, (z0 + z1) / 2, 'Khán đài gỗ')
    hcn(*LO_REN, (120, 80, 60)); chu(sum(LO_REN[:2]) / 2, sum(LO_REN[2:]) / 2, 'Lò rèn')
    hcn(*LIEU_HANG, (190, 70, 70)); chu(sum(LIEU_HANG[:2]) / 2, sum(LIEU_HANG[2:]) / 2, 'Lều hàng')
    hcn(-24, CONG_NAM[0], TUONG_NAM, TUONG_NAM + 1, (150, 150, 160)); hcn(CONG_NAM[1], 24, TUONG_NAM, TUONG_NAM + 1, (150, 150, 160))
    for x, z in LAU_DEN: hcn(x - 1.2, x + 1.2, z - 1.2, z + 1.2, (220, 175, 60))
    hcn(-2.5, 2.5, TUONG_NAM + 1, 22, (180, 180, 190)); chu(0, TUONG_NAM - 1.6, 'Cổng nam, 2 lầu đèn')
    for x, z in COT_CO_NAM: d.ellipse([*P(x - .4, z - .4), *P(x + .4, z + .4)], fill=(200, 50, 50))
    chu(0, 9.6, 'dây cờ đuôi nheo', f2)
    for x, z in THONG: d.ellipse([*P(x - 1.6, z - 1.6), *P(x + 1.6, z + 1.6)], fill=(70, 110, 90), outline=(255, 255, 255), width=2)
    for x, z in ((-12, 0), (12, 0)): pass
    for t, x, z, s in CONG:
        d.rectangle([*P(x - 1.2, z - 1.2), *P(x + 1.2, z + 1.2)], outline=(30, 140, 230), width=3)
        chu(x + (3.5 if t == 'Tay' else -3.5 if t == 'Dong' else 0), z + (1.8 if t == 'Bac' else -1.8 if t == 'Nam' else 1.8), ('↑ ' if t == 'Bac' else '↓ ' if t == 'Nam' else '') + s, f, (20, 90, 180))
    chu(-21, DUONG_TD[0] - 1.2, '← Phố Rèn', f2); chu(21, DUONG_TD[0] - 1.2, 'Chợ Tuyết →', f2)
    chu(-15, 16, 'thông tuyết + đá', f2); chu(15, 16, 'thông tuyết + đá', f2)
    chu(0, 6.5, 'sân lát đá trắng (người đi lại, lính gác, khán giả)', f2)
    im.save(VT + 'so_do_bo_cuc.png'); print('so do', im.size)


if len(sys.argv) > 2 and sys.argv[2] == 'so_do': so_do(); sys.exit()


# ======================= DUNG CANH (lam lai 19/12: user 'map tho, bac khong 3D, bam sat phac thao, lam nhu Trung Chau') =======================
import numpy as np, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ban_do import U, T, DOC, bo_o, ghep_nen, Atlas, M, dai, dai_lap, rung, viet_canh, lat2, _qa, phong_m, cau_thang, xoay_m

AI = VT + 'ai/'; AI2 = VT + 'ai2/'; KD = G + '/gen_ai/ban_do/kim/kim_dien/ai/'
OUT = G + '/canh/kim/dai_tuyen_nguoi/'; os.makedirs(OUT, exist_ok=True)
RES = 'res://canh/kim/dai_tuyen_nguoi/'; NL = '\n'
rng = np.random.default_rng(101)
W0, D0 = 48, 44
ZT = -16.5                                      # tuong thanh bac
DAI = (-7.5, 7.5, -9.0, 0.5)                    # dai: x0, x1, z0, z1
CZ = (DAI[2] + DAI[3]) / 2
SB, WB, WB2 = 3.0, 5.0, 3.4                     # bac: sau, rong (nam/bac), rong (tay/dong)
BAC_DAI = [(-WB / 2, WB / 2, DAI[3], DAI[3] + SB, 'nam'), (-WB / 2, WB / 2, DAI[2] - SB, DAI[2], 'bac'),
           (DAI[0] - SB, DAI[0], CZ - WB2 / 2, CZ + WB2 / 2, 'tay'), (DAI[1], DAI[1] + SB, CZ - WB2 / 2, CZ + WB2 / 2, 'dong')]
DUONG_TD = (3.6, 7.0)                           # duong ra tay/dong
TN = 12.6                                       # tuong thap phia nam
CONG_NAM = (-3.4, 3.4)
TW, TH = round(W0 / (T * U)), round(D0 / (T * U))
cot = lambda x: int(round((x + W0 / 2) / (T * U))); hang = lambda z: int(round((z + D0 / 2) / (T * U)))
px = lambda x, z: (round((x + W0 / 2) / U), round((z + D0 / 2) / U))

# ---------------- mat dat: 0 da lat xanh xam, 1 tuyet, 2 duong da sam ----------------
V = np.zeros((TH + 1, TW + 1), int)
def vung(x0, x1, z0, z1, k=1): V[max(0, hang(z0)):hang(z1) + 1, max(0, cot(x0)):cot(x1) + 1] = k
def dom(cx, cz, r, k=1):
    for i in range(TH + 1):
        for j in range(TW + 1):
            x, z = j * T * U - W0 / 2, i * T * U - D0 / 2
            if (x - cx) ** 2 + ((z - cz) * 1.3) ** 2 <= r * r: V[i, j] = k
vung(DAI[0] - 4.2, DAI[1] + 4.2, DAI[2] - 4.2, DAI[3] + 4.2, 2)         # vanh duong quanh dai
vung(DAI[0] - 2.6, DAI[1] + 2.6, DAI[2] - 2.6, DAI[3] + 2.6, 0)
vung(-2.0, 2.0, ZT, D0 / 2, 2)                                           # truc bac-nam
vung(-W0 / 2, W0 / 2, DUONG_TD[0], DUONG_TD[1], 2)                       # truc tay-dong
vung(-W0 / 2, W0 / 2, -D0 / 2, ZT + 1.0, 1); vung(-W0 / 2, W0 / 2, TN + 1.2, D0 / 2, 1)   # ngoai tuong: tuyet
vung(-2.0, 2.0, TN, D0 / 2, 2)
for x_, z_, r_ in ((-21.5, 10.0, 2.6), (21.5, 10.0, 2.6), (-22.5, -9.0, 2.0), (22.5, -9.0, 2.0), (-12.0, -14.6, 1.5), (12.0, -14.6, 1.5),
                   (-17.0, 11.0, 1.4), (17.0, 11.0, 1.4)):
    dom(x_, z_, r_)
for sx in (-1, 1): vung(sx * 22.8 - 1.2, sx * 22.8 + 1.2, -D0 / 2, D0 / 2, 1) if False else None
vung(-W0 / 2, -22.4, -D0 / 2, DUONG_TD[0] - .4, 1); vung(22.4, W0 / 2, -D0 / 2, DUONG_TD[0] - .4, 1)
vung(-W0 / 2, -22.4, DUONG_TD[1] + .4, D0 / 2, 1); vung(22.4, W0 / 2, DUONG_TD[1] + .4, D0 / 2, 1)
def toi(im, k=(.92, .93, .96), xam=0.):                                     # xam: keo ve xam (anh chot: da xam anh xanh)
    a = np.array(im.convert('RGBA')).astype(float); a[..., :3] *= k
    if xam: L = a[..., :3] @ np.array([.3, .59, .11]); a[..., :3] = a[..., :3] * (1 - xam) + L[..., None] * xam
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
for _ in range(4):                                                         # tuyet va duong sam khong cham nhau: chen da lat giua
    for i in range(TH):
        for j in range(TW):
            o = V[i:i + 2, j:j + 2]
            if (o == 1).any() and (o == 2).any(): o[o == 1] = 0
BT, BD = bo_o(AI2 + 'o_tuyet'), bo_o(AI2 + 'o_duong')
nen = toi(ghep_nen(V, {1: BT, 2: BD}, rng), xam=.45)
DA = toi(BD[(0, 0, 0, 0)][0], xam=.45); DUONG = toi(BD[(1, 1, 1, 1)][0], xam=.45); TUYET = toi(BT[(1, 1, 1, 1)][0])
nen.save(OUT + 'nen.png'); TUYET.save(OUT + 'tuyet_ngoai.png')

# ---------------- vat the ----------------
def anh(f): im = Image.open(f).convert('RGBA'); return im.crop(im.getbbox())
at = Atlas(4096); MH = {}
def tam(k, im, goc=90, la=0., vai=0., y0=0., y1=3.):
    m = M(at); dai(m, im, 0, im.height, 0, 0, goc)
    if la or vai: rung(m, la, vai, y0, y1)
    MH[k] = m
def khoi(k, im, R, st, tl=1., la=0.):                                     # vat 'thoi phong' 3D nhu Trung Chau
    m = M(at); phong_m(m, im, R, st); m.v = [np.asarray(v_) * tl for v_ in m.v]
    if la: rung(m, la=la, y0=1.0 * tl, y1=im.height * U * DOC * tl)
    MH[k] = m
khoi('cong_lau', anh(AI2 + 'cong_lau.png'), 6, 3)
khoi('lo_ren', anh(AI + 'lo_ren.png'), 6, 3); khoi('leu_hang', anh(AI + 'leu_hang.png'), 6, 3)
kd = anh(AI2 + 'khan_dai.png'); khoi('khan_dai_t', kd, 6, 3); khoi('khan_dai_d', kd.transpose(Image.FLIP_LEFT_RIGHT), 6, 3)
khoi('chau_lua', anh(AI + 'chau_lua.png'), 4, 2); khoi('lau_den', anh(AI + 'lau_den.png'), 5, 2); khoi('den_da', anh(AI + 'den_da.png'), 4, 2)
khoi('gia_vk', anh(AI + 'gia_vk.png'), 3, 2); khoi('thung', anh(AI + 'thung.png'), 4, 2)
khoi('thong_to', anh(KD + 'thong_to.png'), 24, 4, la=.45); khoi('cum_thong', anh(KD + 'cum_thong.png'), 24, 4, la=.45)
khoi('vach_da', anh(KD + 'vach_da.png'), 10, 3, tl=.7); khoi('da', anh(AI + 'da.png'), 8, 2)
cc = anh(AI + 'cot_co.png'); h_ = cc.height * U * DOC; tam('cot_co', cc, vai=.5, y0=h_ * .6, y1=h_)
cn = anh(AI + 'co_nheo.png'); h_ = cn.height * U * DOC; tam('co_nheo', cn, vai=.6, y0=h_ * .55, y1=h_)
ct = anh(AI + 'co_treo.png'); tam('co_treo', ct, vai=.25, y0=0, y1=ct.height * U * DOC)
# tuong thanh bac: rang cua (hang tren) + than lap 3 lan, cao ~5.4
TG = anh(AI2 + 'tuong_thanh.png'); RC = TG.crop((0, 0, TG.width, 11)); THAN = TG.crop((0, 11, TG.width, TG.height))
TUONG = Image.new('RGBA', (TG.width, 11 + 3 * THAN.height)); TUONG.paste(RC, (0, 0))
for i in range(3): TUONG.paste(toi(THAN, (1 - .06 * i,) * 3), (0, 11 + i * THAN.height))
HTB = TUONG.height * U * DOC
m = M(at)
for a_, b_ in ((-W0 / 2 - 6, -4.4), (4.4, W0 / 2 + 6)): dai_lap(m, TUONG, a_, b_, 0, 0)
nap = lat2(TUYET, (W0 + 12) / U, 1.6 / U); _qa(m, nap, (-W0 / 2 - 6, HTB - .05, 0), (W0 / 2 + 6, HTB - .05, 0), (W0 / 2 + 6, HTB - .05, -1.6), (-W0 / 2 - 6, HTB - .05, -1.6), (0, 1, 0))
MH['tuong_bac'] = m
m = M(at)                                                                  # tuong thap nam: 1 lop than + rang cua
TN_IM = Image.new('RGBA', (TG.width, 11 + THAN.height)); TN_IM.paste(RC, (0, 0)); TN_IM.paste(THAN, (0, 11))
for a_, b_ in ((-W0 / 2 - 6, CONG_NAM[0] - 1.0), (CONG_NAM[1] + 1.0, W0 / 2 + 6)): dai_lap(m, TN_IM, a_, b_, 0, 0)
MH['tuong_nam'] = m
# ---------------- dai: hop da that (4 vach vien vang) + mat tren lat da vien vang + 4 cau thang 3D ----------------
VD0 = anh(AI2 + 'vach_dai.png'); KH = VD0.crop((0, 13, VD0.width, VD0.height))   # vach dai: tuyet + vien vang + 2 lop da khoi (cao ~2.2)
VD = Image.new('RGBA', (VD0.width, 13 + 2 * KH.height)); VD.paste(VD0.crop((0, 0, VD0.width, 13)), (0, 0)); VD.paste(KH, (0, 13)); VD.paste(toi(KH, (.9, .9, .9)), (0, 13 + KH.height))
CAO = VD.height * U * DOC
x0, x1, z0, z1 = DAI
m = M(at)
def vach(a, b, c, doc, s):                                                 # vach dai doc theo x (doc=False) hoac z
    t = lat2(VD, abs(b - a) / U, VD.height)
    if not doc: _qa(m, t, (a, 0, c), (b, 0, c), (b, CAO, c), (a, CAO, c), (0, 0, s))
    else: _qa(m, t, (c, 0, a), (c, 0, b), (c, CAO, b), (c, CAO, a), (s, 0, 0))
for a, b in ((x0, -WB / 2), (WB / 2, x1)): vach(a, b, z1, False, 1); vach(a, b, z0, False, -1)
for a, b in ((z0, CZ - WB2 / 2), (CZ + WB2 / 2, z1)): vach(a, b, x0, True, -1); vach(a, b, x1, True, 1)
w_, d_ = round((x1 - x0) / U), round((z1 - z0) / U)
mat = lat2(toi(DA, (1.18, 1.17, 1.14)), w_, d_); dm = ImageDraw.Draw(mat)
for i, c_ in enumerate(((120, 90, 30), (230, 185, 70), (250, 220, 120), (200, 150, 40), (120, 90, 30))): dm.rectangle([i, i, w_ - 1 - i, d_ - 1 - i], outline=c_ + (255,))
for r_, c_ in ((66, (200, 150, 40)), (62, (240, 200, 90))): dm.rectangle([w_ // 2 - r_ * 1.6, d_ // 2 - r_, w_ // 2 + r_ * 1.6, d_ // 2 + r_], outline=c_ + (255,), width=2)
ax, ay = at.patch(mat); m.quad((x0, CAO, z1), (x1, CAO, z1), (x1, CAO, z0), (x0, CAO, z0), (ax + .02, ay + .02, ax + w_ - .02, ay + d_ - .02), (0, 1, 0))
MAT_B = toi(DA, (1.12, 1.12, 1.12)); CO_B = toi(DA, (.55, .57, .65)); MA_TREN = Image.new('RGBA', (8, 8), (214, 170, 60, 255))
for a, b, c, e, h in BAC_DAI:
    i0 = len(m.v); w = (b - a) if h in ('nam', 'bac') else (e - c)
    cau_thang(m, w, CAO, SB, MAT_B, CO_B, VD, MA_TREN, w_ma=.45, h_ma=.25)
    if h == 'nam': xoay_m(m, 0, 0, e, i0)
    elif h == 'bac': xoay_m(m, 180, 0, c, i0)
    elif h == 'tay': xoay_m(m, -90, a, CZ, i0)
    else: xoay_m(m, 90, b, CZ, i0)
MH['dai'] = m
for k, m in MH.items(): m.save(OUT + f'{k}.obj')
at.im.save(OUT + 'bang_mau.png')

# ---------------- dat vat ----------------
P = []
def add(k, x, z, y=0., q=0.): P.append((k, x, y, z, q))
add('tuong_bac', 0, ZT); add('cong_lau', 0, ZT + .5); add('tuong_nam', 0, TN + 1)
for x_ in (-20.5, -15.5, -10.0, 10.0, 15.5, 20.5): add('co_treo', x_, ZT + .08, 1.2)
for x_ in (-6.4, 6.4): add('den_da', x_, ZT + 1.8)
add('dai', 0, 0)
for sx in (-1, 1):
    for z_ in (z0 + 1.0, z1 - 1.0): add('chau_lua', sx * (x1 - 1.0), z_, CAO)
add('cot_co', 0, CZ, CAO)
add('khan_dai_t', -16.0, 1.6); add('khan_dai_d', 16.0, 1.6)
add('lo_ren', -19.4, -11.2); add('gia_vk', -14.6, -11.0); add('thung', -22.4, -9.0); add('thung', -14.0, -13.6)
add('leu_hang', 19.4, -11.2); add('thung', 15.0, -11.0)
for x_ in (-4.8, 4.8): add('lau_den', x_, TN + 1.4)
for x_ in (-21.0, -16.5, -12.0, -7.6, 7.6, 12.0, 16.5, 21.0): add('co_nheo', x_, TN - .8)
for x_, z_ in ((-10.6, 9.6), (10.6, 9.6), (-10.6, -6.0), (10.6, -6.0)): add('den_da', x_, z_)
# ngoai bao: sau tuong bac, ngoai mep tay/dong (chua loi ra), ngoai tuong nam
for i, x_ in enumerate(np.arange(-26, 27, 4.4)):
    if abs(x_) < 5: continue
    add('thong_to' if i % 2 else 'cum_thong', x_ + rng.uniform(-.6, .6), ZT - 2.6 - (i % 2) * 1.6)
for sx in (-1, 1):
    for i, z_ in enumerate(np.arange(-14.0, 21.0, 3.6)):
        if DUONG_TD[0] - 2.6 < z_ < DUONG_TD[1] + 1.6: continue
        add('thong_to' if i % 2 == 0 else 'cum_thong', sx * (26.2 + rng.uniform(-.6, .6)), z_ + rng.uniform(-.4, .4))
        add('cum_thong' if i % 2 == 0 else 'thong_to', sx * (30.6 + rng.uniform(-.8, .8)), z_ + 1.8)
        add('thong_to' if i % 2 == 0 else 'cum_thong', sx * (35.4 + rng.uniform(-.8, .8)), z_ + .6); add('cum_thong', sx * 40.6, z_ + 2.2)
    for z_ in (DUONG_TD[0] - 1.4, DUONG_TD[1] + 1.4): add('den_da', sx * 23.6, z_)
    add('vach_da', sx * 9.8, TN + 4.0); add('cum_thong', sx * 15.6, TN + 5.6); add('thong_to', sx * 21.2, TN + 4.4); add('da', sx * 6.6, TN + 3.0)
    add('vach_da', sx * 21.4, 9.4); add('cum_thong', sx * 27.0, TN + 8.0)
mesh = {k: RES + f'{k}.obj' for k in MH}
HV = dict(cong_lau=[(3.6, 1.4, -3.4, -.6), (3.6, 1.4, 3.4, -.6)], lo_ren=[(6.4, 3.4, 0, -1.8)], leu_hang=[(5.6, 3.0, 0, -1.6)],
          chau_lua=[(1.0, .8, 0, -.2)], lau_den=[(1.8, 1.4, 0, -.6)], thong_to=[(1.6, 1.2, 0, -.3)], cum_thong=[(4.0, 2.0, 0, -.6)],
          vach_da=[(4.2, 1.6, 0, -.5)], da=[(3.0, 1.2, 0, -.4)], gia_vk=[(2.2, 1.0, 0, -.3)], thung=[(2.4, 1.2, 0, -.4)], den_da=[(.9, .7, 0, -.2)],
          cot_co=[(.8, .8, 0, -.2)], co_nheo=[(.3, .3, 0, 0)], khan_dai_t=[(7.4, 6.0, 0, -3.2)], khan_dai_d=[(7.4, 6.0, 0, -3.2)])
n = viet_canh(G, 'DaiTuyenNguoi', RES + 'nen.png', W0, D0, spawn=(0.0, 9.6), gioi_min=(-W0 / 2 + .6, ZT + .7), gioi_max=(W0 / 2 - .6, TN - .3),
              quai=False, cam_z=9.6 + 30.2, vat=P, mesh=mesh, vat_lieu={'mat_dtn': (RES + 'bang_mau.png', list(MH))}, hop_va_cham=HV,
              den=('lau_den', 'den_da'), out=OUT + 'dai_tuyen_nguoi.tscn')
c = open(OUT + 'dai_tuyen_nguoi.tscn', encoding='utf8').read()
ER, SR, N_ = [], [], []
def ext(t, p, i): ER.append(f'[ext_resource type="{t}" path="{p}" id="{i}"]'); return i
ext('Script', 'res://canh/mat_cao.gd', 's_cao'); ext('Script', 'res://canh/tuyet_roi.gd', 's_tuyet'); ext('Script', 'res://canh/lua_chay.gd', 's_lua')
ext('Script', 'res://canh/nguoi_cho.gd', 's_nguoi'); ext('Script', 'res://canh/cong_canh.gd', 's_cong'); ext('Texture2D', RES + 'tuyet_ngoai.png', 't_tuyet')
def r2(a, b, c_, e): return f'Rect2({a:g}, {c_:g}, {b - a:g}, {e - c_:g})'
N_.append(f'[node name="MatDai" type="Node3D" parent="."]{NL}script = ExtResource("s_cao"){NL}mat = {r2(x0, x1, z0, z1)}{NL}cao = {CAO:.3f}{NL}'
          f'bac = Array[Rect2]([{", ".join(r2(a, b, c_, e) for a, b, c_, e, _ in BAC_DAI)}]){NL}phia_thap = PackedStringArray({", ".join(chr(34) + p_ + chr(34) for *_, p_ in BAC_DAI)})')
RANH = []
def ranh(a, b, c_, e): RANH.append(((b - a), (e - c_), (a + b) / 2, (c_ + e) / 2))
bn, bb, bt, bd = BAC_DAI; t_ = .3
ranh(x0, bn[0], z1, z1 + t_); ranh(bn[1], x1, z1, z1 + t_); ranh(x0, bb[0], z0 - t_, z0); ranh(bb[1], x1, z0 - t_, z0)
ranh(x0 - t_, x0, z0, bt[2]); ranh(x0 - t_, x0, bt[3], z1); ranh(x1, x1 + t_, z0, bd[2]); ranh(x1, x1 + t_, bd[3], z1)
for a, b, c_, e, p_ in BAC_DAI:                                            # ma ben cau thang
    if p_ in ('nam', 'bac'): ranh(a - .45, a, c_, e); ranh(b, b + .45, c_, e)
    else: ranh(a, b, c_ - .45, c_); ranh(a, b, e, e + .45)
ranh(-W0 / 2, -1.7, ZT - 1, ZT + .5); ranh(1.7, W0 / 2, ZT - 1, ZT + .5)
ranh(-W0 / 2, CONG_NAM[0] + .4, TN + .4, TN + 1.4); ranh(CONG_NAM[1] - .4, W0 / 2, TN + .4, TN + 1.4)
N_.append(f'[node name="RanhDai" type="StaticBody3D" parent="."]')
for i, (w, d, cx, cz) in enumerate(RANH):
    SR.append(f'[sub_resource type="BoxShape3D" id="ranh_{i}"]{NL}size = Vector3({w:.2f}, 2.5, {d:.2f})')
    N_.append(f'[node name="Ranh{i}" type="CollisionShape3D" parent="RanhDai"]{NL}position = Vector3({cx:.2f}, 1.25, {cz:.2f}){NL}shape = SubResource("ranh_{i}")')
k_ = 0
for sx in (-1, 1):
    for z_ in (z0 + 1.0, z1 - 1.0):
        N_.append(f'[node name="Lua{k_}" type="Node3D" parent="."]{NL}position = Vector3({sx * (x1 - 1.0)}, {CAO + 2.2}, {z_ + .05}){NL}script = ExtResource("s_lua"){NL}co = 0.8'); k_ += 1
N_.append(f'[node name="LuaLoRen" type="Node3D" parent="."]{NL}position = Vector3(-20.2, 2.7, -12.6){NL}script = ExtResource("s_lua"){NL}co = 0.6{NL}co_khoi = true{NL}tam_den = 6.0')
N_.append(f'[node name="TuyetRoi" type="Node3D" parent="." node_paths=PackedStringArray("muc_tieu")]{NL}script = ExtResource("s_tuyet"){NL}muc_tieu = NodePath("../NhanVat"){NL}so_hat = 450')
SR.append(f'[sub_resource type="StandardMaterial3D" id="m_tuyet"]{NL}albedo_texture = ExtResource("t_tuyet"){NL}texture_filter = 0{NL}roughness = 1.0{NL}uv1_scale = Vector3(75, 46, 1)')
SR.append(f'[sub_resource type="PlaneMesh" id="q_tuyet"]{NL}material = SubResource("m_tuyet"){NL}size = Vector2(200, 122)')
N_.append(f'[node name="TuyetNgoai" type="MeshInstance3D" parent="."]{NL}position = Vector3(0, -0.06, 0){NL}cast_shadow = 0{NL}mesh = SubResource("q_tuyet")')
NGUOI = [('GacBac0', 'linh_tuan', (-2.6, ZT + 2.0), 'huong_dung = "xuong"'), ('GacBac1', 'linh_tuan', (2.6, ZT + 2.0), 'huong_dung = "xuong"'),
         ('GacNam0', 'linh_tuan', (-2.8, TN - 1.2), 'huong_dung = "len"'), ('GacNam1', 'linh_tuan', (2.8, TN - 1.2), 'huong_dung = "len"'),
         ('ThoRen', 'ban_nam', [(-19.6, -8.6, 8, 'len'), (-16.0, -8.6, 4, 'len'), (-19.6, -8.6, 6, 'xuong')], 'rieng = 0.5\ntoc = 0.8'),
         ('BanHang', 'ban_nu', [(19.6, -8.6, 10, 'xuong'), (16.4, -8.6, 5, 'len'), (19.6, -8.6, 6, 'xuong')], 'rieng = 0.5\ntoc = 0.8'),
         ('ThuSinh', 'thu_sinh', [(-22.0, 5.2, 0, ''), (-12.0, 5.2, 0, ''), (-6.0, 6.0, 7, 'len'), (6.0, 6.0, 6, 'len'), (11.4, 4.0, 0, ''),
                                  (11.4, -10.6, 6, 'trai'), (11.4, 4.0, 0, ''), (-11.0, 5.2, 0, '')], 'toc = 1.1'),
         ('TieuThu', 'tieu_thu', [(13.0, 8.6, 6, 'len'), (2.6, 9.4, 0, ''), (-11.0, -2.0, 6, 'phai'), (-11.0, -12.8, 0, ''), (-5.0, -13.4, 6, 'len'),
                                  (5.0, -13.4, 0, ''), (13.0, -13.4, 5, 'len'), (13.0, 8.6, 0, '')], 'toc = 1.0'),
         ('TreCon', 'tre_con', [(-4.0, 8.4, 5, 'len'), (4.4, 9.0, 4, 'len'), (0.0, 10.2, 5, 'len')], 'co = 0.8\ntoc = 1.6'),
         ('BaGia', 'ba_gia', [(16.0, 8.0, 0, ''), (17.4, -8.0, 8, 'len'), (16.0, 8.0, 6, 'trai')], 'toc = 0.7'),
         ('TruongLaoGhi', 'truong_lao_ghi', (-7.0, 8.0), 'huong_dung = "xuong"\nrieng = 0.6\nnhip = 6.0')]
def v3(ds): return 'PackedVector3Array(' + ', '.join(f'{x:g}, 0, {z:g}' for x, z in ds) + ')'
for ten, a, cho, them in NGUOI:
    ta = ext('Texture2D', f'res://canh/nguoi/{a}.png', f'n_{ten}'); tk = ext('Texture2D', f'res://canh/nguoi/{a}_khoi.png', f'k_{ten}')
    vt = (f'position = Vector3({cho[0]:g}, 0, {cho[1]:g}){NL}' if isinstance(cho, tuple) else
          f'duong = {v3([d[:2] for d in cho])}{NL}dung_tai = PackedFloat32Array({", ".join(str(d[2]) for d in cho)}){NL}nhin_tai = PackedStringArray({", ".join(chr(34) + d[3] + chr(34) for d in cho)}){NL}')
    N_.append(f'[node name="{ten}" type="Node3D" parent="."]{NL}script = ExtResource("s_nguoi"){NL}{vt}anh = ExtResource("{ta}"){NL}khoi = ExtResource("{tk}"){NL}{them}')
CONG = [('Bac', 0, ZT + 1.0, 'Kim Điện'), ('Tay', -W0 / 2 + 1.0, sum(DUONG_TD) / 2, 'Phố Rèn Kiếm'),
        ('Dong', W0 / 2 - 1.0, sum(DUONG_TD) / 2, 'Chợ Tuyết'), ('Nam', 0, TN - .6, 'Đồng Tuyết Trắng')]
NOI = {'Bac': ('res://canh/kim/kim_dien/kim_dien.tscn', 'Nam', (0, 2.6), 'xuong'),
       'Tay': ('res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn', 'Dong', (2.8, 0), 'phai'),
       'Dong': ('res://canh/kim/cho_tuyet/cho_tuyet.tscn', 'Tay', (-2.8, 0), 'trai'),
       'Nam': ('res://canh/kim/dong_tuyet/dong_tuyet.tscn', 'Bac', (0, -2.8), 'len')}
N_.append('[node name="Cong" type="Node3D" parent="."]')
for t_, x_, z_, ten_ in CONG:
    w, d = (4, 1.6) if t_ in ('Bac', 'Nam') else (1.6, 4)
    SR.append(f'[sub_resource type="BoxShape3D" id="hop_cong_{t_}"]{NL}size = Vector3({w}, 3, {d})')
    N_.append(f'[node name="{t_}" type="Area3D" parent="Cong"]{NL}position = Vector3({x_:g}, 0, {z_:g}){NL}collision_layer = 0{NL}collision_mask = 2{NL}'
              f'script = ExtResource("s_cong"){NL}' + (f'toi = "{NOI[t_][0]}"{NL}cong_den = "{NOI[t_][1]}"{NL}vao = Vector3({NOI[t_][2][0]}, 0, {NOI[t_][2][1]}){NL}huong_vao = "{NOI[t_][3]}"'
              if t_ in NOI else f'khoa = "Chưa mở: {ten_}"'))
    N_.append(f'[node name="Vung" type="CollisionShape3D" parent="Cong/{t_}"]{NL}position = Vector3(0, 1.5, 0){NL}shape = SubResource("hop_cong_{t_}")')
c = c.replace('[sub_resource', NL.join(ER) + NL + NL + '[sub_resource', 1)
nd = c.index('[node '); c = c[:nd] + (NL + NL).join(SR) + NL + NL + c[nd:]
c = c.rstrip() + NL + NL + (NL + NL).join(N_) + NL
# anh sang theo Trung Chau (user: dep nhu Trung Chau), chi pha lanh nhe: troi xam xanh, suong mong, tat buom
c = c.replace('background_color = Color(0.16, 0.3, 0.24, 1)', 'background_color = Color(0.62, 0.7, 0.8, 1)')
c = c.replace('fog_light_color = Color(0.72, 0.8, 0.84, 1)', 'fog_light_color = Color(0.74, 0.8, 0.9, 1)')
c = c.replace('light_color = Color(1, 0.92, 0.78, 1)', 'light_color = Color(1, 0.95, 0.86, 1)')
c = c.replace('muc_tieu = NodePath("../NhanVat")\n\n[node name="ChienDau"', 'muc_tieu = NodePath("../NhanVat")\nco_buom = false\n\n[node name="ChienDau"', 1)
c = c.replace('dof_blur_far_distance = 41.0', 'dof_blur_far_distance = 52.0').replace('directional_shadow_max_distance = 70.0', 'directional_shadow_max_distance = 100.0')
open(OUT + 'dai_tuyen_nguoi.tscn', 'w', encoding='utf8', newline='\n').write(c)
print('xong', n, 'vat,', len(RANH), 'ranh, CAO', round(CAO, 2), 'tuong', round(HTB, 2))
