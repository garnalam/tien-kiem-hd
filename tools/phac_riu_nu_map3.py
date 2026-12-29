"""Chiêu 3 rìu nữ "Lên Mây" bản mượt (24/12, user: "nhấp nháy quá, chả mượt gì cả, chau chuốt kĩ animation").
   Người: mỗi bên MỘT đoạn AI 40 khung chạy liền (rnu8/nguoi.py), không nhặt khung nhảy cóc, không lật bên. Hiệu ứng: nội suy giữa các khung, hiện/tan mờ dần, không chớp trắng, rung là sóng tắt dần. 50 khung/giây.
   python tools/phac_riu_nu_map3.py [khung,.. ảnh soi]"""
import os, sys; sys.path.insert(0, 'tools')
from PIL import ImageChops
from scipy.interpolate import PchipInterpolator
import phac_riu_nu_map as pm
from phac_riu_nu_map import *
from phac_riu_nu_map import _k, _bong, _nhuom, _khung_dt
D3 = .02; T1 = T2 = 3.3; C1, C2, C3, DAP = .58, .98, 1.36, 2.02; DAT = DAP + .28


def PC(x, y): f = PchipInterpolator(x, y); return lambda t: float(f(t))
def tron(t, a, b): x = float(np.clip((t - a) / (b - a), 0, 1)); return x * x * (3 - 2 * x)      # vào êm ra êm
def lich(L):      # [(bộ, khung, giây)] -> [(bắt đầu, bộ, khung)]
    o, s = [], 0
    for b, k, g in L: o.append((s, b, k)); s += g
    return o
def tai(L, t): return [(b, k) for s, b, k in L if t >= s - 1e-6][-1]
MA = 'm_leo/east_1'; MB = 'm_chot/east_1'; DA = 'd_do/east_2'; DB = 'd_roi/east_2'
NU = lich([('d_keo/east_1', 4 + i, .04) for i in range(9)] + [(MA, 2, .04), (MA, 3, .04), (MA, 4, .04), (MA, 5, .05), (MA, 6, .03), (MA, 7, .035), (MA, 8, .035), (MA, 9, .04), (MA, 10, .045), (MA, 11, .045), (MA, 12, .045), (MA, 13, .045), (MA, 14, .045), (MA, 15, .03), (MA, 16, .035), (MA, 17, .035)]
          + [(MA, k, .04) for k in range(18, 24)] + [(MA, 24, .03), (MA, 25, .035), (MA, 26, .035), (MA, 27, .04), (MA, 28, .045), (MA, 29, .045), (MA, 30, .045)] + [(MB, k, .042) for k in (7, 8, 9, 10, 11, 12, 13, 14, 15, 16)] + [(MB, 17, .05), (MB, 18, .06), (MB, 19, .06), (MB, 20, .06)] + [(MB, k, .05) for k in range(21, 40)])
CH = [s for s, b, k in NU if (b, k) == (MB, 17)][0]; DAP = round(CH + .03, 3); DAT = DAP + .28; C1 = [s for s, b, k in NU if (b, k) == (MA, 7)][0]; C2 = [s for s, b, k in NU if (b, k) == (MA, 16)][0]; C3 = [s for s, b, k in NU if (b, k) == (MA, 25)][0]
def _ma(L, t0): return [(s + t0, b, k) for s, b, k in lich(L)]
DICH = _ma([(DA, 1, C1 - .44), (DA, 2, .05), (DA, 3, .06)], .36)[:0] + [(0, 'chay', 0)] + _ma([(DA, 2, .05), (DA, 3, .05), (DA, 4, .05)], C1 - .21) + _ma([(DA, 5, .05), (DA, 6, .05), (DA, 7, .05), (DA, 8, .05), (DA, 9, .06), (DA, 10, .06)], C1 - .06) \
    + _ma([(DA, k, .042) for k in range(11, 18)], C2 - .03) + _ma([(DA, 18, .04)] + [(DA, k, .075) for k in range(19, 27)], C3 - .03) + _ma([(DB, k, .034) for k in range(3, 10)] + [(DB, k, .05) for k in range(10, 41)], DAP)


def tach(ten, k):      # tách người và vệt chém AI vẽ; vệt: nhuộm vàng đồng, mép ngoài đậm, phía trong trong dần cho mảnh
    if ('t', ten, k) in _k: return _k[('t', ten, k)]
    a = np.array(anh(f'{N}{ten}/{k:02d}.png')); c = a[..., :3].astype(float); mx, mn, L = c.max(-1), c.min(-1), c.mean(-1); hong = (a[..., 3] > 0) & (mx - mn < 64) & (L > 62); dt = ten[0] == 'd' and ten[:3] != 'd_k'
    I, m = nd.label(hong); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; v = z[I] > (330 if dt else 420); vet = None; Y_, X_ = np.mgrid[:a.shape[0], :a.shape[1]]
    if ten == DA and k in (13, 18): v[:] = False      # vệt dính liền lưỡi đao: để nguyên
    if ten == DA and k == 11: v &= ~((X_ > 148) & (Y_ > 183))      # giữ lưỡi đao
    if ten == MA and k == 15: v &= ~((X_ < 124) & (Y_ > 148))      # giữ khuôn mặt
    if v.any() and not dt:      # giữ lưỡi rìu: vùng lồi bao quanh đầu rìu vàng và viền đen của lưỡi
        va_ = (a[..., 3] > 0) & (c[..., 0] > 190) & (c[..., 1] > 130) & (c[..., 2] < 110); I3, m3 = nd.label(nd.binary_dilation(va_, np.ones((3, 3)), 2)); z3 = np.bincount(I3[va_], minlength=m3 + 1); z3[0] = 0; tam = [np.argwhere((I3 == i) & va_).mean(0) for i in np.argsort(z3)[::-1][:3] if z3[i] > 40]
        if tam:
            than = np.argwhere((a[..., 3] > 0) & (mx - mn > 70) & (c[..., 0] < 180)).mean(0); hy, hx = max(tam, key=lambda q: np.hypot(*(q - than))); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; gan = np.hypot(yy - hy, xx - hx) < 27; D_ = np.argwhere(gan & (a[..., 3] > 0) & ((L < 48) | va_))
            from scipy.spatial import Delaunay
            trong = (Delaunay(D_).find_simplex(np.c_[yy.ravel(), xx.ravel()]) >= 0).reshape(yy.shape); v &= ~trong
    if v.any() and not dt:      # dải trong đỏ sẫm dính liền vệt chém
        if not tam: trong = np.zeros(v.shape, bool)
        sam = ~trong & nd.binary_opening((a[..., 3] > 0) & (mx - mn < 70) & (L > 40) & (c[..., 0] > c[..., 1] + 24) & (np.abs(c[..., 1] - c[..., 2]) < 14), np.ones((3, 3))) & ~v; I2, m2 = nd.label(sam); cham = np.unique(I2[nd.binary_dilation(v, np.ones((3, 3)), 2) & (I2 > 0)]); z2 = np.bincount(I2.ravel(), minlength=m2 + 1); v = v | np.isin(I2, [i for i in cham if z2[i] > 60])
    if v.any():
        vien = (a[..., 3] > 0) & (L < 75) & nd.binary_dilation(v, np.ones((3, 3)), 2) & nd.binary_dilation(a[..., 3] == 0, np.ones((3, 3)), 1) & (mx < 90) & ~(trong if not dt and tam else np.zeros(v.shape, bool))
        x = np.interp(L, [80, 130, 185, 245], [0, .33, .66, 1.]); do, va, ng = (np.array((196, 40, 22)), np.array((255, 128, 40)), np.array((255, 226, 170))) if dt else (np.array((196, 62, 26)), np.array((255, 190, 62)), np.array((255, 250, 222)))
        q = x[..., None]; mau = np.where(q < .5, do * (1 - 2 * q) + va * 2 * q, va * (2 - 2 * q) + ng * (2 * q - 1)); b = np.zeros(a.shape, 'uint8'); b[v, :3] = mau[v].astype('uint8'); b[..., 3] = (v * np.interp(x, [0, .33, .66, 1], [0, 46, 150, 245])).astype('uint8'); al = nd.gaussian_filter(b[..., 3].astype(float), .6); b[..., 3] = np.where(v, al, 0).astype('uint8'); vet = Image.fromarray(b); a[v | vien] = 0
    I, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); z = np.bincount(I.ravel(), minlength=m + 1); z[0] = 0; giu = z[I] > (60 if ten[:5] == 'd_roi' else z.max() * .5); a[~giu] = 0
    if ten == DB and k >= 3:      # đao rơi khỏi tay: cho rơi sát người, nằm sau lưng, khỏi chắn chân cô
        nguoi_ = I == z.argmax(); vk = a.copy(); vk[nguoi_] = 0; a[~nguoi_] = 0; d = int(round(50 * tron(k, 2, 11))); o = np.zeros_like(a); o[:, :256 - d] = vk[:, d:]; a = np.array(Image.alpha_composite(Image.fromarray(o), Image.fromarray(a)))
    if ten == MA and k == 15:      # búi tóc bị vệt chém AI đè mất: lấy của khung 16
        s = np.array(tach(MA, 16)[0]); s = np.roll(s, (-2, -3), (0, 1)); o = (a[..., 3] == 0) & (X_ > 94) & (X_ < 121) & (Y_ < 158); a[o] = s[o]
    if ten == MB and 17 <= k <= 20:      # bụi AI vẽ quanh lưỡi rìu: thay cả đầu rìu bằng đầu rìu sạch của khung 21 (cùng thế quỳ), bỏ cục bụi dưới chân
        s = np.array(anh(f'{N}{ten}/21.png')); g_ = lambda q: np.argwhere((q[..., 3] > 0) & (q[..., 0] > 190) & (q[..., 1] > 130) & (q[..., 2] < 110) & (X_ > 138) & (X_ < 170) & (Y_ > 160)).mean(0); dy, dx = np.round(g_(a) - g_(s)).astype(int); s = np.roll(s, (dy, dx), (0, 1)); a[:, 124:] = s[:, 124:]
        q = a.astype(int); a[(Y_ > 192) & (X_ > 106) & (X_ < 124) & (q[..., 0] > 205) & (q[..., 2] > 130)] = 0
    _k[('t', ten, k)] = (Image.fromarray(a), vet); return _k[('t', ten, k)]
def ve_ng(P, ten, k, x, y, lat=0, am_=0., mau=VANG):
    a, _ = tach(ten, k); q = 105 if lat else 104; a = ImageOps.mirror(a) if lat else a; q = a.width - q if lat else q; dan(P, _nhuom(a, mau, am_) if am_ > .02 else a, round(x) - 2 * q, round(y) - 416)
def ve_vet(P, L, t, X_, Z_, lat=0, dai=.24, mo=1.):      # vệt ở lại đúng chỗ đã chém rồi mờ dần
    for s, b, k in L:
        if 0 <= t - s < dai and b not in ('chay', 'd_keo/east_1') and tach(b, k)[1] is not None and k not in (9, 18 if b == MA else 99, 27, 18 if b == MB else 99, 13):
            v = tach(b, k)[1]; v = ImageOps.mirror(v) if lat else v; q = v.width - 105 if lat else 104; m = mo * (1 - tron(t - s, .03, dai)); quang(P, v, round(X_(s)) - 2 * q + v.width, round(GY - Z_(s)) - 416 + v.height, .5 * m, 5); dan(P, v, round(X_(s)) - 2 * q, round(GY - Z_(s)) - 416, m)
def quang(P, a, x, y, mo, r=7):      # quầng sáng mềm: chính hình đó làm nhòe, đặt dưới; x, y = giữa
    if mo < .02: return
    bb = a.getbbox()
    if bb is None: return
    c = a.crop(bb); w = Image.new('RGBA', (c.width + 6 * r, c.height + 6 * r)); w.paste(c, (3 * r, 3 * r)); q = np.array(w).astype(float); al = q[..., 3:] / 255; rgb = np.dstack([nd.gaussian_filter(q[..., i] * al[..., 0], r) for i in range(3)]); al = nd.gaussian_filter(al[..., 0], r); o = np.dstack([rgb / np.maximum(al[..., None], 1e-3), np.clip(al * 1.5, 0, 1) * 255 * mo]).clip(0, 255).astype('uint8'); o = Image.fromarray(o).resize((2 * w.width, 2 * w.height), Image.BILINEAR)
    x0, y0 = round(x - a.width + 2 * (bb[0] - 3 * r)), round(y - a.height + 2 * (bb[1] - 3 * r)); u = Image.new('RGBA', P.size); u.paste(o, (x0, y0)); P.alpha_composite(u)
def noi(ten, k):      # khung lẻ: hòa hai khung AI liền nhau
    hu8(ten, 0); L = _k[('h8', ten)]; k = np.clip(k, 0, len(L) - 1); i = int(k); g = round((k - i) * 8) / 8
    if g == 0 or i + 1 >= len(L): return L[i]
    if (ten, i, g) not in _k:
        A, B = np.array(L[i]).astype(float), np.array(L[i + 1]).astype(float); al = A[..., 3:] * (1 - g) + B[..., 3:] * g; rgb = (A[..., :3] * A[..., 3:] * (1 - g) + B[..., :3] * B[..., 3:] * g) / np.maximum(al, 1e-3); _k[(ten, i, g)] = Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype('uint8'))
    return _k[(ten, i, g)]
def may3(P, w, x, y, lat=0, song_=.5, mo=1.):      # mây: sợi vàng cuộn tụ lại .2 s, trôi nhẹ, bung thành sợi .42 s
    if not 0 <= w < song_ + .42: return
    a = noi('bac', 6.5 * (1 - tron(w, 0, .2)) if w < .2 else 0 if w < song_ else 7 * (w - song_) / .42); a = ImageOps.mirror(a) if lat else a; m = mo * tron(w, 0, .08) * (1 - tron(w, song_ + .28, song_ + .42)); giua(P, a, round(x), round(y + 3 * np.sin(5 * w + lat)), m)
def lua3(P, ten, w, x, y, dai, mo=1., k1=None):      # nổ/sóng: chạy khung đều, hòa giữa khung, vào ra mờ dần
    if not 0 <= w < dai: return
    n = len(_k.get(('h8', ten)) or [hu8(ten, 0)] and _k[('h8', ten)]); a = noi(ten, (k1 or n - 1) * (w / dai) ** .85)
    if ten in ('nol', 'song'):      # mép khung mờ dần, không lộ cạnh vuông
        if ('mep', a.size) not in _k: yy, xx = np.mgrid[:a.height, :a.width]; _k[('mep', a.size)] = Image.fromarray((255 * np.clip(np.minimum(np.minimum(xx, a.width - 1 - xx) / 20, np.minimum(yy, a.height - 1 - yy) / 9), 0, 1)).astype('uint8'))
        a = a.copy(); a.putalpha(ImageChops.multiply(a.split()[3], _k[('mep', a.size)]))
    m = mo * tron(w, -.02, .04) * (1 - tron(w, dai * .6, dai)); quang(P, a, round(x), round(y), .55 * m, 6); giua(P, a, round(x), round(y), m)
def cong3(P, t, vao, mo_, dong_, x, day=GY - 142):      # cổng trời: dâng lên, cửa mở qua ba nấc hòa vào nhau, tia sáng thở chậm, rồi tan dần lên trên
    if not vao <= t < dong_ + .6: return
    if 'goc' not in _k:
        c = lambda k: np.array(hu8('mon', k).crop((24, 24, 168, 168))).astype(float); _k['goc'] = [c(0), c(1), c(2)]; ti = []
        for k in (6, 9, 12, 15): b = c(k); d = (np.abs(b[..., :3] - _k['goc'][2][..., :3]).sum(-1) > 70) & (b[..., 0] > 200) & (b[..., 3] > 0); b[~d] = 0; yy, xx = np.mgrid[:144, :144]; b[..., 3] *= np.clip((78 - np.hypot(xx - 71.5, (yy - 88) * .95)) / 26, 0, 1); ti.append(Image.fromarray(b.astype('uint8')))
        _k['tia'] = ti; yy, xx = np.mgrid[:144, :144]; _k['bien'] = np.clip(np.minimum(xx, 143 - xx) / 14, 0, 1)
    o = 2 * tron(t, mo_, mo_ + .34) * (1 - tron(t, dong_ - .16, dong_ + .22)); i = min(1, int(o)); g = o - i; q = _k['goc'][i] * (1 - g) + _k['goc'][i + 1] * g; hien, tan = tron(t, vao, vao + .34), tron(t, dong_, dong_ + .58); yy = np.mgrid[:144, :144][0]; k = 1 - yy / 144
    m = np.clip((hien * 1.45 - k) * 3, 0, 1) * np.clip((1.35 - tan * 1.7 - yy / 144 * .35) * 2.4, 0, 1) * _k['bien']; am_ = np.clip(.8 * (1 - hien) + .6 * tan, 0, 1); q = q.copy(); q[..., :3] = q[..., :3] * (1 - am_) + np.array([255, 236, 176]) * am_; q[..., 3] *= m; dy = 14 * (1 - hien) - 22 * tan; a = Image.fromarray(q.clip(0, 255).astype('uint8')); quang(P, a, x, day - 144 + dy, .35 * (1 - tan) * hien, 9); giua(P, a, x, day - 144 + dy)
    s = tron(t, mo_ + .16, mo_ + .5) * (1 - tron(t, dong_ - .1, dong_ + .35))
    if s > .02: p = (t - mo_) / .3; i = int(p) % 4; g = tron(p % 1, 0, 1); quang(P, _k['tia'][i], x, day - 144 + dy, .7 * s, 5); giua(P, _k['tia'][i], x, day - 144 + dy, .8 * s * (1 - g)); giua(P, _k['tia'][(i + 1) % 4], x, day - 144 + dy, .8 * s * g)
def cot3(P, w, x, tren, dai=.62):      # cột sáng: MỘT tấm vân sáng trôi đều xuống, vào ra bằng bề ngang và độ mờ
    if not 0 <= w < dai: return
    if 'cot' not in _k: a = np.array(_nhuom(hu8('cot', 0), (255, 234, 160), .5))[40:200, 84:168]; _k['cot'] = np.vstack([a, a[::-1]])
    h_ = (GY + 6 - tren) // 2; A = np.roll(_k['cot'], int(w * 420), 0)[:h_].astype(float); y, x_ = np.mgrid[:h_, :84]; k = y / h_; r = (6 + 30 * tron(w, 0, .14)) * (1 - .75 * tron(w, .3, dai)); m = np.clip((r - np.abs(x_ - 42)) / 9, 0, 1) * np.clip((tron(w, 0, .13) * 1.3 - k) * 5, 0, 1) * np.clip(k * 7, 0, 1) * (1 - tron(w, .36, dai)); A[..., 3] *= m; a = Image.fromarray(A.astype('uint8')); quang(P, a, x, tren + h_, .8, 7); dan(P, a, round(x) - 84, tren)


ZN = PC([0, C1 - .06, C1 + .2, C2 - .04, C2 + .22, C3 - .05, C3 + .24, DAP - .12, DAP, DAP + .06, DAT + .04, 9], [0, 0, 104, 92, 196, 184, 288, 296, 290, 276, 0, 0]); ZD = PC([0, C1 - .02, C1 + .24, C2, C2 + .26, C3, C3 + .28, DAP - .06, DAP + .03, DAT, 9], [0, 0, 98, 90, 188, 180, 276, 282, 268, 0, 0])
XN = PC([0, .36, C1, C2, C3, DAP - .3, DAP, DAT, 9], [404, 540, 566, 556, 566, 548, 580, 592, 592]); XD = PC([0, .38, C1, C1 + .2, C2, C2 + .2, C3, C3 + .25, DAP, DAT, DAT + .4, 9], [872, 742, 720, 734, 712, 728, 716, 734, 722, 746, 776, 776])
BUOC = [(C1 + .02, 8), (C2 - .03, 92), (C3 - .03, 184), (C3 + .3, 292)]
def rung3(t): w = t - DAT; return (0, 0) if w < 0 else (4 * np.sin(w * 46) * np.exp(-w / .13), 6 * np.sin(w * 52 + .6) * np.exp(-w / .13))
def chung(P, t, xb):      # mây dưới chân cô, sao chạm lưỡi, chạm đất
    for i, (s, z) in enumerate(BUOC): may3(P, t - s, XN(s) - 4, GY - z + 6, i % 2, .5 if i < 3 else DAP - s - .02)
def pvp3(P, t):
    zn, zd, xn, xd = ZN(t), ZD(t), XN(t), XD(t); bong_dat(P, xn, zn); bong_dat(P, xd, zd); cot3(P, t - DAP - .05, GX + 60, GY - 262); chung(P, t, 0)
    for i, (s, z) in enumerate(BUOC): may3(P, t - s - .02, XD(s) + 6, GY - z + 6, 1 - i % 2, .5 if i < 3 else DAP - s - .02)
    ve_vet(P, NU, t, XN, ZN); ve_vet(P, DICH, t, XD, ZD, 1, .2, .85); b, k = tai(DICH, t); nong = .45 * np.exp(-(t - DAP) / .1) if t >= DAP else 0
    if b == 'chay': a, q = _khung_dt('chay', int(t * 24), 'west'); dan(P, a, round(xd) - 2 * q[0], GY - 2 * q[1])
    else: ve_ng(P, b, k, xd, GY - zd, 1, nong, (255, 240, 200))
    b, k = tai(NU, t); ve_ng(P, b, k, xn, GY - zn)
    for s, z, m in ((C1, 78, .75), (C2, 84, .75), (C3, 84, .75)): lua3(P, 'no', t - s, (XN(s) + XD(s)) / 2 + 14, GY - ZN(s) - z, .3, m, 4.5)
    lua3(P, 'song', t - DAT + .02, GX + 70, GY - 26, .74); lua3(P, 'nol', t - DAT, GX + 76, GY - 88, .5, .95)


QX3 = [66, 132, 204]
def pve3(P, t):
    dx = -22; xn = XN(t) + dx; zn = ZN(t); bong_dat(P, xn, zn); XQ = []; H = (C1, C2, C3, DAP)
    for j in range(3): x = GX - 40 + QX3[j] + (1 - tron(t, 0, C1 - .06)) * (100 + 30 * j) + 8 * np.sin(3 * t + j) + 18 * (j - .6) * tron(t, DAT, DAT + .3); z = float(ZD(t - .03 * j)) * (.8 + .1 * j) if t < DAP else float(ZD(t - .02 * j)) * (.8 + .1 * j); XQ.append((x, z)); bong_dat(P, x, z, .9)
    cot3(P, t - DAP - .05, GX + 60, GY - 262); chung(P, t, 0); ve_vet(P, NU, t, lambda s: XN(s) + dx, ZN)
    for j, (x, z) in enumerate(XQ):
        may3(P, t - C1 - .05 - .03 * j, x, GY - z + 14, j % 2, DAP + .02 - C1); u = min([t - h - .03 * j for h in H if t >= h + .03 * j] or [9]); g2 = t - DAT - .02 * j; pu = 6 + min(3, int(g2 / .08)) if g2 > 0 else (2 + min(2, int(u / .09))) if u < .27 or t > DAP else None
        a = quai(j, int(t * 9 + j) % 4 if pu is None else pu, pu is not None); q = .25 * np.exp(-u / .1); a = _nhuom(a, (255, 238, 196), q) if q > .03 else a; dan(P, a, round(x) - 96, round(GY - z) - 130)
    b, k = tai(NU, t); ve_ng(P, b, k, xn, GY - zn)
    for s, z in ((C1, 60), (C2, 70), (C3, 74)): lua3(P, 'no', t - s - .02, GX + 74, GY - ZN(s) - z, .3, .7, 4.5)
    lua3(P, 'song', t - DAT + .02, GX + 70, GY - 26, .74); lua3(P, 'nol', t - DAT, GX + 70, GY - 88, .5, .95)


def khung3(k):
    t = k * D3; hai = t >= T1; u = t - T1 if hai else t; m = nen_map(); P = m.copy(); tt = min(u, T1 - .02)
    cong3(P, tt, C3 - .08, C3 + .24, DAT + .2, GX + 50); v = u if hai else t
    a, b = (425 + 66 * v, 856 - 66 * v) if not hai else (392 + 40 * v, 880 - 40 * v); khach(P, 'moc_gay_nam', 5, int(t * 12), round(a), 430, 1); khach(P, 'tho_dan_nu', 5, int(t * 12), round(b), 470)
    (pve3 if hai else pvp3)(P, tt); khach(P, 'thuy_truong_nu', 2, int(t * 8), 972, 572); dx, dy = (round(q) for q in rung3(tt))
    if dx or dy: P = Image.fromarray(np.pad(np.array(P), ((12, 12), (12, 12), (0, 0)), mode='edge')[12 - dy:732 - dy, 12 - dx:1292 - dx])
    for q in HUD: P.paste(m.crop(q), q[:2])
    P = P.convert('RGB'); ImageDraw.Draw(P).text((400, 18), 'Đánh quái' if hai else 'Đánh người', font=F1, fill=(255, 224, 130), stroke_width=3, stroke_fill=(20, 12, 10)); return P
BM3 = 'gen_ai/ket_qua/tho/rnu8/bang_mau.png'
def khung3q(k): return khung3(k).quantize(palette=_k.setdefault('bm3', Image.open(BM3)) if 'bm3' not in _k else _k['bm3'], dither=0)


def luu_bang(V):      # 219 màu của cảnh + 36 màu riêng của quái (con tím bị xám khi để tự chọn màu)
    q = V.quantize(219, method=0, dither=0).getpalette()[:657]; H = []
    for j in range(3): a = np.array(quai(j, 0, False).convert('RGBA')); H.append(a[a[..., 3] > 200][:, :3])
    for h in H: q += Image.fromarray(h[None]).quantize(12, method=0, dither=0).getpalette()[:36]
    b = Image.new('P', (8, 8)); b.putpalette((q + [0] * 768)[:768]); b.save(BM3)


if __name__ == '__main__':
    n = int((T1 + T2) / D3); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else list(range(n))
    with ProcessPoolExecutor(6 if soi else 11) as ex:
        if not soi: M = list(ex.map(khung3, [35, 52, 72, 88, 104, 114, 118, 135, 196, 206, 215, 232, 250, 270])); V = Image.new('RGB', (1280, 720 * len(M))); [V.paste(a if j % 2 else a.crop((420, 60, 860, 600)).resize((1280, 720), 0), (0, 720 * j)) for j, a in enumerate(M)]; luu_bang(V)
        L = list(ex.map(khung3 if soi else khung3q, I, chunksize=1 if soi else 4))
    if soi:
        V = Image.new('RGB', (4 * 480, -(-len(L) // 4) * 440))
        for j, a in enumerate(L): V.paste(a.crop((400, 40, 880, 640)).resize((352, 440), Image.LANCZOS), (j % 4 * 480, j // 4 * 440)); ImageDraw.Draw(V).text((j % 4 * 480 + 358, j // 4 * 440 + 6), str(I[j]), font=F2, fill='yellow')
        V.save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_map3{e}.gif', ms) for e, ms in (('', 20), ('_cham', 60))]))
