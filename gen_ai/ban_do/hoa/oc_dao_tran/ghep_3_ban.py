"""Ốc Đảo trấn: 3 phương án bố cục, cắt ghép từ chính ảnh gốc, không tốn lượt vẽ.  python -X utf8 ghep_3_ban.py   -> ban_1..3.png, chon_oc_dao_tran.png"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
O = np.array(Image.open(G + 'anh_goc.png').convert('RGB')).astype(float); H, W = O.shape[:2]; R = np.random.default_rng(7); W2, H2 = 2304, 1536
CAT = np.median(O[600:760, 460:640].reshape(-1, 3), 0)
def tim_cat(w=150, h=70):                                                    # mảnh cát trơn nhất trong ảnh, để lát nền
    g = O.mean(2); m = nd.uniform_filter(g, (h, w)); s = nd.uniform_filter(g * g, (h, w)) - m * m + (np.abs(m - CAT.mean()) > 14) * 1e6; s[:h] = s[-h:] = 1e9; s[:, :w] = s[:, -w:] = 1e9; y, x = np.unravel_index(s.argmin(), s.shape); return O[y - h // 2:y + h // 2, x - w // 2:x + w // 2]
P = tim_cat(); P = P - nd.gaussian_filter(P, (20, 20, 0))
def cat(w, h):
    A = np.zeros((h, w, 3)); a, b = P.shape[:2]
    for y in range(0, h, a):
        for x in range(0, w, b): q = P[::R.choice((1, -1)), ::R.choice((1, -1))]; A[y:y + a, x:x + b] = q[:h - y, :w - x]
    n = nd.gaussian_filter(R.normal(0, 1, (h, w)), 60); return A + CAT + (n / n.std() * 3)[..., None]
def mem(w, h, t, n):                                                         # t: các cạnh làm mềm (trái, trên, phải, dưới)
    x, y = np.arange(w), np.arange(h); f = lambda d: np.clip((d + .5) / n, 0, 1); mx = (f(x) if t[0] else 1.) * (f(w - 1 - x) if t[2] else 1.) * np.ones(w); my = (f(y) if t[1] else 1.) * (f(h - 1 - y) if t[3] else 1.) * np.ones(h); return (my[:, None] * mx[None])[..., None]
def dat(A, o, X, Y, lat=False, t=(1, 1, 1, 1), n=16, can=True):              # dán mảnh o = (x0, y0, x1, y1) của ảnh gốc vào (X, Y)
    x0, y0, x1, y1 = o; p = O[y0:y1, x0:x1].copy(); p = p[:, ::-1] if lat else p; h, w = p.shape[:2]; X, Y = int(X), int(Y); m = mem(w, h, t, n)
    a, b, c, d = max(0, -X), max(0, -Y), min(w, A.shape[1] - X), min(h, A.shape[0] - Y); s = np.s_[Y + b:Y + d, X + a:X + c]; A[s] = A[s] * (1 - m[b:d, a:c]) + p[b:d, a:c] * m[b:d, a:c]
def xoa(A, x0, y0, x1, y1, n=18): m = mem(x1 - x0, y1 - y0, (1, 1, 1, 1), n); A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - m) + cat(x1 - x0, y1 - y0) * m
BUI_T = (0, 760, 600, 1024); BUI_P = (1000, 896, 1536, 1024)
def khoet(o, bo=()):                                                         # khoét món đồ khỏi nền cát: khác màu cát thì giữ, bo: các ô bỏ hẳn (tọa độ ảnh gốc)
    x0, y0, x1, y1 = o; p = O[y0:y1, x0:x1]; n = nd.gaussian_filter(p, (1, 1, 0)); m = np.abs(n - CAT).max(2) > 26
    for a, b, c, d in bo: m[max(0, b - y0):max(0, d - y0), max(0, a - x0):max(0, c - x0)] = 0
    m = nd.binary_fill_holes(nd.binary_closing(np.pad(m, 6), iterations=4))[6:-6, 6:-6]; lb, k = nd.label(m); c = nd.sum(m, lb, range(k + 1)); m = m & (c[lb] > 260); return np.dstack([p, nd.gaussian_filter(m.astype(float), .8) * 255])
def tha(A, q, X, Y, lat=False):
    q = q[:, ::-1] if lat else q; h, w = q.shape[:2]; X, Y = int(X), int(Y); a, b, c, d = max(0, -X), max(0, -Y), min(w, A.shape[1] - X), min(h, A.shape[0] - Y)
    if c > a and d > b: s_ = np.s_[Y + b:Y + d, X + a:X + c]; m = q[b:d, a:c, 3:] / 255; A[s_] = A[s_] * (1 - m) + q[b:d, a:c, :3] * m
GIAN = khoet((60, 186, 334, 352), [(0, 0, 176, 262), (0, 0, 206, 214), (326, 180, 340, 360)]); DUA = khoet((30, 592, 312, 742), [(0, 580, 48, 612), (48, 580, 100, 598)]); LAC = khoet((384, 382, 566, 512))
NHA_1 = khoet((62, 158, 604, 350), [(0, 0, 176, 262), (0, 0, 206, 214), (206, 0, 334, 190), (548, 0, 610, 186)]); NHA_2 = khoet((8, 374, 386, 590)); NHA_P = khoet((915, 138, 1400, 346), [(900, 100, 1086, 196), (1340, 100, 1410, 164)]); LO = khoet((600, 336, 676, 430)); BUI = khoet((0, 764, 170, 900)); CO = khoet((268, 740, 340, 790)); NG = khoet((700, 632, 840, 768))
CAY = khoet((36, 0, 332, 196)); LAU_T = O[40:112, 640:735]; LAU_P = O[44:112, 806:890]
def cay(A, x, lat=False): dat(A, (0, 0, 332, 198), x, 0, lat, (1, 0, 1, 1), 14)
def da(A, X):                                                                # gờ đá phía nam hai bên ảnh gốc
    y = A.shape[0]
    for x, o, l in ((X - 585, BUI_T, True), (X - 1170, BUI_T, False), (X + W - 14, BUI_P, True), (X + W + 510, BUI_P, False)): -600 < x < W2 and dat(A, o, x, y - (o[3] - o[1]), l, (1, 1, 1, 0), 20)
def duong(A, x, y0, y1):
    for y in range(y0, y1, 214): dat(A, (662, 772, 858, min(1000, 772 + y1 - y + 14)), x, y, t=(0, 1, 0, 0), n=12)
def ban_2():                                                                 # trấn bên phải, vườn nho và ruộng dưa phía tây, mương nhánh dẫn nước vào vườn
    A = cat(W2, H2); X = 740; [cay(A, X - 322 * k, k % 2 == 1) for k in (3, 2, 1)]; da(A, X); dat(A, (0, 0, W, 612), X, 0, t=(1, 0, 1, 1), n=20)
    k = np.rot90(O[206:266, 748:802], 1).copy(); w = k.shape[1]
    for x in range(40, X + 742, w): e = min(w, X + 742 - x); A[352:352 + k.shape[0], x:x + e] = k[:, :e]
    tha(A, NHA_2, X + 8, 374 + 14); xoa(A, X + 374, 404, X + 590, 524); tha(A, LAC, X + 392, 432); tha(A, LO, X + 600, 336)
    duong(A, X + 662, 604, H2 - 250); dat(A, (590, 772, 950, H), X + 590, H2 - 252, t=(1, 1, 1, 0), n=16); dat(A, BUI_T, X, H2 - 264, t=(1, 1, 1, 0)); dat(A, BUI_P, X + 1000, H2 - 128, t=(1, 1, 1, 0))
    dat(A, (936, 612, 1430, 890), X + 936, 800, n=16); tha(A, DUA, X + 90, 760); tha(A, NHA_1, X + 60, 960, True); tha(A, NG, X + 690, 980)
    for i, x in enumerate((40, 370)): [tha(A, GIAN, x, y, i == 1) for y in (190, 440, 610)]; [tha(A, DUA, x + 6, y) for y in (830, 1010)]
    [tha(A, CO, x, y) for x, y in ((690, 700), (330, 960), (X + 520, 900), (X + 560, 1150), (X + 940, 1180), (680, 1010))]; return A
def ho(A, cx, a1, b1, y1, a2, b2, y2):                                        # hồ trăng khuyết, lau mọc quanh bờ nam
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]; f = (np.hypot((xx - cx) / a1, (yy - y1) / b1) < 1) & (np.hypot((xx - cx) / a2, (yy - y2) / b2) > 1); r = nd.gaussian_filter(f.astype(float), 2)[..., None]; bo = nd.gaussian_filter(nd.binary_dilation(f, iterations=14).astype(float), 5)[..., None]
    A[:] = A * (1 - bo * .5) + np.array((168, 112, 76)) * bo * .5; sau = nd.distance_transform_edt(f); u = np.clip(sau / 90, 0, 1)[..., None]; nuoc = np.array((86, 160, 168)) * (1 - u) + np.array((44, 104, 142)) * u
    g = R.normal(0, 1, A.shape[:2]); v = nd.gaussian_filter(g, (1.1, 11)); v /= v.std(); nuoc = nuoc + (np.clip(v - .9, 0, 2) * 34)[..., None] - (np.clip(-v - 1, 0, 2) * 12)[..., None]; v2 = nd.gaussian_filter(R.normal(0, 1, A.shape[:2]), (.8, 3)); v2 /= v2.std(); nuoc[(v2 > 2.9) & (np.abs(xx - cx) < a1 * .5)] = (236, 248, 240); A[:] = A * (1 - r) + nuoc * r
def ban_3():                                                                 # lội ngược mương: hồ trăng khuyết ở bắc, trấn ở nam
    A = cat(W2, H2); X = (W2 - W) // 2; cx = X + 775; DY = 512; da(A, X); dat(A, (330, 0, 460, 44), 0, 0, t=(0, 0, 0, 1)); d_ = O[0:46, 330:450]
    ho(A, cx, 640, 330, 50, 470, 190, -70); T = khoet_lau(); [tha(A, T[i % 2], cx + 640 * np.cos(q) - 46, 50 + 330 * np.sin(q) - 50, i % 3 == 0) for i, q in enumerate(np.linspace(.08, np.pi - .08, 30)) if abs(cx + 640 * np.cos(q) - cx) > 70]
    [cay(A, x, l) for x, l in ((-200, False), (110, True), (1870, False), (2170, True))]; [tha(A, CAY, x, y, l) for x, y, l in ((880, -90, False), (1130, -96, True))]
    dat(A, (0, 372, W, 745), X, 372 + DY, t=(1, 1, 1, 0), n=26); dat(A, (0, 745, W, H), X, 745 + DY, t=(1, 0, 1, 0), n=26); dat(A, (676, 262, 872, 400), X + 676, 262 + DY, t=(1, 1, 1, 0), n=14)
    for y in range(372, 372 + DY - 60, 60): dat(A, (740, 200, 812, 262), X + 740, y, t=(0, 0, 0, 0), n=2)
    tha(A, NHA_1, X + 62, 158 + DY); tha(A, NHA_P, X + 950, 138 + DY); tha(A, LO, X + 600, 336 + DY); tha(A, LO, X + 858, 336 + DY)
    q = khoet((672, 146, 716, 262)); [tha(A, q, x, y, l) for y in (420, 570) for x, l in ((X + 660, False), (X + 846, True))]
    tha(A, GIAN, 80, 470); tha(A, GIAN, 110, 700); tha(A, DUA, 60, 960); tha(A, DUA, 1960, 500); tha(A, DUA, 1960, 700); tha(A, GIAN, 1980, 900, True); tha(A, LAC, 1420, 470); tha(A, LAC, 1620, 520, True); [tha(A, CO, x, y) for x, y in ((420, 560), (800, 480), (1360, 660), (1880, 440), (360, 1000), (1300, 560), (700, 600))]; return A
def khoet_lau():
    L = []
    for o in ((640, 44, 735, 112), (806, 48, 890, 112)): p = O[o[1]:o[3], o[0]:o[2]]; m = (p[..., 2] < p[..., 1] * .93) & (p.mean(2) < 165) | (p.min(2) > 205); m = nd.binary_closing(m, iterations=2); L.append(np.dstack([p, m * 255.]))
    return L
def luu(A, t): Image.fromarray(A.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save(G + t); print(t)
if __name__ == '__main__':
    Image.fromarray(O.astype(np.uint8)).save(G + 'ban_1.png'); luu(ban_2(), 'ban_2.png'); luu(ban_3(), 'ban_3.png')
    f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 27); T = Image.new('RGB', (1714, 1256), (26, 24, 33)); d = ImageDraw.Draw(T)
    for i, (a, t) in enumerate([('anh_goc', 'Ảnh gốc'), ('ban_1', 'Bản 1: đúng như ảnh, trấn nhỏ quanh bể nước'), ('ban_2', 'Bản 2: trấn rộng, thêm vườn nho và ruộng dưa phía tây'), ('ban_3', 'Bản 3: hồ trăng khuyết ở bắc, theo mương xuống trấn')]):
        x, y = 10 + (i % 2) * 852, 56 + (i // 2) * 618; T.paste(Image.open(G + a + '.png').convert('RGB').resize((842, 564), Image.LANCZOS), (x, y)); d.text((x + 6, y - 42), t, font=f, fill=(245, 230, 200))
    T.save(G + 'chon_oc_dao_tran.png')
