"""Giáo nam Hàn Liệt, 5 chiêu làm lại, hướng ngang (bảng phác user duyệt 25/12 "Đạt, làm thật").
NHAN=10 python tools/gif_giao_nam_b3.py <1..5> [khung,khung ảnh soi]      người: tools/don_giao_nam.py; hiệu ứng: gen_ai/ket_qua/kim/lam_lai/giao_nam/ve_net.py + dong_net.py (vẽ lại 25/12 vì bản đầu bị chê vỡ, không sắc nét: mảng phẳng, viền gọn, đúng cỡ); khung dựng: gif_kiem_nu_b3 (số chiêu trong đó = 10 + số chiêu)"""
import os, sys, math, json; sys.path.insert(0, 'tools')
import gif_kiem_nu_b3 as nu, gif_kiem_nam_b3 as b3
from gif_kiem_nu_b3 import *
from gif_kiem_nam_moi import _P, _m, _bong, _nhuom, _khung_dt, _dau
GN = 'gen_ai/don_moi/kim_giao/moi/'; VN = 'gen_ai/ket_qua/kim/lam_lai/giao_nam/net/'; FX, FY = 122, 196; X0 = 625; SK = {}; MOC = {}
CLIP = {'mui': 'mui_song_2', 'muit': 'mui_tan_2', 'mayd': 'may_dong_2', 'mays': 'may_song_2', 'mayt': 'may_tan_1', 'tuad': 'tua_dong_2', 'tuax': 'tua_xoay_2', 'tuat': 'tua_tan_1', 'sett': 'set_tan_2', 'cots': 'cot_song_2', 'cott': 'cot_tan_1', 'vong': 'vong_chay_2', 'vongt': 'vong_tan_2', 'duoc': 'duoc_song_1', 'mo': 'cuon_mo_2', 'cuon': 'cuon_song_1', 'di': 'cuon_di_2', 'dau': 'dau_gam_2', 'dauc': 'dau_chay_2', 'rmo': 'rong_mo_2', 'rong': 'rong_song_1', 'rnoi': 'rong_noi_2', 'rlao': 'rong_lao_1', 'lao': 'lao_gam_1', 'laoc': 'lao_chay_1', 'cld': 'cl_dong_2', 'cls': 'cl_song_2', 'clt': 'cl_tan_1', 'cvd': 'cv_dong_1', 'cvt': 'cv_tan_1', 'cvnd': 'cvn_dong_2', 'cvnt': 'cvn_tan_1', 'mtrd': 'mtr_dong_1', 'mtrs': 'mtr_song_2', 'mtrt': 'mtr_tan_1'}
# ---- hình nét: mảng phẳng, viền gọn; chỉ phóng đúng 2 lần, xoay / thu qua bản phóng 8 lần kiểu Scale2x nên không gãy điểm ảnh
def don_hat(a, nho=26):      # bỏ hạt li ti AI rắc thêm và chấm đen lạc
    a = a.copy(); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; m8 = np.ones((3, 3)); den = (a[..., 3] > 0) & (a[..., :3].max(-1) < 70); L, n = nd.label(den, m8)
    if n:
        z_ = np.bincount(L.ravel(), minlength=n + 1); it = den & (z_[L] < 9)
        if it.any(): sat = nd.binary_dilation(a[..., 3] == 0, m8); a[it & sat] = 0; it &= ~sat; tot = (a[..., 3] > 0) & ~den; j = nd.distance_transform_edt(~tot, return_distances=False, return_indices=True); a[it] = a[j[0], j[1]][it]
    L, n = nd.label(a[..., 3] > 0, m8); z_ = np.bincount(L.ravel(), minlength=n + 1); a[(z_[L] < nho) & (L > 0)] = 0; return a
def net(ten, k=None):
    if ('net', ten, k) not in _m:
        if k is not None: F = f'{VN}d_{CLIP[ten]}/'; k_ = min(len(os.listdir(F)) - 1, max(0, int(k))); p = f'{F}{k_:02d}.png'
        else: p = f'{VN}k_{ten}.png'
        a = don_hat(np.array(Image.open(p).convert('RGBA')))
        if ten[:3] == 'tua': h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; de = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)); a[nd.distance_transform_edt(np.pad(a[..., 3] > 0, 1, mode='edge'))[1:-1, 1:-1] <= np.clip((26 - de) / 22, 0, 1) * 8] = 0; a = don_hat(a)      # dải lụa chạm mép ảnh: vuốt nhọn, không bị cắt thẳng
        if ten[:2] == 'cl':      # lưỡi trăng chạm mép phải ảnh: gọt cong lại, viền vàng
            h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; g = 254 - 4.5 * ((yy - 86) / 46.) ** 2; o_ = a[..., 3] > 0; a[o_ & (xx > g)] = 0; a[o_ & (xx <= g) & (xx > g - 2) & (xx > 240)] = (244, 176, 66, 255)
        _m[('net', ten, k)] = Image.fromarray(a)
    return _m[('net', ten, k)]
def phong2(a):      # Scale2x (EPX): phóng đôi mà cạnh chéo vẫn gọn
    v = np.pad(a, 1, mode='edge'); P, A, B__, C, D = v[1:-1, 1:-1], v[:-2, 1:-1], v[1:-1, 2:], v[1:-1, :-2], v[2:, 1:-1]; o = np.zeros((a.shape[0] * 2, a.shape[1] * 2), a.dtype)
    o[::2, ::2] = np.where((C == A) & (C != D) & (A != B__), A, P); o[::2, 1::2] = np.where((A == B__) & (A != C) & (B__ != D), B__, P); o[1::2, ::2] = np.where((D == C) & (D != B__) & (C != A), C, P); o[1::2, 1::2] = np.where((B__ == D) & (B__ != A) & (D != C), D, P); return o
def to8(im):
    a = np.ascontiguousarray(np.array(im)).view(np.uint32)[..., 0]
    for _ in range(3): a = phong2(a)
    return a
def bien(im, g=0., sx=1., sy=None, khoa=None):      # xoay g độ theo chiều kim đồng hồ, thu/phóng quanh tâm ảnh
    sy = sx if sy is None else sy; k = ('bi', khoa or id(im), round(g), round(sx * 40), round(sy * 40))
    if k not in _m:
        k8 = ('8', khoa or id(im)); a = _m.get(k8); a = _m.setdefault(k8, (to8(im), im))[0] if a is None else a[0]; w, h = im.size; r = math.radians(round(g)); c, s_ = math.cos(r), math.sin(r); W, H = int(abs(w * sx * c) + abs(h * sy * s_)) + 3, int(abs(w * sx * s_) + abs(h * sy * c)) + 3; yy, xx = np.mgrid[:H, :W] - np.array([(H - 1) / 2, (W - 1) / 2])[:, None, None]; u = (xx * c + yy * s_) / sx + w / 2; v = (-xx * s_ + yy * c) / sy + h / 2; U, V_ = np.floor(u * 8).astype(int), np.floor(v * 8).astype(int); ok = (U >= 0) & (V_ >= 0) & (U < w * 8) & (V_ < h * 8); o = np.zeros((H, W), np.uint32); o[ok] = a[V_[ok], U[ok]]; _m[k] = Image.fromarray(np.ascontiguousarray(o[..., None]).view(np.uint8).reshape(H, W, 4))
    return _m[k]
def toe(ten, q, tam, ra=1.):      # chùm tia: q < 0 chưa có, 0..1 tia rời tâm bay ra và thon lại; ra < 1: đang tỏa ra
    q = round(max(0, q) * 24) / 24; ra = round(min(1, ra) * 12) / 12
    if ('toe', ten, q, ra) not in _m:
        a = np.array(net(ten)); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; d_ = np.hypot(xx - tam[0], yy - tam[1]); R_ = d_[a[..., 3] > 0].max(); e_ = nd.distance_transform_edt(a[..., 3] > 0); r0 = q * R_ * 1.02; m = (d_ >= r0) & (e_ > np.clip((r0 + 55 - d_) / 55, 0, 1) * 6 * (q > 0)) & (d_ <= R_ * ra + 1); a[~m] = 0; _m[('toe', ten, q, ra)] = Image.fromarray(don_hat(a, 14))
    return _m[('toe', ten, q, ra)]
def cat_(im, y0=None, y1=None, x0=None, x1=None): a = np.array(im); b_ = np.zeros_like(a); s_ = (slice(y0, y1), slice(x0, x1)); b_[s_] = a[s_]; return Image.fromarray(b_)
def dat(L, lop, im, x, y, sang=.14, lan=1.4):      # đặt hình đặc (góc trên trái ở (x, y) trên màn) + quầng sáng nhẹ phía sau
    L[lop].append(lambda: dan(P_(), im, round(x), round(y)))
    if sang > .02: L['quang'].append((so_(im), x, y, sang, lan))
def sao(lon=0): return net('chamn')      # tia chạm nhỏ nằm trên; tia lớn 'cham' vẽ SAU lưng người (tia_lon) để không che mặt
def co(im, *v): return im      # tia chạm dùng đúng cỡ vẽ, không thu phóng
def tia_lon(z, t, L):
    for t0, kieu, p, lon, hy_ in z.H:
        v = t - z.that(t0 - 1e-5)
        if lon and 0 <= v < .16: hx, hc = z.dcho(t0); im = toe('cham', (v - .06) / .1, (56, 56), .4 + v / .04); dat(L, 'nen', im, hx - 112, Y0 - hy_ - hc - 112, .3 * (1 - v / .16), 1.5)
def manh(g, dai, mau):      # mảnh sáng hình thoi thon hai đầu, lõi trắng
    g = round(math.degrees(g) / 12) * 12 % 180; dai = max(3, int(dai))
    if ('mh', g, dai, mau) not in _m:
        n = dai + 4; yy, xx = (np.mgrid[:n * 6, :n * 6] + .5) / 6 - n / 2; r = math.radians(g); u = np.abs(xx * math.cos(r) + yy * math.sin(r)) / (dai / 2); v = np.abs(-xx * math.sin(r) + yy * math.cos(r)); w_ = (1 - u) * (1.1 + dai * .07); f = lambda m: m.reshape(n, 6, n, 6).mean((1, 3)) > .42; o = np.zeros((n, n, 4), np.uint8); o[f((u < 1) & (v < w_))] = mau + (255,); o[f((u < .7) & (v < w_ * .45))] = (255, 252, 236, 255); _m[('mh', g, dai, mau)] = Image.fromarray(o)
    return _m[('mh', g, dai, mau)]
VANG = [(255, 206, 84), (244, 150, 44), (255, 232, 150)]
def tia_mau(ds, t0, t, x, y, n, sd, mau, v=1., len_=.32, huong=None):
    w = t - t0
    if not 0 <= w < len_: return
    rg = np.random.default_rng(sd)
    for i in range(max(3, int(n * .34))):
        g = rg.uniform(0, 6.283) if huong is None else rg.normal(huong, .42); s = rg.uniform(150, 430) * v; l = rg.uniform(.6, 1) * len_; c = mau[rg.integers(len(mau))]; d0 = rg.uniform(7, 15)
        if w > l: continue
        q = w / l; d = s * (1 - (1 - q) ** 2) * l * 1.3; vx, vy = math.cos(g) * s * 2.6 * (1 - q), math.sin(g) * s * 2.6 * (1 - q) + 520 * w; ds.append(lambda im=manh(math.atan2(vy, vx), d0 * (1 - q * q) + 1, tuple(c)), px=x + math.cos(g) * d, py=y + math.sin(g) * d + 260 * w * w: giua(P_(), im, px, py))
def tia(ds, t0, t, x, y, n, sd, v=1., len_=.32, huong=None): tia_mau(ds, t0, t, x, y, n, sd, VANG, v, len_, huong)
def nguoi(c, k):
    if ('n', c, k) not in _m: _m[('n', c, k)] = Image.open(f'{GN}{c}/sach/{k:02d}.png').convert('RGBA')
    return _m[('n', c, k)]
def kiem(c, k):
    if ('kk', c) not in _m: _m[('kk', c)] = json.load(open(f'{GN}{c}/sach/kiem.json'))
    q = _m[('kk', c)][k]; return q[0], q[1], q[3]
def bang_mau_vet(muc):      # vệt theo lưỡi: 6 bậc màu phẳng, sợi dài gọn, không hạt
    h, n = nu._lk0().shape[:2]; v = np.arange(h)[:, None] / (h - 1); u = np.arange(n)[None] / (n - 1); soi_ = np.sin(v * 40 + 2.2 * np.sin(u * 2.4)) * np.clip((v - .16) / .2, 0, 1); l = np.clip(1.08 - 1.3 * v ** .7 + .13 * soi_ * (1 - .3 * u), 0, 1); b_ = np.array([0, .16, .36, .56, .76, .94]); l = b_[np.searchsorted(b_, l, 'right') - 1]; return np.stack([np.interp(l, [0, .12, .34, .56, .76, .93, 1], q) for q in muc], -1)
def T_(ten='vang'):      # vệt của giáo nam: mép thép trắng, vàng kim, chìm vào đỏ son của tua thương
    if ('T', ten) not in _m: _m[('T', ten)] = bang_mau_vet({'vang': ([0, 74, 176, 236, 255, 255, 255], [0, 14, 44, 146, 214, 246, 255], [0, 12, 26, 52, 130, 218, 250]), 'do': ([0, 70, 150, 212, 240, 255, 255], [0, 4, 10, 26, 74, 190, 246], [0, 10, 20, 34, 58, 160, 236]), 'set': ([0, 14, 40, 90, 190, 246, 255], [0, 34, 104, 178, 232, 250, 255], [0, 110, 224, 255, 255, 236, 255])}[ten])
    return _m[('T', ten)]
b3.lua_kiem = lambda: T_()
def bang(D, day, ten='vang'): nu.lua_nu = lambda: T_(ten); return nu.bang_theo(D, 0, 0, day)
def them(L, lop, e, k=1., quang=.6):
    if e and k > .02: L[lop].append((e[0], e[1], e[2], k, quang))
def mui_(z, u):      # chỗ mũi thương trên màn ở giờ u (nội suy giữa hai khung kề)
    i = min(len(z.bai) - 1, max(0, int(np.searchsorted(z.S, u, 'right')) - 1)); j = min(len(z.bai) - 1, i + 1); w_ = min(1, max(0, (u - z.S[i]) / z.bai[i][2])); x, y = z.cho(u); p = []
    for q in (i, j): a = kiem(*z.bai[q][:2]); g = math.radians(a[2]); p.append((a[0] + 56 * math.sin(g), a[1] - 56 * math.cos(g)))
    return x + 2 * (p[0][0] + (p[1][0] - p[0][0]) * w_ - FX), y + 2 * (p[0][1] + (p[1][1] - p[0][1]) * w_ - FY)
def mui_dung(z, u): i = min(len(z.bai) - 1, max(0, int(np.searchsorted(z.S, u, 'right')) - 1)); a = kiem(*z.bai[i][:2]); g = math.radians(a[2]); x, y = z.cho(u); return x + 2 * (a[0] + 56 * math.sin(g) - FX), y + 2 * (a[1] - 56 * math.cos(g) - FY)      # đúng khung đang vẽ
def lien(k0, v, buoc, n0, n1): return n0 + (int(k0 + v / buoc) % (n1 - n0 + 1))
def hut(ds, t, v, x, y, n, sd, dai=.3, r=110, mau=((255, 214, 110), (244, 150, 44), (255, 236, 170))):      # mảnh sáng bị hút về một điểm
    rg = np.random.default_rng(sd)
    for i in range(max(3, int(n * .5))):
        g, t0, l, r0 = rg.uniform(0, 6.283), rg.uniform(0, .7) * dai, rg.uniform(.3, .5) * dai, r * rg.uniform(.6, 1); c = tuple(mau[rg.integers(len(mau))]); q = (v - t0) / l
        if not 0 <= q < 1: continue
        d = r0 * (1 - q * q); ds.append(lambda im=manh(g, 4 + 9 * q, c), px=x + math.cos(g) * d, py=y + math.sin(g) * d: giua(P_(), im, px, py))
def B(c, *v): return [(c, q[0], q[1], q[2] if len(q) > 2 else {}) for q in v]
THU = B('g4', (1, .06), (2, .06), (3, .06), (4, .06), (5, .06), (6, .06), (7, .06), (8, .07), (10, .07)) + [('g4', 12, .12, {})]      # thu thương về thế thủ


SK[11] = dict(bai=B('g1', (0, .08, {'x': -5.00}), (1, .05), (2, .045, {'t': 'ep'}), (3, .045), (4, .045), (5, .045), (6, .05, {'t': 'thu', 'x': -5.25}), (8, .06), (10, .06), (12, .06), (14, .06), (16, .06, {'x': -5.50})) + B('g2', (1, .045, {'x': -5.45}), (2, .035, {'t': 'dam', 'x': -4.00}), (3, .035), (4, .035), (5, .035, {'t': 'xuyen', 'x': -0.70}), (6, .04), (8, .06, {'x': 0.20}), (10, .06), (12, .06), (14, .06), (16, .06), (18, .06), (19, .06, {'x': 0.40})) + B('g3', (1, .05), (2, .05, {'x': 0.75}), (3, .06), (5, .06), (7, .06)) + THU,
      chem=[], dam=[], trung=[('ep', 'nhe', .07, 0, 72), ('dam+.03', 'hat', .05, 1, 52), ('xuyen+.02', 'nga', .17, 1, 52)],
      doi=[(0, 2.40, 0), ('ep', -1.45, 0), ('ep+.16', -0.80, 0), ('dam', -0.65, 0), ('dam+.03', -0.40, 0), ('xuyen+.02', 3.00, 8), ('xuyen+.08', 3.50, 22), ('xuyen+.3', 5.00, 84), ('xuyen+.54', 5.90, 0), ('xuyen+.62', 6.00, 12), ('xuyen+.7', 6.05, 0)])
SK[12] = dict(bai=B('h1', (0, .06, {'x': -5.2}), (1, .045), (2, .04, {'t': 'a0'}), (3, .04), (4, .04, {'t': 'a1'}), (5, .045), (6, .045), (7, .045), (8, .045), (9, .05, {'t': 'cam'}), (10, .05), (11, .05), (12, .05), (14, .05), (16, .05), (18, .05)) + B('h2', (1, .05), (2, .05, {'t': 'ha'}), (3, .05), (4, .05), (5, .05), (7, .06, {'x': -5.0}))
      + B('h3', (1, .045), (2, .04, {'t': 'd1', 'x': -4.0}), (3, .045), (4, .05), (6, .05, {'x': -3.8})) + B('h4', (1, .045), (2, .045), (4, .045), (8, .045, {'x': -3.5})) + B('h3', (1, .045), (2, .04, {'t': 'd2', 'x': -2.5}), (3, .045), (4, .05), (6, .05, {'x': -2.3})) + B('h4', (1, .045), (2, .045), (4, .045), (8, .045, {'x': -2.0}))
      + B('h5', (1, .05), (2, .05), (3, .05, {'x': -2.2}), (4, .05), (5, .045), (6, .04, {'t': 'd3', 'x': -.7}), *[(k, .055) for k in range(7, 20)], (20, .06, {'x': -.4})) + B('g3', (1, .05), (2, .05, {'x': -.1}), (3, .06), (5, .06)) + THU,
      chem=[('a0', 'a1', 1, .5, .5, 1.05)], dam=[], trung=[('d1', 'nhe', .07, 0, 66), ('d2', 'nhe', .08, 1, 66), ('d3', 'nhe', .08, 1, 60), ('v1', 'nhe', .0, 0, 90), ('v2', 'nhe', .0, 0, 56), ('no', 'nga', .1, 1, 74)],
      doi=[(0, 3.6, 0), ('cam', .9, 0), ('d1', -.75, 0), ('d1+.14', .1, 0), ('d2', .75, 0), ('d2+.14', 1.7, 0), ('d3', 2.85, 0), ('v1', 3.15, 0), ('v2', 3.5, 0), ('no', 3.9, 0), ('no+.24', 5.6, 96), ('no+.5', 6.7, 0), ('no+.58', 6.85, 14), ('no+.66', 6.9, 0)])
MOC[12] = {'v1': ('d3', .15), 'v2': ('d3', .3), 'no': ('d3', .46)}
SK[13] = dict(bai=B('q1', (0, .06, {'x': -4.4}), *[(k, .045) for k in (1, 2, 3, 4)], (5, .04), (6, .045, {'x': -4.0}), (8, .05), (10, .05)) + B('q2', (1, .045), (2, .055, {'x': -3.8}), (3, .035, {'t': 's0'}), (4, .035, {'t': 's1', 'x': -3.1}), (5, .04), (6, .05, {'x': -2.8}), (7, .055), (8, .055), (9, .05), (10, .05, {'x': -2.7}))
      + B('q3', (1, .05), (2, .035, {'t': 'r0', 'x': -2.5}), (3, .035, {'t': 'r1', 'x': -1.9}), (4, .04), (5, .05), (6, .055, {'x': -1.7}), (7, .055), (8, .05), (9, .05))
      + B('q4', (1, .05, {'x': -1.7}), (2, .05), (3, .04, {'t': 'nhac', 'x': -2.1}), (4, .05), (5, .05, {'x': -2.7}), *[(k, .05) for k in (6, 7, 8, 9)], (10, .06, {'x': -2.8})) + B('q5', (1, .06, {'t': 'g0', 'x': -2.4, 'y': 0}), (2, .035, {'t': 'g1', 'x': -1.2, 'y': 26}), (3, .04, {'x': -.75, 'y': 10}), (4, .045, {'x': -.45, 'y': 0}), (5, .055), (6, .06, {'x': -.2}), (7, .065), (8, .07), (9, .07), (10, .07), (12, .07), (14, .07, {'x': 0})) + THU,
      chem=[], dam=[], vung=['nhac+.1'], trung=[('s1', 'nhe', .07, 0, 44), ('r1', 'nhe', .08, 1, 44), ('g1+.02', 'nga', .17, 1, 60)],
      doi=[(0, 2.6, 0), ('s0', -.75, 0), ('s1+.16', .15, 0), ('r0', .1, 0), ('r1+.16', .95, 0), ('nhac+.1', 1.05, 0), ('g0', 1.0, 0), ('g1', 1.25, 0), ('g1+.26', 3.4, 118), ('g1+.54', 5.0, 0), ('g1+.62', 5.2, 15), ('g1+.7', 5.3, 0)])
DP = [('hoa_dai_dao_nu', .95, -74, 0, 1.1), ('thuy_quat_nam', 2.0, 16, 0, .8)]      # hai địch phụ: tên, lệch ngang (mét), lệch sâu (điểm), trễ, bay cao hơn
SK[14] = dict(bai=B('m1', (0, .05, {'x': -2.2}), (1, .045), (2, .045), (3, .05), (5, .05), (7, .05), (9, .05)) + B('m2', (1, .04), (2, .04, {'t': 'bat', 'y': 0}), (3, .035, {'y': 26}), (4, .04), (5, .04, {'y': 44}), (6, .045, {'t': 'hung', 'x': -2.1}), *[(k, .045) for k in range(7, 19)], (19, .045, {'y': 56})) + B('m3', (1, .04, {'t': 'lon'}), (2, .035), (3, .035), (4, .035), (5, .035), (6, .035, {'x': -1.5, 'y': 86}), (7, .035), (8, .035), (9, .035, {'t': 'bo', 'x': -.9, 'y': 96}), (10, .03), (12, .03, {'x': -.1, 'y': 66})) + B('m4', (0, .03, {'t': 'cam', 'x': .3, 'y': 0}), (1, .04), (2, .04), (3, .045), (4, .05), (5, .05), *[(k, .065) for k in range(6, 19)]) + B('m5', *[(k, .06) for k in (1, 2, 3, 4, 5, 6, 7, 8, 10)], (12, .12, {'x': .3})),
      chem=[], dam=[], vung=['bat+.05', 'hung+.5'], trung=[('cam', 'giat', .16, 1, 60), ('no', 'nga', .08, 1, 60)],
      doi=[(0, 2.9, 0), ('bat', .1, 0), ('hung', .3, 0), ('lon', 1.3, 0), ('bo', 1.9, 0), ('cam', 2.1, 0), ('no', 2.35, 0), ('no+.24', 4.1, 120), ('no+.52', 5.5, 0), ('no+.6', 5.7, 15), ('no+.68', 5.8, 0)])
MOC[14] = {'no': ('cam', .2)}
SK[15] = dict(bai=B('n1', (0, .05, {'x': -3.4}), (1, .045), (2, .045), (3, .04, {'t': 'a0'}), (4, .04), (5, .045, {'t': 'a1'}), *[(k, .05) for k in range(6, 17)]) + B('n2', (1, .045, {'t': 'b0'}), (2, .04), (3, .045, {'t': 'b1'}), (4, .05), *[(k, .055) for k in range(5, 12)]) + B('n3', (1, .05), (2, .05, {'t': 'c0', 'x': -3.5}), (4, .04, {'t': 'c1', 'x': -3.0}), (5, .05), (7, .05), (9, .05)) + B('h4', (1, .05), (2, .05), (4, .05), (6, .055), (8, .055), (10, .055, {'x': -3.3})) + B('h5', (1, .055), (2, .055), (3, .055, {'x': -3.5}), (4, .06), (5, .045), (6, .035, {'t': 'lao', 'x': -2.6}), (7, .035), (8, .035), (9, .035), (10, .035), (11, .035, {'t': 'dung', 'x': 1.2}), *[(k, .06) for k in range(12, 20)], (20, .07, {'x': 1.7})) + B('g3', (1, .05), (2, .05, {'x': 2.0}), (3, .06), (5, .06)) + THU,
      chem=[('a0', 'a1', -1, .6, .5, 1.05), ('b0', 'b1', 1, .5, .6, 1.15), ('c0', 'c1', -1, .42, .7, 1.3)], dam=[], vung=['b1+.1', 'c1+.38'], trung=[('c1', 'nhe', .09, 1, 66), ('lao+.05', 'hat', .05, 1, 60), ('dung', 'nga', .18, 1, 60)],
      doi=[(0, 4.4, 0), ('a1', 2.0, 0), ('b1', 1.0, 0), ('c1', .25, 0), ('c1+.16', 1.5, 0), ('lao', 1.0, 0), ('lao+.05', 1.3, 0), ('dung', 4.9, 14), ('dung+.24', 5.7, 112), ('dung+.52', 6.3, 0), ('dung+.6', 6.4, 14), ('dung+.68', 6.45, 0)])


class Bai(nu.Bai):
    def __init__(z, so): z.vung = SK[so].get('vung', []); super().__init__(so); z.VU = [z.g(v) for v in z.vung]
    def cho(z, u): return X0 + float(z.X(u)) * MX, z.y0 - (max(0, float(z.Y(u))) if u > z.Y0_ else 0)
_dt0 = nu.doi_thu
def doi_thu(z, tau, hh='west'):
    j = max([i for i, v in enumerate(z.T) if tau >= v], default=-1)
    if j < 0 or z.H[j][1] in ('nhe', 'giat') and tau - z.T[j] > .3:
        for v in z.VU:
            if -.2 <= tau - v < .26: return _khung_dt('j1', max(0, min(12, int(4 + (tau - v) / .05))), hh)
    if j >= 0 and z.H[j][1] == 'giat': return _dau('trung2', rn.TRUNG[2 + int((tau - z.T[j]) / .03) % 3], hh)      # điện giật: rung người
    return _dt0(z, tau, hh)


# ---------------------------------------------------------------- 1. Long Thương Xuyên Vân: ngăn, ép, một nhát đâm dài hết sân xuyên vòng mây
def hinh11(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; mx, my = mui_dung(z, tau); v = w('thu'); vd = w('dam'); vx = w('xuyen') - .02
    if -.2 <= v < .12 and tau > z.S[1]: them(L, 'sau', bang([mui_(z, u) for u in np.linspace(max(z.S[1], tau - .16), tau, 26)], 6), 1 - em(v / .12), .5)
    if v >= 0 and vd < 0:      # dồn lực: mảnh sáng tụ về lưỡi thương
        g = em(v / .26); hut(L['tren'], t, v, mx - 16, my, 34, 4, .34, 120)
        if g > .4 and int(t / .06) % 2: L['tren'].append(lambda: giua(P_(), sao(), mx - 14, my))
    if vd >= 0 and vx < .5:      # mũi thương sáng: phần sau lưng anh nằm dưới, phần chìa ra trước đè lên địch
        ext = 40 + 150 * em(vd / .1) + 150 * em(vx / .07); im = net('mui', lien(0, t, .04, 1, 8)) if vx < .2 else net('muit', 1 + (vx - .2) / .03); tx = mx + ext + 40 * em((vx - .2) / .3); bx, by = tx - 2 * 251, my - 2 * 56; c_ = int(np.clip((mx - 46 - bx) / 2, 0, 256)); lo = int(np.clip((mx - 300 * em(vd / .06) - bx) / 2, 0, 256)); dat(L, 'nen', cat_(im, x0=lo, x1=c_), bx, by, .25, 1.2); dat(L, 'giu', cat_(im, x0=c_), bx, by, .3, 1.2); r = 5 * (vd < .3)
    if vx >= 0 and vx < .67:      # vòng mây bung ra lúc mũi thương xuyên qua
        xa = z.cho(z.M['xuyen'])[0] + 74; im = net('mayd', [10, 8, 6, 4, 2][int(vx / .03)]) if vx < .15 else net('mays', 1 + (vx - .15) / .045) if vx < .42 else net('mayt', 2 + (vx - .42) / .036); im = bien(im, 0, .78, khoa=('may', id(im))); dat(L, 'nen', im, xa - im.width, Y0 - 112 - im.height, .1 + .5 * math.exp(-vx / .1), 1.5); r = max(r, 18 * math.exp(-vx / .12)); tia_mau(L['tren'], t - vx, t, xa, Y0 - 90, 34, 8, [(206, 220, 244), (255, 224, 150), (255, 190, 80)], 1.8, .5)
    return r
# ---------------------------------------------------------------- 2. Bách Điểm Thương Ảnh: dộng cán dựng hàng thương, cả hàng hạ mũi đâm ba nhịp, nhịp ba bắn dồn
def cay_goc(g):      # g: 0 = mũi lên, 90 = mũi sang phải
    if 'cg' not in _m: _m['cg'] = net('giao').crop(net('giao').getbbox())
    return bien(_m['cg'], round(g / 3) * 3 - 90, khoa='giao')
HANG = [(-236, 7), (-190, 5), (-144, 3), (-98, 1), (138, 0), (184, 2), (230, 4), (276, 6)]      # x lúc dựng, thứ tự độ cao lúc hạ
def hinh12(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; v = w('cam'); va = w('ha'); v3 = w('d3')
    if v < 0: return 0
    xc = z.cho(z.M['cam'])[0] + 30; r = 9 * math.exp(-v / .08)
    if .02 < v < .72:      # vòng lửa vàng trên đất
        im = net('vongt', [5, 5, 4, 3, 2, 1][int(v / .025)]) if v < .15 else net('vong', lien(0, t, .05, 1, 8)) if v < .56 else net('vongt', 2 + (v - .56) / .044); bx, by = xc - 2 * 128, Y0 - 4 - 2 * 64; dat(L, 'nen', cat_(im, y1=64), bx, by, .2, 1.3); dat(L, 'mat', cat_(im, y0=64), bx, by, .2, 1.3); tia(L['tren'], t - v, t, xc + 46, Y0, 30, 3, 1.2, .4, -math.pi / 2)
    mx, my = mui_dung(z, tau); th = max([0] + [math.exp(-w(m) / .09) for m in ('d1', 'd2') if w(m) >= 0])
    if v3 < 0:
        for i, (dx, j) in enumerate(HANG):
            q = em((v - .015 * abs(i - 3.5)) / .16); q = 1 - (1 - q) ** 2
            if q <= .02: continue
            h = em((va - .02 * j) / .22); xd, yd = xc + dx, Y0 - 122 + 244 * (1 - q) + 2 * math.sin(t * 5 + i); cao = 30 + 33 * j + (12 if j else 0); xn, yn = mx - 122 - 22 * (j % 3) + 34 * th, Y0 - cao; px, py = xd + (xn - xd) * h, yd + (yn - yd) * h; im = cay_goc(90 * h)
            if q < .99: im = cat_(im, y1=max(0, int((Y0 + 4 - (py - im.height)) / 2)))
            dat(L, 'nen' if h < .5 else 'giu', im, px - im.width, py - im.height, .1 + .5 * math.exp(-v / .14) + .3 * th, 1.2)
            if th > .1 and h > .9: them(L, 'sau', bang([(px - 230 + 330 * u, py) for u in np.linspace(0, 1, 12)], 7, 'do' if j % 3 == 0 else 'vang'), 1.1 * th, .6)
        for m in ('d1', 'd2'):
            c = w(m)
            if 0 <= c < .4: [tia(L['tren'], t - c, t, mx + 10, Y0 - 40 - 52 * j, 9, 30 + j, 1.1, .3, 0) for j in range(5)]
    else:      # trăm mũi như mưa
        rg = np.random.default_rng(12); xg = mui_(z, z.M['d3'] + .05)[0]
        for j in range(52):
            t0 = 0 if j < 8 else rg.uniform(.02, .47); hy = 30 + 33 * j if j < 8 else rg.uniform(24, 290); q = v3 - t0; xs = xg - 150 - rg.uniform(0, 110) - (26 * (j % 3) if j < 8 else 0); vt = rg.uniform(1500, 1900); hd = rg.uniform(26, 112); lui = rg.uniform(-16, 16)
            if q < 0: continue
            dich, cd = ox + lui, oc + hd; hd_ = max(60, dich - xs); g = math.atan2(hy - cd, hd_); L_ = math.hypot(hd_, hy - cd); di = vt * q; q2 = (di + 106 - L_) / vt; ux, uy = math.cos(g), math.sin(g)
            if q2 >= 0:      # cắm trúng: tóe lửa
                if q2 < .3: tia(L['tren'], t - q2, t, dich, Y0 - cd, 9, 90 + j, 1.3, .28)
                if q2 < .07 and j % 5 == 0: L['tren'].append(lambda s=sao(), a=dich - 26, b=Y0 - cd: giua(P_(), s, a, b))
                continue
            px, py = xs + ux * di, Y0 - hy + uy * di; mo = min(1, q / .03); im = cay_goc(90 + math.degrees(g)); L['giu'].append(lambda px=px, py=py, mo=mo, im=im: giua(P_(), im, px, py, mo)); them(L, 'sau', bang([(px - ux * (200 - 210 * u), py - uy * (200 - 210 * u)) for u in np.linspace(0, 1, 12)], 5, 'do' if j % 3 == 0 else 'vang'), .8 * mo, .35)
        r = max(r, 6 * (1 - em((v3 - .4) / .1)))
    return r
# ---------------------------------------------------------------- 3. Phi Long Hồi Thương: kéo thương giả thua, quay phắt lại, tua đỏ xòe che mắt, mũi thương chui ra hất lên
import doi_thu_khac as dk
def dich_phu(z, t, tau, L):      # hai địch phụ chạy vào, đánh, trúng đòn cùng lúc với địch chính
    for i, (ten, dx, dz, tre, cao) in enumerate(DP):
        u = max(0, tau - tre); j = max([q for q, v in enumerate(z.T) if u >= v], default=-1); x, h = z.dcho(u); w = u - z.T[j] if j >= 0 else 9; x += dx * MX * (1 + .35 * em((u - z.T[-1]) / .4)); h *= cao; vu = u - z.VU[0] - .1 * i
        if j == 2: c, p = dk.khung(ten, 'dau', 0 if w < .2 else 2 if w < .52 else 3)
        elif j >= 0 and w < .3: c, p = dk.khung(ten, 'dau', 0 if w < .16 else 1)
        elif -.12 < vu < .3: c, p = dk.khung(ten, 'j1', 0 if vu < .1 else 9)
        else: c, p = dk.khung(ten, 'chay', int(u * 22 + 5 * i))
        y = Y0 + dz; lop = 'nen' if dz < 0 else 'mat'; v = t - z.that(z.T[j] - 1e-5) - tre if j >= 0 else 9; c = _nhuom(c, (255, 240, 220), .14) if 0 <= v < .055 else c
        L[lop].append(lambda c=c, x=x, y=y, h=h: giua(P_(), _bong(c, .3 - .1 * min(1, h / 90)), x, y + 5)); L[lop].append(lambda c=c, p=p, x=x, y=y, h=h: dan(P_(), c, round(x - 2 * p[0]), round(y - h - 2 * p[1])))
        if 0 <= v < .15: L['tren'].append(lambda x=x, y=y, h=h: giua(P_(), sao(), x - 26, y - h - 38)); tia_mau(L['tren'], t - v, t, x - 26, y - h - 38, 20, 31 + i + j, CO, 1.3, .3)
CO_PHU = True; CO = [(255, 206, 84), (96, 140, 236), (255, 232, 150)]
def hinh13(z, t, tau, w, x, yh, ox, oc, L):      # Hoành Tảo Thiên Quân: hai nhát quét mở đường, nhát ba kéo theo lá cờ trận thêu rồng
    r = 0; mx, my = mui_dung(z, tau); vn = w('nhac'); v0 = w('g0'); v1 = w('g1')
    for m, lat, dx in (('s', 0, 62), ('r', 1, 34)):      # vệt quét sát đất ôm quanh anh, đuôi là dải cờ xanh
        v = w(m + '0')
        if 0 <= v < .5:
            im = net('cvd', [8, 5, 3, 2, 1][int(v / .02)]) if v < .1 else net('cv') if v < .17 else net('cvt', 1 + (v - .17) / .03)
            im = im.transpose(Image.FLIP_LEFT_RIGHT) if lat else im; xa = z.cho(min(tau, z.M[m + '1'] + .06))[0]; dat(L, 'nen', cat_(im, y1=64), xa + dx - 224, Y0 - 160, .3 * math.exp(-v / .15), 1.5); dat(L, 'mat', cat_(im, y0=64), xa + dx - 224, Y0 - 160, .3 * math.exp(-v / .15), 1.5)
    if vn >= 0 and v0 < 0:      # giơ thương lấy đà: ánh vàng, ánh xanh tụ về lưỡi
        hut(L['tren'], t, vn % .3, mx + 14, my, 30, 7 + int(vn / .3), .3, 120, CO); r = 2.5
        if -.13 < v0: L['tren'].append(lambda: giua(P_(), sao(), mx + 12, my))
    if v0 >= 0 and v1 < .95:      # nhát ba: lá cờ trận bung ra sau vệt trăng, trùm cả bầy rồi rách thành dải lụa bay
        im = net('cld', [9, 8, 7, 6, 5, 4, 3, 2, 1][int(v0 / .021)]) if v0 < .189 else net('cls', lien(0, v0 - .189, .035, 1, 12)) if v1 < .46 else net('clt', 1 + (v1 - .46) / .032)
        q = em(min(1, v0 / .3)); xe = z.cho(z.M['g1'])[0] + 372 + 60 * em(v1 / .5) - 150 * (1 - q); dat(L, 'nen', im, xe - 2 * 250, Y0 - 262, .12 + .5 * math.exp(-max(0, v1) / .14), 1.6)
        if v1 >= 0: r = 20 * math.exp(-v1 / .15); tia_mau(L['tren'], t - v1, t, xe - 60, Y0 - 90, 70, 9, CO, 2.2, .7, 0)
    if CO_PHU: dich_phu(z, t, tau, L)      # khi ghi vào game thì bỏ: quái thật đứng vào chỗ đó
    return r
DO = [(255, 90, 70), (206, 24, 40), (255, 150, 120)]
# ---------------------------------------------------------------- 4. Thiên Thương Trụy: chống cán bật qua nhát quét, giơ thương hứng sét, cưỡi tia sét cắm xuống
XANH = [(150, 226, 255), (70, 160, 255), (255, 214, 110)]
COT_CAO = 0      # nối cột sét cao thêm bấy nhiêu điểm (hướng xuống, lên)
def cot_(ten, k=None):      # cột sét: nối cao thêm lên trời, mạng sét trên đất ép dẹt theo mặt sân; chân cột ở (128, 202 + COT_CAO)
    e = COT_CAO
    if ('cot', ten, k, e) not in _m: a = net(ten, k); b_ = bien(a.crop((0, 172, 256, 224)), 0, 1, .62, khoa=('dat', ten, k)); o = Image.new('RGBA', (256, 240 + e)); v = np.array(a.crop((0, 0, 256, 172))); o.paste(Image.fromarray(np.concatenate([v[:30 + e][::-1], v], 0)), (0, 0)); o.paste(b_, (-1, 201 + e), b_); _m[('cot', ten, k, e)] = o
    return _m[('cot', ten, k, e)]
def hinh14(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; vb = w('bat'); vh = w('hung') - .1; vl = w('lon'); vo = w('bo'); vc = w('cam'); mx, my = mui_dung(z, tau)
    if 0 <= vb < .4: xa = z.cho(z.M['bat'])[0] - 20; tia(L['tren'], t - vb, t, xa, Y0, 26, 3, 1., .36, -math.pi / 2); them(L, 'sau', bang([(xa + 26 * math.sin(u * 3), Y0 - 10 - 190 * u) for u in np.linspace(0, min(1, vb / .1), 16)], 8, 'set'), 1 - em((vb - .08) / .24), .5)
    if vh >= 0 and tau < z.M['bo']:      # sét đánh xuống mũi thương
        if vh < .5: im = cat_(net('set'), y1=int(240 * min(1, .3 + vh / .05))) if vh < .06 else [net('sett', 0), net('sett', 1)][int(vh / .07) % 2] if vh < .32 else net('sett', 2 + (vh - .32) / .06); q0 = 71 if im.width == 144 else 87; dat(L, 'nen', im, mx - 2 * q0, my + 14 - 2 * 240, .12 + .6 * math.exp(-vh / .1), 1.6)
        r = 9 * math.exp(-vh / .08); tia_mau(L['tren'], t - vh, t, mx, my, 40, 5, XANH, 1.3, .4); g = .5 + .5 * math.sin(t * 34)
        for j in range(3): hut(L['tren'], t, (vh + j * .11) % .33, x + 4, yh - 74, 10, 40 + j + int((vh + j * .11) / .33) * 7, .33, 90, XANH)
        q = nguoi(*z.bai[min(len(z.bai) - 1, int(np.searchsorted(z.S, tau, 'right')) - 1)][:2]); s_ = np.array(q)[..., 3] > 0; v_ = nd.binary_dilation(s_, np.ones((3, 3)), 2) & ~s_; e = np.zeros((*s_.shape, 3)); e[v_] = (60, 150, 250); L['sau'].append((e, x - 2 * FX, yh - 2 * FY, .55 + .35 * g, .9))
    if vo >= 0 and vc < 0: dat(L, 'nen', net('set'), mx - 2 * 71, my + 14 - 2 * 240, .35, 1.6); r = 6
    if vc >= 0 and vc < .75:
        xa = mui_(z, z.M['cam'] + .001)[0]; im = cot_('cots', [0, 2, 4, 6][int(vc / .06) % 4]) if vc < .52 else cot_('cott', min(4, 1 + int((vc - .52) / .05)))
        if vc < .1: a = np.array(im); yy, xx = np.mgrid[:240 + COT_CAO, :256]; yy = yy - COT_CAO; a[(yy > 196) & (np.hypot(xx - 128, (yy - 202) * 2.4) > 40 + 100 * vc / .1)] = 0; im = Image.fromarray(a)
        dat(L, 'nen', im, xa - 2 * 128, Y0 - 6 - 2 * (202 + COT_CAO), .16 + .8 * math.exp(-vc / .12), 1.7); r = 20 * math.exp(-vc / .16); tia_mau(L['tren'], t - vc, t, xa, Y0 - 12, 80, 14, XANH, 2.1, .6, -math.pi / 2); tia_mau(L['tren'], t - vc, t, xa, Y0 - 12, 40, 15, XANH, 1.6, .5)
    return r
def lua_tan(q):      # rồng hóa lại vòng lửa rồi mảnh dần
    q = round(q * 6) / 6
    if ('lt', q) not in _m: a = np.array(net('mo', 13 if q < .5 else 12)); e_ = nd.distance_transform_edt(a[..., 3] > 0); a[e_ <= q * e_.max()] = 0; _m[('lt', q)] = Image.fromarray(don_hat(a, 40))
    return _m[('lt', q)]
# ---------------------------------------------------------------- 5. Kim Long Phá Thiên: vung thương thắp vòng đuốc, lửa xoáy thành rồng quấn quanh, xông vào cùng đầu rồng
def hinh15(z, t, tau, w, x, yh, ox, oc, L):
    r = 0; x0 = z.cho(z.M['a1'])[0]; va = w('a1') + .02; vb = w('b0') + .06; vl = w('lao') + .07; vd = w('dung'); hx = x0 + (x - x0) * em((tau - z.M['c0']) / .5) if tau > z.M['c0'] else x0; bx, by = hx - 2 * 128, Y0 + 56 - 2 * 222
    def vong_(im, sang): dat(L, 'nen', cat_(im, y1=170), bx, by, sang, 1.5); dat(L, 'mat', cat_(im, y0=170), bx, by, sang, 1.5)      # nửa gần nằm trước chân anh
    if va >= 0 and vb < 0:      # thắp lần lượt mười hai đuốc theo vòng thương
        for j in range(12):
            g = math.pi + 2 * math.pi * j / 12; v = va - .034 * j
            if v < 0: continue
            im = net('duoc', lien(j, t, .05, 1, 8)); im = im.crop((16, 8, 48, 56)); im = cat_(im, y0=int(30 * (1 - v / .06))) if v < .06 else im; px, py = bx + 2 * (128 + 100 * math.cos(g)), by + 2 * (118 + 82 * math.sin(g)); dat(L, 'nen' if math.sin(g) < .5 else 'mat', im, px - 32, py - 50, .2 + .8 * math.exp(-v / .07), 1.6); tia(L['tren'], t - v, t, px, py - 14, 9, 60 + j, .5, .26, -math.pi / 2)
    vm = w('lao') + .34      # rồng bung mình: từ thế cuộn duỗi thẳng ra, lao cùng anh
    if vb >= 0 and vm < 0: k = vb / .046; im = net('rmo', 1 + k) if k < 19 else net('rong', lien(0, (vb - .874), .055, 0, 15)); vong_(im, .14); r = 3 if 6 < k < 19 else 1.5
    if vm >= 0 and vd < .42:
        mx, my = mui_dung(z, tau); lx, ly = mx - 2 * 236, Y0 - 2 * 152      # hình 256 x 160, chân anh ngang móng rồng
        if vm < .42: q = em(vm / .42) ** 1.5; k = int(vm / .03); im = net('rnoi', 1 + k) if k < 12 else net('rlao', k - 6); dat(L, 'nen', im, bx + (lx - bx) * q, by + (ly - 64 - by) * q, .16, 1.6)
        else: im = net('lao', lien(0, t, .045, 1, 12)) if vd < .08 else net('laoc', 1 + (vd - .08) / .042); dat(L, 'nen', im, lx, ly, .14, 1.6)
        r = max(r, 7 if vl > 0 else 3)
    if vd >= 0:
        mx, my = mui_dung(z, z.M['dung'] + .001); r = 20 * math.exp(-vd / .14)
        if vd < .55: im = toe('nov', (vd - .16) / .36, (32, 104), .3 + vd / .05); dat(L, 'nen', im, mx - 10 - 2 * 32 + 50 * em(vd / .5), my - 2 * 104, .15 + .6 * math.exp(-vd / .12), 1.7)
        tia_mau(L['tren'], t - vd, t, mx + 30, my, 90, 5, VANG + [(230, 70, 20)], 2.1, .7)
    return r


def _boc(f):
    def g(z, t, tau, w, x, yh, ox, oc, L): tia_lon(z, t, L); return f(z, t, tau, w, x, yh, ox, oc, L)
    return g
hinh11, hinh12, hinh13, hinh14, hinh15 = map(_boc, (hinh11, hinh12, hinh13, hinh14, hinh15))
for k_, v_ in dict(SK=SK, MOC=MOC, Bai=Bai, doi_thu=doi_thu, nguoi=nguoi, kiem=kiem, VN=VN, CLIP=CLIP, FX=FX, FY=FY, hinh11=hinh11, hinh12=hinh12, hinh13=hinh13, hinh14=hinh14, hinh15=hinh15, sao=sao, co=co, tia=tia).items(): setattr(nu, k_, v_)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = int(sys.argv[1]); s1 = so + 10; z = Bai(s1); n = int(z.het / DT); soi = len(sys.argv) > 2; I = (list(range(*[int(v) for v in sys.argv[2].split(':')])) if ':' in sys.argv[2] else [int(v) for v in sys.argv[2].split(',')]) if soi else range(n); print(so, n, 'khung', round(z.het, 2), 'giây;', {m: round(z.that(v) / DT) for m, v in z.M.items()})
    with ProcessPoolExecutor(int(os.environ.get('NHAN', 5))) as ex: A = list(ex.map(nu.khung, [(s1, min(v, n - 1)) for v in I], chunksize=2))
    if soi and len(I) <= 6: Z = Image.new('RGB', (2 * W_, -(-len(I) // 2) * H_)); [Z.paste(a, (j % 2 * W_, j // 2 * H_)) for j, a in enumerate(A)]; Z.save(sys.argv[3])
    elif soi:
        W = Image.new('RGB', (4 * 480, -(-len(I) // 4) * 252))
        for j, a in enumerate(A): W.paste(a.resize((480, 252), Image.LANCZOS), (j % 4 * 480, j // 4 * 252)); ImageDraw.Draw(W).text((j % 4 * 480 + 4, j // 4 * 252 + 4), str(I[j]), fill='red')
        W.save(sys.argv[3])
    else:
        rg = np.random.default_rng(1); q = np.concatenate([np.array(a).reshape(-1, 3)[rg.integers(W_ * H_, size=1800)] for a in A[::2]]); s = np.concatenate([(lambda v: v[v[:, 3] > 0][:, :3])(np.array(v).reshape(-1, 4)) for v in (nguoi('g1', 0), nguoi('g2', 10), nguoi('g3', 10), nguoi('n1', 10), _khung_dt('j1', 3, 'west')[0], _khung_dt('chay', 3, 'west')[0])]); s = s[rg.integers(len(s), size=70000)]
        bm = Image.fromarray(np.concatenate([q, s]).astype(np.uint8)[None]).quantize(255, kmeans=3); B_ = [a.quantize(palette=bm, dither=0) for a in A]
        for ten, ms in (('', 30), ('_cham', 80)): rn.luu((B_, f'gen_ai/tong_hop/giao_nam_b3_chieu{so}{ten}.gif', ms))
