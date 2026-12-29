"""Ảnh động 5 chiêu Mộc cung nữ, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_cung_nu.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi] [so]
'so' ở cuối: ghép dưới cung nam -> gen_ai/tong_hop/cung_nam_nu_chieu<n>.gif"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
KQ = 'gen_ai/ket_qua/moc/'; CH = (88, 144)      # chân trong khung 176


def nho(a, k): return a.resize((round(a.width * k), round(a.height * k)), 0)
def giua(P, im, x, y, mo=1.): dan(P, im, x - im.width, y - im.height, mo)
def chan(P, im, x, y, mo=1.): dan(P, im, x - im.width, y - 2 * im.height, mo)      # gốc cây ở giữa mép dưới


def cong(C, n=40):
    """đường cong mượt qua các điểm, chia đều theo chiều dài"""
    C = np.array([2 * np.array(C[0]) - C[1]] + list(C) + [2 * np.array(C[-1]) - C[-2]], float); t = np.linspace(0, 1, n, endpoint=False)[:, None]; P = []
    for i in range(1, len(C) - 2): a, b, d, e = C[i - 1:i + 3]; P.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3))
    V = np.concatenate(P + [C[-2:-1]]); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(V, axis=0).T))]); g = np.arange(0, L[-1], 1.); return np.stack([np.interp(g, L, V[:, 0]), np.interp(g, L, V[:, 1])], 1)


def uon(P, A, V, duoi, dau, X, Y, dai=340, day=.62):
    """dải hình A (nằm ngang, đầu bên phải) uốn theo đường V (điểm ảnh GIF) từ duoi tới dau; vẽ ở lưới 2 điểm ảnh cho đúng chất pixel"""
    duoi = max(0, duoi); dau = min(len(V) - 1, dau)
    if dau - duoi < 8: return
    W, H = P.width // 2, P.height // 2; R = np.zeros((H, W, 4), np.uint8); g = np.arange(duoi, dau, .5); T = np.gradient(V, axis=0); T = np.stack([np.convolve(np.pad(T[:, i], 9, 'edge'), np.ones(19) / 19, 'valid') for i in (0, 1)], 1); T /= np.maximum(np.hypot(*T.T), 1e-3)[:, None]
    gi = g.astype(int); u = np.clip((A.shape[1] - 1) * (1 - (dau - g) / dai), 0, A.shape[1] - 1).astype(int); C = V[gi] + [X, Y]; N = np.stack([-T[gi][:, 1], T[gi][:, 0]], 1)
    for r in range(A.shape[0]):
        for s in (0, .5):
            q = ((C + N * 2 * day * (r + s - A.shape[0] / 2)) / 2).astype(int); px = A[r, u]; m = (px[:, 3] > 0) & (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H); R[q[m, 1], q[m, 0]] = px[m]
    P.alpha_composite(Image.fromarray(R).resize((W * 2, H * 2), 0))


def sang(a): a[a[..., :3].max(-1) < 150] = 0; return a      # bỏ viền tối của vệt gió


def bo_cut(a, k=1500):
    """bỏ hạt bị mép trên / trái / phải của khung cắt cụt"""
    from scipy import ndimage
    x = np.array(a); l, n = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3)))
    for i in set(l[0]) | set(l[:, 0]) | set(l[:, -1]):
        if i and (l == i).sum() < k: x[l == i] = 0
    return Image.fromarray(x)


# chiêu 1: khung buông tên / vẩy tay; gốc bông lớn (m); cỡ bông; 3 chỗ tên lượn qua (điểm ảnh từ chân, trên mặt đất); đường bay của tên (điểm ảnh từ chân)
TH = {'east': (12, 28, 7.4, .8, [(212, 26), (330, -34), (506, 16)], [(92, -88), (150, -76), (212, -34), (330, -94), (506, -44), (576, -116), (510, -214), (430, -176), (403, -8)]),
      'south': (13, 27, 11.3, .6, [(80, 130), (-86, 205), (94, 270)], [(4, -44), (52, 30), (80, 75), (-86, 150), (94, 215), (134, 150), (66, 100), (6, 190), (0, 335)]),
      'north': (12, 31, 5.0, .6, [(-86, -170), (94, -235), (-98, -310)], [(0, -180), (-50, -195), (-86, -225), (94, -290), (-98, -365), (-54, -446), (42, -440), (14, -330), (0, -150)])}
BAY = .66; MOC = .34      # giây tên bay hết đường; giây bông lớn mọc và nở
_th = {}; RUNG = {}


def truy_hon(P, h, X, Y, t):
    if not _th:
        K = KQ + 'bo_cong_anh/'; g = doc(KQ + 'soi_nha/vong_go/*.png')
        _th.update(ten=[nho(x, .72) for x in doc(K + 'tien_bay/*.png')[:8]], gio=sang(np.array(Image.open(K + 'gio_vet.png').convert('RGBA'))), nmoc=[nho(x, .8) for x in doc(K + 'nho2_thu/*.png')[8::-1]], nbay=[nho(x, .8) for x in doc(K + 'nho2_bay/*.png')[4:11]], hat=[[nho(x, .75) for x in doc(K + f'hat{k}_bay/*.png')[:8]] for k in (1, 2, 5)],
                   o=[g[i] for i in (4, 5, 6, 7, 8, 9, 10, 11)]); R = np.random.default_rng(3); _th['so'] = R.random((54, 6))
        for h_ in TH: z = TH[h_][3]; _th[h_] = ([nho(x, z) for x in doc(K + 'lon_thu/*.png')[15::-1]], [nho(x, z) for x in doc(K + 'lon_dua/*.png')[:12]], [nho(bo_cut(x), z) for x in doc(K + 'lon_bay1/*.png')[3:15]], cong(TH[h_][5]))
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kb, kv, dm, z, cho, _ = TH[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); moc, dua, bay, V = _th[h]
    u = t - s0[kb] + 1e-6; w = t - s0[kv]; cx, cy = X + hx * dm * G_, Y + hy * dm * G_; n = len(V); p = min(1, max(0, u / BAY)); di = (1 - (1 - p) ** 1.25) * (n - 1)
    qua = [BAY * (1 - (1 - np.argmin(np.hypot(V[:, 0] - a, V[:, 1] - b + 60)) / (n - 1)) ** .8) for a, b in cho]      # lúc tên lượn qua từng chỗ
    RUNG[h] = max([k * (1 - v / .16) for v, k in ((u - BAY, 2), (w, 5)) if 0 <= v < .16], default=0)
    def vet():
        if u > 0: uon(P, _th['gio'], V, (di - 340) if p < 1 else n - 1 - 340 * (1 - (u - BAY) / .22), di, X, Y) if u < BAY + .2 else None
    def ten():
        if 0 <= u < BAY:
            i = int(di); d = V[min(n - 1, i + 6)] - V[max(0, i - 6)]; im = _th['ten'][int(t * 24) % 8].rotate(round(np.degrees(np.arctan2(-d[1], d[0])) / 5) * 5, expand=True); giua(P, im, X + V[i][0], Y + V[i][1])
    def nhobe(i):      # bông nhỏ bật lên chỗ tên lượn qua, gió thổi thì bung hạt
        x, y = X + cho[i][0], Y + cho[i][1]; v = u - qua[i] - .03; b = w - .05 - .03 * i
        if v < 0: return
        im = _th['nmoc'][min(8, int(v * 34))] if b < 0 else _th['nbay'][int(b * 15)] if b * 15 < 7 else None
        if im: chan(P, im, x, y + 8)
    def lon():
        v = u - BAY; k = int(v * 22)
        if 0 <= v and k < 8: im = nho(_th['o'][k], 1.0 * z); im = im.resize((im.width, round(im.height * .42)), 0); giua(P, im, cx, cy)
        if v < 0: return
        if w < 0: im = moc[int(v / MOC * 16)] if v < MOC else dua[int((v - MOC) * 14) % 12]
        else: im = bay[int(w * 15)] if w * 15 < 12 else None
        if im: chan(P, im, cx, cy + 4)
    def hat():      # hạt bồ công anh bay theo gió, lấp đầy cả vùng
        if w < 0: return
        r0 = 150 * z; c = np.array([cx, cy - 352 * z])
        for i, (a, b, k, d, e, q) in enumerate(_th['so']):
            v = w - .02 - .20 * k; T = .75 + .55 * d
            if not 0 <= v < T: continue
            goc = a * 2 * np.pi; p0 = c + r0 * b ** .5 * np.array([np.cos(goc), np.sin(goc)]); di = 1 - np.exp(-v * 2.6)
            if hx: x, y = p0 + np.array([(190 + 210 * e) * di, (90 - 190 * q) * di + 14 * np.sin(v * 5 + i)])
            else: x, y = p0 + np.array([(2 * e - 1) * 230 * di + 14 * np.sin(v * 5 + i), ((60 + 190 * q) if hy > 0 else (110 - 190 * q)) * di])
            giua(P, _th['hat'][i % 3][int(v * 12 + i) % 8], x, y, min(1, (T - v) / .22))
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    if hy >= 0: nguoi()
    vet(); thu = sorted(range(3), key=lambda i: cho[i][1]); [nhobe(i) for i in thu if Y + cho[i][1] < cy]; lon(); [nhobe(i) for i in thu if Y + cho[i][1] >= cy]; ten(); hat()
    if hy < 0: nguoi()


# chiêu 2: khung bắt đầu xoay / buông mũi cuối, đầu mũi tên, tâm trận (điểm ảnh từ chân), 5 ảo ảnh: (lệch khỏi tâm, góc nhìn, lật)
LC = {'east': (8, 29, (92, -88), (366, 0), [(-128, -96, 'south', 0), (128, -96, 'south', 0), (214, 4, 'east', 1), (120, 100, 'north', 0), (-120, 100, 'north', 0)]),
      'south': (8, 27, (4, -46), (0, 270), [(-190, -46, 'east', 0), (190, -46, 'east', 1), (-128, 78, 'north', 0), (128, 78, 'north', 0), (0, 108, 'north', 0)]),
      'north': (8, 29, (0, -180), (0, -236), [(-190, 18, 'east', 0), (190, 18, 'east', 1), (128, -74, 'south', 0), (-128, -74, 'south', 0), (0, -108, 'south', 0)])}
DAU = {'east': (88, -88), 'south': (2, -50), 'north': (0, -92)}      # chỗ tên rời ảo ảnh (quay lưng: ngang ngực, người che phần đuôi)
TACH, NHIP_BAN = .34, .115      # giây ảo ảnh lướt ra; giãn cách từng phát
_lc = {}


def dep(a, kx, ky): return a.resize((max(1, round(a.width * kx)), max(1, round(a.height * ky))), 0)      # ép dẹt theo mặt đất


def anh_ngoc(a):      # ảo ảnh: đúng hình cô, đổi sang hai sắc mực ngọc -> trắng, hơi trong
    x = np.array(a).astype(float); l = np.clip(x[..., :3] @ [.3, .59, .11] / 165, 0, 1)[..., None] ** .8; x[..., :3] = np.array([62, 128, 112]) * (1 - l) + np.array([240, 255, 246]) * l; x[..., 3] *= .9; return Image.fromarray(x.astype(np.uint8))
    x = np.array(a).astype(float); x[..., :3] = x[..., :3] * .5 + np.array([206, 242, 226]) * .5; x[..., 3] *= .86; return Image.fromarray(x.astype(np.uint8))


def lien_chau(P, h, X, Y, t):
    if not _lc:
        K = KQ + 'la_lieu/'; g = doc(K + 'nob_thu/*.png'); V = doc(K + 'nob_tan/*.png')
        _lc.update(ten=[nho(x, .8) for x in doc(K + 'ten_bay/*.png')[:8]], tenL=doc(K + 'tenb_bay/*.png')[:8], la=[nho(x, .55) for x in doc(K + 'la_bay/*.png')[:8]], gio=sang(np.array(Image.open(KQ + 'bo_cong_anh/gio_vet.png').convert('RGBA'))),
                   moc=[dep(x, .5, .26) for x in g[10:1:-1]], roi=[dep(x, .5, .26) for x in V[3:12]], no=[dep(x, 1, .72) for x in doc(K + 'no_thu/*.png')[11::-1]], xoay=[dep(x, 1, .72) for x in doc(K + 'no_xoay/*.png')[:12]], tan=[dep(x, 1, .72) for x in doc(K + 'no_tan/*.png')[4:13]])
        for e in HU: f = B[e][0]; n = LC[e][1]; _lc[e] = [anh_ngoc(f[i]) for i in (n - 1, n, n + 1, n + 2, n - 2)]
        _lc['so'] = np.random.default_rng(8).random((44, 5))
    f, g, s0 = B[h]; kx, kb, (mx, my), (ax, ay), VONG = LC[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); cx, cy = X + ax, Y + ay; t0 = s0[kx]; u = t - s0[kb] + 1e-6; ban = [t0 + TACH + .04 + NHIP_BAN * i for i in range(5)]; DEN = .13
    RUNG[h] = max([k * (1 - (t - m) / .14) for m, k in [(b + .09, 1.6) for b in ban] + [(s0[kb] + DEN, 6)] if 0 <= t - m < .14], default=0)
    def mui(im, A, C, v, T, them, day, dai):      # tên bay thẳng từ A qua C rồi đi tiếp `them` điểm ảnh, kéo vệt gió
        A, C = np.array(A, float), np.array(C, float); d = C - A; L = np.hypot(*d); d /= L; n = int(L + them); V = np.arange(n)[:, None] * d; q = v / T * n
        if v < 0 or n < 12 or q > n + dai: return
        uon(P, _lc['gio'], V, q - dai, min(q, n - 1), *A, dai=dai, day=day)
        if q < n: x, y = A + d * q; giua(P, im.rotate(round(np.degrees(np.arctan2(-d[1], d[0])) / 5) * 5, expand=True), x, y)
    def anh(i):
        dx, dy, e, lat = VONG[i]; w = t - t0 - .02 * i; x, y = cx + dx, cy + dy
        if w < 0 or u > .52: return
        k = int((w - TACH + .12) * 30)
        if 0 <= k < 9: giua(P, _lc['moc'][k], x, y)
        v = t - ban[i]; c = 0 if v < 0 or u < 0 and v > .34 else min(3, 1 + int(v * 16)) if u < 0 else min(3, 1 + int(u * 14)); im = _lc[e][c]; im = im.transpose(0) if lat else im
        ve = lambda q, mo: dan(P, im, X + (x - X) * q - CH[0] * 2 + 60 * np.sin(q * np.pi) * (1 if i % 2 else -1) * (ay != 0), Y + (y - Y) * q - CH[1] * 2 - 40 * np.sin(q * np.pi) * (ay == 0), mo)
        q = min(1, w / TACH); q = 1 - (1 - q) ** 2.2
        if q < 1: [ve(max(0, q - z), m) for z, m in ((.22, .25), (.11, .45))]
        if u < .22: ve(q, min(1, .3 + w * 4))
        elif u < .5: ve(1, max(0, 1 - (u - .22) / .2)); k = int((u - .22) * 30); k < 9 and giua(P, _lc['roi'][k], x, y)
    def bong(i):      # phát bắn dồn: xuyên qua giữa sang bên kia, sáu vệt gió giao thành hình sao
        dx, dy, e, lat = VONG[i]; a, b = DAU[e]; A = (cx + dx + (-a if lat else a), cy + dy + b); C = (cx, cy - 46); mui(_lc['ten'][int(t * 24) % 8], A, C, t - ban[i], .15, 110, .3, 170); mui(_lc['ten'][int(t * 24) % 8], A, C, u, DEN, -20, .3, 130)
    def no():
        v = u - DEN; k = int(v * 40)
        if v < 0: return
        im = _lc['no'][k] if k < 12 else _lc['xoay'][int((v - .3) * 24) % 12] if v < .52 else _lc['tan'][int((v - .52) * 18)] if (v - .52) * 18 < 9 else None
        if im: giua(P, im, cx, cy - 30)
        for i, (a, b, c, d, e) in enumerate(_lc['so']):      # lá liễu tung theo vòng xoáy rồi lả tả rơi
            w = v - .10 - .12 * c; T = .65 + .5 * d
            if not 0 <= w < T: continue
            q = 1 - np.exp(-w * 3.2); goc = a * 2 * np.pi + 1.5 * q; r = 40 + (150 + 130 * b) * q; giua(P, _lc['la'][int(w * 13 + i) % 8], cx + r * np.cos(goc), cy - 30 + .66 * r * np.sin(goc) - 70 * q * e + 60 * w * w, min(1, (T - w) / .2))
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    thu = sorted(range(5), key=lambda i: VONG[i][1]); truoc = [i for i in thu if VONG[i][1] >= 0]
    if h != 'north': nguoi()
    [anh(i) for i in thu if i not in truoc]; no(); [bong(i) for i in range(5)]; [anh(i) for i in truoc]; mui(_lc['tenL'][int(t * 24) % 8], (X + mx, Y + my), (cx, cy - 46), u, DEN, -10, .5, 220)
    if h == 'north': nguoi()


# chiêu 3: khung tên rời cung / bắt đầu kéo dây / buông dây; đầu tên, chỗ cắm (điểm ảnh từ chân); lá lớn: (x, y gốc từ chân, cỡ, lật, loại) theo thứ tự mọc
QD = {'east': (6, 14, 20, (70, -24), (104, 2), [(150, -26, .60, 0, 0), (200, 46, .34, 0, 5), (345, 34, .52, 1, 0), (315, -34, .70, 0, 0), (410, 54, .34, 0, 5), (520, 36, .56, 1, 0), (480, -36, .76, 0, 0), (650, 34, .56, 1, 0)]),
      'south': (6, 14, 20, (0, -8), (0, 26), [(-128, 150, .40, 0, 0), (128, 150, .40, 1, 0), (-196, 205, .30, 0, 5), (196, 205, .30, 1, 5), (-150, 250, .54, 0, 0), (150, 250, .54, 1, 0), (-176, 350, .66, 0, 0), (176, 350, .66, 1, 0), (0, 385, .34, 0, 5)]),
      'north': (6, 14, 20, (0, -100), (0, -120), [(-150, -70, .56, 0, 0), (150, -70, .56, 1, 0), (-205, -130, .34, 0, 5), (205, -130, .34, 1, 5), (-150, -170, .52, 0, 0), (150, -170, .52, 1, 0), (-140, -270, .46, 0, 0), (140, -270, .46, 1, 0), (0, -310, .34, 0, 5)])}
_qd = {}; GOC = 78      # gốc lá nằm ở cột 78 của khung 224


def quyen_diep(P, h, X, Y, t):
    if not _qd:
        K = KQ + 'duong_xi/'
        for l in (0, 5): _qd[l] = dict(moc=doc(K + f'cuon{l}_lan/*.png')[11::-1], cuon=doc(K + f'la{l}_cuon/*.png'), dua=doc(K + f'la{l}_dua/*.png')[:12], tan=doc(K + f'la{l}_tan/*.png'))
        _qd.update(bui=doc(K + 'bui_lan/*.png')[7::-1], b3=doc(K + 'bung3_tan/*.png'), b5=doc(K + 'bung5_tan/*.png'), ten=[nho(x, .8) for x in doc(KQ + 'la_lieu/ten_bay/*.png')[:8]], co={})
    f, g, s0 = B[h]; kb, kk, kv, (mx, my), (dx, dy), LA = QD[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); t0, t1, t2 = s0[kb], s0[kk], s0[kv]; CHAM = .05; u = t - t2 + 1e-6
    RUNG[h] = max([k * (1 - (t - m) / d) for m, k, d in ((t0 + CHAM, 2, .12), (t2 + .03, 6, .2)) if 0 <= t - m < d], default=0)
    def hinh(l, bo, i, z, lat):      # hình đã thu nhỏ, nhớ lại cho nhanh
        c = _qd['co']; q = (l, bo, i, z, lat)
        if q not in c: a = nho(_qd[l][bo][i] if l in (0, 5) else _qd[bo][i], z); c[q] = a.transpose(0) if lat else a
        return c[q]
    def goc(im, x, y, z, lat): dan(P, im, x - 2 * (im.width - GOC * z if lat else GOC * z), y - 2 * im.height)
    def la(i):
        x, y, z, lat, l = LA[i]; x += X; y += Y; m = t0 + CHAM + .04 + .04 * i; w = t - m
        if w < 0: return
        v = u - .022 * i; C = _qd[l]['cuon']; n = len(C); sau = 11 if l == 0 else 13
        if v < 0:
            a = int(w * 64)
            if a < 12: im = ('moc', a)
            elif a - 12 < n: im = ('cuon', n - 1 - int((1 - (1 - (a - 12) / n) ** 1.6) * n))      # búp mở ra
            else: im = ('dua', int((w - m) * 14 + i * 3) % 12)
            c0 = max(t1, m + (12 + n) / 64); p = (t - c0) / max(.1, t2 - .05 - c0)
            if p > 0: im = ('cuon', int(min(1, p) ** 1.2 * sau))      # dây cung kéo tới đâu lá cuộn tới đó
        else:
            im = ('cuon', int(sau * (1 - v / .07))) if v < .07 else ('dua', int(v * 40) % 12) if v < .2 else ('tan', int((v - .2) * 19)) if (v - .2) * 19 < len(_qd[l]['tan']) else None
        if im: goc(hinh(l, *im, z, lat), x + (2 if v < 0 and t > t2 - .12 and int(t * 60) % 2 else 0), y, z, lat)
        k = int(w * 30)
        if k < 12 and l == 0: b = hinh('', 'b5', k, round(z * .4, 2), 0); dan(P, b, x - b.width, y - 2 * b.height)
        k = int((v - .03) * 22)
        if 0 <= k < 12 and l == 0: b = hinh('', 'b3' if i % 2 else 'b5', k, round(z * .85, 2), 0); dan(P, b, x - b.width, y - 2 * b.height + 14)
    def dat():      # mũi tên cắm xuống đất, mầm nhỏ bật lên
        v = t - t0; x, y = X + dx, Y + dy
        if 0 <= v < CHAM + .02: q = min(1, v / CHAM); a = np.degrees(np.arctan2(-(dy - my), dx - mx)); giua(P, _qd['ten'][0].rotate(a, expand=True), X + mx + (dx - mx) * q, Y + my + (dy - my) * q)
        v -= CHAM; k = int(v * 26)
        if v < 0: return
        if k < 12: b = hinh('', 'b5', k, .24, 0); dan(P, b, x - b.width, y - 2 * b.height + 8)
        k = min(7, int(v * 24)) if u < 0 else 7 - int(u * 20)
        if k >= 0 and h != 'north': b = hinh('', 'bui', k, .5, 0); dan(P, b, x - b.width, y - 2 * b.height + 6)
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2); thu = sorted(range(len(LA)), key=lambda i: LA[i][1])
    [la(i) for i in thu if LA[i][1] < 0]; h == 'north' and dat(); nguoi(); h != 'north' and dat(); [la(i) for i in thu if LA[i][1] >= 0]


# chiêu 4: 3 chỗ tên cắm (x, y từ chân, cỡ chùm), tâm giàn hoa cuối (x, y, cỡ), đầu tên so với chân người
DH = {'east': ([(250, 30, .72), (365, -26, .80), (480, 34, .72)], (375, 12, .86), (78, -88)),
      'south': ([(-155, 190, .66), (155, 235, .70), (0, 345, .66)], (0, 345, .80), (2, -50)),
      'north': ([(-165, -235, .70), (165, -290, .68), (0, -365, .60)], (0, -340, .78), (0, -112))}
DU_L, DU_A, DU_H = 340, .40, 92      # dây đu dài, góc đưa, độ cao ghế ở điểm thấp (điểm ảnh)
_dh = {}


def _du(h, t, s0):
    """(góc đu, phần đã lên ghế 0..1, dây thả 0..1)"""
    a, b, c, d, e = s0[7], s0[7] + .46, s0[7] + .88, s0[26] + .10, s0[34]
    m = [(0, -DU_A * .2), (a, -DU_A), (b, DU_A), (c, -DU_A * .9), (d, DU_A * 1.1), (e + .05, -DU_A * .1), (9, -DU_A * .1)]
    for (p, x), (q, y) in zip(m, m[1:]):
        if t < q: k = (t - p) / (q - p); g = x + (y - x) * (.5 - .5 * np.cos(k * np.pi)); break
    len_ = lambda k: k * k * (3 - 2 * k)
    n = len_(min(1, max(0, (t - .08) / (a - .08)))) * (1 - len_(min(1, max(0, (t - e) / .22)))); day = min(1, t / .24) if t < e else max(0, 1 - (t - e) / .3); return g, n, day


def dang_hoa(P, h, X, Y, t):
    if not _dh:
        K = KQ + 'tu_dang/'; R = np.random.default_rng(5); D2 = Image.open(K + 'du_2.png').convert('RGBA'); D2 = D2.crop(D2.getbbox())
        DD = Image.new('RGBA', (D2.width, 2 * D2.height - 24), (0,) * 4); DD.alpha_composite(D2.crop((0, 0, D2.width, D2.height - 24))); DD.alpha_composite(D2, (0, D2.height - 24))      # nối dây dài khỏi màn hình
        _dh.update(du=DD, day=Image.open(K + 'day_4.png').convert('RGBA'), van=D2.crop((14, D2.height - 17, D2.width - 14, D2.height - 5)).resize((26, 10), 0), ten=[nho(x, .8) for x in doc(K + 'ten2_bay/*.png')[:8]], tenL=[nho(x, 1.15) for x in doc(K + 'ten0_bay/*.png')[:8]],
                   canh=[[nho(x, z) for x in doc(K + f'canh{k}_bay/*.png')[:8]] for k, z in ((2, .34), (4, .30), (2, .26))], so=R.random((46, 6)), hinh={})
        for n in ('chum0', 'chum5', 'man0', 'man1'): _dh[n] = dict(moc=doc(K + n + '_moc/*.png')[11::-1], dua=doc(K + n + '_dua/*.png')[:12], tan=doc(K + n + '_tan/*.png'))
        _dh['gio'] = sang(np.array(Image.open(KQ + 'bo_cong_anh/gio_vet.png').convert('RGBA')))
    f, g, s0 = B[h]; CUM, (gx, gy, gz), (mx, my) = DH[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    def cho(t):
        a, n, day = _du(h, t, s0); d = DU_L * np.sin(a); cao = DU_H + DU_L * (1 - np.cos(a)); x, y = (d, 0) if h == 'east' else (0, d * SA / NG * (1 if h == 'south' else -1)); return X + x * n, Y + y * n, cao * n, a, day
    hx, hy, cao, a, day = cho(t); TB = .15; ban = [s0[8 + 6 * i] for i in range(3)]; tb = s0[26]; tc = tb + .16
    RUNG[h] = max([k * (1 - (t - m) / q) for m, k, q in [(b + TB, 1.5, .1) for b in ban] + [(tc, 3, .12), (tc + .24, 5, .2)] if 0 <= t - m < q], default=0)
    def treo(n, bo, i, x, y, z):      # y = chỗ ngọn hoa chạm đất
        q = (n, bo, i, z); H = _dh['hinh']
        if q not in H: H[q] = nho(_dh[n][bo][i], z)
        im = H[q]; dan(P, im, x - im.width, y - 2 * im.height)
    def hoa(n, x, y, z, v, vo):      # v: giây từ lúc buông xuống; vo: giây từ lúc vỡ
        if v < 0: return
        k = int(v * 40)
        if vo >= 0: k = int(vo * 22); k < len(_dh[n]['tan']) - 3 and treo(n, 'tan', k, x, y, z)
        elif k < 12: treo(n, 'moc', k, x, y, z)
        else: treo(n, 'dua', int((v - .3) * 13) % 12, x, y, z)
    def ten(bo, t0, dich, T, day_):
        v = t - t0
        if not 0 <= v < T + .1: return
        x0, y0, c0, _, _ = cho(t0); A = np.array([x0 + mx, y0 - c0 + my]); C = np.array([X + dich[0], Y + dich[1] - (46 if h == 'north' else 0)]); d = C - A; L = np.hypot(*d); d /= L; V = np.arange(int(L))[:, None] * d; q = v / T * L
        uon(P, _dh['gio'], V, q - 150, min(q, L - 1), *A, dai=150, day=day_)
        if q < L: im = bo[int(t * 24) % 8]; w = im.width * .9; p = A + d * (w + max(0, L - 2 * w) * q / L); giua(P, im.rotate(round(np.degrees(np.arctan2(-d[1], d[0])) / 5) * 5, expand=True), *p)
    def mua():      # hoa nhỏ tung lên rồi lả tả rơi khi giàn hoa đổ xuống
        v = t - tc - .22
        for i, (p, q, r, w, e, o) in enumerate(_dh['so']):
            u = v - .16 * r; T = .6 + .45 * w
            if not 0 <= u < T: continue
            k = 1 - np.exp(-u * 3.5); go = p * 2 * np.pi; im = _dh['canh'][i % 3][int(u * 14 + i) % 8]; giua(P, im, X + gx + np.cos(go) * (60 + 210 * q) * k, Y + gy + .5 * np.sin(go) * (60 + 170 * q) * k - (60 + 130 * e) * k + 150 * u * u, min(1, (T - u) / .18))
    def du():      # xích đu ở sau lưng
        if day <= 0: return
        sx, sy = hx - (2 if h == 'east' else 0), hy - cao - 2 * (20 if cur < 27 else 16) + (0 if cao > 4 else -10); tr = (1 - day) ** 2 * 520
        if h == 'east':
            im = _dh['day']; W = Image.new('RGBA', (150, 2 * im.height), (0,) * 4); W.alpha_composite(im, (75 - im.width // 2 - 5, 0)); W.alpha_composite(im, (75 - im.width // 2 + 5, 3)); W = W.rotate(np.degrees(a) * 1., center=(75, im.height), resample=0) if False else W
            W = W.crop((0, 0, 150, im.height + 4)); C = Image.new('RGBA', (2 * W.height, 2 * W.height), (0,) * 4); C.alpha_composite(W, (W.height - 75, 0)); C.alpha_composite(_dh['van'], (W.height - 13, W.height - 5)); C = C.rotate(np.degrees(a), resample=0); dan(P, C, sx - C.width, sy - C.height - tr)
        else:
            im = _dh['du']; ky = 1 + .22 * np.sin(a) * (1 if h == 'south' else -1) / .4; im = im.resize((im.width, round(im.height * ky)), 0); dan(P, im, sx - im.width, sy - 2 * im.height + 22 - tr)
    def nguoi(): du(); dan(P, f[cur], hx - CH[0] * 2, hy - cao - CH[1] * 2)
    VE = [(CUM[i][1], lambda i=i: hoa(('chum0', 'chum5', 'chum0')[i], X + CUM[i][0], Y + CUM[i][1], CUM[i][2], t - ban[i] - TB, t - tc - .12 - .03 * i)) for i in range(3)]
    VE += [(gy - 24, lambda: hoa('man0', X + gx - 14, Y + gy - 24, gz, t - tc, t - tc - .40)), (gy + 24, lambda: hoa('man1', X + gx + 14, Y + gy + 24, gz * .94, t - tc - .05, t - tc - .46))]
    VE.sort(key=lambda a: a[0]); [v() for y, v in VE if y < 0]; h == 'north' and mua(); h != 'north' and nguoi(); [v() for y, v in VE if y >= 0]
    if h != 'north': mua()
    [ten(_dh['ten'], ban[i], CUM[i], TB, .3) for i in range(3)]; ten(_dh['tenL'], tb, (gx, gy), .16, .5)
    if h == 'north': nguoi()


# chiêu 5: gốc cây (x, y, cỡ), đầu tên lúc buông, hướng bay lên, (khung buông tên, khung phất tay)
VD = {'east': ((370, 16, .95), (62, -138), (.62, -.79), (19, 34)), 'south': ((0, 368, .70), (54, -108), (.45, -.89), (17, 31)), 'north': ((0, -305, .88), (0, -196), (0, -1), (17, 28))}
_vd = {}


def van_diep(P, h, X, Y, t):
    if not _vd:
        K = KQ + 'bach_qua/'; R = np.random.default_rng(11)
        _vd.update(moc=doc(K + 'cay_moc/*.png')[18::-1], dua=doc(K + 'cay_dua/*.png')[:16], tan=doc(K + 'cay_tan/*.png')[5:15], bthu=doc(K + 'baob_thu/*.png')[11::-1], bxoay=doc(K + 'baob_xoay/*.png')[:12], btan=doc(K + 'baob_tan/*.png')[:11],
                   ten=doc(K + 'ten_bay/*.png')[:8], la=[[[nho(x, z).rotate(45 * g, expand=True, resample=0) for g in range(8)] for x in doc(K + n + '_bay/*.png')[:8]] for n, z in (('la', .55), ('lab', .42), ('lac', .42), ('la', .40))], so=R.random((150, 6)), hinh={})
        _vd['gio'] = sang(np.array(Image.open(KQ + 'bo_cong_anh/gio_vet.png').convert('RGBA')))
    f, g, s0 = B[h]; (gx, gy, gz), (mx, my), (ux, uy), (ib, ip) = VD[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    tb, tp = s0[ib], s0[ip] + .10; tr = tb + .33; tc = tr + .05; tv = tp + .78; GX, GY = X + gx, Y + gy      # tr: tên chạm đất, tc: cây mọc, tp: gió nổi, tv: bão tan
    RUNG[h] = max([k * (1 - (t - m) / q) for m, k, q in [(tr, 5, .18), (tc + .30, 3, .15), (tp + .05, 3, .5)] if 0 <= t - m < q], default=0)
    def hinh(bo, i, kx, ky):
        q = (bo, i, kx, ky); H = _vd['hinh']
        if q not in H: H[q] = dep(_vd[bo][i], kx, ky)
        return H[q]
    def mui(x, y, dx, dy, mo=1): im = _vd['ten'][int(t * 24) % 8]; giua(P, im.rotate(round(np.degrees(np.arctan2(dx, dy))), expand=True, resample=0), x, y, mo)
    def bay(x0, y0, dx, dy, L, v, T, day):      # tên bay thẳng + vệt gió
        if not 0 <= v < T + .16: return
        V = np.arange(int(L))[:, None] * np.array([dx, dy]); q = v / T * L; uon(P, _vd['gio'], V, q - 230, min(q, L - 1), x0, y0, dai=230, day=day)
        if q < L: mui(x0 + dx * q, y0 + dy * q, dx, dy)
    def tu():      # lá tụ về đầu cung thành mũi tên
        for i, (p, q, r, w, e, o) in enumerate(_vd['so'][:14]):
            u = (t - (tb - .46 + .16 * r)) / .30
            if 0 <= u < 1: k = (1 - u) ** 1.6; go = np.arctan2(uy, ux) + (p - .5) * 2.6 + k * .9; giua(P, _vd['la'][3][int(t * 16 + i) % 8][int(i * 3 + t * 9) % 8], X + mx + np.cos(go) * (50 + 70 * q) * k, Y + my + np.sin(go) * (50 + 70 * q) * k, min(1, u * 4))
    def vong(v0, ky=.80):      # vòng bão lá dưới đất
        v = t - v0
        if v < 0: return
        kx = round(gz * (1.18 if t < tp else 1.18 + .30 * min(1, (t - tp) / .4)), 2); w = t - tv
        if w >= 0: k = int(w * 24); bo, i = ('btan', k)
        elif v < .4: bo, i = 'bthu', int(v * 30)
        else: bo, i = 'bxoay', int((v - .4) * 20) % 12
        if i < len(_vd[bo]): giua(P, hinh(bo, i, kx, round(kx * ky, 2)), GX, GY)
    def cay():
        v = t - tc
        if v < 0: return
        if t >= tp:
            k = int((t - tp) * 17)
            if k < len(_vd['tan']): im = hinh('tan', k, gz, gz)
            elif (t - tp) < .59 + .20: im = hinh('tan', 9, gz, gz); dan(P, sang_mo(im, 1 - (t - tp - .59) / .20), GX - im.width, GY - 2 * im.height + 14 * gz); return
            else: return
        else: im = hinh('moc', int(v * 42), gz, gz) if v < .45 else hinh('dua', int((v - .45) * 12) % 16, gz, gz)
        dan(P, im, GX - im.width, GY - 2 * im.height + 14 * gz)
    def bao(truoc):      # lá lìa cành cuốn vòng quanh thân cây, rồi văng ra
        for i, (p, q, r, w, e, o) in enumerate(_vd['so']):
            v = t - tp - .30 * r
            if v < 0: continue
            vo = max(0, t - tv - .10 * w); T = .40 + .25 * e
            if vo >= T: continue
            go = p * 2 * np.pi + v * (4.6 + 1.6 * o); s = np.sin(go)
            if (s >= 0) != truoc: continue
            vao = min(1, v / .35); vao = vao * vao * (3 - 2 * vao); R0 = gz * (70 + 190 * q) * (.45 + .55 * vao); R1 = R0 + (60 + 130 * e) * gz * (1 - (1 - vo / T) ** 2); cao = gz * ((330 - 130 * q) * (1 - vao) + vao * (20 + 270 * w ** 1.3 * (1 - .35 * q))) * (1 - .55 * vo / T)
            giua(P, _vd['la'][i % 4][int(t * 15 + i) % 8][int(o * 8 + t * (3 + 5 * r) * (1 if i % 2 else -1)) % 8], GX + np.cos(go) * R1, GY + .5 * s * R1 - cao, min(1, v / .08, (T - vo) / .15))
    def nguoi(): dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    RX, RY = (430, 600) if h == 'south' else (0, 620); RL = np.hypot(RX, RY)      # hướng xuống: rơi chéo để không cắt ngang người
    def canh(): vong(tr); bao(False); cay(); bao(True); bay(GX + RX, GY - RY, -RX / RL, RY / RL, RL, t - tr + .13, .13, .5)
    canh(); nguoi(); tu(); bay(X + mx, Y + my, ux, uy, 900, t - tb, .26, .45)


def sang_mo(a, k):
    b = a.copy(); b.putalpha(b.getchannel('A').point(lambda v: int(v * max(0, min(1, k))))); return b


CHIEU = {'5': ('kn5_van_diep', 'Vạn Diệp Triều Phong', van_diep), '4': ('kn4_dang_hoa', 'Đằng Hoa Tiễn', dang_hoa), '3': ('kn3_quyen_diep', 'Quyển Diệp Tiễn', quyen_diep), '2': ('kn2_lien_chau', 'Liên Châu Tiễn', lien_chau), '1': ('kn1_truy_hon', 'Truy Hồn Tiễn', truy_hon)}
NHIP1 = {'east': [.06, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .10] + [.06, .07, .06, .06, .06, .06, .07, .07] + [.07, .07, .07, .06, .06, .06, .05, .05] + [.07, .08, .08, .08, .08, .08, .06, .05, .05, .05, .05, .05, .08],
         'south': [.06, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .06, .08] + [.07, .07, .07, .07, .07] + [.08, .07, .07, .08, .08, .07, .07, .06, .06] + [.07, .08, .08, .08, .08, .08, .08, .06, .06, .06, .06, .08],
         'north': [.06, .05, .05, .05, .05, .05, .05, .05, .05, .05, .06, .10] + [.06, .05, .05, .05, .05, .05, .05, .05, .06] + [.06, .06, .06, .06, .06, .06, .05, .05, .05, .05] + [.09, .09, .09, .09, .08, .06, .06, .05, .05, .06, .08]}
_X = [.05, .045, .045, .04, .04, .04, .04, .04, .04, .045, .045, .05, .05, .06]
NHIP2 = {'east': [.06, .05, .05, .05, .06, .06, .06, .06] + _X + [.06, .06, .06, .06, .07, .08, .20] + [.06, .07, .08, .08, .08, .08, .08, .08, .07, .06, .06, .08],
         'south': [.06, .05, .05, .05, .06, .06, .06, .06] + _X[1:] + [.08, .08, .10, .12] + [.12, .12] + [.07, .08, .09, .09, .09, .09, .09, .08, .08, .10],
         'north': [.06, .05, .05, .05, .06, .06, .06, .06] + _X + [.06, .06, .06, .06, .07, .08, .20] + [.06, .07, .08, .08, .08, .08, .08, .08, .07, .06, .06, .08]}
_B3 = [.05, .05, .07, .08, .09, .09, .09, .09, .08, .08, .09, .10, .12, .16]
NHIP3 = {'east': [.06, .06, .06, .07, .08, .14] + _B3 + [.06, .07, .08, .08, .08, .08, .08, .08, .07, .06, .06, .08],
         'south': [.06, .06, .06, .07, .08, .14] + _B3 + [.07, .09, .10, .10, .10, .10, .08, .08, .08, .08],
         'north': [.06, .06, .06, .07, .08, .14] + _B3 + [.06, .07, .08, .08, .08, .08, .08, .08, .07, .06, .06, .08]}
NHIP4 = {h: [.05, .06, .06, .06, .06, .06, .05, .05] + [.05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .05, .06, .06, .07, .18] + [.06, .06, .07, .08, .09, .09, .09, .10] + [.07, .07, .07, .08, .08, .10] for h in ('east', 'south', 'north')}
_D = lambda *a: [round(T / n, 4) for n, T in a for _ in range(n)]
NHIP5 = {'east': _D((10, .52), (8, .46), (1, .14), (15, .92), (14, 1.18), (1, .12)), 'south': _D((8, .52), (8, .46), (1, .14), (14, .92), (14, 1.18), (1, .12)), 'north': _D((10, .52), (6, .46), (1, .14), (11, .92), (13, 1.18), (1, .12))}
KH = {'5': ([('east', 820, 130, 590, 'ngang'), ('south', 600, 300, 300, 'xuống'), ('north', 600, 300, 800, 'lên')], 860), '4': ([('east', 820, 205, 500, 'ngang'), ('south', 600, 300, 385, 'xuống'), ('north', 600, 300, 710, 'lên')], 780), '3': ([('east', 820, 110, 440, 'ngang'), ('south', 600, 300, 220, 'xuống'), ('north', 600, 300, 600, 'lên')], 660), '2': ([('east', 800, 120, 440, 'ngang'), ('south', 620, 310, 220, 'xuống'), ('north', 620, 310, 570, 'lên')], 660), '1': ([('east', 980, 130, 480, 'ngang'), ('south', 520, 260, 220, 'xuống'), ('north', 520, 260, 570, 'lên')], 620)}
B = {}; DUOI = {'1': .55, '2': .35, '3': .30, '4': .40, '5': .60}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/moc_cung_nu/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI.get(so, .6)) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (cung nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/cung_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    print(len(A), {h: (round(sum(B[h][1]), 2), round(B[h][2][TH[h][0]], 2), round(B[h][2][TH[h][1]] - B[h][2][TH[h][0]], 2)) for h in B} if so == '1' else '')
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
        V.save(sys.argv[3])
    if 'so' in sys.argv:      # cạnh cung nam
        N = Image.open(f'gen_ai/tong_hop/cung_nam_chieu{so}.gif'); Q = []; M = []
        for k in range(N.n_frames): N.seek(k); n = N.convert('RGB'); M += [n] * max(1, round(N.info['duration'] / 30))
        for k in range(max(len(M), len(A))):
            n = M[min(k, len(M) - 1)]; a = A[min(k, len(A) - 1)]; W = Image.new('RGB', (max(n.width, a.width), n.height + a.height + 6), (30, 36, 28)); W.paste(n, (0, 0)); W.paste(a, (0, n.height + 6)); Q.append(W.quantize(220, dither=0))
        Q[0].save(f'gen_ai/tong_hop/cung_nam_nu_chieu{so}.gif', save_all=True, append_images=Q[1:], duration=30, loop=0)
