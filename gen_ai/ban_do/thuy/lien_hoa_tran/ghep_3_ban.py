"""Liên Hoa trấn: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(int); H, W = O.shape[:2]
r, g, b = O[..., 0], O[..., 1], O[..., 2]; mx, mn = O.max(2), O.min(2)
hue = np.where((mx == b) & (mx > mn), 240 - 60 * (g - r) / np.maximum(mx - mn, 1), np.where(mx == g, 120 + 60 * (b - r) / np.maximum(mx - mn, 1), 0))
NUOC = (hue > 172) & (hue < 208) & (mx - mn > 38)
R = np.random.default_rng(7)

def manh(x0, y0, x1, y1, da=None, bo=(), it=150, sen=False):
    """Cắt một mảnh: bỏ nước, giữ các cụm đủ lớn; da = đa giác giới hạn, bo = các ô bỏ hẳn."""
    m = ~NUOC[y0:y1, x0:x1]; l, n = nd.label(~m); c = nd.sum(~m, l, range(n + 1)); m = ~((~m) & (c[l] > 12))
    if sen: m &= nd.binary_dilation((((mx == g) & (mx - mn > 40)) | ((r > g + 25) & (b > g - 10) & (r > 165)) | ((r > 200) & (g > 150)))[y0:y1, x0:x1], iterations=1)
    if da:
        k = Image.new('L', (x1 - x0, y1 - y0), 0); ImageDraw.Draw(k).polygon([(x - x0, y - y0) for x, y in da], fill=255); m &= np.array(k) > 0
    for q in bo: m[max(0, q[1] - y0):q[3] - y0, max(0, q[0] - x0):q[2] - x0] = False
    m = nd.binary_opening(m, iterations=1) | (m & nd.binary_dilation(nd.binary_opening(m, iterations=1)))
    l, n = nd.label(m); c = nd.sum(m, l, range(n + 1)); m &= c[l] > it
    return Image.fromarray(np.dstack([O[y0:y1, x0:x1], m * 255]).astype('uint8'))

def nen_nuoc():
    """Mặt nước sạch: ghép các ô nước không dính đồ, mép hòa vào nhau, giữ độ sáng theo hàng."""
    B, V = 56, 20; lanh = nd.binary_opening(~NUOC, iterations=2); ti = nd.maximum_filter(lanh.astype('uint8'), B + 6); cot = nd.maximum_filter(nd.uniform_filter((~NUOC).astype(float), 9), B)
    ys, xs = np.where((ti == 0) & (cot < .3) & (np.arange(H)[:, None] > 560) & (np.arange(H)[:, None] < H - 30)); print('ô nước sạch', len(ys)); T = np.zeros((H, W, 3)); K = np.zeros((H, W, 1))
    f = np.minimum(np.arange(B) + 1, np.arange(B)[::-1] + 1).clip(0, V) / V; f = (f[:, None] * f[None])[..., None]
    for y in range(0, H, B - V):
        for x in range(0, W, B - V):
            i = int(R.integers(len(ys))); yy, xx = int(np.clip(ys[i] - B // 2, 0, H - B)), int(np.clip(xs[i] - B // 2, 0, W - B))
            h_, w_ = min(B, H - y), min(B, W - x); o = O[yy:yy + B, xx:xx + B][:, ::int(R.choice([1, -1]))][:h_, :w_]; T[y:y + h_, x:x + w_] += o * f[:h_, :w_]; K[y:y + h_, x:x + w_] += f[:h_, :w_]
    return (T / np.maximum(K, 1e-3)).clip(0, 255)
NEN = nen_nuoc()

san = O[500:572, 600:838]; san = np.concatenate([san, san[:, ::-1]], 1); GO = np.tile(san, (H // san.shape[0] + 1, W // san.shape[1] + 1, 1))[:H, :W]
TRUOC = np.array(manh(1351, 468, 1408, 542, it=20)); SAU = np.array(manh(1324, 411, 1394, 452, it=20)); TRAI = np.array(manh(448, 505, 463, 610, it=20)); PHAI = np.array(manh(957, 505, 973, 600, it=20)); BAC = O[852:914, 662:730]

def dan(A, m, x, y):
    m = np.array(m); h, w = m.shape[:2]; X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = m[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:] / 255.; A[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a

def doan(v):      # các đoạn liên tiếp
    v = np.concatenate([[0], v.astype(int), [0]]); d = np.diff(v); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))

def dung(A, o, do, mo=(), tuong=()):
    """o = các ô sàn, do = [(mảnh, x, y chân, y trên)], mo = chỗ để trống lan can, tuong = các mép trước có tường thấp thay cho cọc."""
    M = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in o: M[max(0, y0):y1, max(0, x0):x1] = True
    bong = nd.shift(M.astype(float), (34, 0), order=0) > 0; A[bong & ~M] = A[bong & ~M] * .62
    A[M] = GO[M]; T = np.zeros((H, W), bool)
    for q in mo: T[max(0, q[1]):q[3], max(0, q[0]):q[2]] = True
    L = []
    tr, du = M & ~np.roll(M, 1, 0), M & ~np.roll(M, -1, 0)
    for y in range(1, H - 1):
        for x0, x1 in doan(tr[y] & ~T[y]):
            if x1 - x0 > 8: L.append((y, 'sau', x0, x1))
        for x0, x1 in doan(du[y] & ~T[y]):
            if x1 - x0 > 8: L.append((y + 1, 'truoc', x0, x1))
    tl, pl = M & ~np.roll(M, 1, 1), M & ~np.roll(M, -1, 1)
    for x in range(1, W - 1):
        for y0, y1 in doan(tl[:, x] & ~T[:, x]):
            if y1 - y0 > 8: L.append((y0 + 2, 'trai', x, y0, y1))
        for y0, y1 in doan(pl[:, x] & ~T[:, x]):
            if y1 - y0 > 8: L.append((y0 + 2, 'phai', x, y0, y1))
    for q in do: L.append((q[3] if len(q) > 3 else q[2], 'do', q))
    for q in sorted(L, key=lambda q: q[0]):
        if q[1] in ('sau', 'truoc'):
            y, k, x0, x1 = q; s = SAU if k == 'sau' else TRUOC; n = s.shape[1]; d = (x1 - x0) - 12; so = max(1, round(d / n)); p = d / so
            for i in range(so):
                a = Image.fromarray(s).resize((int(round((i + 1) * p) - round(i * p)), s.shape[0]), 0); dan(A, a, x0 + int(round(i * p)), y - (30 if k == 'sau' else 14))
            dan(A, s[:, :14], x1 - 13, y - (30 if k == 'sau' else 14))
        elif q[1] in ('trai', 'phai'):
            y, k, x, y0, y1 = q; s = TRAI if k == 'trai' else PHAI; y0 -= 22; n = s.shape[0]
            for yy in range(y0, y1 - 6, n): dan(A, s[:min(n, y1 - 6 - yy)], x - 6 if k == 'trai' else x - 9, yy)
        else: m, x, y = q[2][:3]; dan(A, m, x, y - m.height)

def tuong(A, x0, y, x1, cao):      # tường gỗ dưới sân trên
    s = np.tile(GO[:cao, x0:x1] * .42, 1); A[y:y + cao, x0:x1] = s
    for x in range(x0, x1, 57): A[y:y + cao, x:x + 12] = (104, 72, 50)
    A[y:y + 6, x0:x1] = GO[:6, x0:x1] * .55
def bac(A, x0, y, x1, cao):
    s = np.array(Image.fromarray(BAC.astype('uint8')).resize((68, cao), 0)); s = np.tile(s, (1, (x1 - x0) // 68 + 1, 1))[:, :x1 - x0]; A[y:y + cao, x0:x1] = s
    A[y:y + cao, x0 - 5:x0] = (118, 86, 62); A[y:y + cao, x1:x1 + 5] = (118, 86, 62)

# ======================== các mảnh ========================
M_A = manh(216, 58, 502, 272, [(218, 172), (262, 146), (256, 112), (262, 104), (314, 98), (318, 72), (334, 70), (336, 80), (414, 80), (418, 58), (436, 58), (440, 82), (499, 82), (499, 176), (497, 206), (478, 210), (478, 268), (442, 272), (386, 272), (300, 272), (250, 268), (246, 220), (230, 220), (230, 190)])
M_B = manh(1036, 260, 1290, 497, [(1036, 372), (1062, 366), (1064, 320), (1110, 316), (1160, 262), (1184, 262), (1190, 290), (1272, 320), (1272, 340), (1288, 396), (1282, 410), (1280, 497), (1062, 497), (1062, 420), (1040, 400)])
M_C = manh(18, 484, 486, 824, [(18, 824), (18, 730), (34, 670), (66, 612), (100, 600), (128, 556), (250, 520), (262, 484), (290, 484), (300, 515), (420, 555), (425, 660), (486, 660), (486, 824)], [(66, 800, 128, 824), (140, 800, 193, 824), (207, 800, 220, 824)])
M_D = manh(1050, 558, 1396, 842, None, [(1050, 558, 1195, 580), (1245, 558, 1396, 580), (1335, 558, 1396, 655)]); M_GIAN = manh(74, 314, 316, 489, [(120, 489), (120, 474), (74, 474), (74, 430), (98, 314), (290, 314), (290, 420), (312, 420), (312, 470), (232, 474), (232, 489)])
M_XUONG = manh(816, 100, 1138, 298); M_MIEU = manh(1222, 64, 1504, 268); M_THUYEN = manh(736, 786, 1034, 932, [(740, 870), (786, 845), (786, 810), (810, 786), (985, 790), (1034, 812), (1034, 880), (1005, 932), (780, 932)]); M_CON = manh(76, 800, 208, 858)
def hop(*h):      # cột đèn đứng trên sàn: ghép từ các ô chữ nhật khít
    x0, y0, x1, y1 = min(q[0] for q in h), min(q[1] for q in h), max(q[2] for q in h), max(q[3] for q in h); a = np.zeros((y1 - y0, x1 - x0, 4), 'uint8'); a[..., :3] = O[y0:y1, x0:x1]
    for q in h: a[q[1] - y0:q[3] - y0, q[0] - x0:q[2] - x0, 3] = 255
    return Image.fromarray(a)
DEN_T = hop((494, 317, 508, 480), (456, 335, 546, 351), (457, 350, 476, 382), (508, 362, 560, 372), (516, 372, 552, 452), (486, 477, 518, 510))
DEN_P = hop((861, 317, 875, 480), (822, 335, 912, 351), (893, 350, 913, 382), (809, 362, 862, 372), (817, 372, 854, 452), (851, 477, 884, 510))
S1, S2, S3, S4 = manh(0, 840, 280, 1024, None, [(205, 840, 280, 925), (125, 840, 165, 903)], it=40, sen=True), manh(214, 864, 440, 965, None, [(214, 918, 268, 965), (378, 864, 404, 914)], it=40, sen=True), manh(1364, 590, 1536, 712, it=40, sen=True), manh(1376, 745, 1536, 935, None, [(1376, 745, 1396, 840)], it=40, sen=True); S5, S6 = manh(1055, 920, 1255, 1010, it=40, sen=True), manh(1350, 270, 1536, 408, it=40, sen=True)
NG = manh(630, 385, 718, 490, [(634, 402), (660, 400), (670, 392), (700, 392), (716, 412), (712, 462), (702, 488), (672, 488), (660, 470), (660, 440), (636, 425)])
def canh(nha_a=True):
    A = NEN.copy(); k = np.zeros((H, W), bool); k[:112, :440] = True; k[:96, 440:1120] = True; k[:58, 1120:] = True; k[:150, 1428:] = True; k[112:275, :215] = True
    f = nd.gaussian_filter((k | (~NUOC & (np.arange(H)[:, None] < 96) & (np.arange(W)[None] < 1120))).astype(float), 5)[..., None]; A = O * f + NEN * (1 - f); A[60:270, :210] = O[60:270, :210]; return A
def luu(A, t): Image.fromarray(A.clip(0, 255).astype('uint8')).save(G + t); print(t)

# ======================== Bản 1: đúng như ảnh, thêm cầu sang nhà ông lão và miếu ========================
A = O.astype(float).copy(); X = Image.fromarray(np.dstack([O[430:565, 1284:1536], np.full((135, 252), 255)]).astype('uint8'))
A[690:800, 850:1060] = NEN[690:800, 850:1060]; A[655:800, 975:1056] = NEN[655:800, 975:1056]; A[300:356, 1305:1370] = NEN[300:356, 1305:1370]
dung(A, [(772, 716, 1072, 768), (1326, 262, 1392, 432)], [], [(760, 700, 776, 790), (1066, 700, 1090, 790), (1320, 250, 1400, 266), (1320, 426, 1400, 440)])
dan(A, M_THUYEN, 736, 786); luu(A, 'ban_1.png')

# ======================== Bản 2: hai bậc sân, trên là nhà, dưới là bến ========================
A = canh(); dan(A, M_MIEU, 1222, 64); Y1, Y2 = 404, 466
o = [(180, 226, 1190, Y1), (640, 88, 736, 230), (1186, 336, 1390, 396), (1324, 262, 1390, 340)]
dung(A, o, [(M_A, 216, 272), (M_B, 916, 372), (DEN_T, 520, 392), (DEN_P, 770, 392)], [(630, 80, 745, 96), (180, 220, 540, 300), (610, Y1 - 4, 770, Y1 + 4), (1320, 250, 1400, 266), (1180, 330, 1200, 400)])
D2 = [(120, Y2, 1330, 660), (1326, 540, 1536, 610), (610, 650, 770, 900), (440, 850, 620, 902), (760, 850, 1010, 902)]
dung(A, D2, [(M_GIAN, 170, 640), (M_XUONG, 985, 650, 560), (NG, 650, 590)], [(120, Y2 - 4, 1330, Y2 + 4), (430, 840, 450, 910), (1000, 840, 1016, 910), (1530, 500, 1536, 700), (640, 890, 740, 910)])
tuong(A, 180, Y1 + 18, 1190, Y2 - Y1 - 18); A[Y1:Y1 + 20, 610:770] = GO[Y1:Y1 + 20, 610:770]; bac(A, 610, Y1 + 6, 770, Y2 - Y1)
dan(A, M_C, -10, 684); dan(A, M_D, 990, 684); bac(A, 645, 900, 735, 50); dan(A, M_THUYEN, 740, 878); dan(A, M_CON, 480, 940)
for m, x, y in ((S3, 1364, 660), (S4, 1364, 800), (S5, 792, 712), (S6, 1390, 400)): dan(A, m, x, y)
luu(A, 'ban_2.png')

# ======================== Bản 3: bến thuyền hình móng ngựa ========================
A = canh(); o = [(180, 226, 1240, 392), (640, 88, 736, 230), (1236, 268, 1440, 392), (1436, 312, 1536, 374), (46, 388, 440, 750), (1130, 388, 1440, 612), (1130, 600, 1390, 760), (640, 388, 740, 620), (520, 606, 860, 668)]
dan(A, M_MIEU, 1222, 64)
dung(A, o, [(M_A, 216, 272), (M_B, 900, 356), (DEN_T, 500, 384), (DEN_P, 756, 384), (M_GIAN, 90, 500), (M_XUONG, 1120, 600, 500), (NG, 650, 350)], [(630, 80, 745, 96), (180, 220, 540, 300), (1320, 258, 1400, 276), (1530, 300, 1536, 400), (46, 740, 440, 756), (1130, 750, 1440, 766)])
dan(A, M_C, -8, 554); dan(A, M_D, 1072, 624); dan(A, M_THUYEN, 800, 660); dan(A, M_THUYEN.transpose(0), 480, 690); dan(A, M_CON, 480, 470); dan(A, M_CON.transpose(0), 850, 470); dan(A, M_CON, 960, 540)
for m, x, y in ((S1, 0, 880), (S2, 560, 900), (S5, 860, 920), (S4, 1390, 830), (S3, 1200, 930)): dan(A, m, x, y)
luu(A, 'ban_3.png')
