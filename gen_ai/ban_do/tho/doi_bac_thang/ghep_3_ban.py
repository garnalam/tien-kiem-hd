"""Đồi Bậc Thang: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(float); H, W = O.shape[:2]
r, g, b = O[..., 0], O[..., 1], O[..., 2]; mx, mn = O.max(2), O.min(2)
R = np.random.default_rng(5); X = np.arange(W); YY, XX = np.mgrid[0:H, 0:W]

def lat(o, B=36, V=14):      # lát kín một mặt từ các ô mẫu, mép hòa vào nhau
    T = np.zeros((H, W, 3)); K = np.zeros((H, W, 1)); f = np.minimum(np.arange(B) + 1, np.arange(B)[::-1] + 1).clip(0, V) / V; f = (f[:, None] * f[None])[..., None]
    for y in range(0, H, B - V):
        for x in range(0, W, B - V):
            x0, y0, x1, y1 = o[int(R.integers(len(o)))]; xx, yy = int(R.integers(x0, x1 - B + 1)), int(R.integers(y0, y1 - B + 1)); h, w = min(B, H - y), min(B, W - x)
            T[y:y + h, x:x + w] += O[yy:yy + h, xx:xx + w] * f[:h, :w]; K[y:y + h, x:x + w] += f[:h, :w]
    T = T / np.maximum(K, 1e-3); return T - .8 * (nd.gaussian_filter(T, (16, 16, 0)) - T.mean((0, 1)))
CO = lat([(370, 982, 500, 1024), (1445, 545, 1530, 590), (540, 985, 610, 1024)]); DAT = lat([(660, 940, 830, 1020), (400, 420, 460, 480), (872, 185, 935, 235)])

def da_giac(p, them=0):
    k = Image.new('L', (W, H), 0); ImageDraw.Draw(k).polygon(p, fill=255); k = np.array(k) > 0; return nd.binary_dilation(k, iterations=them) if them else k
def cat(o, p=None, bo=None):      # cắt một món: ô, đa giác, màu bỏ đi
    x0, y0, x1, y1 = o; m = da_giac(p)[y0:y1, x0:x1] if p else np.ones((y1 - y0, x1 - x0), bool)
    if bo is not None: m = m & ~bo[y0:y1, x0:x1]
    m = nd.binary_opening(m) | (m & nd.binary_dilation(nd.binary_opening(m))); l, n = nd.label(m); c = nd.sum(m, l, range(n + 1)); m &= c[l] > 60
    return np.dstack([O[y0:y1, x0:x1], m * 255.])
def dan(A, m, x, y, lat_=False):      # x giữa, y chân
    if lat_: m = m[:, ::-1]
    h, w = m.shape[:2]; x, y = int(x - w // 2), int(y - h); X0, Y0, X1, Y1 = max(0, x), max(0, y), min(A.shape[1], x + w), min(A.shape[0], y + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = m[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:] / 255; A[Y0:Y1, X0:X1] = A[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a
def bong(A, x, y, rx, ry): k = ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 < 1; A[k] *= .72

TROI = (b > r + 4); XANH = (g > r - 6) & (mx - mn > 40); VANG = (r > 120) & (r > b + 60) & (g > b + 28)
xam = (mx - mn < 46) & (mx > 60)
def khoi(w, c, t, m):      # một viên đá kè: mặt trên sáng, mặt trước tối
    q = np.zeros((c + t, w, 4)); q[..., 3] = 255; q[:t, :, :3] = np.array([196, 190, 172]) * m; q[t:, :, :3] = np.array([132, 128, 120]) * m; q[t:t + 2, :, :3] = np.array([214, 208, 190]) * m
    q[..., :3] *= (.9 + .2 * nd.gaussian_filter(R.random((c + t, w)), 1.2) / .55)[..., None]; q[-2:, :, :3] *= .6; q[:, :1, :3] *= .7; q[:, -2:, :3] *= .7
    for y, x in ((0, 0), (0, 1), (1, 0), (0, -1), (0, -2), (1, -1), (-1, 0), (-1, -1)): q[y, x, 3] = 0
    return q
DA = [khoi(int(R.integers(18, 24)), int(R.integers(9, 14)), int(R.integers(8, 11)), R.uniform(.88, 1.06)) for _ in range(14)]
SOC = np.arange(770, 950); SOC = np.concatenate([SOC, SOC[::-1]])      # mép cỏ + vách đất
LUA = np.arange(690, 1130); LUA = np.concatenate([LUA, LUA[::-1]])
LUA_A = nd.binary_closing(VANG & (g > 95), iterations=1)
CHOI = cat((150, 294, 352, 460), [(150, 350), (200, 318), (202, 298), (282, 296), (288, 310), (346, 346), (344, 360), (326, 362), (326, 402), (350, 402), (350, 440), (332, 448), (215, 458), (206, 446), (172, 430), (172, 360), (150, 356)])
BU = cat((786, 426, 882, 524), [(804, 448), (828, 427), (858, 446), (856, 452), (880, 454), (880, 464), (858, 470), (850, 490), (840, 492), (840, 523), (829, 523), (829, 492), (818, 488), (814, 470), (788, 474), (788, 464), (812, 458)])
HONG = cat((1184, 304, 1376, 466), [(1190, 380), (1212, 330), (1250, 320), (1262, 306), (1330, 308), (1350, 330), (1372, 366), (1362, 380), (1320, 384), (1306, 400), (1308, 440), (1326, 450), (1326, 458), (1246, 464), (1256, 446), (1282, 436), (1278, 400), (1255, 386), (1210, 392)])
BO = cat((1064, 434, 1196, 492), [(1068, 486), (1074, 436), (1090, 436), (1105, 470), (1108, 436), (1124, 436), (1134, 470), (1138, 436), (1154, 436), (1165, 470), (1170, 434), (1184, 434), (1194, 486), (1180, 490), (1080, 490)])
DEN = cat((548, 766, 664, 930), [(596, 768), (614, 768), (628, 788), (628, 802), (660, 804), (662, 852), (640, 856), (634, 816), (616, 826), (614, 896), (624, 902), (624, 922), (606, 928), (588, 922), (588, 902), (598, 896), (598, 826), (580, 816), (574, 854), (552, 856), (550, 804), (582, 802), (582, 788)])
CO1 = cat((492, 788, 546, 934), [(494, 800), (526, 800), (528, 790), (542, 790), (544, 804), (540, 812), (540, 932), (530, 932), (530, 894), (502, 894), (502, 812), (494, 808)])
_RAO = 0; RAO = cat((186, 880, 488, 934), [(188, 884), (204, 882), (206, 894), (256, 894), (258, 884), (272, 884), (272, 894), (328, 894), (328, 884), (344, 884), (354, 882), (366, 882), (390, 882), (402, 894), (470, 894), (470, 882), (484, 882), (486, 920), (400, 926), (270, 932), (190, 930)])
LAU = cat((1060, 832, 1190, 900), [(1062, 896), (1064, 862), (1110, 842), (1130, 838), (1184, 874), (1182, 886), (1150, 886), (1110, 896)], (r > g + 30) & (r < 170))
QUYT = cat((408, 914, 512, 980), [(410, 962), (420, 934), (450, 916), (480, 920), (504, 942), (508, 970), (470, 978), (430, 974)])
TUNG = cat((1364, 698, 1536, 962), [(1364, 850), (1380, 792), (1396, 744), (1420, 706), (1450, 702), (1490, 730), (1536, 752), (1536, 890), (1510, 900), (1520, 950), (1500, 962), (1450, 956), (1470, 900), (1384, 904)], (b > g - 2) | (mx > 150) & (mx - mn < 70))
TUNG2 = cat((0, 528, 208, 736), [(0, 592), (50, 545), (90, 530), (116, 560), (152, 580), (204, 598), (196, 634), (140, 654), (80, 660), (64, 700), (70, 732), (14, 732), (36, 690), (40, 656), (0, 640)], (b > g - 2) | (mx > 150) & (mx - mn < 70))
DA_T = cat((48, 880, 232, 988), [(52, 920), (80, 894), (110, 884), (144, 890), (160, 930), (200, 932), (228, 968), (200, 986), (140, 976), (110, 950), (56, 948)])
AO1 = cat((78, 712, 578, 820), [(80, 745), (95, 727), (130, 714), (200, 716), (260, 721), (340, 731), (430, 725), (500, 727), (545, 747), (566, 770), (560, 786), (490, 788), (488, 814), (420, 818), (300, 812), (200, 802), (120, 780), (85, 762)])
AO2 = cat((612, 548, 1394, 682), [(615, 612), (700, 597), (800, 604), (900, 599), (1000, 589), (1100, 574), (1200, 561), (1290, 551), (1320, 549), (1350, 564), (1385, 589), (1391, 610), (1370, 633), (1300, 651), (1200, 663), (1100, 669), (950, 676), (800, 679), (700, 661), (640, 641)])
for _x, _l in ((452, 0),): dan(AO1[..., :3], QUYT, _x, 112); k_ = np.zeros((108, 500, 4)); dan(k_[..., :3], np.dstack([QUYT[..., 3:].repeat(3, 2), QUYT[..., 3]]), _x, 112); AO1[..., 3] = np.maximum(AO1[..., 3], k_[..., 0])
NGUOI = cat((716, 832, 766, 924), [(736, 834), (752, 834), (764, 852), (764, 880), (760, 906), (752, 922), (730, 922), (718, 902), (722, 866), (724, 848)])

def cong(p, n=24):      # đường cong trơn qua các điểm
    p = np.array([p[0]] + list(p) + [p[-1]], float); o = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, False): a, b_, c, d = p[i - 1:i + 3]; o.append(.5 * (2 * b_ + (c - a) * t + (2 * a - 5 * b_ + 4 * c - d) * t * t + (3 * b_ - a - 3 * c + d) * t ** 3))
    return np.array(o + [p[-2]])
def duong(p):      # p = [(x, y, nửa rộng)] -> mặt nạ, hai mép
    c = cong(p); d = np.gradient(c[:, :2], axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(*d.T), 1e-6)[:, None]; n[:, 1] *= .75
    a, z = c[:, :2] + n * c[:, 2:], c[:, :2] - n * c[:, 2:]; M = np.zeros((H, W), bool)
    for i in range(len(c) - 1): M |= da_giac([tuple(q) for q in (a[i], a[i + 1], z[i + 1], z[i])])
    return nd.binary_closing(M, iterations=2), [a, z]
def da_vien(A, mep, M, bo=()):      # xếp đá dọc hai mép
    L = []
    for q in mep:
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        for t in np.arange(8, s[-1], 21):
            x, y = np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])
            if not any(u[0] < x < u[2] and u[1] < y < u[3] for u in bo): L.append((y, x))
    for y, x in sorted(L):
        if 0 <= int(x) < W and 0 <= int(y) < H and not nd.binary_erosion(M[max(0, int(y) - 12):int(y) + 12, max(0, int(x) - 12):int(x) + 12], iterations=9).any(): dan(A, DA[int(R.integers(len(DA)))], x, y + 11)

def dung(ten, bac, lua, ao, duongs, do, giu, bo_da=(), suoi=None, san=None):
    """bac = các đường mép bậc từ trên xuống y(x); lua = [(bậc, x0, x1, số hàng)]; giu = hàng giữ nguyên từ ảnh gốc ở trên cùng."""
    A = O.copy(); D = [duong(p) for p in duongs]; M = np.zeros((H, W), bool)
    for m, _ in D: M |= m
    if san is not None: M |= san
    K = nd.binary_dilation(M, iterations=26); tr = np.where(giu < 0, 0, giu); duoi = YY > tr[None]; A[duoi] = CO[duoi]
    if suoi: S, _ = duong(suoi); K |= nd.binary_dilation(S, iterations=14)
    for k, f in enumerate(bac):
        for q in lua:
            if q[0] != k: continue
            for h in range(q[3]):
                ok = np.zeros(W, bool)
                for x in range(q[1], q[2]): y = int(f[x]) - 34 - (q[3] - 1 - h) * 24; ok[x] = 0 <= y < H and not K[y, x]
                xa = nd.distance_transform_edt(np.pad(ok, 1))[1:-1] + (0 if q[1] else (X < 200) * 200) + (0 if q[2] < W else (X > W - 200) * 200)
                for x in np.where(ok)[0]:
                    y = int(f[x]) - 34 - (q[3] - 1 - h) * 24
                    s = LUA[(x + 97 * h + 53 * k) % len(LUA)]; c = O[316:392, s]; a = LUA_A[316:392, s].copy(); a[:max(0, 76 - int(20 + xa[x] * 1.5 + 9 * R.random()))] = False; Y0 = max(0, y - 76); z = 76 - (y - Y0); A[Y0:y, x][a[z:]] = c[z:][a[z:]]
        for x in range(W):
            y = int(f[x])
            if y >= H + 30 or y < 0: continue
            s = SOC[x % len(SOC)]; c = O[686:728, s]; Y0 = max(0, y - 8); e = min(H, y + 34)
            if e > Y0: A[Y0:e, x] = c[Y0 - (y - 8):e - (y - 8)]
            e2 = min(H, y + 40); A[min(H, y + 34):e2, x] *= .8
    for q in ao: dan(A, *q)
    if suoi:
        A[nd.binary_dilation(S, iterations=7)] = np.array([112, 78, 44]) * (.85 + .3 * R.random((H, W)))[nd.binary_dilation(S, iterations=7)][:, None]
        n = 26; T = np.array([104, 128, 140.]) * (.92 + .16 * nd.gaussian_filter(R.random((H, W)), (1, 5)))[..., None]; A[S] = T[S]; k = S & (nd.gaussian_filter(R.random((H, W)), (.8, 5)) > .56); A[k] = (196, 214, 222)
    A[nd.binary_dilation(M, iterations=3) & duoi] = CO[nd.binary_dilation(M, iterations=3) & duoi] * .85; A[M & duoi] = DAT[M & duoi]
    for m, e in D: da_vien(A, e, M, bo_da)
    for q in sorted(do, key=lambda q: q[2]):
        if q[0] is not None: dan(A, *q)
    Image.fromarray(A.clip(0, 255).astype('uint8')).save(G + ten); print(ten)
def noi(p): p = np.array(p, float); return nd.gaussian_filter1d(np.interp(X, p[:, 0], p[:, 1]), 38, mode='nearest') + 3 * np.sin(X / 47.)
def cau(rong, cao):      # cầu ván
    m = np.zeros((cao, rong, 4)); m[..., 3] = 255; m[..., :3] = (150, 104, 62)
    for x in range(0, rong, 13): m[:, x:x + 2, :3] = (92, 58, 34); m[:, x + 2:x + 5, :3] = (174, 126, 78)
    for y in (0, cao - 9): m[y:y + 9, :, :3] = (112, 72, 42); m[y:y + 2, :, :3] = (180, 130, 82)
    return m

# ======================== Bản 1: đúng như ảnh, nối lối đông vào đường chính ========================
A = O.copy(); p = [(1462, 470, 42), (1450, 560, 44), (1478, 650, 42), (1480, 760, 40), (1440, 880, 44), (1300, 968, 40), (1050, 985, 38), (800, 975, 40)]; M, e = duong(p); M &= (YY > 528) & ((XX > 846) | (YY < 900)); V_ = nd.binary_dilation(M, iterations=4) & (YY > 528) & (XX > 862)
A[V_] = CO[V_] * .88; A[M] = DAT[M]; da_vien(A, [q[q[:, 1] > 548] for q in e], M, [(600, 800, 880, 1024)])
dan(A, TUNG, 1450, 962); Image.fromarray(A.clip(0, 255).astype('uint8')).save(G + 'ban_1.png'); print('ban_1.png')

# ======================== Bản 2: ruộng ôm quanh sân phơi lúa ========================
giu = noi([(0, 210), (160, 190), (240, 150), (700, 130), (860, 128), (1300, 175), (1420, 200), (1536, 230)])
f = [noi([(0, y0 + d), (260, y0 + d * .55), (560, y0 + d * .1), (980, y0 + d * .1), (1280, y0 + d * .55), (1536, y0 + d)]) for y0, d in ((180, 110), (300, 170), (430, 300))]; f += [noi([(0, 948), (500, 930), (1000, 930), (1536, 948)])]
san = ((XX - 768) / 330) ** 2 + ((YY - 640) / 118) ** 2 < 1
dung('ban_2.png', f, [(1, 20, 1520, 1), (2, 30, 1510, 1)], [(AO1, 300, 885), (AO1, 1200, 885, True)],
     [[(782, 40, 30), (790, 130, 40), (770, 260, 46), (775, 400, 48), (768, 560, 52)], [(768, 700, 60), (750, 850, 62), (740, 1024, 70)], [(1000, 640, 48), (1200, 640, 46), (1380, 600, 46), (1540, 590, 46)]],
     [(CHOI, 560, 690), (BO, 960, 610), (BO, 930, 700), (HONG, 1130, 560), (BU, 430, 455), (BU, 1290, 470), (NGUOI, 768, 660), (DEN, 630, 940), (DEN, 860, 940), (CO1, 550, 945), (CO1, 940, 945, True), (TUNG2, 90, 760), (TUNG, 1450, 900), (RAO, 330, 1000), (RAO, 1180, 1000), (LAU, 90, 960), (LAU, 1400, 1000), (QUYT, 480, 1010), (DA_T, 120, 1024), (DA_T, 1440, 1024, True)], giu, [(480, 540, 1060, 740)], san=san)

# ======================== Bản 3: hai quả đồi, mương nước chảy giữa ========================
def doi(y0, c, t, ph): return noi([(0, y0 - c * .5), (330, y0), (620, y0 - c * .6), (720, y0 - c), (840, y0 - c), (930, y0 - c * .6), (1200, y0 + ph), (1536, y0 - c * .5 + ph)])
f = [doi(215, 95, 0, 0), doi(350, 105, 0, 10), doi(490, 115, 0, 8), doi(660, 120, 0, 8), doi(862, 110, 0, 4)]
dung('ban_3.png', f, [(1, 0, 1536, 1), (2, 0, 1536, 1)], [(AO1, 320, 608), (AO1, 330, 806), (AO1, 1225, 818, True), (AO1, 1235, 628, True)],
     [[(782, 40, 30), (790, 130, 40), (800, 300, 48), (770, 520, 52), (740, 760, 56), (740, 1024, 66)], [(830, 566, 34), (1000, 520, 34), (1250, 512, 36), (1540, 500, 40)]],
     [(CHOI, 250, 470), (HONG, 1330, 470), (BO, 1130, 478), (BO, 480, 330), (BU, 440, 452), (BU, 1010, 330), (NGUOI, 742, 900), (DEN, 600, 950), (DEN, 920, 950), (CO1, 530, 955), (CO1, 992, 955, True), (cau(120, 62), 905, 580), (TUNG2, 70, 770), (TUNG, 1460, 930), (RAO, 300, 990), (RAO, 1200, 990), (LAU, 110, 930), (LAU, 1390, 700), (QUYT, 460, 1010), (DA_T, 110, 1024), (DA_T, 1420, 1024, True), (DA_T, 925, 178)], giu, [(850, 480, 960, 600)],
     suoi=[(905, 150, 10), (912, 300, 15), (890, 450, 18), (900, 600, 20), (868, 760, 22), (862, 1030, 26)])
