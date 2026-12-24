"""Chiêu 5 rìu nữ "Đèn Kéo Quân" (user chọn A 24/12, thay Khai Thiên), phác chuyển động trên map thật, hướng ngang.
   Cô chỉ rìu ra lệnh -> vòng đèn giấy dựng lên quanh sân, bóng kỵ binh phi trên giấy -> cô vừa chạy vừa chém, mỗi nhát có một kỵ binh lao ra đánh theo -> cả đạo quân nhập thành tướng khổng lồ, vung cùng nhịp với cô, đèn rách tung.
   python tools/phac_riu_nu_den.py [khung,.. ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import phac_riu_nu_khai2 as k2
from khoa_dau import khoa5
from phac_riu_nu_khai2 import *
from phac_riu_nu_khai2 import _k, _bong, _nhuom, _khung_dt, _ma
R13 = 'gen_ai/ket_qua/tho/rnu13/'
def _sach(a): a = np.array(a.convert('RGBA')); a[..., 3] = np.where(a[..., 3] > 127, 255, 0); I, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(I.ravel(), minlength=m + 1); a[z[I] < 24] = 0; return Image.fromarray(a)
def bong_nguoi(a):      # người thật -> bóng: da và chỗ trắng thành đồng tối, thêm viền vàng mảnh quanh hình
    q = np.array(_sach(a)).astype(int); R_, G_, B_ = q[..., 0], q[..., 1], q[..., 2]; c = q[..., 3] > 0; da = c & (R_ > 150) & (B_ > 88) & (R_ - B_ < 125) & (G_ > 95); L = q[..., :3].mean(-1, keepdims=True) / 255
    q[da, :3] = (np.array([176, 104, 48]) * (.35 + .75 * L[da])).astype(int); v = nd.binary_dilation(c, iterations=1) & ~c; q[v] = (240, 176, 66, 255); return Image.fromarray(q.clip(0, 255).astype('uint8'))
_R = lambda d: R13.replace('rnu13', 'rnu14') if d == 'atg' else R13      # tướng mặt uy nghi: mày xếch, mắt vàng, râu dài (user 24/12)
for _t, _d in (('ky', 'akl'), ('kyb', 'akc'), ('tuongm', 'atg'), ('chem', 'chem')): _k[('h8', _t)] = [(bong_nguoi if _t != 'chem' else lambda q: q)(Image.open(f'{_R(_d)}d_{_d}/{f}').convert('RGBA')) for f in sorted(os.listdir(f'{_R(_d)}d_{_d}'))]      # lính nón dấu, lính cờ đuôi nheo, tướng lông trĩ (user 24/12: đừng tây âu hóa)
KL, KX = '../kn5/k_lenh/east_2', '../kn5/k_xung/east_1'
NU5 = lich([(GC, 4 + i, .036) for i in range(8)] + [(KL, 1, .05), (KL, 2, .055), (KL, 3, .06), (KL, 4, .05)] + [(KL, k, .045) for k in range(5, 12)] + [(KL, 21, .045)] + [(KX, k, .042) for k in (3, 4, 5, 6, 7)] + [(KX, k, .046) for k in range(8, 16)] + [(KX, 16, .05)]
           + [(KX, k, .046) for k in range(17, 23)] + [(KX, 23, .05), (KX, 24, .05), (KX, 25, .05), (KX, 28, .045)] + [(GK, k, .05) for k in range(5, 15)] + [(GK, k, .06) for k in (16, 17, 18, 19)] + [(GK, k, .085) for k in range(20, 26)] + [(GK, 26, .05), (GK, 27, .05)] + [(GK, k, .07) for k in range(28, 41)] + [(GK, 40, 9)])
def l5(b, k): return [s for s, q, i in NU5 if (q, i) == (b, k)][0]
S1, S2, S3, S4 = l5(KL, 4), l5(KX, 8), l5(KX, 16), l5(KX, 23); DA5 = l5(GK, 5); CAT5 = l5(GK, 16); DG5 = .1; TK5 = 4.5; CS5 = [S1, S2, S3, S4]; CD5 = CAT5 - .42
def bai5(u): return u if u < CAT5 + .04 else CAT5 + .04 if u < CAT5 + .04 + DG5 else u - DG5
DI5 = [(0, 'chay', 0)] + _ma([(FD, 1, .06), (FD, 2, .06), (FD, 3, .05), (FD, 4, .06), (FD, 5, .06), (FD, 7, .06)], S1 - .125) + _ma([(FD, 8, .05), (FD, 9, .04), (FD, 10, .05), (FD, 11, .06), (FD, 12, .06)], S2 - .06) + _ma([(FD, 13, .045), (FD, 14, .045), (FD, 16, .045), (FD, 17, .06), (FD, 19, .06), (FD, 20, .06), (FD, 22, .05)], S3 - .09) \
    + _ma([(FD, 23, .05), (FD, 24, .045), (FD, 25, .045), (FD, 28, .11), (FD, 29, .05), (FD, 30, .05), (FD, 31, .05)], S4 - .15) + _ma([(FD, 33, .11), (FD, 34, .05), (FB, 1, .05), (FB, 2, .06), (FB, 3, .06), (FB, 4, .1)], CD5) + _ma([(FB, 7, .09), (FB, 8, .1), (FB, 9, .09), (FB, 10, .06), (FB, 11, .06)] + [(FB, k, .06) for k in range(12, 32)] + [(FB, 32, 9)], CAT5 + .04)
E2, E3, E4 = S2 + .15, S3 + .13, S4 + .13      # kỵ binh đánh theo, sau nhát của cô nửa nhịp
XN5 = PC([0, .29, S1, S1 + .3, S2, S3, S4, DA5, CAT5 - .05, CAT5 + .04, CAT5 + .3, 9], [392, 470, 506, 520, 596, 662, 690, 682, 664, 712, 724, 724])
XD5 = PC([0, S1 - .1, S1, S1 + .16, S2 - .04, E2, E2 + .1, S3 - .04, S3 + .06, E3 + .06, S4 - .04, E4, E4 + .14, CD5 + .1, CAT5 - .05, CAT5 + .04, CAT5 + .14, CAT5 + .38, CAT5 + .75, 9], [886, 724, 708, 744, 766, 786, 822, 828, 850, 878, 874, 866, 888, 884, 892, 908, 932, 944, 946, 946])
ZD5 = PC([0, CAT5 + .04, CAT5 + .18, CAT5 + .38, 9], [0, 0, 62, 0, 0]); VET5 = [(S3, KX, 16), (S4, KX, 23)]; DVO5 = [(q, tai(DI5, q + .001)) for q in (S2 - .01, S3 + .01, S4 + .01)]

# ---- vòng đèn: giấy đèn AI vẽ quấn quanh một hình trụ, tự quay; tính ở nửa cỡ rồi phóng đúng 2 lần
_g2 = np.array(Image.open(R13 + 'h_giay2_0.png').convert('RGB').crop((3, 2, 253, 102))).astype(float); GI = np.vstack([_g2[:, :], ]); HG, WG = GI.shape[:2]
RX, RY, CXR, CYR = 166, 46, 338, 262; LV = int(2 * np.pi * RX); TH = np.radians(np.concatenate([np.arange(-90, 90, .2), -np.arange(90, 118, .2), np.arange(90, 118, .2)]))
def _bong_ky(t):      # dải bóng ngựa phi chạy quanh vòng giấy
    B = np.zeros((HG, LV)); ra = [(R1[0], 0), (R2[0], 2), (R3[0], 4)]
    for i in range(7):
        ten = 'kyb' if i % 3 == 1 else 'ky'; L = _k[('h8', ten)]; k = int(t * 17 + 2 * i) % 16
        if ('bk', ten, k) not in _k: a = L[k]; bb = (58, 58, 200, 196); q = a.crop(bb).resize((98, 94), Image.NEAREST); _k[('bk', ten, k)] = np.array(q)[..., 3] / 255
        b = _k[('bk', ten, k)]; x = int(i * LV / 7 + 112 * t) % LV; m = 1 - tron(t, DA5 - .06, DA5 + .34); y0 = 3; ix = (np.arange(98) + x) % LV; B[y0:y0 + 94, ix] = np.maximum(B[y0:y0 + 94, ix], b[:HG - y0] * m)
    return B
def den_(t):      # ảnh 640x360 của vòng đèn ở thời điểm t
    o = np.zeros((360, 640, 4)); u = (RX * TH * 1. - 34 * t).astype(int) % WG; ub = (RX * TH).astype(int) % LV; X = np.round(CXR + RX * np.sin(TH)).astype(int); Yb = np.round(CYR - RY * np.cos(TH)).astype(int); B = _bong_ky(t); lech = np.abs(np.degrees(TH) + 30) / 150; r = np.array([tron(t, S1 + .02 + .22 * q, S1 + .28 + .22 * q) for q in lech]); sang = np.clip(1.02 - .4 * np.abs(np.sin(TH)) ** 3, 0, 1) * (1 + .03 * np.sin(5 * t)); v = np.arange(HG)
    for i in range(len(TH)):
        n = int(HG * r[i])
        if n < 2: continue
        c = GI[:n, u[i]].copy(); b = B[:n, ub[i]][:, None] * .9; c = c * (1 - b) + np.array([66, 22, 10]) * b; c *= sang[i]; y0 = Yb[i] - n; o[y0:y0 + n, X[i], :3] = c; o[y0:y0 + n, X[i], 3] = 255
        if r[i] < 1: s = 1 - r[i]; o[max(y0, Yb[i] - 7):Yb[i], X[i], :3] = o[max(y0, Yb[i] - 7):Yb[i], X[i], :3] * (1 - s) + np.array([255, 244, 200]) * s
    return o
def anh2(o): return Image.fromarray(o.clip(0, 255).astype('uint8')).resize((1280, 720), Image.NEAREST)
def anh_den(P, t):      # sân tối nhẹ, ánh đèn hổ phách hắt xuống gạch quanh chân tường
    m = tron(t, S1 + .05, S1 + .5) * (1 - tron(t, CAT5 + .1, CAT5 + .8))
    if m < .02: return
    if 'ad' not in _k: yy, xx = np.mgrid[:720, :1280]; d = np.hypot((xx - 2 * CXR) / (2 * RX + 90), (yy - 2 * CYR - 10) / (2 * RY + 74)); trong = np.clip((1.18 - d) / .4, 0, 1); trong = trong * trong * (3 - 2 * trong); va = np.exp(-((np.hypot((xx - 2 * CXR) / (2 * RX), (yy - 2 * CYR) / (2 * RY)) - .92) / .3) ** 2) * trong; _k['ad'] = (trong, va)
    tr, va = _k['ad']; P.alpha_composite(Image.fromarray(np.dstack([np.full((720, 1280), 34), np.full((720, 1280), 16), np.full((720, 1280), 14), 255 * .34 * m * tr]).astype('uint8'))); P.alpha_composite(Image.fromarray(np.dstack([np.full((720, 1280), 255), np.full((720, 1280), 178), np.full((720, 1280), 62), 255 * .4 * m * va]).astype('uint8')))
def manh():      # xé đúng tấm đèn lúc trúng đòn thành mảnh
    if 'mh' in _k: return _k['mh']
    o = den_(CAT5); ys, xs = np.nonzero(o[..., 3]); g = np.random.default_rng(5); n = 150; tam = np.c_[g.choice(xs, n), g.integers(ys.min(), ys.max(), n)]
    from scipy.spatial import cKDTree
    q = np.c_[xs + 3 * np.sin(ys / 3.), ys + 3 * np.sin(xs / 4.)]; ai_ = cKDTree(tam).query(q)[1]; L = []
    for i in range(n):
        s = ai_ == i
        if s.sum() < 30: continue
        x, y = xs[s], ys[s]; a = np.zeros((y.max() - y.min() + 1, x.max() - x.min() + 1, 4), 'uint8'); a[y - y.min(), x - x.min()] = o[y, x]; al = a[..., 3] > 0; vi = al & ~nd.binary_erosion(al); a[vi, :3] = (255, 226, 130); cx, cy = x.mean(), y.mean(); d = np.array([cx - 352, (cy - 215) * .9]); d = d / (np.hypot(*d) + 20); L.append((Image.fromarray(a), x.min(), y.min(), d * g.uniform(46, 118) + np.array([g.uniform(8, 46), g.uniform(-26, 6)]), g.uniform(0, .16), g.uniform(.55, .95)))
    _k['mh'] = L; return L
def den(P, t):
    if t < S1: return
    if t < CAT5 + .02: a = anh2(den_(t)); quang(P, a.resize((640, 360), Image.NEAREST), 640, 360, .34 * tron(t, S1 + .1, S1 + .4), 9); P.alpha_composite(a); return
    w = t - CAT5 - .02
    if w > 1.1: return
    o = Image.new('RGBA', (640, 360))
    for a, x, y, v, tre, dai in manh():
        s = max(0, w - tre * .5); m = 1 - tron(s, dai * .35, dai); f = 1 - np.exp(-3.4 * s)
        if m < .03: continue
        q = np.array(a).astype(float); H_, W_ = q.shape[:2]; n_ = np.random.default_rng(int(x * 7 + y)).random((H_ // 3 + 1, W_ // 3 + 1)).repeat(3, 0).repeat(3, 1)[:H_, :W_]; q[..., 3] *= np.clip((m * 1.25 - n_) * 6, 0, 1); q[..., :3] += (np.array([255, 214, 110]) - q[..., :3]) * (1 - m) * .7; b = Image.fromarray(q.clip(0, 255).astype('uint8')); X, Y = int(x + v[0] * f), int(y + v[1] * f + 26 * s * s)
        if -40 < X < 640 and -40 < Y < 360: u = Image.new('RGBA', o.size); u.paste(b, (X, Y)); o.alpha_composite(u)
    P.alpha_composite(o.resize((1280, 720), Image.NEAREST))

# ---- bóng quân: hiện ra / tan đi bằng mép cháy vàng, không mờ phẳng
_n = nd.gaussian_filter(np.random.default_rng(3).random((256, 256)), 2.6, mode='wrap'); _n = np.argsort(np.argsort(_n.ravel())).reshape(256, 256) / 65535.
def chay_mep(im, r, huong=0):      # r = 1 đủ hình, 0 hết; huong > 0: tan từ đuôi (trái) sang
    if r >= .995: return im
    q = np.array(im).astype(float); n = _n[:q.shape[0], :q.shape[1]]; bb = im.getbbox() or (0, 0, 1, 1); u = np.clip((np.mgrid[:q.shape[0], :q.shape[1]][1] - bb[0]) / (bb[2] - bb[0]), 0, 1); n = n if not huong else .3 * n + .7 * (1 - u if huong > 0 else u); q[n > r] = 0; m = (n > r - .07) & (q[..., 3] > 0); q[m, :3] = (255, 208, 96); return Image.fromarray(q.astype('uint8'))
# (hiện, tan, loại, lật, x theo t, y theo t, lúc trúng)
R1 = (E2 - .5, E2 + .34, 'ky', 0, PC([E2 - .5, E2, E2 + .4], [388, 700, 1010]), PC([E2 - .5, E2 - .12, E2 + .4], [GY - 96, GY - 42, GY - 54]), 3)
R2 = (E3 - .46, E3 + .32, 'kyb', 0, PC([E3 - .46, E3, E3 + .4], [420, 770, 1040]), PC([E3 - .46, E3 - .1, E3 + .4], [GY - 98, GY - 36, GY - 58]), 9)
R3 = (E4 - .42, E4 + .36, 'ky', 1, PC([E4 - .42, E4, E4 + .4], [1030, 968, 560]), PC([E4 - .42, E4 - .08, E4 + .4], [GY - 86, GY - 38, GY - 66]), 6)
_m0, _m1 = DA5 - .04, CAT5 - .16
RG = [(_m0 + .03 * i, _m1 + .03 * i, 'kyb' if i % 2 else 'ky', i % 2, PC([_m0 + .03 * i, _m1 + .03 * i], [(410, 960, 470, 1000)[i], (640, 740, 650, 730)[i]]), PC([_m0, _m1 + .1], [GY - (92, 84, 60, 58)[i], GY - 34]), 2 * i) for i in (0, 1)]
def ky_(P, t, R_, dx=0):
    t0, t1, ten, lat, fx, fy, ph = R_
    if not t0 <= t < t1: return
    a = noi2(ten, (t * 25 + ph) % 16); d = t1 - t0; r = min(tron(t, t0 - .02, t0 + .16) * 1.05, 1.05 * (1 - tron(t, t1 - .3, t1))); a = chay_mep(a, r, 1); x, y = fx(t) + dx, fy(t)
    a = ImageOps.mirror(a) if lat else a; quang(P, _nhuom(a, (255, 190, 80), .85), x, y - 104, .5 * min(1, r), 5); giua(P, a, round(x), round(y) - 104)
def tuong_(P, t, dx=0):      # cả đạo quân nhập làm một tướng, vung cùng nhịp với cô
    w = t - CAT5; t0 = DA5 + .12
    if t < t0 or w > .98: return
    k = np.interp(t, [t0, CAT5 - .1, CAT5 - .03], [0, 4, 5]) if w < -.02 else 7 if w < .02 else np.interp(w, [.02, .1, .9], [7, 8, 20]); a = _k[('h8', 'tuongm')][int(round(k))]; r = 1.05 * (tron(t, t0, t0 + .3) if w < 0 else 1 - tron(w, .42, .96)); a = chay_mep(a, r, 1)
    X = XN5(min(t, CAT5 + .3)) + dx - 24; X0, Y0 = X + 256 - 190, GY - 26 + 256 - 480; quang(P, _nhuom(a, (255, 190, 80), .9), X0, Y0, .55 * min(1, r), 7); giua(P, a, round(X0), round(Y0))
def chem5(P, t, dx=0):
    w = t - CAT5 + .02
    if not 0 <= w < .5: return
    a = noi2('chem', 6.6 * tron(w, .13, .5)); q = np.array(a).astype(float); u = np.mgrid[:256, :256][1] / 256; q[..., 3] *= np.clip((tron(w, -.03, .06) * 1.3 - u) * 6, 0, 1) * (1 - tron(w, .34, .5)); im = Image.fromarray(q.clip(0, 255).astype('uint8')); x, y = XN5(CAT5 + .1) + dx + 60, GY - 96; quang(P, _nhuom(im, (255, 196, 84), .5), x, y, .7 * (1 - tron(w, .2, .5)), 9); giua(P, im, round(x), round(y))
KHOA = 'gen_ai/don_moi/tho_riu_nu/kn5/khoa/'
def cam(b, k):      # người đã khóa đầu: mọi khung dùng đúng một cái đầu gốc (user 24/12: mặt biến đổi liên tục)
    if ('cam', b, k) not in _k:
        f = KHOA + '_'.join(b.split('/')[-2:]) + f'_{k:02d}.png'
        if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime('tools/khoa_dau.py'): os.makedirs(KHOA, exist_ok=True); khoa5(dang(b, k) if '/east' in b else tach(b, k)[0], b, k).save(f + f'.{os.getpid()}', 'PNG'); os.replace(f + f'.{os.getpid()}', f)
        _k[('cam', b, k)] = Image.open(f).convert('RGBA')
    return _k[('cam', b, k)]
# Đối thủ = ĐÚNG hình đại đao nam trong game (chien_dau/hoa_dai_dao_combo.png), không dùng dáng AI vẽ riêng cho gif: J, JJ, nhảy bổ JJJ rồi trúng đòn
HD = {'west': (0, 1, 2, 12), 'south': (3, 4, 5, 13), 'north': (6, 7, 8, 14)}      # hàng J, JJ, JJJ, nối JJ
def ma_dt(hh):
    a, b, c, n = HD[hh]; L = [(0, 'chay', 0)] + [(S1 - .245 + .045 * i, a, 1 + i) for i in range(11)]; L += [(S2 - .4 + .045 * i, b, i) for i in range(8 if b != 7 else 7)]; m = L[-1][0]; L += [(S2 - .02 + .05 * i, b, (8 if b != 7 else 7) + i) for i in range(3)]
    L += [(S3 - .2 + .04 * i, a, 1 + i) for i in range(6)]; L += [(S4 - .13 + .035 * i, n, i) for i in range(4)] + [(S4 + .01 + .05 * i, n, 4 + i) for i in range(4)]; L += [(CD5 + .2 + .05 * i, c, 1 + i) for i in range(5)]
    return L + [(CAT5 + .04, 18, 0), (CAT5 + .2, 18, 1), (CAT5 + .95, 'dung', 0)]
def dt_(r, k):      # (người, vệt đao) tách riêng để vệt nằm dưới, không che ai
    if ('dt_', r, k) in _k: return _k[('dt_', r, k)]
    if 'cbo' not in _k: _k['cbo'] = Image.open('chien_dau/hoa_dai_dao_combo.png').convert('RGBA'); _k['dch'] = Image.open('nhan_vat/hoa_dai_dao_di_chuyen.png').convert('RGBA')
    a = np.array(_k['cbo'].crop((k * 264, r * 264, k * 264 + 264, r * 264 + 264))); q = a.astype(int); R_, G_, B_ = q[..., 0], q[..., 1], q[..., 2]; m = (q[..., 3] > 0) & (R_ > 238); I, n = nd.label(m, np.ones((3, 3))); z = np.bincount(I.ravel(), minlength=n + 1); z[0] = 0; v = z[I] > 90
    if v.any(): v |= nd.binary_dilation(v, iterations=2) & (q[..., 3] > 0) & (R_ > 215) & (R_ - B_ > 100)
    ng, vt = a.copy(), a.copy(); ng[v] = 0; vt[~v] = 0; J, n = nd.label(ng[..., 3] > 0, np.ones((3, 3))); z = np.bincount(J.ravel(), minlength=n + 1); ng[z[J] < 12] = 0; _k[('dt_', r, k)] = Image.fromarray(ng), (Image.fromarray(vt) if v.sum() > 90 else None); return _k[('dt_', r, k)]
def dich_thu(P, t, hh, x, y, n_=0., phan='nv'):      # vẽ đối thủ; x, y = chỗ chân chạm đất
    dt_(0, 0); r, k = tai(_k.setdefault(('ma', hh), ma_dt(hh)), t)
    if r in ('chay', 'dung'): d = {'north': 0, 'south': 1, 'west': 2}[hh] + (6 if r == 'chay' else 0); f = int(t * (24 if r == 'chay' else 10)) % 16; a, v, ax, ay = _k['dch'].crop((f * 112, d * 112, f * 112 + 112, d * 112 + 112)), None, 56, _khung_dt('chay', 0, hh)[1][1]
    else: a, v = dt_(r, k); ax, ay = 132, 202
    if v is not None and 'v' in phan: dan(P, v, round(x) - 2 * ax, round(y) - 2 * ay, .8)
    if 'n' in phan: dan(P, _nhuom(a, (255, 240, 206), n_) if n_ > .02 else a, round(x) - 2 * ax, round(y) - 2 * ay)
def cao_dt(t): return 84 * tron(t, CD5 + .17, CD5 + .24) * (1 - tron(t, CAT5 + .03, CAT5 + .06))      # lúc nhảy bổ hình trong game đã ở trên không: thanh máu theo lên
def nu5(P, t, dx=0): b, k = tai(NU5, t); dan(P, cam(b, k), round(XN5(t) + dx) - 208, GY - 416)
def vet5(P, t, dx=0):
    for s, b, k in VET5:
        if 0 <= t - s < .28 and tach(b, k)[1] is not None: v = tach(b, k)[1]; m = 1 - tron(t - s, .06, .28); x, y = round(XN5(s) + dx) - 208, GY - 416; quang(P, v, x + v.width, y + v.height, m, 6); dan(P, v, x, y, m)
CH5 = [(S1, 0, -72, 1.), (S2, 0, -56, .9), (E2, 1, -84, .8), (S3, 0, -60, .9), (E3, 1, -90, .8), (S4, 0, -56, .9), (E4, 2, -84, .8)]


def nen5(P, t, dx=0):
    anh_den(P, t); den(P, t)
    for q in (R1, R2, R3, *RG): ky_(P, t, q, dx)
    tuong_(P, t, dx); chem5(P, t, dx)
def pvp5(P, t):
    xn, xd = XN5(t), XD5(t); nen5(P, t); bong_dat(P, xn, 0); bong_dat(P, xd, ZD5(t)); n_ = max([.4 * np.exp(-(t - c) / .06) for c in (E2, E3, E4) if t >= c] + [.18 * np.exp(-(t - CAT5 - .03) / .07) if t > CAT5 + .03 else 0])
    dich_thu(P, t, 'west', xd, GY - ZD5(t), n_)
    vet5(P, t); nu5(P, t)
    for c, loai, dy, m in CH5: x = (XN5(c) + XD5(c)) / 2 + 18 if loai == 0 else XD5(c) + (-26 if loai == 1 else 26); lua3(P, 'no', t - c, x, GY + dy, .26, m, 4)
    d = 1 - .07 * sum(t > c + .04 for c in (E2, E3, E4)) - .45 * tron(t, CAT5 + .03, CAT5 + .08); mau_(P, xd, GY - ZD5(t) - 140 - cao_dt(t), d, max(d, 1 - .07 * sum(t > c + .4 for c in (E2, E3, E4)) - .45 * tron(t, CAT5 + .6, CAT5 + 1.1)))


Q5 = [(0, 752), (1, 812), (2, 874), (1, 936)]; HQ5 = [(S1, 0), (S2, 0), (E2, 1), (S3, 1), (E3, 2), (S4, 2), (E4, 3), (E4 + .04, 0)]
def pve5(P, t):
    dx = -8; nen5(P, t, dx); bong_dat(P, XN5(t) + dx, 0); D = []; NO = []
    for j, (loai, x0) in enumerate(Q5):
        x = x0 + (1 - tron(t, 0, S1 - .04)) * (110 + 22 * j) + 9 * np.sin(4.2 * t + 1.7 * j) + (34 - 4 * j) * tron(t, S2, S3) + (22 - 6 * j) * tron(t, S3, S4); z = 5 * abs(np.sin(6 * t + j)) if S1 < t < CAT5 else 0.; pu = None; n_ = 0
        for c, i in HQ5:
            if i == j:
                w = t - c; NO.append((c, x)) if 0 <= w < .26 else 0; n_ = max(n_, .36 * np.exp(-w / .07) if w >= 0 else 0); x += 18 * tron(w, 0, .08) * (1 - tron(w, .12, .32)); z += 26 * np.sin(np.pi * np.clip(w / .24, 0, 1)) if c not in CS5 else 0; pu = 2 + min(2, int(w / .08)) if 0 <= w < .24 else pu
        w = t - CAT5 - .03 - .025 * j
        if w > 0: n_ = .16 * np.exp(-w / .07); x += (104, 112, 116, 118)[j] * tron(w, 0, .5) ** .8; z = (74, 40, 92, 54)[j] * np.sin(np.pi * np.clip(w / (.42 + .04 * j), 0, 1)); pu = 2 + min(2, int(w / .12)) if w < .36 else 6 + min(3, int((w - .36) / .08))
        z = max(0, z); bong_dat(P, x, z, .9); a = quai(loai, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); a = _nhuom(a, (255, 246, 214), n_) if n_ > .03 else a; dan(P, a, round(x) - 96, round(GY - z) - 130); d = 1 - .16 * sum(t > c + .04 for c, i in HQ5 if i == j) - .62 * tron(t, CAT5 + .03, CAT5 + .08); D.append((x, GY - z - 104, max(.04, d)))
    vet5(P, t, dx); nu5(P, t, dx)
    for c, x in NO: lua3(P, 'no', t - c, x - 18, GY - 58, .26, .85, 4)
    for x, y, d in D: mau_(P, x, y, d, max(d, 1 if t < S1 + .3 else d), 48)


def rung5(t): y = sum(1.8 * tron(t - c, 0, .05) * (1 - tron(t - c, .05, .2)) for c in (S1, E2, E3, E4)); w = t - CAT5; return 0, y + 7 * tron(w, 0, .06) * (1 - tron(w, .08, .5))
def khung5(k):
    ut = k * D3; hai = ut >= TK5; t = bai5(ut - TK5 if hai else ut); u = ut - TK5 if hai else ut; m = nen_map(); P = m.copy(); khach(P, 'moc_gay_nam', 5, int(ut * 12), round(332 - 26 * u), 430); khach(P, 'tho_dan_nu', 5, int(ut * 12), round(1016 + 34 * u), 470, 1)
    (pve5 if hai else pvp5)(P, t); khach(P, 'thuy_truong_nu', 2, int(ut * 8), 1150, 612); dx, dy = (round(q) for q in rung5(t))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
BM5 = R13 + 'bang_mau.png'
def bang5(V):
    q = V.quantize(146, method=0, dither=0).getpalette()[:438]
    for ds, n in ([(quai(j, 0, False), 10) for j in range(3)] + [(dang(GD, 14), 22), (Image.fromarray(GI.astype('uint8')), 38), (_k[('h8', 'chem')][0], 14), (_k[('h8', 'ky')][0], 6)]): a = np.array(ds.convert('RGBA')); q += Image.fromarray(a[a[..., 3] > 200][:, :3][None]).quantize(n, method=0, dither=0).getpalette()[:3 * n]
    b = Image.new('P', (8, 8)); b.putpalette((q + [0] * 768)[:768]); b.save(BM5)
def khung5q(k): return khung5(k).quantize(palette=_k['bm5'] if 'bm5' in _k else _k.setdefault('bm5', Image.open(BM5)), dither=0)


if __name__ == '__main__':
    n = int(round(2 * TK5 / D3)); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 12) as ex:
        if not soi: V = Image.new('RGB', (1280, 720 * 20)); [V.paste(a, (0, 720 * j)) for j, a in enumerate(ex.map(khung5, np.linspace(10, n - 12, 20).astype(int).tolist()))]; bang5(V)
        L = list(ex.map(khung5 if soi else khung5q, I, chunksize=1 if soi else 4))
    if soi:
        print('S', [round(c / D3) for c in CS5], 'da', round(DA5 / D3), 'cat', round(CAT5 / D3)); V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 350))
        for j, a in enumerate(L): V.paste(a.crop((290, 100, 1120, 690)).resize((480, 341), Image.LANCZOS), (j % 4 * 480, j // 4 * 350)); ImageDraw.Draw(V).text((j % 4 * 480 + 4, j // 4 * 350 + 324), str(I[j]), font=F2, fill='red')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu5_den{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
