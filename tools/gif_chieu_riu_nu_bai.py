"""Rìu nữ chiêu 1 bản 3 "bài rìu": cô cầm rìu đánh năm nhát khác nhau, không xoay vòng. python tools/gif_chieu_riu_nu_bai.py 3 [khung,khung,... ảnh soi] = ba hướng; 1 = ngang; 4 = bốn kiểu vệt
bổ chéo đập đao xuống -> móc râu rìu kéo đối thủ về -> quét thấp hất chân -> hất ngược lên trời -> gác rìu lên vai một nhịp -> dốc cả người bổ chốt, trâu vàng lao theo nhát bổ.
Người + rìu + vệt rìu: tools/chieu_riu_nu_bai.py (pixminimax, 192x192, giữa chân x=88, đất y=160). Ở đây chỉ xếp khung, nhuộm vệt rìu sang đồng đỏ / vàng / trắng ngà, cho vệt tan dần, đặt đối thủ và trâu."""
import os, sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator
import gif_chieu_riu_nam as rn
from gif_chieu_riu_nam import dan, giua, co, em, F, DT, NG, _bong, _nhuom, _tan, _khung_dt, _dau
from gif_chieu_riu_nu import anh, _tan_trau, K, G
Q = G + 'kn1/'; A, B, B2, D = Q + 'b1/east_1/', Q + 'b2/east_1/', Q + 'b2/east_2/', Q + 'b3/east_1/'; GX, GY = 88, 160; RUNG = [0]
BAI = [(A, 0, .12), (A, 1, .05), (A, 2, .05), (A, 3, .06), (A, 5, .085), (A, 6, .055), (A, 7, .05), (A, 9, .085), (A, 11, .06), (A, 13, .055), (A, 15, .085), (A, 17, .055),
       (B2, 17, .05), (B, 8, .1), (A, 21, .055), (A, 22, .055), (A, 23, .1), (A, 24, .09), (D, 29, .05), (D, 30, .06), (D, 32, .13), (D, 33, .1), (D, 34, .1), (D, 35, .07), (D, 36, .07), (D, 37, .06), (D, 40, .4)]
C1S, C2S, C1N, C2N, C3N = Q + 'c1/south_2/', Q + 'c2/south_1/', Q + 'c1/north_2/', Q + 'c2/north_1/', Q + 'c2/north_2/'
_GIAY = [b[2] for b in BAI]      # hướng xuống / lên dùng đúng nhịp của hướng ngang, mỗi khung một dáng tương ứng
_ghep = lambda L: [(n, k, g) for (n, k), g in zip(L, _GIAY, strict=True)]
BAIS = {'east': BAI, 'south': _ghep([(C1S, k) for k in (0, 1, 2, 3, 5, 6, 10, 11, 12, 14, 17, 17, 38, 20, 22, 23, 24, 26, 28)] + [(C2S, k) for k in (20, 24, 25, 27, 30, 35, 36, 40)]),
        'north': _ghep([(C1N, k) for k in (0, 3, 4, 5, 7, 8, 9, 10, 12, 14, 16, 17, 37, 20)] + [(C3N, k) for k in (8, 10, 12, 14)] + [(C1N, 27), (C1N, 28)] + [(C2N, k) for k in (26, 27, 29, 33, 37, 38, 40)])}
CHAN = {'east': (88, 160), 'south': (96, 136), 'north': (96, 160)}; HH = ['east']
TRE = .035      # lưỡi rìu quét hết đường trong chừng này giây rồi mới chạm
# nhát: (ảnh AI có vệt cũ để lấy đúng ĐƯỜNG LƯỠI ĐI, tâm xoay, góc đầu vệt là góc nhỏ hay lớn, bề dày vệt, khung bắt đầu)
NHAT_ = {'east': [([(A, 4)], (88, 128), 1, 15, 4), ([(A, 8)], (92, 122), 1, 12, 7), ([(A, 14)], (98, 112), -1, 13, 10), ([(B, 6), (B, 7)], (92, 112), -1, 18, 12), ([(D, 31)], (88, 122), 1, 29, 20)],
 'south': [((36, 104, 66, 66, -58, 60), (36, 104), 1, 9, 4), ((96, 112, 46, 66, 88, 166), (96, 112), 1, 12, 7), ([(C1S, 15)], (96, 96), -1, 13, 10), ([(C1S, 18), (C1S, 19)], (94, 96), -1, 18, 12), ([(C2S, 21)], (92, 100), 1, 27, 20)],
 'north': [((-44, 66, 146, 146, -20, 14), (-44, 66), 1, 9, 4), ((96, 128, 50, 66, 178, 250), (96, 128), -1, 12, 7), ([(C1N, 15)], (96, 120), -1, 13, 10), ([(C1N, 18), (C1N, 19)], (94, 118), -1, 18, 12), ([(C2N, 22)], (96, 124), 1, 27, 20)]}
KIEU = {'A': ('Tơ vàng', 'lua_2_0', (16, 12, 238, 50), 1.15), 'B': ('Sơn son thếp vàng', 'son_3_0', (30, 20, 226, 43), 1.), 'C': ('Đồng nung', 'nung_1_0', (26, 15, 256, 48), 1.), 'D': ('Màn nắng', 'sang_3_0', (0, 24, 226, 48), 1.25)}
CHON = [os.environ.get('VET', 'B')]
S0 = np.r_[0, np.cumsum([b[2] for b in BAI])]
def gio(i, p=0.): return S0[i] + p * _GIAY[i]


T1, T2, T3, T4, TK = [gio(i) + TRE for i in (4, 7, 10, 12, 20)]; PA = [(T1, .07), (T2, .05), (T3, .06), (T4, .08), (TK, .18)]; TS = [T1, T2, T3, T4, TK]
DI = PchipInterpolator([0, gio(2), T1, T2, gio(9), T3, T4, gio(13), gio(19), TK, 99], [0, .05, .6, .62, .65, 1.1, 1.25, 1.3, 1.45, 2.3, 2.3])
DOI = PchipInterpolator([0, T1 - .04, T1, T1 + .12, T2, T2 + .13, T3, T3 + .12, T4, T4 + .25, TK, TK + .5, 99], [5.2, 2.55, 2.5, 2.7, 2.75, 1.95, 2.55, 2.85, 2.95, 3.5, 4.05, 7.6, 7.8])
CAO = PchipInterpolator([0, T3, T3 + .1, T4, T4 + .2, T4 + .32, TK, TK + .12, TK + .34, TK + .44, TK + .54, 99], [0, 0, 26, 20, 150, 165, 70, 58, 0, 14, 0, 0])
_v = {}


def anh_sach(p):      # bỏ hạt lẻ quanh trâu
    if ('s', p) not in _v: a = np.array(anh(p)); L, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=m + 1); z[0] = 0; a[L != z.argmax()] = 0; _v[('s', p)] = Image.fromarray(a)
    return _v[('s', p)]


def khung_nguoi(n, k):      # trả (người, vệt rìu đã nhuộm hoặc None)
    if (n, k) in _v: return _v[(n, k)]
    a = np.array(anh(f'{n}{k:02d}.png')); L, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(L.ravel(), minlength=m + 1); z[0] = 0; a[z[L] < 40] = 0; vet = None      # bỏ hạt lẻ
    if 0:
        c = a[..., :3].astype(float); mx, mn = c.max(-1), c.min(-1); l = c.mean(-1); xam = (a[..., 3] > 0) & (mx - mn < 62) & (l > 62) & (c[..., 0] >= c[..., 1] - 4)
        L, m = nd.label(nd.binary_opening(xam, np.ones((3, 3)))); z = np.bincount(L.ravel(), minlength=m + 1); z[0] = 0; v = nd.binary_dilation(L == z.argmax(), np.ones((3, 3)), 2) & (a[..., 3] > 0) & (mx - mn < 75) & (l > 40)
        t = np.clip((l - 70) / 165, 0, 1)[..., None]; d, g, w = np.array((178, 58, 26)), np.array((250, 186, 66)), np.array((255, 251, 230)); mau = np.where(t < .5, d * (1 - 2 * t) + g * 2 * t, g * (2 - 2 * t) + w * (2 * t - 1))
        b = np.zeros_like(a); b[v, :3] = mau[v].astype(np.uint8); b[v, 3] = 255; a[v] = b[v]; vet = Image.fromarray(b)
    _v[(n, k)] = (Image.fromarray(a), vet); return _v[(n, k)]


def _cuon(g, m): return np.where(g < -90, g + 360, g) if m == 1 or (m == 2 and HH[0][:4] == 'giap') else np.where(g > 135, g - 360, g) if m > 2 else g      # nối góc qua chỗ 180 độ


def _duong(m):      # đường mép ngoài của lưỡi rìu ở nhát m: góc -> bán kính (đo từ vệt AI vẽ)
    key = ('d', HH[0], m)
    if key in _v: return _v[key]
    if isinstance(NHAT_[HH[0]][m][0], tuple): *_t, r0, r1, g0, g1 = NHAT_[HH[0]][m][0]; G_ = np.arange(g0, g1 + 1); R_ = np.linspace(r0, r1, len(G_)) if NHAT_[HH[0]][m][2] > 0 else np.linspace(r1, r0, len(G_)); _v[key] = (G_, R_); return _v[key]
    ks, (cx, cy), *_ = NHAT_[HH[0]][m]; V = np.zeros((192, 192), bool)
    for n, k in ks:
        a = np.array(anh(f'{n}{k:02d}.png')); c = a[..., :3].astype(float); mx, mn = c.max(-1), c.min(-1); l = c.mean(-1); xam = (a[..., 3] > 0) & (mx - mn < 62) & (l > 62) & (c[..., 0] >= c[..., 1] - 4)
        L, q = nd.label(nd.binary_opening(xam, np.ones((3, 3)))); z = np.bincount(L.ravel(), minlength=q + 1); z[0] = 0; V |= L == z.argmax()
    yy, xx = np.nonzero(V); g = np.degrees(np.arctan2(yy - cy, xx - cx)); rr = np.hypot(xx - cx, yy - cy)
    g = _cuon(g, m)
    lo, hi = int(np.percentile(g, .5)), int(np.percentile(g, 99.5)); G_ = np.arange(lo, hi + 1); R_ = np.array([rr[abs(g - t) < 2.5].max() if (abs(g - t) < 2.5).any() else np.nan for t in G_]); ok = ~np.isnan(R_); R_ = np.interp(G_, G_[ok], R_[ok]); R_ = nd.gaussian_filter1d(R_, 16 if m == 3 else 7, mode='nearest')
    if m == 3: G_, R_ = np.r_[np.arange(lo - 22, lo), G_], np.r_[np.linspace(R_[0] - 4, R_[0], 22), R_]      # kéo vệt hất tới sát lưỡi rìu trên đỉnh
    _v[key] = (G_, R_); return _v[key]


def vet_riu(m, h, d):      # vệt nhát m: đầu vệt đã tới h, đuôi đã rút tới d (0..1). Chất liệu PixelLab uốn theo đường lưỡi, đầu sáng luôn ở lưỡi rìu, thon hai đầu
    G_, R_ = _duong(m); _, (cx, cy), chieu, day_, _k = NHAT_[HH[0]][m]; ten, f, hop, ng = KIEU[CHON[0]]; T = np.array(anh(f'{K}vet/{f}.png').crop(hop)); n = 240; yy, xx = np.mgrid[:n, :n] - 24; g = np.degrees(np.arctan2(yy - cy, xx - cx))
    g = _cuon(g, m)
    u = (g - G_[0]) / (G_[-1] - G_[0]); u = u if chieu > 0 else 1 - u; ro = np.interp(g, G_, R_) + 1; rr = np.hypot(xx - cx, yy - cy); w = np.clip((u - d) / max(.05, h - d), 0, 1); day = day_ * ng * np.minimum(1, w / .75) ** .8 * np.minimum(1, (1 - w) / .1 + .3); v = (ro - rr) / np.maximum(day, .6)
    k = (u >= d) & (u <= h) & (v >= 0) & (v < 1); tu = np.clip(((1 - (h - u) * .95) * T.shape[1]).astype(int), 0, T.shape[1] - 1); tv = np.clip((v * T.shape[0]).astype(int), 0, T.shape[0] - 1); o = T[tv, tu].copy(); e = k & (v * day < 1.6) & (w > .3) & (CHON[0] in 'BE' or HH[0][:4] == 'giap'); o[e, :3] = (o[e, :3] * .2 + np.array((255, 250, 226)) * .8).astype(np.uint8); o[e, 3] = 255; o[~k] = 0; return Image.fromarray(o)


def la_vang(m, w_, P, x_, Y):      # vụn vàng lá rơi ra từ vệt (cắt từ ảnh sơn thếp)
    GX, GY = CHAN[HH[0]]
    G_, R_ = _duong(m); _, (cx, cy), *_r = NHAT_[HH[0]][m]; rg = np.random.default_rng(m + 3); S_ = anh(K + 'vet/son_1_0.png')
    for j in range(20 if m == 4 else 11):
        i = rg.integers(len(G_)); g = np.radians(G_[i]); q = w_ - rg.random() * .08; dai = .28 + .2 * rg.random()
        if not 0 < q < dai: continue
        R0 = R_[i] - rg.random() * 8 + 34 * q; sx, sy = 14 + rg.integers(20), 18 + rg.integers(20); c = 2 + int(rg.random() < .5) - int(q > dai * .6); b = S_.crop((sx, sy, sx + c, sy + c)); dan(P, b, x_ + 2 * (cx + R0 * np.cos(g) - GX) - 20 * q, Y + 2 * (cy + R0 * np.sin(g) - GY) + 170 * q * q)


def _tan_muot(a, q):      # vệt rìu tan thành sợi cong mượt, không ra ô vuông
    from gif_chieu_dao_nu import _muot
    n = _muot(); a = np.array(a); h, w = a.shape[:2]; n = np.tile(n, (h // n.shape[0] + 1, w // n.shape[1] + 1))[:h, :w]; a[n < q, 3] = 0; return Image.fromarray(a)


def mua(P, X, Y0, t):
    RUNG[0] = 0; tau, dung = rn._warp(t, PA); that = lambda v: rn._that_gio(v, PA); vat, dat = [], []; i = min(len(_GIAY) - 1, int(np.searchsorted(S0, tau, 'right')) - 1); H = HH[0]; GX, GY = CHAN[H]; vx, vy = {'east': (NG, 0), 'south': (0, 29.7), 'north': (0, -29.7)}[H]; c, _ = khung_nguoi(*BAIS[H][i][:2]); wK = t - that(TK); cho = lambda v: X + float(DI(v)) * vx; choy = lambda v: Y0 + float(DI(v)) * vy; gx = cho(tau); Y = choy(tau); xa = {'east': 1, 'south': 1.6, 'north': 1.2}[H]; xadoi = lambda v: float(DI(v)) + (float(DOI(v)) - float(DI(v))) * xa * (1 if v < TK else 1 - .2 * em((v - TK) / .5)); oy = Y0 + xadoi(tau) * vy + (0 if H == 'east' else .5)
    k_ = em((tau - gio(18)) / .1) * (1 - em((wK - .4) / .3))
    if k_ > .01: P.alpha_composite(Image.new('RGBA', P.size, (22, 10, 20, int(120 * k_))))
    dat.append(lambda: giua(P, _bong(c, .28), gx + 2 * (c.width / 2 - GX), Y + 4)); vat.append((Y, lambda: dan(P, c, gx - 2 * GX, Y - 2 * GY)))
    for m, nh in enumerate(NHAT_[HH[0]]):      # vệt rìu: đầu chạy theo lưỡi, đuôi đuổi theo rồi tắt
        bd = S0[nh[4]]; quet = .085 if m == 3 else TRE; h = min(1, (tau - bd + .012) / quet); w_ = t - that(bd + quet); d = 0 if w_ < .02 else em((w_ - .02) / (.34 if m == 4 else .19))
        if h <= .05 or d >= .97: continue
        b = vet_riu(m, h, d); kh = Y - .1 if H == 'east' else max(Y, oy) + 1 if H == 'south' else Y + .5 if m == 2 else Y - .1; vat.append((kh, lambda b=b, x_=cho(bd + quet), y_=choy(bd + quet): dan(P, b, x_ - 2 * (GX + 24), y_ - 2 * (GY + 24))))
    for m, nh in enumerate(NHAT_[HH[0]]):
        w_ = t - that(TS[m])
        if 0 < w_ < .56: vat.append((max(Y, oy) + 2, lambda m=m, w_=w_, x_=cho(TS[m]), y_=choy(TS[m]): la_vang(m, w_, P, x_, y_)))
    v = t - that(TK - .06)
    if 0 <= v < .8:
        f = min(8, int(v / .065)); q_ = 1 - (1 - min(1, v / .76)) ** 1.7; z = .85 + .15 * em(v / .15); b = _tan_trau(_nhuom(co(anh_sach(f'{K}trau{"" if H == "east" else "_" + H}/{f:02d}.png'), z), (255, 226, 140), .16 + .5 * (1 - em(v / .14))), em((v - .36) / .4)); mo = em(v / .06) * .94
        if H == 'east': x_ = cho(TK) + NG * (-1.2 + 5.2 * q_); vat.append((Y - 1.2, lambda: dan(P, b, x_ - b.width, Y + 22 - 2 * b.height, mo)))
        else: y_ = choy(TK) + (-14 + 78 * q_ if H == 'south' else -6 - 120 * q_); vat.append((min(Y, oy) - 1.2 if H == 'north' else Y - 1.2, lambda: dan(P, b, gx - b.width, y_ + 14 - 2 * b.height, mo)))
    ox = X + float(DOI(tau)) * vx + (0 if H == 'east' else 16); bay = float(CAO(tau)) * (.38 if H == 'south' else 1)
    DOI_NHIN = {'east': 'west', 'south': 'north', 'north': 'south'}[H]
    if tau < T1 - .2: a, q = _khung_dt('chay', int(tau * 26), DOI_NHIN)
    elif tau < T1: a, q = _khung_dt('j1', min(6, max(0, int(round(6 + (tau - T1) / .04)))), DOI_NHIN)
    elif tau < T3: w_ = tau - (T2 if tau >= T2 else T1); a, q = _dau('trung2', rn.TRUNG[min(len(rn.TRUNG) - 1, int(w_ / .036))], 'west')
    elif tau < TK: a, q = _dau('nga2', (3 if tau < T3 + .06 else 4) if tau < T4 else 5 if tau < T4 + .1 else 6, 'west')
    else: w_ = tau - TK; a, q = _dau('nga2', 6 if w_ < .3 else 7 if w_ < .36 else 8 if w_ < .46 else 9, 'west')
    CHAM = {T1: (2.3, 70), T2: (2.45, 60), T3: (2.6, 34), T4: (2.95, 70), TK: (3.95, 96)}
    for th in TS:
        w_ = t - that(th); lon = th == TK
        if 0 <= w_ < .07 and th != T2: a = _nhuom(a, (255, 244, 214), .75)
        if 0 <= w_ < .18: tt = co(rn.hu('tia2' if lon else 'tia', 'tu_dien')[min(2, int(w_ * 17))], 1.9 if lon else 1.1); tx, ty = (X + CHAM[th][0] * NG, Y0 - CHAM[th][1]) if H == 'east' else (X + 16, Y0 + xadoi(th) * vy - CHAM[th][1] * .9); vat.append((max(Y, oy) + 3, lambda tt=tt, tx=tx, ty=ty, mo=1 - em((w_ - .1) / .08): giua(P, tt, tx, ty, mo))); RUNG[0] = max(RUNG[0], (18 if lon else 9 if th == T4 else 6) * np.exp(-w_ / .08))
    r_ = 3 * (-1) ** int(t * 40) if dung else 0; dat.append(lambda: giua(P, _bong(a, .26 - .12 * min(1, bay / 80)), ox, oy + 5)); vat.append((Y - .3 if H == 'east' else oy, lambda: dan(P, a, ox + r_ - 2 * q[0], oy - bay - 2 * q[1])))
    for x in dat: x()
    for _, x in sorted(vat, key=lambda z: z[0]): x()
    if 0 <= wK < .1: P.alpha_composite(Image.new('RGBA', P.size, (255, 240, 205, int(130 * np.exp(-wK / .035)))))


RONG, CAO_ = 860, 470; HET = S0[-1] + sum(p for _, p in PA)


def khung(k):
    W = Image.new('RGBA', (RONG, CAO_), (64, 78, 60, 255)); P = Image.new('RGBA', W.size); mua(P, 200, 400, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P
    W.alpha_composite(P); ImageDraw.Draw(W).text((12, 8), f'{CHON[0]}. {KIEU[CHON[0]][0]}', font=F, fill='white'); return W.convert('RGB')


def khung3(k):      # ba hướng cạnh nhau, vệt sơn son thếp vàng
    W = Image.new('RGB', (1700, 650))
    for h, x0, w, X, Y, ten in (('east', 0, 780, 160, 500, 'ngang'), ('south', 780, 460, 220, 280, 'xuống'), ('north', 1240, 460, 210, 580, 'lên')):
        HH[0] = h; B_ = Image.new('RGBA', (w, 650), (64, 78, 60, 255)); P = Image.new('RGBA', B_.size); mua(P, X, Y, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P; B_.alpha_composite(P); ImageDraw.Draw(B_).text((12, 8), f'Múa Rìu (rìu nữ), {ten}', font=F, fill='white'); W.paste(B_.convert('RGB'), (x0, 0))
    HH[0] = 'east'; return W


def khung3_gif(k): return khung3(k).quantize(250, dither=0)


def khung4(k):      # bốn kiểu vệt cạnh nhau
    W = Image.new('RGB', (1240, 780))
    for j, x in enumerate(KIEU): CHON[0] = x; a = khung(k); W.paste(a.crop((90, 75, 710, 465)), (j % 2 * 620, j // 2 * 390)); ImageDraw.Draw(W).rectangle((j % 2 * 620, j // 2 * 390, j % 2 * 620 + 619, j // 2 * 390 + 389), outline=(30, 36, 30)); ImageDraw.Draw(W).text((j % 2 * 620 + 12, j // 2 * 390 + 8), f'{x}. {KIEU[x][0]}', font=F, fill='white')
    return W


def khung4_gif(k): return khung4(k).quantize(250, dither=0)


def khung_gif(k): return khung(k).quantize(230, dither=0)


if __name__ == '__main__':      # python ... 4 [khung,khung ảnh soi] = bốn kiểu; VET=A python ... 1 = một kiểu
    from concurrent.futures import ProcessPoolExecutor
    che = sys.argv[1]; n = int(HET / DT); soi = len(sys.argv) > 3; I = [int(x) for x in sys.argv[2].split(',')] if soi else range(n); print(n, 'khung', round(HET, 2), 'giây; trúng đòn ở khung', [round(rn._that_gio(v, PA) / DT) for v in TS])
    with ProcessPoolExecutor(8) as ex: A_ = list(ex.map({'1': (khung_gif, khung), '3': (khung3_gif, khung3), '4': (khung4_gif, khung4)}[che][soi], [min(k, n - 1) for k in I]))
    if soi:
        cot = {'1': 3, '3': 2, '4': 2}[che]; w, h = A_[0].size; V = Image.new('RGB', (cot * w, -(-len(I) // cot) * h))
        for j, a in enumerate(A_): V.paste(a, (j % cot * w, j // cot * h)); ImageDraw.Draw(V).text((j % cot * w + 300, j // cot * h + 6), str(I[j]), fill='yellow')
        V.save(sys.argv[3])
    else:
        ten = {'1': 'bai', '3': '3huong', '4': 'vet4'}[che]
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(A_, f'gen_ai/tong_hop/riu_nu_chieu1_{ten}{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
