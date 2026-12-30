"""Rừng Thông Núi: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py   -> ban_1..3.png, chon_rung_thong_nui.png"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(float); H, W = O.shape[:2]; YY, XX = np.mgrid[0:H, 0:W]; R = np.random.default_rng(7)
r, g, b = O[..., 0], O[..., 1], O[..., 2]; mx, mn = O.max(2), O.min(2)
def lat(o, B=36, V=14):                                      # lát kín một mặt từ các ô mẫu, mép hòa vào nhau
    T = np.zeros((H, W, 3)); K = np.zeros((H, W, 1)); f = np.minimum(np.arange(B) + 1, np.arange(B)[::-1] + 1).clip(0, V) / V; f = (f[:, None] * f[None])[..., None]
    for y in range(0, H, B - V):
        for x in range(0, W, B - V):
            x0, y0, x1, y1 = o[int(R.integers(len(o)))]; xx, yy = int(R.integers(x0, x1 - B + 1)), int(R.integers(y0, y1 - B + 1)); h, w = min(B, H - y), min(B, W - x)
            T[y:y + h, x:x + w] += O[yy:yy + h, xx:xx + w] * f[:h, :w]; K[y:y + h, x:x + w] += f[:h, :w]
    T = T / np.maximum(K, 1e-3); return T - .8 * (nd.gaussian_filter(T, (16, 16, 0)) - T.mean((0, 1)))
CO = lat([(524, 704, 590, 742), (890, 645, 1000, 688), (1010, 865, 1100, 902)]); DAT = lat([(700, 660, 800, 760), (690, 880, 800, 1010), (560, 600, 690, 640)])
NH = sum(nd.gaussian_filter(R.normal(size=(H, W)), s) * s * k for s, k in ((3, 3.), (9, 4.), (22, 5.)))      # nhiễu làm mép cỏ lởm chởm
def dg(p, w=W, h=H): k = Image.new('L', (w, h), 0); ImageDraw.Draw(k).polygon(p, fill=255); return np.array(k) > 0
def cat(o, p=None, giu=None, mem=0):                          # o: ô; p: đa giác; giu: màu giữ lại; mem: mép mờ dần (món nằm trên cỏ)
    x0, y0, x1, y1 = o; m = dg(p)[y0:y1, x0:x1] if p else np.ones((y1 - y0, x1 - x0), bool)
    if giu is not None: m = m & giu[y0:y1, x0:x1]; m = nd.binary_closing(np.pad(m, 4), iterations=2)[4:-4, 4:-4]; l, n = nd.label(m); c = nd.sum(m, l, range(n + 1)); m &= c[l] > 90
    a = m.astype(float)
    if mem: a = nd.gaussian_filter(nd.binary_erosion(np.pad(m, 1), iterations=mem)[1:-1, 1:-1].astype(float), mem * .5)
    return np.dstack([O[y0:y1, x0:x1], a * 255])
def to(m, k): n = (int(m.shape[1] * k), int(m.shape[0] * k)); return np.array(Image.fromarray(m.clip(0, 255).astype(np.uint8)).resize(n, Image.LANCZOS)).astype(float)
def dan(A, m, x, y, lat_=False):                              # x giữa, y chân
    if lat_: m = m[:, ::-1]
    h, w = m.shape[:2]; x, y = int(x - w // 2), int(y - h); X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 > X0 and Y1 > Y0: s = m[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:] / 255; A[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a
def bong(A, x, y, rx, ry, d=.68): k = np.clip(1.25 - np.hypot((XX - x) / rx, (YY - y) / ry) + NH / 60, 0, 1).clip(0, .35) / .35; A *= (1 - (1 - d) * k)[..., None]
LA = (g > r + 4) & (b > r * .72) & (g < 200); THAN = (r > g + 26) & (r > b + 30) & (mx < 205) & (mn < 105); TOI = mx < 78; CAY = LA | THAN | TOI
QUA = (r > g + 50) & (b < 110)
THONG = cat((1186, 505, 1536, 900), [(1186, 640), (1190, 620), (1225, 590), (1345, 555), (1350, 545), (1370, 520), (1430, 505), (1536, 505), (1536, 872), (1400, 872), (1335, 898), (1326, 892), (1350, 850), (1425, 830), (1432, 780), (1405, 735), (1340, 750), (1270, 735), (1195, 700), (1200, 675), (1290, 655)], CAY)
THONG1 = cat((0, 90, 374, 462), None, CAY & ~((XX < 100) & (YY > 345)) & ~((XX > 262) & (YY < 190) & ((XX > 292) | (YY < 130))) & ~((YY > 428) & (XX < 172)) & ~((YY > 285) & (XX > 300))); THONG2 = cat((380, 106, 642, 346), None, CAY & ~((XX < 404) & (YY < 208)) & ~((XX > 545) & (YY > 236)) & ~((XX < 410) & (YY > 232)))
THONG3 = cat((1050, 98, 1370, 345), None, CAY & ~((YY > 232) & (XX < 1212)) & ~((YY > 312) & (XX > 1282)))
TUNG = cat((1098, 316, 1152, 452), [(1125, 316), (1131, 318), (1152, 410), (1150, 452), (1098, 452), (1100, 400), (1110, 352)], (mx < 112)); TUNG_L = cat((1360, 34, 1492, 270), None, (mx < 104) & (g > r))
HONG = cat((1006, 645, 1232, 828), [(1008, 720), (1008, 690), (1040, 672), (1120, 645), (1200, 645), (1200, 690), (1232, 736), (1220, 760), (1160, 764), (1142, 826), (1108, 826), (1106, 770), (1060, 750)], CAY | QUA | ((r > 150) & (b < 105)))
TAO = cat((304, 292, 454, 432), None, (THAN | TOI | QUA | ((g < 140) & (r < 150) & (b < 90))) & (YY < 424) & ~((YY > 400) & ((XX < 352) | (XX > 392))))
DA1 = cat((888, 764, 1118, 870), None, mem=8); DA2 = cat((408, 634, 536, 752), [(414, 712), (430, 660), (470, 638), (520, 640), (532, 680), (520, 700), (500, 735), (440, 742), (430, 712)], mem=5)
GO = cat((200, 798, 424, 916), None, mem=8); LAU1 = cat((550, 636, 706, 716), None, mem=10); LAU2 = cat((434, 836, 628, 952), None, mem=10); LAU3 = cat((1108, 780, 1276, 874), None, mem=10)
BUI1 = cat((894, 724, 1006, 792), None, mem=6); BUI2 = cat((1204, 892, 1374, 976), None, mem=7); RAO = cat((14, 495, 352, 645), [(118, 520), (232, 492), (350, 505), (350, 545), (235, 530), (130, 560), (108, 600), (45, 648), (22, 640), (22, 600), (60, 575)], mem=3)
HO = cat((46, 540, 482, 800), [(52, 686), (80, 640), (150, 606), (184, 598), (136, 578), (180, 556), (240, 545), (300, 552), (390, 572), (445, 588), (478, 616), (472, 640), (432, 648), (416, 700), (424, 720), (438, 748), (400, 768), (375, 778), (330, 796), (240, 788), (160, 770), (105, 738), (72, 706)], mem=3)
NGUOI = cat((738, 512, 812, 610), [(742, 530), (764, 514), (782, 514), (808, 526), (808, 540), (792, 552), (798, 590), (786, 606), (752, 606), (742, 594), (748, 560)], mem=1); QT = [cat(o, None, mem=2) for o in ((570, 404, 592, 424), (982, 442, 1020, 466), (400, 794, 462, 830), (864, 820, 890, 842))]
PHIEN = cat((966, 552, 1192, 634), None, mem=12); PHIEN2 = cat((744, 448, 908, 508), None, mem=10)
BAC_DA = cat((716, 232, 934, 324)); SOC = np.r_[np.arange(1056, 1236), np.arange(1235, 1055, -1)]

def cong(p, n=24):
    p = np.array([p[0]] + list(p) + [p[-1]], float); o = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, False): a, b_, c, d = p[i - 1:i + 3]; o.append(.5 * (2 * b_ + (c - a) * t + (2 * a - 5 * b_ + 4 * c - d) * t * t + (3 * b_ - a - 3 * c + d) * t ** 3))
    return np.array(o + [p[-2]])
def duong(p):                                                 # p = [(x, y, nửa rộng)] -> khoảng cách tới mép (âm = trong)
    c = cong(p); D = np.full((H // 2, W // 2), 1e9); y, x = YY[::2, ::2], XX[::2, ::2]
    for a in c[::3]: D = np.minimum(D, np.hypot(x - a[0], (y - a[1]) * 1.25) - a[2])
    return nd.zoom(D, 2, order=1)
def ve_duong(A, ds, trong=None):
    D = np.min([duong(p) for p in ds], 0) + NH * 1.1; k = np.clip(.5 - D / 5, 0, 1); k = k if trong is None else k * trong
    A[:] = A * (1 - .12 * np.clip(1 - np.abs(D) / 9, 0, 1) * (trong if trong is not None else 1))[..., None]; A[:] = A * (1 - k[..., None]) + DAT * k[..., None]
def khe_bac(A):                                               # khe núi phía bắc: đường đất len giữa hai vách, bậc đá ở đoạn dốc
    t = (YY / 345.).clip(0, 1); gi = 418 + 26 * np.sin(t * 3.4) - 6 * t; nua = 26 + 34 * t ** 1.4; D = np.abs(XX - gi) - nua + NH * .35; v = YY < 352
    nh = np.clip((335 - YY) / 90., 0, 1)[..., None]; A[:] = A * (1 - nh * (.20 * ((D < 26) & v) + .22 * ((D < 15) & v) + .22 * ((D < 5) & v))[..., None]); k = (D < 0) & v; A[k] = DAT[k] * (.70 + .30 * t[k])[:, None]
    for y in range(70, 270, 25): z = (np.abs(YY - y) < 8) & (np.abs(XX - gi) < nua - 5); A[z] = np.where((YY[z] < y + 2)[:, None], np.array((206., 180, 142)), np.array((140., 108, 80))) * (.9 + .16 * R.random(z.sum()))[:, None] * (.74 + .26 * y / 270)
    s = np.exp(-((YY - 6) / 60.) ** 2) * np.exp(-((XX - 420) / 90.) ** 2) * .55; A[:] = A * (1 - s[..., None]) + np.array((206., 194, 190)) * s[..., None]
    dan(A, THONG1, 187, 462); dan(A, THONG2, 511, 346)
def luu(A, t): Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(G + t); print(t)
def giu(A, m, mo=10): a = nd.gaussian_filter(m.astype(float), mo)[..., None]; A[:] = A * (1 - a) + O * a

# ======================== Bản 1: đúng như ảnh, thêm khe núi lên hướng bắc ========================
A = O.copy(); k = nd.gaussian_filter((dg([(300, 288), (460, 288), (490, 330), (470, 400), (420, 436), (320, 436), (296, 380)])).astype(float), 6)[..., None]; A = A * (1 - k) + CO * k
ve_duong(A, [[(434, 330, 48), (470, 400, 44), (560, 455, 46), (680, 500, 60)]], (YY > 300)); khe_bac(A); dan(A, DA1, 316, 470) if 0 else None
giu(A, dg([(395, 395), (520, 395), (585, 440), (580, 486), (480, 486), (395, 450)]), 3); dan(A, TAO, 640, 420); luu(A, 'ban_1.png')

# ======================== nền chung cho bản 2, 3: giữ vách núi, cửa đá, bậc lên phía đông ========================
def nen(phan): A = CO.copy(); giu(A, phan, 9); return A
TREN = dg([(0, 0), (W, 0), (W, 300), (1536, 330), (1180, 352), (1000, 330), (940, 326), (700, 326), (660, 300), (560, 330), (300, 300), (0, 300)]); DONG = dg([(1210, 300), (W, 270), (W, 486), (1440, 490), (1350, 498), (1336, 588), (1230, 590), (1120, 560), (1110, 520), (1190, 440), (1200, 370)])

# ======================== Bản 2: hố đất sét lớn ở giữa, đường vòng quanh ========================
A = nen(TREN | DONG)
ve_duong(A, [[(822, 330, 74), (815, 400, 66), (800, 440, 60)], [(800, 440, 56), (560, 440, 50), (330, 560, 50), (290, 720, 50), (430, 860, 52), (740, 900, 60)], [(800, 440, 56), (1010, 470, 52), (1160, 600, 50), (1170, 740, 50), (1020, 860, 52), (740, 900, 60)], [(740, 900, 66), (742, 1030, 72)], [(434, 330, 46), (450, 400, 44), (520, 450, 48)], [(1165, 575, 46), (1100, 560, 40)]], (YY > 318) & ~nd.binary_erosion(DONG, iterations=12)); khe_bac(A); giu(A, nd.binary_erosion(DONG, iterations=8), 3)
bong(A, 745, 672, 330, 178, .86); dan(A, to(HO, 1.42), 742, 850)
for m, x, y, f in ((PHIEN2, 815, 420, 0), (PHIEN, 1130, 632, 0), (TAO, 610, 400, 0), (THONG, 1361, 900, 0), (THONG1, 90, 800, 1), (HONG, 1010, 985, 0), (DA1, 1330, 985, 0), (TUNG, 60, 560, 0), (TUNG, 212, 520, 0), (DA2, 180, 860, 0), (RAO, 420, 560, 0), (GO, 210, 960, 0), (LAU2, 470, 1010, 0), (LAU3, 1130, 900, 0), (BUI2, 1470, 1010, 0), (BUI1, 380, 960, 0), (LAU1, 250, 640, 0) if 0 else (BUI1, 1060, 420, 0), (DA2, 575, 990, 0), (LAU1, 100, 900, 0), (QT[0], 900, 455, 0), (QT[2], 380, 800, 0), (QT[3], 1080, 800, 0), (NGUOI, 745, 930, 0)): dan(A, m, x, y, f)
luu(A, 'ban_2.png')

# ======================== Bản 3: hai tầng, sân cửa đá ở trên, rừng thông ở dưới ========================
A = nen(TREN); MEP = 505 + 14 * np.sin(np.arange(W) / 90.) + 9 * np.sin(np.arange(W) / 37. + 1) + 26 * ((np.arange(W) - 768) / 768.) ** 2
ve_duong(A, [[(822, 330, 74), (815, 400, 84), (800, 470, 78)], [(434, 330, 46), (500, 400, 46), (680, 430, 56), (815, 430, 60)], [(815, 430, 60), (1050, 440, 50), (1300, 425, 46), (1560, 400, 46)]], YY > 318); khe_bac(A)
for x in range(W):                                                                            # vách ngăn hai tầng
    y = int(MEP[x]); c = O[908:1022, SOC[(x * 1) % len(SOC)]]; n = 92; A[y:y + n, x] = c[14:14 + n] * np.r_[np.ones(n - 14), np.linspace(1, .72, 14)][:, None]; A[y + n:y + n + 26, x] *= np.linspace(.62, 1, 26)[:, None]
b_ = to(BAC_DA, 1.12); b_ = np.array(Image.fromarray(b_.clip(0, 255).astype(np.uint8)).resize((b_.shape[1], 142), Image.LANCZOS)).astype(float); ve_duong(A, [[(800, 630, 84), (770, 720, 66), (690, 800, 62), (700, 900, 62), (742, 1030, 72)], [(690, 800, 50), (520, 790, 46), (380, 800, 50)]], YY > 612); dan(A, b_, 800, 632)
for m, x, y, f in ((PHIEN2, 815, 405, 0), (to(HO, 1.0), 262, 930, 0), (PHIEN, 1330, 470, 0), (TAO, 640, 415, 0), (HONG, 1120, 400, 0) if 0 else (BUI1, 1010, 400, 0), (THONG2, 540, 770, 0), (THONG3, 1010, 800, 0), (THONG1, 1240, 905, 1), (to(THONG, .95), 1440, 1010, 0), (THONG1, 60, 760, 1) if 0 else (TUNG, 60, 660, 0), (TUNG, 104, 684, 0), (to(THONG2, .95), 330, 700, 1), (TUNG, 900, 740, 0), (GO, 1010, 960, 0), (HONG, 520, 985, 0), (LAU1, 860, 850, 0), (LAU2, 1200, 1000, 0), (BUI1, 880, 990, 0), (DA2, 610, 1000, 0), (LAU3, 90, 1010, 0), (BUI2, 300, 1012, 0), (LAU1, 1370, 760, 0), (BUI1, 700, 690, 0), (LAU1, 80, 480, 0), (DA2, 330, 470, 0), (QT[0], 720, 860, 0), (QT[1], 830, 780, 0), (QT[2], 620, 830, 0), (NGUOI, 745, 850, 0)): dan(A, m, x, y, f)
luu(A, 'ban_3.png')

f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30); T = Image.new('RGB', (1714, 1256), (26, 24, 33)); d = ImageDraw.Draw(T)
for i, (a, t) in enumerate([('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh, thêm khe núi lên hướng bắc'), ('ban_2', 'Bản 2: hố đất sét lớn ở giữa, đường vòng quanh'), ('ban_3', 'Bản 3: hai tầng, sân cửa đá trên, rừng thông dưới')]):
    x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618; T.paste(Image.open(G + a + '.png').convert('RGB').resize((842, 564), Image.LANCZOS), (x, y)); d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
T.save(G + 'chon_rung_thong_nui.png')
