"""Ảnh động chiêu đao nữ (Đan Hà, Hỏa), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_dao_nu.py 1 [soi khung,khung... ảnh soi]
Dùng chung máy dựng với đao nam (gif_chieu_dao_nam.py). Hiệu ứng từ gen_ai/ket_qua/hoa/<bộ>/ (PixelLab), ở đây chỉ co giãn, lật, xoay, uốn, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
import gif_chieu_dao_nam as dn
from gif_chieu_dao_nam import hu, quai, nam, dai_lua, _tan, doc, dan, giua, co, em, day, F, DT, NG, SA, HU, HG, CH, TAU, K1
DT = .02; B = {}; RUNG = {}; GAME = False; XUAT = {}; _m = {}      # GAME: đang ghi hình cho game (tools/ghep_dao_nu.py); nd trong các lambda = hình neo ở chỗ cô đi được nd m, không có nd = theo người
tr15 = lambda g: round(g / 15) * 15 if GAME else g      # game: góc xoay, cỡ chia nấc để các mảnh nhỏ dùng lại được hình
nac = lambda z: round(z * 20) / 20 if GAME else z


def ng(cx, cy, cao=0.): XUAT['ng'](cx, cy, cao)      # game: chỉ ghi chỗ đứng của cô


def anh(p):
    if p not in _m: _m[p] = Image.open(K1 + p).convert('RGBA')
    return _m[p]


def mui(a):      # mũi đao trong một khung: điểm màu lưỡi đao xa thân nhất
    b = np.array(a).astype(int); r, g, bl, al = [b[..., i] for i in range(4)]; m = (al > 200) & (r > 215) & (g > 55) & (g < 150) & (bl < 120) & (r - g > 80); y, x = np.nonzero(m)
    if len(x) < 6: return None
    n = np.array([m[max(0, j - 2):j + 3, max(0, i - 2):i + 3].sum() for j, i in zip(y, x)]); d = np.hypot(x - 88, y - 112) * (n >= 5); k = d.argmax(); return (2 * (x[k] - CH[0]), 2 * (y[k] - CH[1])) if d[k] > 20 else None


def duong_mui(h):      # đường mũi đao theo giờ: (giờ, x, y so với chân)
    if ('mui', h) not in _m:
        f, gg, s0 = B[h]; L = [(s0[i] + gg[i] / 2, mui(a)) for i, a in enumerate(f)]; L = [(t, *q) for t, q in L if q]; _m[('mui', h)] = np.array(L, float).T
    return _m[('mui', h)]


_rn = np.random.default_rng(7).random((400, 500))


def hoa(ten, tam, v, rong=.28, dai=1.25, ru=52):      # hoa sắt: tia dài dần ra từ tâm, rủ xuống, tắt dần từ trong ra ngoài, đầu tia lấp lánh. v giây từ lúc nở
    if v < 0 or v > dai: return None
    A = np.array(anh(ten)); H_, W_ = A.shape[:2]; y, x = np.mgrid[:H_, :W_]; R = np.hypot(x - tam[0], y - tam[1]); Rm = 190. if W_ > 300 else 150. if W_ > 200 else 58.
    p = max(0, (v - rong * .8) / (dai - rong * .8)); D = ru * p ** 1.6 * (R / Rm) ** 1.2; ys = np.round(y - D).astype(int); ok = (ys >= 0) & (ys < H_); o = A[np.clip(ys, 0, H_ - 1), x] * ok[..., None]; r = np.hypot(x - tam[0], y - D - tam[1])
    ngoai = Rm * 1.25 * (1 - (1 - min(1, v / rong)) ** 2.4) + Rm * .06; trong = Rm * 1.5 * max(0, (v - rong * 1.3) / (dai - rong * 1.3)) ** 1.35; n = _rn[:H_, :W_]
    al = np.where(r < ngoai, 1., 0)
    if trong > 3: al *= np.where(n < np.clip((r - trong + Rm * .5) / (Rm * .7), 0, 1) * 1.2, 1., 0)      # tắt lốm đốm, không mờ đục
    al *= np.where((np.roll(n, int(v * 40) * 17, 1) < .28 * em(v / rong)) & (r > Rm * .45), 0, 1)
    if W_ > 200: e = np.minimum(H_ - 1 - y, y * 2.2 + 8); al *= np.where(np.roll(n[0] if n.ndim == 1 else n, 31, 0)[(y // 6) % H_, x] < np.clip(e / (H_ * .24), 0, 1) * 1.1, 1, 0)      # đầu tia dài ngắn khác nhau, không dừng thẳng hàng
    c = o.astype(float); c[..., 1] *= 1 - .28 * p; c[..., 2] *= 1 - .6 * p; c[..., 3] = (o[..., 3] > 90) * 255 * al; return Image.fromarray(c.astype(np.uint8))


def mua(v, rong, cao, z, toc, hat, mo):      # mưa sắt: ảnh mưa cuộn xuống, mờ dần ở trên và hai bên. Trả ảnh nửa cỡ rong x cao
    a = co(anh('hoa_sat/p_mua_2_0.png').crop((30, 4, 230, 190)), z); A = np.array(a); H_, W_ = A.shape[:2]; y, x = np.mgrid[:cao, :rong]; o = A[(y - int(v * toc) + hat * 37) % H_, (x + hat * 53 + (y - int(v * toc)) // H_ * 61) % W_]
    u = np.abs(x - rong / 2) / (rong / 2); k = np.clip((1 - u ** 1.5) * 1.15, 0, 1) * np.clip((y / cao - .3 * u ** 2) / .6, 0, 1) * np.clip((cao * (1 - .16 * u * u * 2) - y) / 5, 0, 1); n = _rn[(y - int(v * toc)) % 400, x % 500]; o = o.copy(); o[..., 3] = np.where((o[..., 3] > 90) & (n < k * mo), 255, 0); return Image.fromarray(o)


def dong_sat(size, Q, sau, t, z, mo=1.):      # dòng sắt nung uốn theo đường mũi đao, hai đầu vuốt nhọn. Trả [lớp xa, lớp gần]
    a = np.array(hu('dai', 'hoa_sat')[1 + int(t * 16) % 8]); hc = np.nonzero(a[..., 3].any(1))[0]; a = a[hc[0]:hc[-1] + 1, 4:222]; Q = np.array(Q) / 2; d = np.hypot(*np.diff(Q, axis=0).T); s = np.concatenate([[0], np.cumsum(d)]); L = s[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 6: return [Image.fromarray(x) for x in o]
    ss = np.arange(0, L, .4); X = np.interp(ss, s, Q[:, 0]); Y = np.interp(ss, s, Q[:, 1]); g_ = np.interp(ss, s, np.array(sau, float)) > .5; tx, ty = np.gradient(X), np.gradient(Y); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n
    zz = z * min(1, .3 + L / 80) * np.sqrt(np.clip((L - ss) / min(26, L * .4), 0, 1)); hh = a.shape[0] / 2; u = np.clip((ss / L * a.shape[1]).astype(int), 0, a.shape[1] - 1)
    for w in np.arange(-hh, hh, .35):
        px, py = np.round(X + nx * w * zz).astype(int), np.round(Y + ny * w * zz).astype(int); c = a[min(a.shape[0] - 1, int(w + hh)), u]; ok = (c[:, 3] > 120) & (zz > .05) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], ok & g_), (o[1], ok & ~g_)): x[py[mk], px[mk]] = c[mk]
    for x in o: x[..., 3] = (x[..., 3] * mo).astype(np.uint8)
    return [Image.fromarray(x) for x in o]


def luoi_chem(size, tam, rx, ry, goc, dai, chieu, day_, v=0., bang='hoa_sat/p_luoi_1_0.png'):      # lưỡi chém to: dải 'luoi' uốn thành hình lưỡi liềm. tam: tâm cung (điểm màn); goc: góc đầu lưỡi (độ, y xuống); dai: độ dài cung; chieu: 1 xuôi kim đồng hồ; v 0..1 tàn dần. Trả [lớp xa, lớp gần]
    T = np.array(anh(bang)); hc = np.nonzero(T[..., 3].any(1))[0]; T = T[hc[0]:hc[-1] + 1, 2:226]; y, x = np.mgrid[:size[1] // 2, :size[0] // 2]; X_ = (x - tam[0] / 2) / (rx / 2); Y_ = (y - tam[1] / 2) / (ry / 2); ro = np.hypot(X_, Y_)
    o = np.zeros((*y.shape, 4), np.uint8); lech = ((goc - np.degrees(np.arctan2(Y_, X_))) * chieu) % 360; u = 1 - lech / max(dai, 1); pr = np.clip(u, 0, 1) ** .55 * np.clip((1 - u) / .3, 0, 1) ** .75 * 1.12 * day_ * (1 - .6 * v); w = (1 - ro) / np.maximum(pr, 1e-3)
    ok = (u > 0) & (u < 1) & (w >= 0) & (w < 1); ok &= _rn[y % 400 // 2, x % 500 // 2] > v * 1.05 - .25 * u
    o[ok] = T[(w[ok] * (T.shape[0] - 1)).astype(int), (u[ok] * (T.shape[1] - 1)).astype(int)]; o[..., 3] = np.where(o[..., 3] > 110, 255, 0); a, b = o.copy(), o.copy(); a[Y_ >= 0] = 0; b[Y_ < 0] = 0; return [Image.fromarray(a), Image.fromarray(b)]


def tia(v, goc, z):      # tia sắt tóe theo hướng chém: phóng ra rồi đứt dần từ gốc. Trả (ảnh, lệch tâm)
    a = np.array(anh('hoa_sat/p_tia_2_0.png')); H_, W_ = a.shape[:2]; y, x = np.mgrid[:H_, :W_]; k = (x - 20) / 160; n = _rn[:H_, :W_]; a[(k > v / .05 + .15) | (n + k * .9 < (v - .06) / .12 * 1.9), 3] = 0
    P_ = Image.new('RGBA', (2 * W_, 2 * W_)); P_.paste(Image.fromarray(a), (W_ - 20, W_ - H_ // 2)); return co(P_.rotate(-goc, resample=0), z)


def trang(c, k):      # chớp trắng khi trúng đòn
    b = np.array(c).astype(float); b[..., :3] += (np.array([255, 244, 214]) - b[..., :3]) * k; return Image.fromarray(b.astype(np.uint8))


def toi(rx, ry, mo):      # nền tối dịu dưới vòm hoa cho tia lửa nổi lên
    y, x = np.mgrid[-ry:ry, -rx:rx]; k = np.clip(1 - np.hypot(x / rx, y / ry), 0, 1); o = np.zeros((2 * ry, 2 * rx, 4), np.uint8); o[..., :3] = (14, 10, 22); o[..., 3] = (255 * mo * np.clip(k * 1.7, 0, 1)).astype(np.uint8); return Image.fromarray(o)


# chiêu 1 Hoa Sắt (duyệt phác B 20/12): mốc khung xem BO['kn1_hoa_sat'] trong tools/chieu_dao_nu.py
M1 = dict(ray=7, hat=12, no=20, da=26, bo=28, giu1=33, len=37, giu2=42, ha=46, xoay=51, dung=83, chui=87, hat2=94, no2=98, thu=107, lang=113, ve=121)
QUAI1 = {'east': [(0, 3.9, 1.3), (1, 4.5, -1.7), (2, 5.5, 1.9), (0, 6.2, -1.5), (1, 7.4, .8)], 'doc': [(0, 3.7, 1.5), (1, 4.4, -1.6), (2, 5.4, 1.9), (0, 6.2, -1.5), (1, 7.2, .9)]}
# cung chém: (tâm x, y so với chân, rx, ry, góc đầu, góc cuối), độ, y xuống
CUNG = {'bo': {'east': (16, -70, 158, 150, -150, 52), 'south': (4, -72, 140, 142, -100, 122), 'north': (0, -88, 146, 104, 14, -186)},
        'len': {'east': (16, -70, 160, 154, 62, -128), 'south': (4, -72, 142, 146, 128, -92), 'north': (0, -88, 148, 108, -190, 14)}}
G0 = {'east': 0, 'south': 90, 'north': -90}
TAM1 = ('phac_dnu1/hoa1_0.png', (125, 81)); TAM2 = ('hoa_sat/p_to_2_0.png', (202, 95))


def hoa_sat(P, h, X, Y, t):
    f, gg, s0 = B[h]; S = lambda k: s0[M1[k]]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; vat = []; RUNG[h] = 0
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    di = lambda v: float(np.interp(v, [S('ray') - .1, S('hat') + .05, S('no'), S('bo'), S('giu1'), S('len'), S('giu2'), S('xoay'), S('dung'), S('hat2')], [0, 1.15, 1.35, 1.4, 2.5, 2.55, 3.35, 3.45, 5.2, 5.3])); cx, cy = cho(di(t)); T_, mx, my = duong_mui(h)
    dm = lambda v: (lambda c: (c[0] + np.interp(v, T_, mx), c[1] + np.interp(v, T_, my)))(cho(di(v)))      # mũi đao trên màn
    H = lambda n_: hu(n_, 'hoa_sat'); no1, no2 = S('no'), S('no2')
    # rãnh sắt nung trên đất
    if S('ray') - .06 <= t < no1 + 1.1:
        q = em((min(t, S('hat')) - S('ray') + .06) / (S('hat') - S('ray') + .06)); r = H('ray')[min(4, int(max(0, t - S('hat') - .1) * 7))]; W_ = r.width; r = np.array(r); r[:, int(W_ * (.02 + .98 * q)):] = 0; dx0 = {'east': 1.25, 'south': .55, 'north': .9}[h]
        im, bx, by = nam(Image.fromarray(r), *cho(dx0), {'east': 0., 'south': np.pi / 2, 'north': -np.pi / 2}[h], .33, 1.25 if hx else .9, (4, 24)); mo = 1 - em((t - no1 - .45) / .6); vat.append((-9e3, lambda im=im, bx=bx, by=by, mo=mo, nd=.6: dan(P, im, bx, by, mo)))
        if t < S('hat') + .05:
            a = hoa('hoa_sat/p_nho_1_3.png', (64, 60), .05 + (t * 1.0) % .11, .12, .3, 14); ex, ey = (cho(di(t) + 1.2) if h == 'north' else dm(t)); vat.append((cy + (1 if h != 'north' else -2), lambda a=a, ex=ex, ey=ey: giua(P, co(a, .62), ex, ey - 8)))
    # dòng sắt nung theo mũi đao lúc múc lên
    for v0, v1, dai_, z in ((S('hat'), no1, .34, .95),):
        if not v0 <= t < v1 + .13: continue
        vs = np.arange(max(v0, t - dai_ + 2.2 * max(0, t - v1)), min(t, v1), .004)
        if len(vs) < 4: continue
        Q = [dm(v) for v in vs]
        if t > v1 - .06:      # dòng sắt rời mũi đao, bắn tiếp lên chỗ hoa nở
            e_ = min(1, (t - v1 + .06) / .1); q0, q1 = np.array(Q[-1]), np.array(dm(v1 + .03)) - (0, 34 if v1 == no1 else 52); Q += [tuple(q0 + (q1 - q0) * e_ * k / 8) for k in range(1, 9)]
        b0, b1 = dong_sat(P.size, Q, [h == 'north'] * len(Q), t, z, 1 - .75 * em((t - v1) / .13)); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
    # lưỡi chém: bổ, hất ngược, hất lớn
    for ten, v0, v1, z in (('bo', S('bo') - .01, S('giu1') - .01, 1.), ('len', S('len') - .01, S('giu2') - .01, 1.04), ('len', S('hat2') - .01, no2 + .02, 1.22)):
        if not v0 <= t < v1 + .26: continue
        ox, oy, rx, ry, a0, a1 = CUNG[ten][h]; p_ = min(1, (t - v0) / (v1 - v0)); p_ = 1 - (1 - p_) ** 1.8; s_ = 1 if a1 > a0 else -1; tan_ = max(0, (t - v1 - .07) / .19); dai = abs(a1 - a0) * p_ * (1 - .55 * tan_); qx, qy = cho(di(min(t, v1)))
        b0, b1 = luoi_chem(P.size, (qx + ox, qy + oy), rx * z, ry * z, a0 + (a1 - a0) * p_, dai, s_, .52, tan_); lop = -.6 if h == 'north' else .6; vat += [(cy + lop, lambda b=b, nd=di(min(t, v1)): dan(P, b, 0, 0)) for b in (b0, b1)]
    # quét vòng: lượt sau rộng hơn lượt trước
    xg = lambda v: float(np.interp(v, [S('xoay'), s0[67], S('dung')], [0, 1, 2]))
    if S('xoay') <= t < S('dung') + .28:
        q = xg(t); tan_ = max(0, (t - S('dung') - .07) / .21); z = .92 + .16 * q; b0, b1 = luoi_chem(P.size, (cx, cy - 46), 178 * z, 96 * z, G0[h] + 360 * q, min(300, 360 * q + 8) * (1 - .5 * tan_), 1, .5, tan_); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
    # đất nứt đỏ chỗ bổ xuống và chỗ hất lớn
    for v0, d0, z, nghich in ((S('giu1') - .01, 2.5 + (1.9 if hx else 1.5), .62, .0), (S('hat2'), 5.3 + (1.7 if hx else 1.3), .78, .4)):
        v = t - v0
        if not 0 <= v < S('ve') - v0 + .2: continue
        b = co(anh('hoa_sat/p_nut_1_0.png'), z * (.7 + .3 * em(v / .05))); b = b.transpose(Image.FLIP_LEFT_RIGHT) if nghich else b; px, py = cho(d0); mo = 1 - em((t - (no2 + .5 if not nghich else S('ve') - .2)) / .4); vat.append((-9e3, lambda b=b, px=px, py=py, mo=mo, nd=5.3 if nghich else 2.5: giua(P, b, px, py, mo)))
    for v0, luc, dai_ in ((S('giu1') - .02, 8, .12), (S('giu2') - .04, 5, .09), (S('dung') - .02, 6, .11), (no2, 8, .16)):
        if 0 <= t - v0 < dai_: RUNG[h] = round(luc * (1 - .6 * (t - v0) / dai_))
    # hai lần hoa nở
    for (ten, tam), tn, z, len_, cao in ((TAM1, no1, .78, 1.15, 34), (TAM2, no2, .92, 1.75, 52)):
        v = t - tn; a = hoa(ten, tam, v, .26 if tn == no1 else .34, len_, 40 if tn == no1 else 66); gx, gy = dm(tn + .03); gy -= cao * min(1, .35 + v * 4)
        if a is None: continue
        s_ = co(a, z); vat.append((-9e2, lambda a=s_, tam=tam, gx=gx, gy=gy, z=z, nd=di(tn): dan(P, a, gx - 2 * tam[0] * z, gy - 2 * tam[1] * z)))
        tt = toi(int(150 * z * 1.3), int(105 * z * 1.3), .5 * em(v / .15) * (1 - em((v - len_ * .6) / (len_ * .4)))); vat.append((-9.9e3, lambda a=tt, gx=gx, gy=gy, nd=di(tn): giua(P, a, gx, gy + 90)))
        if v < .1: g_ = co(hoa('hoa_sat/p_nho_1_1.png', (64, 58), v + .03, .12, .4, 0), 1.); vat.append((-8e2, lambda a=g_, gx=gx, gy=gy, nd=di(tn): giua(P, a, gx, gy)))
    # mưa sắt: lớp sau, lớp trước; đốm nảy trên đất
    for tn, het, rg, cd in ((no1 + .24, no2 - .05, 260, 3.2), (no2 + .34, S('ve') + .1, 290, 5.4)):
        if not tn <= t < het + .35: continue
        mo = em((t - tn) / .2) * (1 - em((t - het + .25) / .55)) * (1.15 if rg > 270 else 1.); gx, gy = cho(cd + (.6 if hx else .2))
        for hat, dy, z, m_, yy in ((1, -46, .5, 1.05, -8e2), (2, 34, .62, .34, 8e3)): b = mua(t - tn, rg, 175, z, 300 if hat == 1 else 360, hat, mo * m_); vat.append((yy, lambda b=b, dy=dy, gx=gx, gy=gy, nd=di(tn): dan(P, b, gx - b.width, gy + dy - 2 * b.height + 8)))
        for k in range(3 if rg > 270 else 2): b = co(H('toe')[(1, 2, 5, 6, 7, 8)[(int(t * 13) + 2 * k) % 6]], .78); ox, oy = ((-120, -18), (110, 10), (0, 44))[k]; vat.append((-8.5e3, lambda b=b, ox=ox, oy=oy, gx=gx, gy=gy, mo=mo, nd=di(tn): giua(P, b, gx + ox, gy + oy, min(1, mo))))
    # quái: co rúm dưới vòm hoa; bổ: bị dằn rạp xuống rồi lồm cồm; hất ngược: bật ngửa, nhấc khỏi đất một chút; quét vòng: văng trượt theo chiều đao, quay lơ láo; cây hoa lớn: khuỵu từng con
    for j, (loai, cd, cl) in enumerate(QUAI1['east' if hx else 'doc']):
        d_, l_ = cd, cl; hit = []; lech = lambda v: (d_ - di(v), l_)
        for ten, v in (('bo', S('giu1') - .03), ('len', S('giu2') - .05)):
            a_, b_ = lech(v)
            if -.6 < a_ < 3.3 and abs(b_) < 2.4: hit.append((v + .008 * j, ten, (.5 if ten == 'bo' else .62, .12 * np.sign(b_)))); d_ += hit[-1][2][0]; l_ += hit[-1][2][1]
        for v in np.arange(S('xoay') + .03, S('dung'), .003):
            a_, b_ = lech(v); gx_, gy_ = (a_, b_) if hx else (b_, hy * a_); g_ = (np.radians(G0[h]) + TAU * xg(v) - np.arctan2(gy_, gx_) + np.pi) % TAU - np.pi
            if np.hypot(a_, b_) < 3.4 and abs(g_) < .12 and (hit == [] or hit[-1][1] != 'quet' or v - hit[-1][0] > .12):
                n_ = np.hypot(gx_, gy_) + 1e-6; tx, ty = -gy_ / n_ * .5 + gx_ / n_ * .34, gx_ / n_ * .5 + gy_ / n_ * .34; m_ = (tx, ty) if hx else (ty * hy, tx); hit.append((float(v), 'quet', m_)); d_ += m_[0]; l_ += m_[1]
        tn = [q for q in hit if q[0] <= t]; d_, l_ = cd, cl; cao_ = 0
        for q0, kieu, (u0, u1) in tn:
            s_ = em((t - q0 - .05) / .17); d_ += u0 * s_; l_ += u1 * s_
            if kieu == 'len': cao_ += 34 * np.sin(np.pi * min(1, max(0, t - q0 - .04) / .3))
        x, y = cho(d_, l_); lac = 0; mo = 1.; d1 = abs(cd - 1.9) + abs(cl); t1 = no1 + .12 + .03 * d1; tk = no2 + .14 + .07 * j; trai = x > cx; v = t - tn[-1][0] if tn else 9; kieu = tn[-1][1] if tn else ''
        if t >= tk: w = t - tk; c = quai(loai, 5 + min(4, int(w * 12)), True); lac = 4 * np.sin(w * 60) * (w < .2); mo = 1 - em((t - S('ve') - .1) / .35)
        elif v < .06: c = quai(loai, {'bo': 5, 'len': 1, 'quet': 0}[kieu], True); lac = 6 * (-1) ** int(t / .02)
        elif kieu == 'bo' and v < .34: c = quai(loai, 6 if v < .2 else 5, True)
        elif kieu == 'len' and v < .34: c = quai(loai, 2, True)
        elif tn: c = quai(loai, 2 + int(t * 9 + j) % 3, True); lac = 3 * np.sin(t * 11 + j * 2); trai = (len(tn) + j) % 2 == 0 if kieu == 'quet' and v < .5 else trai
        elif t >= t1: c = quai(loai, int(t * 7 + j) % 2, True); lac = 2 * np.sin(t * 45 + j)
        else: c = quai(loai, int(t * 6 + j) % 3)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; c = trang(c, .85 if v < .03 else .45) if v < .055 else c
        for q0, kieu, (u0, u1) in tn:
            w = t - q0; sx, sy = (u0 * NG, u1 * SA) if hx else (u1 * NG, hy * u0 * SA); g_ = np.degrees(np.arctan2(sy, sx)) + {'bo': 12 if hx else 0, 'len': -38 if hx else 0, 'quet': 0}[kieu]
            if w < .2: b = tia(w, g_, .56 if kieu == 'quet' else .68); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 44)))
            if w < .3: b = co(hoa('hoa_sat/p_nho_1_3.png', (64, 60), w + .05, .1, .36, 18), .7); vat.append((y + 2.1, lambda b=b, x=x, y=y: giua(P, b, x, y - 44)))
        vat.append((y, lambda c=c, x=x, y=y, lac=lac, mo=mo, cao_=cao_: dan(P, c, x + lac - 96, y - 2 * 64 - cao_, mo)))
    a = f[cur]; vat.append((cy, lambda: ng(cx, cy) if GAME else day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# chiêu 2 Cờ Lửa (duyệt phác B 21/12): mốc khung xem BO['kn2_co_lua'] trong tools/chieu_dao_nu.py
KV = SA / NG; R2 = 3.7      # bán kính vòng cờ (m)
M2 = dict(ghim=7, van=9, quet1=10, k1=18, quet2=22, k2=40, nhac=43, treo=49, cam=51, k3=54, giu=57, rut=61, xong=67); DC2 = 1.9      # DC2: m tiến tới lúc cắm cờ
QUAI2 = {'east': [(0, 3.0, 1.0), (1, 3.3, -1.5), (2, 4.2, 2.1), (0, 4.8, -.6), (1, 2.2, 2.7)], 'doc': [(0, 2.9, 1.2), (1, 3.2, -1.5), (2, 4.2, 2.0), (0, 4.6, -.5), (1, 2.0, -2.8)], 'bac': [(0, 2.9, -1.2), (1, 3.2, 1.6), (2, 4.0, 2.9), (0, 4.6, .7), (1, 2.0, 2.8)]}
COT = {'east': (-36, 1), 'south': (-42, 1), 'north': (42, -1)}      # chân cán lúc cắm, phía cờ bay
DAI, CAO_ = 400, 160; LAP2 = 3 / 1.55      # cỡ lá cờ (điểm màn)


def HZ2(): return (24 / LAP2, 20 / LAP2) if GAME else (13, 12)      # tốc độ đổi ảnh vải, vòng lửa; game: khớp vòng lặp LAP2 giây của lá cờ


def vai(size, P, org, t, hien=1., chay=0.):      # vẽ lá cờ theo lưới điểm 3 chiều P[u, w] = (ngang, sâu, cao) so với chân. hien: cờ đã mọc tới đâu; chay: cháy tan từ đuôi về cán. Trả [lớp sau người, lớp trước người]
    T = np.array(hu('co', 'co_lua')[1 + int(t * HZ2()[0]) % 12])[40:120, 2:250]; H_, W_ = T.shape[:2]; nu, nw = P.shape[:2]; U, V = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nw), indexing='ij')
    c = T[(V * (H_ - 1)).astype(int), (U * (W_ - 1)).astype(int)].copy(); a, b = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(a, b); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-6
    s = np.abs(N @ np.array([.45, .72, .53])); s = .62 + .5 * s; s = np.round(s * 7) / 7; s = np.maximum(s, np.where((c[..., 1] > 185) & (c[..., 0] > 235), 1., 0)); c[..., :3] = np.clip(c[..., :3] * s[..., None], 0, 255)
    n = _rn[(V * 60).astype(int), (U * 190).astype(int)]; ok = (c[..., 3] > 110) & (U < hien * 1.12 - .12 * n)
    if chay > 0: ok &= (U + .3 * n) < 1.35 * (1 - chay) ** 1.2; ria = (U + .3 * n) > 1.35 * (1 - chay) ** 1.2 - .1; c[ria, :3] = (255, 226, 150)
    px = np.round((org[0] + P[..., 0]) / 2).astype(int); py = np.round((org[1] + P[..., 1] * KV - P[..., 2]) / 2).astype(int); w, h = size[0] // 2, size[1] // 2; ok &= (px >= 0) & (px < w) & (py >= 0) & (py < h); ra = []
    for mk in (ok & (P[..., 1] < 0), ok & (P[..., 1] >= 0)):
        o = np.zeros((h, w, 4), np.uint8); i = np.argsort(P[..., 1][mk], kind='stable'); o[py[mk][i], px[mk][i]] = c[mk][i]
        q = o[..., 3] > 0; lo = ~q & np.roll(q, 1, 0) & np.roll(q, -1, 0); o[lo] = np.roll(o, 1, 0)[lo]; q = o[..., 3] > 0; lo = ~q & np.roll(q, 1, 1) & np.roll(q, -1, 1); o[lo] = np.roll(o, 1, 1)[lo]; o[..., 3] = np.where(o[..., 3] > 0, 255, 0); ra.append(Image.fromarray(o))
    return ra


_U, _W = np.meshgrid(np.linspace(0, 1, 620), np.linspace(1, 0, 230), indexing='ij')      # _W: 1 = mép ngoài (ngọn cán)


def co_vac(tip, phia, t, dai):      # cờ lúc vác trên vai: cán nghiêng theo lưỡi đao
    d = np.array([tip[0], -tip[1] - 46.]); d /= np.hypot(*d); s = -48 + 118 * _W; al = .55 * np.sin(TAU * (1.2 * _U - 1.9 * t)) * (.35 + .65 * _U); L = DAI * dai / 620
    X = tip[0] + d[0] * s + phia * np.cumsum(np.cos(al), 0) * L; Y = -24 + np.cumsum(np.sin(al), 0) * L; Z = -tip[1] + d[1] * s - 44 * _U ** 1.5 * dai; return np.stack([X, Y, Z], -1)


def co_quet(th, phi, t):      # cờ lúc quét: cán nằm ngang xoay quanh người (th độ), vải quăng lại sau phi độ; lúc đổi chiều thì vải hất vồng lên rồi lật qua
    r = (56 + 160 * _W) * (1 - .1 * _U * _W); len_ = np.sqrt(np.clip(1 - (phi / 168) ** 2, 0, 1)); a = np.radians(th + phi * _U ** .92)      # len_: vải đang vồng lên cao
    Z = 46 + len_ * 205 * np.sin(np.pi / 2 * np.minimum(1, _U * 1.05)) + (9 + 6 * _W) * np.sin(TAU * (1.5 * _U - 4.2 * t) + _W) * np.sqrt(_U) + 10 * _W
    k = len_ * 150 * np.sin(np.pi * .62 * _U) * (1 if phi >= 0 else -1) * max(.55, abs(np.sin(np.radians(th)))); return np.stack([r * np.cos(a) - k * np.sin(np.radians(th)), r * np.sin(a) + k * np.cos(np.radians(th)), Z], -1)      # k: vải cuộn sang ngang, không bao giờ quay đúng cạnh về máy quay


def co_cam(h, t, nang, giat, sz=1.):      # cờ dựng đứng: vải bay ngang trên đầu, lượn sóng chạy từ cán ra đuôi
    x0, ph = COT[h]; L = DAI * sz / 620; al = (.72 + .3 * giat) * np.sin(TAU * (1.45 * _U - 1.55 * t) + .5 * _W) * (.25 + .75 * _U); X = x0 + ph * np.cumsum(np.cos(al), 0) * L; Y = -20 + np.cumsum(np.sin(al), 0) * L
    Z = 116 + CAO_ * (1 - sz) + nang + CAO_ * sz * _W - 20 * _U ** 2 * (1 - giat) + (6 + 20 * giat) * np.sin(TAU * (1.1 * _U - 1.55 * t) + 1) * _U; return np.stack([X, Y, Z], -1)


_ng = {}


def nguoi(k, i):      # đối thủ là người chơi (Chu Dã): chay / dung quay mặt trái, trung / nga quay mặt phải. Trả (ảnh, điểm chân)
    if not _ng:
        a = Image.open('nhan_vat/hoa_dai_dao_di_chuyen.png').convert('RGBA'); o = lambda h_, c_: a.crop((c_ * 112, h_ * 112, c_ * 112 + 112, h_ * 112 + 112)).transpose(Image.FLIP_LEFT_RIGHT)
        _ng.update(chay=[o(8, c_) for c_ in range(16)], dung=[o(2, c_) for c_ in range(16)], trung=doc('gen_ai/don_moi/hoa_dai_dao/trung/sach/east/*.png'), nga=doc('gen_ai/don_moi/hoa_dai_dao/nga2/lan2/east/*.png'))
    L = _ng[k]; return L[i % len(L)], {'chay': (56, 88), 'dung': (56, 88), 'trung': (68, 109), 'nga': (104, 170)}[k]


def nghieng(c, g_):      # nghiêng quái quanh chân, g_ độ, dương = ngả sang phải. Trả (ảnh, điểm chân)
    W = Image.new('RGBA', (200, 200)); W.paste(c, (52, 72)); return W.rotate(-g_, resample=0, center=(100, 136)), (100, 136)


def co_lua(P, h, X, Y, t, dau=False):      # dau: cảnh 1 đối 1 với người chơi khác
    f, gg, s0 = B[h]; S = lambda k: s0[M2[k]]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; vat = []; RUNG[h] = 0; H = lambda n_: hu(n_, 'co_lua')
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    TJ = S('xong') + .1; VE = TJ + XUAT.get('giu', 1.35); gx, gy = cho(DC2)      # TJ: hết chiêu, cô đánh tiếp bằng J; VE: cờ tàn
    di = lambda v: float(np.interp(v, [S('van'), S('k1'), S('quet2'), S('k2')], [0, .9, .95, DC2])) + .9 * em((v - TJ - .04) / .2); cx, cy = cho(di(t)); T_, mx, my = duong_mui(h); tip = (float(np.interp(t, T_, mx)), float(np.interp(t, T_, my)))
    tc = S('cam') + .05; px_, ph = COT[h]
    # --- lá cờ
    SZ = 1 - .4 * em((t - S('rut')) / .32); cao_cot = 116 + CAO_ * (1 - SZ)      # cô rút đao rồi thì cờ thu nhỏ, kéo cao lên để không che người đánh nhau
    F0 = G0[h]; em2 = lambda a: a * a * (3 - 2 * a); v1 = min(1, max(0, (t - S('van')) / (S('k1') - S('van')))); v2 = min(1, max(0, (t - S('quet2')) / (S('k2') - S('quet2'))))
    th = lambda v: F0 + float(np.interp(v, [S('van'), S('quet1'), S('k1'), S('quet2'), S('k2')], [-150, -124, 45, 45, -360]))
    phi = float(np.interp(t, [S('van'), S('quet1') + .07, S('k1'), S('k1') + .06, S('quet2') - .02, S('quet2') + .05, S('k2'), S('k2') + .07, S('k2') + .16], [-70, -165, -165, -60, 110, 165, 165, 50, -70]))
    if S('ghim') <= t < VE + .12:
        hien = em((t - S('ghim')) / .24); chay = min(1, max(0, (t - VE + .28) / .38))
        if t < S('van'): M = co_vac(tip, -1 if h != 'south' else 1, t, .45 + .4 * hien)
        elif t < S('nhac'):
            b = em2(min(1, (t - S('van')) / .11)); M = co_quet(th(t), phi, t)
            if b < 1: M = M * b + co_vac(tip, -1 if h != 'south' else 1, t, .85) * (1 - b)
        else:
            nang = 18 * em((t - S('nhac')) / .25) * (1 - min(1, max(0, (t - S('cam')) / .05))); M = co_cam(h, t, nang, max(0, 1 - abs(t - tc - .06) / .3) if t > tc - .05 else 0, SZ); b = em2(min(1, (t - S('nhac')) / (S('treo') - S('nhac'))))
            if b < 1: M = M * b + co_quet(th(t), -70, t) * (1 - b)
        sau, truoc = vai(P.size, M, (gx, gy) if t >= S('cam') else (cx, cy), t, hien, chay); lt = 46 if S('van') < t < S('nhac') + .1 else .6; cy_ = gy if t >= S('cam') else cy; nd_ = DC2 if t >= S('cam') else di(t); vat += [(cy_ - .6, lambda b=sau, nd=nd_: dan(P, b, 0, 0)), (cy_ + lt, lambda b=truoc, nd=nd_: dan(P, b, 0, 0))]
    if S('ghim') <= t < S('ghim') + .2:      # lưỡi đao bén lửa
        b = co(H('bung')[min(12, int((t - S('ghim')) * 55))], .42); vat.append((cy - .7, lambda b=b: dan(P, b, cx + tip[0] - b.width, cy + tip[1] + 70 - 2 * b.height)))
    # vệt sáng mảnh ở ngọn cờ
    for a0, a1, v, vt, het in ((-124, 45, t - S('quet1'), S('k1') - S('quet1'), .14), (45, -360, t - S('quet2'), S('k2') - S('quet2'), .18)):
        if not 0 <= v < vt + het: continue
        q = min(1, v / vt); tn_ = max(0, (v - vt) / het); qx, qy = cho(di(min(t, S('k1') if a1 == 45 else S('k2')))); b0, b1 = luoi_chem(P.size, (qx, qy - 52), 236, 236 * KV, F0 + a0 + (a1 - a0) * q, min(240, abs(a1 - a0) * q + 6) * (1 - .5 * tn_), 1 if a1 > a0 else -1, .13, tn_); vat += [(cy - .8, lambda b=b0, nd=di(t): dan(P, b, 0, 0)), (cy + 46.5, lambda b=b1, nd=di(t): dan(P, b, 0, 0))]
    for v0, luc, dai_ in ((S('k1') - .02, 5, .09), (S('k2') - .02, 7, .11), (tc, 11, .18)):
        if 0 <= t - v0 < dai_: RUNG[h] = round(luc * (1 - .6 * (t - v0) / dai_))
    # --- cắm cờ: cột lửa phượng, vòng sóng, vòng cờ trên đất
    v = t - tc; 
    if v >= 0:
        if v < .5: b = co(H('bung')[min(12, int(v * 24))], .95); vat.append((cy - .9, lambda b=b, nd=DC2: dan(P, b, gx + px_ - b.width + 6, gy + 8 - 2 * b.height)))
        if v < .34: z = .25 + 1.15 * em(v / .4); b = np.array(H('song')[min(5, int(v * 18))]); b[_rn[:128, :256] < (v - .14) / .2, 3] = 0; b = co(Image.fromarray(b), z); vat.append((-8.9e3, lambda b=b, nd=DC2: giua(P, b, gx, gy)))
        mo = em(v / .12) * (1 - em((t - VE + .02) / .3))
        if mo > 0:
            z = R2 * NG / 245 * (.35 + .65 * em(v / .2)); b = H('vong')[1 + int(t * HZ2()[1]) % 10].resize((round(256 * z), round(128 * z * 1.08)), 0); A = np.array(b); m_ = b.height // 2 + 2; s_, t_ = A.copy(), A.copy(); s_[m_:] = 0; t_[:m_] = 0
            if mo < 1: k = _rn[:A.shape[0], :A.shape[1]] > mo; s_[k] = 0; t_[k] = 0
            s_, t_ = Image.fromarray(s_), Image.fromarray(t_); oy = gy - 6 * z; vat += [(-9e3, lambda b=s_, oy=oy, nd=DC2: giua(P, b, gx, oy)), (-8.95e3, lambda b=t_, oy=oy, nd=DC2: giua(P, b, gx, oy))]
            b = toi(int(R2 * NG / 2 * 1.5), int(R2 * SA / 2 * 1.5), .34 * mo); vat.append((-9.9e3, lambda b=b, nd=DC2: giua(P, b, gx, gy)))
    # --- cờ tự đứng: cán lửa thay cho cây đao đã rút; lửa phúc theo cô khi còn cờ
    if S('rut') + .02 <= t < VE + .12:
        b = hu('co', 'co_lua')[1 + int(t * HZ2()[0]) % 12].crop((2, 44, 7, 116)).resize((4, int(cao_cot / 2) + 6), 0); a_ = np.array(b); a_[_rn[:a_.shape[0], :4] < em((t - VE + .1) / .2), 3] = 0; vat.append((gy - .7, lambda b=Image.fromarray(a_), nd=DC2: dan(P, b, gx + px_ - (1 if ph > 0 else 7), gy - 11 - cao_cot - 10)))
        b = co(H('bung')[(10, 11, 12, 11)[int(t * HZ2()[0]) % 4]], .5); vat.append((gy - .65, lambda b=b, nd=DC2: dan(P, b, gx + px_ - b.width, gy - 2 - 2 * b.height)))
    if v > .15 and t < VE + .1 and not GAME:
        hb = np.array(H('hao')[1 + int(t * 13) % 10]).astype(float); l_ = hb[..., :3].min(-1); hb[..., 1] = np.where(l_ > 200, 214, hb[..., 1]); hb[..., 2] = np.where(l_ > 200, 120, hb[..., 2]); k_ = em((v - .15) / .2); y_ = np.arange(144)[:, None]; hb[..., 3] = np.where((y_ > 134 - 130 * k_) & (hb[..., 3] > 90), 255, 0) * (1 - em((t - VE + .1) / .2)); hb = co(Image.fromarray(hb.astype(np.uint8)), .72); vat.append((cy - .5, lambda b=hb: dan(P, b, cx - b.width, cy + 10 - 2 * b.height)))
    h1, h2 = TJ + .11, TJ + .26      # hai nhát J của cô
    if not GAME and 0 <= t - h2 + .03 < .32:      # nhát hai được lửa cờ tiếp sức: lưỡi lửa to
        w = t - h2 + .03; q = 1 - (1 - min(1, w / .08)) ** 1.8; tn_ = max(0, (w - .13) / .19); ox, oy, rx, ry, a0, a1 = CUNG['bo'][h]; b0, b1 = luoi_chem(P.size, (cx + ox, cy + oy), rx, ry, a0 + (a1 - a0) * q, abs(a1 - a0) * q * (1 - .5 * tn_), 1 if a1 > a0 else -1, .5, tn_); lop = -.6 if h == 'north' else .6; vat += [(cy + lop, lambda b=b: dan(P, b, 0, 0)) for b in (b0, b1)]
        if w < .12: RUNG[h] = round(7 * (1 - .6 * w / .12))
    # --- quái: cờ quật lôi đi nghiêng ngả, quét hai quật nằm sang bên kia; cắm cờ: gồng người bị đẩy trượt ra ngoài vòng; một con lao vào lại thì bén lửa, chậm chân, ăn hai nhát J văng ra
    Q = [(3, 3.3, .1)] if dau else QUAI2[{'east': 'east', 'south': 'doc', 'north': 'bac'}[h]]; GD = [(hx and 1 or 0, 0)] ; dc = DC2; gan = None
    for j, (loai, cd, cl) in enumerate(Q):
        d_, l_ = cd, cl; hit = []
        for ten, v0, v1_, sg in (('q1', S('quet1'), S('k1'), 1), ('q2', S('quet2'), S('k2'), -1)):
            for u in np.arange(v0, v1_, .003):
                a_, b_ = d_ - di(u), l_; gx_, gy_ = (a_, b_) if hx else (b_, hy * a_); g_ = (np.radians(th(u)) - np.arctan2(gy_, gx_) + np.pi) % TAU - np.pi; r_ = np.hypot(a_, b_)
                if r_ < 4.3 and abs(g_) < .12:
                    tx, ty = -gy_ / r_ * sg, gx_ / r_ * sg; kt, kr = (.95, .25) if ten == 'q1' else (.8 if dau else 1.15, 1.35 if dau else .45); m_ = (tx * kt + gx_ / r_ * kr, ty * kt + gy_ / r_ * kr); hit.append((float(u), ten, m_ if hx else (m_[1] * hy, m_[0]))); d_ += hit[-1][2][0]; l_ += hit[-1][2][1]; break
        a_, b_ = d_ - dc, l_; r_ = np.hypot(a_, b_) + 1e-6; can = max(R2 + .5 + .22 * (j % 3), r_ + .5); hit.append((tc + .05 + .02 * j, 'day', (a_ / r_ * (can - r_), b_ / r_ * (can - r_)))); ket = (d_ + hit[-1][2][0], l_ + hit[-1][2][1]); dd = abs(ket[1]) + 3 * (ket[0] < dc + 1)
        if gan is None or dd < gan[0]: gan = (dd, j)
        Q_ = (loai, cd, cl, hit, ket); GD.append(Q_)
    for j, (loai, cd, cl, hit, ket) in enumerate(GD[1:]):
        d_, l_ = cd, cl; tn = [q for q in hit if q[0] <= t]; thu = j == gan[1]; tt = TJ - .34; TP = np.array([dc + 2.9, np.clip(ket[1] * .4, -.5, .5) if h != 'north' else 1.15])
        for q0, kieu, (u0, u1) in tn: s_ = em((t - q0 - .03) / {'q1': .26, 'q2': .3, 'day': .34}[kieu]); d_ += u0 * s_; l_ += u1 * s_
        if thu and t > tt: e1 = min(1, (t - tt) / (h1 - tt)) ** .85; d_, l_ = np.array(ket) + (TP - ket) * e1 + np.array([.25, 0]) * em((t - h1) / .1) + np.array([1.7, 0]) * em((t - h2) / .3)      # lao vào, trúng hai nhát, văng ra
        if dau and not tn: d_ += 2.6 * (1 - min(1, t / .55))
        x, y = cho(d_, l_); lac = 0; mo = 1 - em((t - VE - .12) / .3) if not dau else 1; w = t - tn[-1][0] if tn else 9; kieu = tn[-1][1] if tn else ''; g_ = 0; trai = x > cx
        sx = 0 if not tn else np.sign(tn[-1][2][0] if hx else tn[-1][2][1])
        if not tn: c = quai(loai, int(t * 6 + j) % 3)
        elif kieu == 'q1': c = quai(loai, 1 if w < .1 else 2 + int(t * 9 + j) % 3, True); g_ = sx * 34 * np.sin(np.pi * min(1, w / .36)) ** .8; lac = 2 * np.sin(t * 12 + j)
        elif kieu == 'q2':
            len_ = (t - S('nhac') - .1 - .03 * j) / .06; c = quai(loai, 1 if w < .07 else max(5, min(9, 5 + int((w - .07) / .035))) if len_ < 0 else max(5, 9 - int(len_)), True); g_ = sx * 30 * np.sin(np.pi * min(1, w / .22)) if w < .22 else 0
        elif kieu == 'day': c = quai(loai, int(t * 8 + j) % 2, True); g_ = np.sign(x - gx) * 16 * (1 - em((w - .2) / .2)) * em(w / .05); lac = 2 * np.sin(t * 40 + j) * (w > .3)
        if thu and t > tt: w1, w2 = t - h1, t - h2; w = w2 if w2 >= 0 else w1 if w1 >= 0 else 9; c = quai(loai, int(t * 10) % 3) if w1 < 0 else quai(loai, 1, True) if w2 < .07 else quai(loai, min(9, 5 + int((w2 - .07) / .05)), True); lac = 0; g_ = 24 * np.sin(np.pi * min(1, max(0, w2) / .26)) * (1 if x > cx else -1) if w2 > 0 else 0
        ch_ = (48, 64)
        if loai == 3:      # người chơi khác
            if thu and t > tt: c, ch_ = nguoi('chay', int(t * 22)) if w1 < 0 else nguoi('trung', 3) if w2 < .05 else nguoi('nga', 6 if w2 < .16 else 7 if w2 < .22 else 8 + int(t * 8) % 4)
            elif not tn: c, ch_ = nguoi('chay', int(t * 24))
            elif kieu == 'q1': c, ch_ = nguoi('trung', min(7, 2 + int(w / .045)))
            elif kieu == 'q2': c, ch_ = nguoi('trung', 4) if w < .06 else nguoi('nga', 6 if w < .14 else 7) if t < S('nhac') + .12 else nguoi('trung', 6)
            elif kieu == 'day': c, ch_ = nguoi('trung', 5) if w < .34 else nguoi('trung', 7) if w < .44 else nguoi('dung', int(t * 10))
            if t > h2 + .05: g_ = 0
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; ch_ = (c.width - ch_[0], ch_[1]) if trai else ch_; c = trang(c, .85 if w < .03 else .45) if w < .055 and (kieu != 'day' or thu and t > h1) else c
        for k2_, (ox_, oy_, z_) in enumerate(((-9, 0, .42), (8, 2, .5))):
            if thu and t > tt + .12 and t < VE: b = co(hu('chay', 'dot_mau')[(0, 1, 0, 8)[int(t * 12 + k2_ * 2) % 4]], z_); vat.append((y + 1, lambda b=b, x=x, y=y, ox_=ox_, oy_=oy_: dan(P, b, x + ox_ - b.width, y + oy_ + 4 - 2 * b.height)))
        if abs(g_) > 3: W_ = Image.new('RGBA', (300, 300)); W_.paste(c, (150 - ch_[0], 200 - ch_[1])); c = W_.rotate(-g_, resample=0, center=(150, 200)); ch_ = (150, 200)
        vat.append((y, lambda c=c, x=x, y=y, lac=lac, mo=mo, ch_=ch_: dan(P, c, x + lac - 2 * ch_[0], y - 2 * ch_[1], mo)))
        for q0, ki, (u0, u1) in tn:
            w = t - q0
            if ki != 'day' and w < .15 and not (dau and w < 0): sx_, sy_ = (u0 * NG, u1 * SA) if hx else (u1 * NG, hy * u0 * SA); b = co(H('quat')[1 + min(2, int(w * 20))].rotate(-np.degrees(np.arctan2(sy_, sx_)), expand=True, resample=0), .62); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 46)))
        for v0, z_ in ((h1, .6), (h2, .9)):
            if thu and 0 <= t - v0 < .15: nx_, ny_ = x - cx, y - cy; b = co(H('quat')[1 + min(2, int((t - v0) * 20))].rotate(-np.degrees(np.arctan2(ny_, nx_)), expand=True, resample=0), z_); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 46)))
    if GAME: vat.append((cy, lambda: ng(*cho(DC2) if t > S('xong') else (cx, cy))))
    elif t >= TJ:      # cô đánh tiếp bằng đòn J thường
        if ('J', h) not in _m: _m[('J', h)] = doc(f'gen_ai/don_moi/hoa_dai_dao_nu/j_lien/lan30/{h}/*.png')
        D_ = _m[('J', h)]; w = t - TJ; a = D_[min(len(D_) - 1, 1 + (int(w / .036) if w < .216 else 6 + int((w - .216) / .055)))]; sau_ = D_[0].getbbox()[3] - f[0].getbbox()[3] + CH[1]; vat.append((cy, lambda: dan(P, a, cx - a.width, cy - 2 * sau_)))
    else:
        a = f[cur]; vat.append((cy, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# chiêu 3 Niết Bàn (duyệt phác A bảng tăng sức 21/12): mốc khung xem BO['kn3_niet_ban'] trong tools/chieu_dao_nu.py
M3 = dict(len=1, gio=5, xuong=6, khoac=11, ve=13, danh=18, guc=19, tro=25, bay=33, lo=39, dap=47, xong=54)
QUAI3 = {'east': [(0, 3.4, .5), (1, 3.9, -1.5), (2, 4.4, 1.8), (0, 2.2, 2.6), (1, 1.6, -2.7)], 'doc': [(0, 3.3, .7), (1, 3.7, -1.6), (2, 4.2, 2.0), (0, 2.0, 2.9), (1, 1.4, -2.9)], 'bac': [(0, 3.3, -.8), (1, 3.7, 1.7), (2, 3.6, -2.6), (0, 2.0, 2.9), (1, 1.4, -2.9)]}
CO_AO = {'east': (106, 22), 'south': (72, 20), 'north': (72, 20)}; Z_AO = {'east': .6, 'south': .58, 'north': .55}      # cổ áo trong ảnh áo, cỡ áo


def vang(a, nguong=205, mau=(255, 224, 146)):      # chỗ trắng lóa -> vàng kim, cho hợp lửa
    b = np.array(a).copy(); m = b[..., :3].min(-1) > nguong; b[m, :3] = mau; return Image.fromarray(b)


def toc(a):      # phần tóc, nơ, đầu (nhìn từ sau thì tóc xõa đè lên áo choàng)
    b = np.array(a).astype(int); r, g, bl, al = [b[..., i] for i in range(4)]; m = (al > 200) & (r > 70) & (r < 200) & (g > 24) & (abs(g - bl) < 28) & ~((r > 150) & (g < 50)) & (r - g > 48); y, x = np.nonzero(m)
    if len(x) < 30: return None, None
    cx_, y0 = np.median(x), np.percentile(y, 1); yy, xx = np.mgrid[:a.height, :a.width]; m &= (abs(xx - cx_) < 24) & (yy < y0 + 48); q = m.copy()
    for s_, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)): q |= np.roll(m, s_, ax) & (al > 200)
    q |= (al > 200) & (yy < y0 + 22) & (abs(xx - cx_) < 20); o = b.astype(np.uint8); o[~q] = 0; return Image.fromarray(o), (cx_, y0)


def co_vai(a, h):      # chỗ cổ áo bám vào trong một khung người: giữa khăn lông trắng (ngang, xuống) hay gáy (lên)
    k = ('cv', id(a), h)
    if k not in _m:
        t_, q = toc(a)
        if h == 'north': _m[k] = (t_, q and (q[0], q[1] + 27))
        else:
            b = np.array(a).astype(int); m = (b[..., 3] > 200) & (b[..., :3].min(-1) > 160) & (b[..., 0] - b[..., 2] < 60); y, x = np.nonzero(m); ok = (abs(x - q[0]) < 26) & (abs(y - q[1] - 30) < 22) if q else np.zeros(len(x), bool)
            _m[k] = (t_, (q[0] + .5 if h == 'south' else np.median(x[ok]) - 1, np.median(y[ok]) - 4) if ok.sum() > 8 else q and (q[0], q[1] + 27))
    return _m[k]


def ao(h, t, gio, hien=1., chay=0.):      # áo choàng lông phượng: lượn sóng theo gió, gio: gió tạt (0 đứng yên .. 1 lao đi). hien: dệt từ cổ xuống; chay: cháy tan từ gấu lên. Trả (ảnh, điểm cổ áo)
    H = hu('ao_' + h, 'niet_ban'); a = vang(H[int(t * 14) % 12] if h == 'east' else H[(0, 1, 2, 3, 4, 3, 2, 1)[int(t * 9) % 8]] if h == 'north' else H[0], 235); A = np.zeros((190, 230, 4), np.uint8); A[20:148, 60:204] = np.array(a); ax, ay = CO_AO[h][0] + 60, CO_AO[h][1] + 20
    y, x = np.mgrid[:190, :230]; k = np.clip((y - ay) / 96, 0, 1.3); lon = (3.5 + 6 * gio) * np.sin(TAU * (1.15 * k - 1.5 * t)) * k
    if h == 'east': g = np.radians(34 * gio + 5 * np.sin(TAU * 1.1 * t)); dx, dy = x - ax, y - ay; u = ax + dx * np.cos(g) + dy * np.sin(g) + lon * .6; w = ay - dx * np.sin(g) + dy * np.cos(g) + lon
    else: u = ax + (x - ax) / (1.28 if h == 'south' else 1.06) / (1 + (.1 + .28 * gio) * k * (1 + .25 * np.sin(TAU * 1.2 * t))) + lon * (.8 if h == 'south' else 1.); w = ay + (y - ay) * (1 + .12 * gio * k)
    u, w = np.round(u).astype(int), np.round(w).astype(int); ok = (u >= 0) & (u < 230) & (w >= 0) & (w < 190); o = np.zeros_like(A); o[ok] = A[w[ok], u[ok]]; kk = np.clip((w - ay + 14) / 120, 0, 1); n = _rn[:190, :230][(y // 2), (x // 2)]
    if hien < 1: f_ = kk + .18 * n; o[f_ > hien * 1.2, 3] = 0; o[(f_ > hien * 1.2 - .12) & (o[..., 3] > 0), :3] = (255, 226, 150)
    if chay > 0: f_ = 1 - kk + .3 * n; o[f_ < chay * 1.35, 3] = 0; o[(f_ < chay * 1.35 + .12) & (o[..., 3] > 0), :3] = (255, 206, 110)
    z = Z_AO[h]; P_ = Image.fromarray(o); r = P_.convert('RGBa').resize((round(230 * z), round(190 * z)), Image.BOX).convert('RGBA'); b = np.array(r); b[..., 3] = np.where(b[..., 3] > 118, 255, 0); b[..., :3] = np.clip((b[..., :3].astype(float) - 128) * 1.12 + 132, 0, 255); return Image.fromarray(b), (ax * z, ay * z)


def hoa_tro(a, k, sau_):      # người cháy thành tro từ trên xuống: xám đi, viền than hồng, rụng dần
    b = np.array(a).copy(); m = b[..., 3] > 0; y, x = np.nonzero(m); y0 = y.min(); yy = np.mgrid[:a.height, :a.width][0]; u = (yy - y0) / max(1, sau_ - y0); n = _rn[:a.height, :a.width]; f_ = u + .35 * n; g = b[..., :3].mean(-1, keepdims=True); x_ = min(1, k * 3); tro_ = np.clip(g * .75 + 22, 0, 255) * np.array([1., .95, .95]); b[..., :3] = np.where(m[..., None], b[..., :3] * (1 - x_) + tro_ * x_, b[..., :3]); ng_ = -.05 + 1.5 * max(0, (k - .22) / .78)
    b[(f_ < ng_ + .16) & m, :3] = (255, 120, 40); b[(f_ < ng_ + .07) & m, :3] = (255, 220, 140); b[f_ < ng_, 3] = 0; return Image.fromarray(b)


def long_lua(P, vat, x, y, v, dai, so, toa, len_, lp, z=.8, seed=0, tu=False):      # lông phượng cháy bay riêng từng chiếc: tỏa ra (tu: tụ vào), chao nghiêng, teo dần. v giây từ lúc tung, sống dai giây
    if not 0 <= v < dai: return
    if 'long' not in _m:
        from scipy.ndimage import label
        A = np.array(hu('long', 'niet_ban')[0]); L, n = label(A[..., 3] > 0); _m['long'] = [Image.fromarray(np.where((L == i)[..., None], A, 0).astype(np.uint8)).crop(Image.fromarray(((L == i) * 255).astype(np.uint8)).getbbox()) for i in range(1, n + 1) if (L == i).sum() > 60]
    R_ = np.random.default_rng(seed); u = v / dai
    for i in range(so):
        g, q, f_, z_, tre, tt = R_.random(6); k = u if not tu else 1 - u; e = 1 - (1 - k) ** 2.2; goc = TAU * (i + .7 * g) / so; rr = toa * (.45 + .6 * q) * (.22 + .78 * e); px = x + rr * np.cos(goc) + 13 * np.sin(TAU * (1.1 * v + f_)) * (not tu); py = y + rr * .72 * np.sin(goc) - len_ * u * (.6 + .6 * tre)
        c = _m['long'][int(tt * 997) % len(_m['long'])]; zz = z * (.7 + .5 * z_) * min(1, 3.2 * (1 - k if not tu else .4 + .6 * k) + .05)
        if zz < .16: continue
        c = co(c, nac(zz)).rotate(tr15(360 * f_ + 50 * np.sin(TAU * (1.1 * v + f_)) + 160 * v * (1 if i % 2 else -1)), resample=0, expand=True); vat.append((lp, lambda c=c, px=px, py=py: giua(P, c, px, py)))


def kim(a, k):      # hóa vàng kim: 1 = cả người là ánh lửa vàng
    b = np.array(a).astype(float); l = b[..., :3].mean(-1, keepdims=True) / 255; m = np.clip(np.array([255, 170, 60]) + (np.array([255, 246, 190]) - np.array([255, 170, 60])) * np.clip(l * 1.7, 0, 1), 0, 255); b[..., :3] += (m - b[..., :3]) * k; return Image.fromarray(b.astype(np.uint8))


def tan_min(a, k):      # tan hạt mịn, không viền
    b = np.array(a).copy(); b[_rn[:b.shape[0] % 400 or 400, :][np.mgrid[:b.shape[0], :b.shape[1]][0] % (b.shape[0] % 400 or 400), np.mgrid[:b.shape[0], :b.shape[1]][1] % 500] < k, 3] = 0; return Image.fromarray(b)


def lop_lua(a, k, seed=0):      # tan lốm đốm
    b = np.array(a).copy(); n = np.roll(_rn, seed * 37, 1)[:b.shape[0] // 2 + 1, :b.shape[1] // 2 + 1].repeat(2, 0).repeat(2, 1)[:b.shape[0], :b.shape[1]]; b[n < k, 3] = 0; b[(n < k + .1) & (n >= k) & (k > 0) & (b[..., 3] > 0), :3] = (255, 214, 120); return Image.fromarray(b)


def niet_ban(P, h, X, Y, t, dau=False):
    f, gg, s0 = B[h]; S = lambda k: s0[M3[k]]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; vat = []; RUNG[h] = 0; H = lambda n_: hu(n_, 'niet_ban')
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    TJ = S('danh') + .03; h1, h2 = TJ + .11, TJ + .26; HG_ = S('guc'); D1, D2 = HG_ - .62, HG_ - .03      # h1 h2: hai nhát của cô; D1 D2: hai đòn phản công của địch, đòn hai cô gục
    TRO = S('tro') + .26; SINH = S('bay') - .42; BUNG = SINH + .3; TAN = S('lo') + .12      # TRO: bắt đầu hóa tro; SINH: lửa tái sinh; BUNG: phượng xòe cánh, sóng đẩy; TAN: phượng tan thành lông lửa
    di = lambda v: 0. if GAME else 1.5 * em((v - TJ - .02) / .16) - .25 * em((v - D1) / .1) - .35 * em((v - D2) / .14); cx, cy = cho(di(t)); gx, gy = cho(di(9))
    # --- người: chọn ảnh, điểm chân, độ cao
    a, (fx, fy) = f[cur], CH; cao = 0; w = t - TJ
    if 0 <= w < HG_ - TJ and not GAME:
        if ('J', h) not in _m: _m[('J', h)] = doc(f'gen_ai/don_moi/hoa_dai_dao_nu/j_lien/lan30/{h}/*.png')
        if ('tr', h) not in _m: _m[('tr', h)] = doc('gen_ai/don_moi/hoa_dai_dao_nu/trung/sach/east/*.png')
        D_ = _m[('J', h)]; i = 1 + (int(w / .036) if w < .216 else 6 + int((w - .216) / .05)); nghi = i >= len(D_) - 1
        if t >= D1 and h == 'east' and t < D2 + .03: j = min(8, 2 + int((t - D1) / .055)); a = _m[('tr', h)][j]; fx, fy = 62, 99
        elif not nghi: a = D_[i]; fx, fy = a.width / 2, D_[0].getbbox()[3] - f[0].getbbox()[3] + CH[1]
    if 0 <= t - D2 < .06 and h == 'east' and not GAME: a = _m[('tr', h)][3]; fx, fy = 62, 99
    song_ = t < TRO + .62; tai = t >= BUNG + .12
    if tai: cao = 78 * em((t - BUNG - .1) / .3) * (1 - em((t - S('dap') - .02) / .26)) + 5 * np.sin(t * 7) * (S('lo') < t < S('dap'))
    _, cv = co_vai(a, h); tc_ = co_vai(a, h)[0]; at = lambda q, dz=0: (cx + 2 * (q[0] - fx), cy + 2 * (q[1] - fy) - cao - dz)
    # --- áo choàng
    KH_ = S('xuong') + .07; het_ao = D2 + .1; hien = em((t - KH_) / .26); chay = min(1, max(0, (t - het_ao) / .45))
    if KH_ <= t < het_ao + .46 and cv:
        gio = max(.9 * em((t - KH_) / .08) * (1 - em((t - KH_ - .2) / .4)), em((t - TJ + .02) / .07) * (1 - em((t - TJ - .4) / .4)), .7 * max(0, 1 - abs(t - D1 - .08) / .16), .5 * max(0, 1 - abs(t - D2 - .08) / .2), .22 if h == 'east' else .1) + .08 * np.sin(t * 5)
        b, (ox, oy) = ao(h, t, gio, hien, chay); qx, qy = at(cv); qx -= 6 * (h == 'east'); qy -= 6; vat.append((cy + (.3 if h == 'north' else -.3), lambda b=b, qx=qx, qy=qy, ox=ox, oy=oy: dan(P, b, qx - 2 * ox, qy - 2 * oy)))
        if h == 'north' and tc_ and chay < .5: vat.append((cy + .4, lambda b=tc_: dan(P, b, cx - 2 * fx, cy - 2 * fy - cao)))
    # --- dệt áo: hai dải lông lửa xoắn từ đất lên, lông bay tụ về
    v = t - S('len') - .02
    if 0 <= v < .62:
        b = np.array(vang(H('det')[1 + int(t * 24) % 12])); y_ = np.arange(192)[:, None]; n = _rn[:192, :176]; b[(y_ < 185 - 190 * em(v / .26) + 14 * n) | (n < (v - .34) / .26), 3] = 0; b = co(Image.fromarray(b), .74); m_ = np.array(b); s_, u_ = m_.copy(), m_.copy(); xx = np.mgrid[:b.height, :b.width][1]; k = (np.mgrid[:b.height, :b.width][0] // 11 + int(t * 24)) % 2 == 0; s_[k] = 0; u_[~k] = 0
        for im, lp in ((s_, -.5), (u_, .5)): vat.append((cy + lp, lambda im=Image.fromarray(im): dan(P, im, cx - im.width, cy + 16 - 2 * im.height)))
    long_lua(P, vat, cx, cy - 62, v, .44, 12, 190, 0, cy + 1, .8, 5, True)
    v = t - KH_
    if 0 <= v < .34: z = .12 + .72 * em(v / .3); b = tan_min(co(vang(H('song')[4 + int(v * 14) % 3]), z), max(0, (v - .1) / .24)); vat.append((-8.9e3, lambda b=b: giua(P, b, cx, cy)))
    if S('danh') - .2 > t >= S('xuong') - .02:      # vệt lửa theo nhát đao hạ xuống
        v = t - S('xuong') + .02; q = 1 - (1 - min(1, v / .13)) ** 1.8; tn_ = max(0, (v - .16) / .2); ox, oy, rx, ry, a0, a1 = {'east': (0, -70, 128, 128, -20, -215), 'south': (0, -70, 128, 126, -20, -215), 'north': (0, -70, 128, 126, 200, 395)}[h]
        if tn_ < 1: b0, b1 = luoi_chem(P.size, (cx + ox, cy + oy), rx, ry, a0 + (a1 - a0) * q, abs(a1 - a0) * q * (1 - .5 * tn_), 1 if a1 > a0 else -1, .42, tn_); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
    # --- hai nhát J có áo: lưỡi lửa to
    for v0, ten in ((h1, 'len'), (h2, 'bo')):
        w_ = t - v0 + .04
        if 0 <= w_ < .32:
            q = 1 - (1 - min(1, w_ / .08)) ** 1.8; tn_ = max(0, (w_ - .12) / .2); ox, oy, rx, ry, a0, a1 = CUNG[ten][h]; b0, b1 = luoi_chem(P.size, (cx + ox, cy + oy), rx * 1.08, ry * 1.08, a0 + (a1 - a0) * q, abs(a1 - a0) * q * (1 - .5 * tn_), 1 if a1 > a0 else -1, .5, tn_); lop = -.6 if h == 'north' else .6; vat += [(cy + lop, lambda b=b: dan(P, b, 0, 0)) for b in (b0, b1)]
            if w_ < .12: RUNG[h] = round(6 * (1 - .6 * w_ / .12))
    for v0, luc in ((D1, 5), (D2, 9), (BUNG + .06, 12)):
        if 0 <= t - v0 < .16: RUNG[h] = round(luc * (1 - .6 * (t - v0) / .16))
    # --- gục: trời sầm lại; người thành tro, lông cháy bay lên, đống tro còn một đốm lửa
    toi_ = .42 * em((t - D2) / .3) * (1 - em((t - BUNG) / .12))
    if toi_ > .02: b = toi(330, 210, toi_); vat.append((-9.9e3, lambda b=b: giua(P, b, gx, gy - 40)))
    long_lua(P, vat, gx, gy - 50, t - TRO - .14, .95, 9, 60, 130, cy + 1, .62, 11)
    if TRO + .2 <= t < BUNG + .1:
        zt = .62 * em((t - TRO - .2) / .4); b = H('tro')[int(t * 9) % 10].crop((8, 30, 122, 82)); b = co(b, .62, max(.06, zt)); b = lop_lua(b, max(0, (t - SINH - .08) / .3)); vat.append((cy + .1, lambda b=b: dan(P, b, gx - b.width, gy + 16 - 2 * b.height)))
        if t > TRO + .6: r = 60 + 14 * np.sin(t * 9); yy, xx = np.mgrid[-40:40, -60:60]; k = np.clip(1 - np.hypot(xx / r, yy / (r * .55)), 0, 1); o = np.zeros((80, 120, 4), np.uint8); o[..., :3] = (255, 140, 50); o[..., 3] = (np.round(k * 5) / 5 * 120).astype(np.uint8); vat.append((-9.8e3, lambda b=Image.fromarray(o): giua(P, b, gx, gy)))
    # --- tái sinh: phượng khép cánh trong lửa, mở bung, bay lên rồi tan thành lông lửa
    ZP = .74; v = t - SINH
    if v >= 0 and t < TAN + .42:
        k = -1 if v < .16 else min(8, int((t - BUNG + .1) / .04)) if t > BUNG - .1 else 0
        if v < .16: b = H('trung')[0]; q = em(v / .16); b = co(b, ZP * (.35 + .65 * q), ZP * (.12 + .88 * q)); b = kim(b, .9 * (1 - v / .16)); day_ = b.getbbox()[3]
        elif t < TAN - .12: b = co(H('trung')[max(0, k)], ZP); day_ = round(244 * ZP); b = kim(b, .7) if 0 <= t - BUNG < .05 else b
        else: i = min(5, int((t - TAN + .12) / .06)); b = lop_lua(co(H('phuong')[i], ZP), max(0, (t - TAN - .02) / .42)); day_ = round(250 * ZP)
        nh = 26 * em((t - BUNG) / .3) + 34 * em((t - TAN + .1) / .5); vat.append((gy - .9, lambda b=b, nh=nh, day_=day_: dan(P, b, gx - b.width, gy + 10 - 2 * day_ - nh)))
    v = t - BUNG - .04
    for tre, zz in ((0, 1.12), (.13, .72)):
        if 0 <= v - tre < .5: q = 1 - (1 - min(1, (v - tre) / .42)) ** 2; b = tan_min(co(vang(H('song')[4 + int(v * 14) % 3]), .2 + zz * q), max(0, (v - tre - .12) / .36)); vat.append((-8.9e3, lambda b=b: giua(P, b, gx, gy)))
    long_lua(P, vat, gx, gy - 120, t - BUNG - .06, 1.25, 14, 250, 10, gy + 1.5, .85, 21); long_lua(P, vat, gx, gy - 170, t - TAN - .05, 1.1, 8, 130, 60, gy + 1.5, .7, 31)
    # --- đôi cánh sau lưng cô khi phượng tan, đáp xuống thì cánh thành lông lửa
    if tai and t >= TAN - .1 and cv:
        q = em((t - TAN + .1) / .25); tan_ = max(0, (t - S('dap') - .12) / .4)
        if tan_ < 1: b = H('canh')[(0, 1, 2, 3, 4, 5, 6, 7, 8, 9)[int((t - TAN) * 15) % 10]]; A = np.array(b); e = np.minimum(np.mgrid[:192, :256][1], 255 - np.mgrid[:192, :256][1]); e = np.minimum(e, np.mgrid[:192, :256][0] + 2); A[_rn[:192, :256] > (e + 1) / 18, 3] = 0; b = lop_lua(co(Image.fromarray(A), .58), max(1 - q, tan_), 2); qx, qy = at(cv); vat.append((cy + (.3 if h == 'north' else -.3), lambda b=b, qx=qx, qy=qy: dan(P, b, qx - b.width - (8 if h == 'east' else 0), qy - 2 * 127 * .58 + 10)))
        if h == 'north' and tc_ and tan_ < 1: vat.append((cy + .4, lambda b=tc_: dan(P, b, cx - 2 * fx, cy - 2 * fy - cao)))
        qx, qy = at(cv); long_lua(P, vat, qx, qy - 10, t - S('dap') - .14, .95, 12, 170, 20, cy + 1, .75, 41)
    # --- địch
    Q = [(3, 3.5, .1)] if dau else QUAI3[{'east': 'east', 'south': 'doc', 'north': 'bac'}[h]]; TB = BUNG + .1
    for j, (loai, cd, cl) in enumerate(Q):
        d_, l_ = cd, cl; cao_ = 0; lac = 0; g_ = 0; tr = 0.; ch_ = (48, 64); gan_ = abs(cl) < 2 and cd < 4.1
        if loai != 3 or t < h1: d_ += (2.3 if loai == 3 else .5) * (1 - min(1, t / (h1 - .1)))
        if gan_:
            for v0, u in ((h1, .25), (h2, .75)): d_ += u * em((t - v0) / .22)
        trai = None; kb = t - TB; G_ = di(9)
        if loai == 3:      # Chu Dã: trúng hai nhát, trả lại hai đòn, tưởng thắng quay lưng đi, bị sóng phượng hất ngã
            d_ -= .75 * em((t - D1 + .3) / .2) + .1 * em((t - D2 + .3) / .2); c = None; DI = TRO + .55
            if t < h1: c, ch_ = nguoi('chay', int(t * 24))
            elif t < h2 + .4: w_ = t - (h2 if t >= h2 else h1); c, ch_ = nguoi('trung', min(7, 2 + int(w_ / .055)))
            elif D1 - .2 <= t < D1 + .22 or D2 - .34 <= t < D2 + .5:
                ten, n0, v0 = ('j_quet', 5, D1) if t < D1 + .22 else ('jjj_bo', 7, D2); L = doc(f'gen_ai/don_moi/hoa_dai_dao/{ten}/lan30/east/*.png') if ('cd', ten) not in _m else _m[('cd', ten)]; _m[('cd', ten)] = L; i = n0 + int(np.floor((t - v0) / (.045 if t < v0 else .05))); c = L[min(len(L) - 1, max(1, i))]; ch_ = (L[0].width / 2, L[0].getbbox()[3])
            elif t < DI: c, ch_ = nguoi('dung', int(t * 10))
            elif t < SINH + .1: c, ch_ = nguoi('chay', int((t - DI) * 13)); trai = False; d_ += 1.5 * (t - DI)
            elif t < TB: d_ += 1.5 * (SINH + .1 - DI); c, ch_ = nguoi('dung', int(t * 10))
            else:
                d_ += 1.5 * (SINH + .1 - DI) + 1.25 * em(kb / .4); c, ch_ = nguoi('trung', 3) if kb < .06 else nguoi('nga', 6 if kb < .16 else 7 if kb < .24 else 8 + int(t * 8) % 4) if kb < 1. else nguoi('trung', 6 if kb < 1.35 else 7)
            x, y = cho(d_, l_); trai = x > cx if trai is None else trai; tr = max([.85 - 8 * (t - v0) for v0 in (h1, h2, TB) if 0 <= t - v0 < .07] + [0])
        else:      # bầy quái: con gần trúng hai nhát; rồi từng con nhảy vào cắn; cô thành tro thì lơ ngơ nhìn; sóng phượng: mỗi con một kiểu
            VO = D1 + (D2 - D1) * (j % 3) / 2 - (.0 if j < 3 else -.12); lao = np.sin(np.pi * min(1, max(0, (t - VO + .16) / .34))); r_ = np.hypot(d_ - di(t), l_) + 1e-6; k = lao * max(0, r_ - 1.0) / r_; tt_ = t < TRO
            if 0 < lao and tt_: d_ += (di(t) - d_) * k; l_ += (0 - l_) * k; cao_ = 40 * lao
            if t > h2 + .5 or not gan_: c = quai(loai, int(t * 7 + j) % 3)
            else: c = quai(loai, int(t * 6 + j) % 3) if t < h1 else quai(loai, 1 if t < h2 + .07 else 2 + int(t * 9) % 3, True)
            if t > SINH and kb < 0: c = quai(loai, int(t * 9 + j) % 2, True); lac = 2 * np.sin(t * 50 + j)
            if kb >= 0:
                a_, b_ = d_ - G_, l_; r_ = np.hypot(a_, b_) + 1e-6; m_ = (1.7, 1.1, 1.4, 1.9, 1.2)[j] * em(kb / .38); d_ += a_ / r_ * m_; l_ += b_ / r_ * m_; kieu = j % 3; sg = np.sign(a_ if hx else b_) or 1
                if kieu == 0: c = quai(loai, int(t * 10) % 2, True); g_ = -sg * 20 * em(kb / .06) * (1 - em((kb - .4) / .25)); lac = 2 * np.sin(t * 45) * (kb > .35)
                elif kieu == 1: c = quai(loai, min(9, 5 + int(kb / .06)), True)
                else: c = quai(loai, 2 + int(t * 9) % 3, True); cao_ = 46 * np.sin(np.pi * min(1, kb / .34)); g_ = sg * 40 * np.sin(np.pi * min(1, kb / .38))
            x, y = cho(d_, l_); trai = x > cx; tr = max([.85 - 8 * (t - v0) for v0 in (h1, h2, TB) if 0 <= t - v0 < .07 and (gan_ or v0 == TB)] + [0])
            if 0 <= t - VO < .1 and tt_: b = co(hu('quat', 'co_lua')[1 + int((t - VO) * 20)], .5); vat.append((cy + 2, lambda b=b: giua(P, b, cx, cy - 54)))
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; ch_ = (c.width - ch_[0], ch_[1]) if trai else ch_; c = trang(c, tr) if tr > 0 else c
        if abs(g_) > 3: W_ = Image.new('RGBA', (300, 300)); W_.paste(c, (round(150 - ch_[0]), round(200 - ch_[1]))); c = W_.rotate(-g_, resample=0, center=(150, 200)); ch_ = (150, 200)
        vat.append((y, lambda c=c, x=x, y=y, lac=lac, ch_=ch_, cao_=cao_: dan(P, c, x + lac - 2 * ch_[0], y - 2 * ch_[1] - cao_)))
        for v0, z_ in ((h1, .6), (h2, .85)):
            if gan_ and 0 <= t - v0 < .15: b = co(hu('quat', 'co_lua')[1 + min(2, int((t - v0) * 20))].rotate(-np.degrees(np.arctan2(y - cy, x - cx)), expand=True, resample=0), z_); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 46)))
    if dau:
        for v0, z_ in ((D1, .7), (D2, 1.)):
            if 0 <= t - v0 < .15: b = co(hu('quat', 'co_lua')[1 + min(2, int((t - v0) * 20))].transpose(Image.FLIP_LEFT_RIGHT), z_); vat.append((cy + 2, lambda b=b: giua(P, b, cx, cy - 56)))
    # --- vẽ người
    tr = max([.85 - 8 * (t - v0) for v0 in (D1, D2) if 0 <= t - v0 < .08] + [0]); b = trang(a, tr) if tr > 0 else a
    if t >= TRO and not tai: b = hoa_tro(a, (t - TRO) / .62, fy)
    if tai: k = t - BUNG - .12; b = kim(a, min(1, max(0, 1.25 - k * 3.4))); b = tan_min(b, max(0, 1 - k / .1))
    rieng = t >= TRO and not (tai and t - BUNG - .12 > .37)      # game: lúc thành tro, lúc hiện ra trong lửa thì người là hình riêng
    if GAME: XUAT['an'] = int(rieng); vat.append((cy - .01, lambda: ng(cx, cy, cao)))
    if (song_ or tai) and (rieng or not GAME): vat.append((cy, lambda b=b: dan(P, b, cx - 2 * fx, cy - 2 * fy - cao)))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# chiêu 4 Ráng Đỏ (duyệt phác lần 2 C 21/12): mốc khung xem BO['kn4_rang_do'] trong tools/chieu_dao_nu.py
M4 = dict(gio=1, ghim=6, bo=8, l1=11, k1=14, hat=16, l2=19, k2=21, xoay=26, l3=40, k3=42, gio2=44, tu=48, chem=56, l4=59, k4=62, ve=65, xong=71)
QUAI4 = {'east': [(0, 4.2, .3), (1, 5.4, -1.1), (2, 5.8, 1.5), (0, 7.2, -.5), (1, 7.6, .9)], 'doc': [(0, 4.0, .5), (1, 5.2, -1.5), (2, 5.7, 1.7), (0, 7.2, -.4), (1, 7.7, 1.2)]}
VM = 15.5; DRD = 'rang_do/p_dai_2_0.png'      # lưỡi mây bay (m mỗi giây); dải màu ráng chiều cho lưỡi chém


def _muot():      # nhiễu mượt 0..1, mép tan cong như sợi mây, không ra ô vuông
    if '_rs' not in _m:
        from scipy.ndimage import gaussian_filter as gf
        a = gf(_rn, (2.2, 5), mode='wrap') + .55 * gf(np.roll(_rn, 91, 0), (1., 2.2), mode='wrap'); _m['_rs'] = np.argsort(np.argsort(a, axis=None)).reshape(a.shape) / a.size
    return _m['_rs']


def diu(a, k, mau=(52, 20, 58)):      # làm dịu lớp nền để người nổi lên
    b = np.array(a).astype(float); b[..., :3] += (np.array(mau) - b[..., :3]) * k; return Image.fromarray(b.astype(np.uint8))


def may(ten, t, lech=0):      # khung mây đi tới rồi đi lui, bỏ các khung lệch màu
    n = {'mayxa': 7, 'maygan': 5}[ten]; i = (int(t * 7) + lech) % (2 * n - 2); return hu(ten, 'rang_do')[i if i < n else 2 * n - 2 - i]


def mo_may(a, q, tan_=0., seed=0):      # mây mở ra từ giữa sang hai bên (q 0..1), tan thành sợi từ hai đầu vào (tan_ 0..1)
    A = np.array(a); H_, W_ = A.shape[:2]; y, x = np.mgrid[:H_, :W_]; u = np.abs(x - W_ / 2) / (W_ / 2); n = np.roll(_muot(), seed * 53, 1)[y, x]; A[(u > q * 1.35 - .3 * n) | (.45 * (1 - u) + .75 * n < tan_ * 1.2), 3] = 0; return Image.fromarray(A)


def may_vun(P, vat, x, y, v, dai, so, toa, bay, lp, z=.8, seed=0, huong=0., nd=0.):      # vụn mây cuộn trôi chậm rồi teo nhỏ. bay: dâng lên, huong: trôi ngang
    if not 0 <= v < dai: return
    if 'manh' not in _m:
        from scipy.ndimage import label
        A = np.array(anh('rang_do/p_manh_2_0.png')); L, n = label(A[..., 3] > 0, np.ones((3, 3))); _m['manh'] = [Image.fromarray(np.where((L == i)[..., None], A, 0).astype(np.uint8)).crop(Image.fromarray(((L == i) * 255).astype(np.uint8)).getbbox()) for i in range(1, n + 1) if (L == i).sum() > 60]
    R_ = np.random.default_rng(seed); u = v / dai; e = 1 - (1 - u) ** 2.4
    for i in range(so):
        g, q, f_, z_, tre, tt = R_.random(6); goc = TAU * (i + .7 * g) / so; rr = toa * (.3 + .7 * q) * (.25 + .75 * e); zz = z * (.55 + .55 * z_) * min(1, 2.2 * (1 - u))
        if zz > .2: c = co(_m['manh'][1 + int(tt * 997) % (len(_m['manh']) - 1)], nac(zz)); c = c.transpose(Image.FLIP_LEFT_RIGHT) if i % 2 else c; vat.append((lp, lambda c=c, px=x + rr * np.cos(goc) + huong * e * (.4 + .6 * tre), py=y + rr * .6 * np.sin(goc) - bay * u * (.5 + .7 * tre) + 4 * np.sin(TAU * (v + f_)), nd=nd: giua(P, c, px, py)))


def luoi_may(h, k, t, z, v, xa=999):      # lưỡi đao mây. k 0 bổ xuống, 1 hất lên, 2 quét ngang (nằm bẹt), 3 nhát lớn. Trả (ảnh, điểm mũi lưỡi). v giây từ lúc phóng, xa: điểm màn tính từ người tới mũi lưỡi (đuôi mây không dài quá người)
    q = em(v / .09); i = int(t * 22) % 10
    if h == 'east': a = hu('luoi', 'rang_do')[i]; W = Image.new('RGBA', (440, 440)); W.paste(a, (220 - 188, 220 - 72)); sx, sy, g_ = [(1, .92, 13), (1, .92, -13), (1.08, .5, 0), (1, 1, 0)][k]
    else:
        a = hu('luoi_d', 'rang_do')[i]; W = Image.new('RGBA', (440, 440)); W.paste(a, (220 - 76, 220 - 163)); sx, sy, g_ = [(.9, .85, 15), (.9, .85, -15), (1.3, .7, 0), (1, .9, 0)][k]
        if h == 'north': W = W.transpose(Image.FLIP_TOP_BOTTOM)
    A = np.array(W); y, x = np.mgrid[:440, :440]; th = np.radians(g_); dx, dy = (x - 220) / (z * sx), (y - 220) / (z * sy); u = np.round(220 + dx * np.cos(th) + dy * np.sin(th)).astype(int); w = np.round(220 - dx * np.sin(th) + dy * np.cos(th)).astype(int); ok = (u >= 0) & (u < 440) & (w >= 0) & (w < 440); o = np.zeros_like(A); o[ok] = A[w[ok], u[ok]]
    d = (220 - x if h == 'east' else 220 - y if h == 'south' else y - 220) / z; n = _muot()[y % 400, x]; o[d > min(24 + 170 * q, 10 + xa / 2 / z) - 30 * n * (d > 22), 3] = 0; return Image.fromarray(o)      # đuôi mây mọc dài dần


def rang_do(P, h, X, Y, t, dau=False):
    f, gg, s0 = B[h]; S = lambda k: s0[M4[k]]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; vat = []; RUNG[h] = 0; H = lambda n_: hu(n_, 'rang_do')
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    di = lambda v: .35 * em((v - S('bo')) / .12) + .3 * em((v - S('hat')) / .12) + .45 * em((v - S('xoay')) / .3) - 1.0 * em((v - S('gio2')) / .26) + .9 * em((v - S('chem')) / .13)
    cx, cy = cho(di(t)); T_, mx, my = duong_mui(h); dm = lambda v: (lambda c: (c[0] + np.interp(v, T_, mx), c[1] + np.interp(v, T_, my)))(cho(di(v)))
    L = [S('l1'), S('l2'), S('l3'), S('l4')]; XE = L[3] + .02; D0 = [di(L[0]) + .9, di(L[1]) + .9, di(L[2]) + .9, di(L[3]) + .7]; XA = [8.6, 8.6, 8.6, 9.2]; HN = [1.15, 1.15, 1.75, 2.5]
    # --- trời chiều sau lưng: nền tối tím, mặt trời mọc lên khỏi mây, hai tầng mây mở ra
    sx, sy = X - (26 if h == 'east' else 0), Y - 8; mo = em((t - S('gio') - .15) / .26); hut = em((t - S('tu') + .06) / .34); tan_ = max(0, (t - XE - .42) / .6)
    toi_ = .34 * mo * (1 - em((t - XE - .3) / .5))
    if toi_ > .02: b = toi(380, 230, toi_); vat.append((-9.9e3, lambda b=b, nd=0.: giua(P, b, sx, sy - 90)))
    if t > S('gio') - .05 and tan_ < 1:
        ZS = .86; b = diu(co(anh('rang_do/p_troil_3_0.png'), ZS), .12); R_ = b.width; dy = 120 * (1 - mo); tam = (sx, sy - 128 + dy); gc = -38 if h != 'north' else -142      # gc: góc nhát xẻ
        vq = t - XE; c = b
        if t < S('gio') + .45: c = Image.fromarray(np.where((np.mgrid[:R_, :R_][0] * 2 < R_ - dy + 4)[..., None], np.array(b), 0).astype(np.uint8))
        if vq < 0 and mo > .02: vat.append((-9.6e3, lambda b=c, nd=0.: giua(P, b, *tam)))
        elif vq >= 0:      # hai nửa mặt trời trượt dọc theo đường xẻ và tách ra, rồi tan thành vụn mây
            th = np.radians(gc); ux, uy = np.cos(th), np.sin(th); yy, xx = np.mgrid[:R_, :R_] - R_ / 2; ben = -uy * xx + ux * yy; qx = 1 - (1 - min(1, vq / .5)) ** 3; n = _muot()[:R_, :R_]
            for sg in (-1, 1):
                A = np.array(b); A[(ben * sg < 1) | (n < tan_ * 1.1), 3] = 0; A[(ben * sg < 4) & (A[..., 3] > 0), :3] = (255, 244, 196); kx, ky = tam[0] + sg * (-uy * 15 + ux * 26) * qx, tam[1] + sg * (ux * 15 + uy * 26) * qx; vat.append((-9.6e3, lambda A=Image.fromarray(A), kx=kx, ky=ky, nd=0.: giua(P, A, kx, ky)))
            if vq < .2: a_ = anh('phac_dnu4/chi_0.png'); a_ = a_.crop(a_.getbbox()); a_ = co(a_, 1.5 * min(1, .3 + vq / .05), max(.4, 2.2 * (1 - vq / .2))).rotate(-gc, resample=0, expand=True); vat.append((-9.5e3, lambda a_=a_, nd=0.: giua(P, a_, *tam)))
        thua = .62 * hut + tan_; dr = 7 * t
        for ten, ox, oy, lat, z_, lp, sd in (('mayxa', -96, -74, 0, .95, -9.7e3, 1), ('mayxa', 104, -66, 1, .95, -9.7e3, 2), ('mayxa', 6, -50, 1, 1.1, -9.4e3, 3), ('maygan', -10, -18, 0, 1.1, -9.3e3, 4)):
            q = em((t - S('gio') + .03 - .02 * sd) / .3); A = may(ten, t, sd)
            A = A.transpose(Image.FLIP_LEFT_RIGHT) if lat else A
            if thua < 1 and q > 0: b = diu(mo_may(co(A, z_), q, min(1, thua), sd), .34 if ten == 'maygan' else .3); vat.append((lp, lambda b=b, ox=ox, oy=oy, z_=z_, lat=lat, nd=0.: giua(P, b, sx + ox * q + (dr if lat else -dr) - (0 if lat else -10), sy + oy)))
    may_vun(P, vat, sx, sy - 60, t - S('gio') - .1, .9, 7, 250, 26, -9.2e3, .8, 3); may_vun(P, vat, sx, sy - 130, t - XE - .34, 1.0, 12, 190, 50, -9.2e3, .95, 9)
    # --- mây tụ về lưỡi đao: cuộn xoáy nhỏ dần vào mũi đao, lưỡi sáng rực
    v = t - S('gio2') - .1; hv = L[3] - .06 - S('gio2') - .1
    if 0 <= v < hv:
        u = v / hv; px, py = dm(t); b = H('cuon')[1 + int(t * 26) % 12].rotate(-520 * v, resample=0); z_ = (.92 - .6 * u) * em(v / .12) * (1 if u < .86 else (1 - u) / .14); A = np.array(b); n = _rn[:176, :176]; yy, xx = np.mgrid[:176, :176] - 88; rr = np.hypot(xx, yy) / 88; A[(n < .25 * rr) | (rr > 1.02 - .25 * n), 3] = 0
        if z_ > .08: b = co(Image.fromarray(A), z_); vat.append((cy - .7, lambda b=b, px=px, py=py: giua(P, b, px, py)))
    # --- lưỡi chém quanh người, màu ráng chiều
    for v0, ten in ((S('bo') + .01, 'bo'), (S('hat') + .01, 'len'), (S('chem') + .01, 'bo')):
        w_ = t - v0; lon = v0 > S('tu')
        if 0 <= w_ < .34:
            q = 1 - (1 - min(1, w_ / .1)) ** 1.7; tn_ = max(0, (w_ - .13) / .2); ox, oy, rx, ry, a0, a1 = CUNG[ten][h]; k = 1.12 if lon else .98; b0, b1 = luoi_chem(P.size, (cx + ox, cy + oy), rx * k, ry * k, a0 + (a1 - a0) * q, abs(a1 - a0) * q * (1 - .5 * tn_), 1 if a1 > a0 else -1, .6 if lon else .46, tn_, DRD); lop = -.6 if h == 'north' else .6; vat += [(cy + lop, lambda b=b: dan(P, b, 0, 0)) for b in (b0, b1) if abs(a1 - a0) * q > 80]
    w_ = t - S('xoay')
    if 0 <= w_ < .5:
        tx_ = S('l3') - S('xoay'); q = min(1, w_ / tx_); tn_ = max(0, (w_ - tx_ - .02) / .18); b0, b1 = luoi_chem(P.size, (cx, cy - 52), 152, 62, G0[h] + 360 * q, 230 * min(1, q * 2.2) * (1 - .4 * tn_), 1, .5, min(1, tn_), DRD); vat += [(cy - .6, lambda b=b0: dan(P, b, 0, 0)), (cy + .6, lambda b=b1: dan(P, b, 0, 0))]
    for v0, luc in ((L[0], 3), (L[1], 3), (L[2], 5), (L[3], 11)):
        if 0 <= t - v0 < .2: RUNG[h] = round(luc * (1 - .7 * (t - v0) / .2))
    # --- bốn lưỡi đao mây bay đi
    for k in range(4):
        v = t - L[k]; d = D0[k] + VM * v; z_ = (.66, .66, .82, 1.22)[k] * (1 if h == 'east' else .8)
        if v >= 0 and d < XA[k] + 2.2:
            b = luoi_may(h, k, t, z_ * (.55 + .45 * em(v / .1)), v, abs((cho(d)[0] - cx) if hx else (cho(d)[1] - cy))); tn_ = max(0, (d - XA[k]) / 2.2); b = tan_min(b, tn_ * 1.05) if tn_ > 0 else b; x, y = cho(d, 0); ca = (64, 56, 46, 62)[k]
            vat.append((y - .4, lambda b=b, x=x, y=y - ca, nd=d: giua(P, b, x, y)))
        for m_ in range(3 if k < 3 else 4):      # vụn mây rơi lại dọc đường bay
            dd = D0[k] + 1.2 + 1.9 * m_; x, y = cho(dd, 0); may_vun(P, vat, x, y - 52, v - (dd - D0[k]) / VM - .03, .55, 2 if k < 3 else 4, 34 if k < 3 else 70, 22, y - 1, .6 if k < 3 else .9, 17 + 7 * k + m_, 26 * hx, dd)
    # --- địch
    Q = [(3, 5.2, 0.)] if dau else QUAI4['east' if h == 'east' else 'doc']
    for j, (loai, cd, cl) in enumerate(Q):
        d_, l_ = cd, cl; cao_ = 0; lac = 0; g_ = 0; tr = 0.; ch_ = (48, 64); trung_ = []
        if loai == 3:      # Chu Dã: lao vào, trúng nhát một, né nhát hai, nhát ba quét ngang không né được, xông tới lúc cô lùi lại, trúng nhát lớn: trượt dài rồi khuỵu
            d_ = 7.0 - 1.9 * min(1, t / L[0]); h1 = L[0] + (d_ - D0[0]) / VM; h3 = L[2] + (4.9 - D0[2]) / VM; h4 = L[3] + (3.9 - D0[3]) / VM; ne = em((t - h1 - .2) / .12) * (1 - em((t - L[2] - .02) / .12)); l_ = 1.9 * ne; trai = None
            TX = S('gio2') + .12
            if t < h1: c, ch_ = nguoi('chay', int(t * 24))
            elif t < h1 + .19: c, ch_ = nguoi('trung', min(7, 2 + int((t - h1) / .05))); d_ = 5.1 + .35 * em((t - h1) / .12)
            elif t < h3: c, ch_ = nguoi('chay', int(t * 26)); d_ = 5.45 - .55 * em((t - h1 - .19) / .3); cao_ = 26 * np.sin(np.pi * min(1, max(0, (t - h1 - .2) / .18)))
            elif t < TX + .04: c, ch_ = nguoi('trung', min(7, 2 + int((t - h3) / .05))); d_ = 4.9 + .75 * em((t - h3) / .2)
            elif t < h4: c, ch_ = nguoi('chay', int(t * 24)); d_ = 5.65 - 1.75 * min(1, (t - TX - .04) / (h4 - TX - .04))
            else: kb = t - h4; d_ = 3.9 + 2.5 * (1 - (1 - min(1, max(0, kb - .07) / .5)) ** 2.4); c, ch_ = nguoi('trung', 3 if kb < .12 else 4 if kb < .3 else 5 if kb < .5 else min(7, 6 + int((kb - .5) / .12))); g_ = -13 * em((kb - .06) / .07) * (1 - em((kb - .36) / .2)); lac = 2 * np.sin(t * 50) * (.55 < kb < 1.1)
            trung_ = [h1, h3, h4]; x, y = cho(d_, l_); trai = x > cx
            if t >= h4 + .07 and t < h4 + .62: may_vun(P, vat, *cho(4.3 + 1.0 * em((t - h4) / .5), .1), t - h4 - .1, .5, 5, 40, 10, y + 1, .55, 71, -20)
        else:
            d_ += .5 * (1 - min(1, t / L[0])); tong = 0; gan = None
            for k in range(4):
                v0 = L[k] + (cd - D0[k]) / VM
                if abs(cl) < HN[k] + .25: trung_.append(v0); tong += (.22, .22, .4, 0)[k] * em((t - v0) / .16); gan = (k, v0) if t >= v0 else gan
            d_ += tong; c = quai(loai, int(t * 7 + j) % 3)
            if gan and gan[0] < 3 and t - gan[1] < .5: c = quai(loai, int(t * 9 + j) % 2, True) if (gan[0] + j) % 2 else quai(loai, 2 + int(t * 9) % 3, True); g_ = -10 * hx * em((t - gan[1]) / .05) * (1 - em((t - gan[1] - .16) / .15)); lac = 2 * np.sin(t * 46 + j)
            elif gan and gan[0] == 3:
                kb = t - gan[1]; kieu = (1, 2, 0, 1, 0)[j]; d_ += (.5, 1.4, .9)[kieu] * em(kb / .42)
                if kieu == 0: c = quai(loai, int(t * 10) % 2, True); g_ = -20 * (hx or (1 if cl > 0 else -1)) * em(kb / .06) * (1 - em((kb - .4) / .25)); lac = 2 * np.sin(t * 45) * (kb > .35)
                elif kieu == 1: c = quai(loai, min(9, 5 + int(kb / .07)), True)
                else: c = quai(loai, 2 + int(t * 9) % 3, True); cao_ = 34 * np.sin(np.pi * min(1, kb / .34)); g_ = 30 * np.sin(np.pi * min(1, kb / .4)) * (1 if cl > 0 else -1)
            x, y = cho(d_, l_); trai = x > cx
        tr = max([.8 - 9 * (t - v0) for v0 in trung_ if 0 <= t - v0 < .07] + [0])
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if trai else c; ch_ = (c.width - ch_[0], ch_[1]) if trai else ch_; c = kim(c, tr) if tr > 0 else c
        if abs(g_) > 3: W_ = Image.new('RGBA', (300, 300)); W_.paste(c, (round(150 - ch_[0]), round(200 - ch_[1]))); c = W_.rotate(g_, resample=0, center=(150, 200)); ch_ = (150, 200)
        vat.append((y, lambda c=c, x=x, y=y, lac=lac, ch_=ch_, cao_=cao_: dan(P, c, x + lac - 2 * ch_[0], y - 2 * ch_[1] - cao_)))
        for i, v0 in enumerate(trung_):
            v = t - v0; lon = i == len(trung_) - 1 and v0 > L[3]
            if 0 <= v < .2 and not lon: b = tan_min(co(vang(H('no')[min(3, int(v * 22))]), .62), max(0, (v - .08) / .12)); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 50)))
            if lon and dau and 0 <= v < .5: b = H('xe')[min(9, int(v * 22))]; b = co(tan_min(b, max(0, (v - .26) / .24)), .92); xx_, yy_ = cho(3.95 + .7 * em(v / .3), 0); vat.append((y + (2 if v < .12 else -1), lambda b=b, xx_=xx_, yy_=yy_: giua(P, b, xx_, yy_ - 62)))
            if lon and not dau and 0 <= v < .2: b = tan_min(co(vang(H('no')[min(3, int(v * 22))]), .8), max(0, (v - .08) / .12)); vat.append((y + 2, lambda b=b, x=x, y=y: giua(P, b, x, y - 50)))
    if not dau and not GAME:      # nhát lớn giữa bầy: mây bị xẻ đôi một lần
        v = t - L[3] - (5.6 - D0[3]) / VM
        if 0 <= v < .5: b = co(tan_min(H('xe')[min(9, int(v * 22))], max(0, (v - .26) / .24)), 1.15); x, y = cho(5.8, 0); vat.append((y + (3 if v < .1 else -60), lambda b=b, x=x, y=y: giua(P, b, x, y - 60)))
    a = f[cur]; k = max(0, 1 - abs(t - S('gio') - .3) / .12) * .35; k = max(k, .5 * hut * (t < L[3]) * (.6 + .4 * np.sin(t * 40)))
    if k > .03:      # lưỡi đao bắt sáng ráng chiều
        b = np.array(a).astype(float); m = (b[..., 3] > 0) & (b[..., 0] > 190) & (b[..., 0] - b[..., 2] > 100) & (b[..., 1] < 150); b[m, :3] += (np.array([255, 236, 170]) - b[m, :3]) * k; a = Image.fromarray(b.astype(np.uint8))
    vat.append((cy, lambda a=a: ng(cx, cy) if GAME else dan(P, a, cx - 2 * CH[0], cy - 2 * CH[1])))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# chiêu 5 Lạc Nhật (user chọn 21/12). Cả cảnh thành biển hoàng hôn, người thành bóng đen viền vàng, một nhát, im lặng, mặt trời rơi xuống biển, vệt chém bùng lửa, bức tranh cháy lan ra trả lại sân đấu
M5 = dict(ha=1, cho=7, chem=15, im=16, thu=24, no=30, ve=32, xong=39)
QUAI5 = {'east': [(0, 3.3, .2), (1, 4.3, -1.0), (2, 4.8, 1.3), (0, 6.0, -.3), (1, 6.6, .9)], 'doc': [(0, 3.3, .5), (1, 4.3, -1.8), (2, 4.9, 2.0), (0, 6.2, -.5), (1, 6.7, 1.5)]}
HC = 190; LN = 'lac_nhat/'      # hàng chân trời trong ảnh cảnh


def bong(c, k, sx):      # hóa bóng đen, viền vàng phía mặt trời (sx: mặt trời bên phải 1, bên trái -1, ngay sau 0)
    if k <= .02: return c
    A = np.array(c); m = A[..., 3] > 120; l = A[..., :3].mean(-1, keepdims=True) / 255; den = np.array([30, 9, 30]) + l * np.array([58, 16, 22]); b = A.astype(float)
    tren = m & ~np.roll(m, 1, 0); ben = m & ~np.roll(m, 1 if sx < 0 else -1, 1) if sx else np.zeros_like(m); den = np.where(ben[..., None], (255, 176, 70), np.where(tren[..., None], (255, 208, 112), den)); b[..., :3] += (den - b[..., :3]) * k; return Image.fromarray(b.astype(np.uint8))


def bo_den(a):      # bỏ viền đen của lửa
    b = np.array(a); b[b[..., :3].max(-1) < 84, 3] = 0; return Image.fromarray(b)


def soi_nuoc(c, t, mo, dep=.62):      # bóng lật trên mặt nước, gợn theo hàng
    A = np.array(c.resize((c.width, max(1, round(c.height * dep))), 0))[::-1].copy(); H_ = A.shape[0]
    for y in range(H_): A[y] = np.roll(A[y], round((.6 + 2.4 * y / H_) * np.sin(y * .85 + t * 7)), 0)
    y = np.arange(H_)[:, None]; A[..., 3] = (A[..., 3] > 120) * 255 * mo * np.clip(1.05 - y / H_, 0, 1) * ((y + int(t * 9)) % 5 != 0); return Image.fromarray(A.astype(np.uint8))


def mat_troi():
    if 'mt' not in _m:      # mặt trời: cắt tròn từ ảnh nền đen, lật cho vàng ở trên, đỏ ở dưới
        a = np.array(anh(LN + 'p_troiden_1_0.png')); yy_, xx_ = np.nonzero(a[..., :3].max(-1) > 60); cx_, cy_, r_ = (xx_.min() + xx_.max()) / 2, (yy_.min() + yy_.max()) / 2, (xx_.max() - xx_.min()) / 2; Y_, X_ = np.mgrid[:a.shape[0], :a.shape[1]]; a[..., 3] = (np.hypot(X_ - cx_, Y_ - cy_) < r_ - .5) * 255; _m['mt'] = co(Image.fromarray(a).crop((int(cx_ - r_), int(cy_ - r_), int(cx_ + r_) + 1, int(cy_ + r_) + 1)).transpose(Image.FLIP_TOP_BOTTOM), .62)
    return _m['mt']


def canh_ao(w, hh, ax, ay, rx, ry, q, sup, toi_, loa, t):      # mặt đất hóa mặt nước soi hoàng hôn (nửa cỡ): không che bản đồ. ax, ay: tâm; rx, ry: nửa rộng, nửa cao
    A = np.array(anh(LN + 'p_canh_2_0.png').convert('RGB')); y, x = np.mgrid[:hh, :w]; v_ = np.clip((y - ay + ry) / (2 * ry), 0, 1); yy = (HC + 7 + v_ * 122).astype(int); gon = np.round(1.6 * np.sin(y * 1.1 + t * 5)).astype(int); o = A[yy, np.clip(x - ax + 344 + gon - int(4 * t), 0, 687)].astype(float)
    b = np.array(co(mat_troi(), .8, .34).transpose(Image.FLIP_TOP_BOTTOM)).astype(float); bh, bw = b.shape[:2]; cy = ay - 1 - (ry + bh / 2 + 2) * sup + 14 * (1 - q)
    if toi_ > 0: l = o.mean(-1, keepdims=True) / 255; dem = np.array([30, 10, 44]) + l ** 1.5 * np.array([170, 46, 80]); o += (dem - o) * toi_ + np.array([20, -22, -24]) * toi_ * (1 - toi_) * 4; b[..., :3] += (b[..., :3] * [1, .52, .35] - b[..., :3]) * toi_
    for j in range(bh):
        yj = round(cy - bh / 2) + j
        if 0 <= yj < hh:
            c = b[j]; X_ = round(ax - bw / 2) + np.arange(bw) + round(1.8 * np.sin(j * .9 + t * 7)); m = (c[:, 3] > 0) & (X_ >= 0) & (X_ < w) & ((np.arange(bw) * 1.3 + j * 37 + 12 * np.sin(j + t * 6)) % 23 > 1 + 5 * (j / bh) ** 2); o[yj, X_[m]] = c[m, :3]
    if loa > 0: o += (np.array([255, 212, 146]) - o) * loa
    return o


def canh_ln(w, hh, hor, sx, q, sup, toi_, loa, t):      # cảnh nửa cỡ. hor: hàng chân trời, sx: tâm mặt trời, q: mặt trời nhô 0..1, sup: rơi xuống biển 0..1, toi_: đêm xuống, loa: chớp vàng
    A = np.array(anh(LN + 'p_canh_2_0.png').convert('RGB')); y, x = np.mgrid[:hh, :w]; yy = np.clip(y - hor + HC, 0, 383); gon = np.where(y > hor + 2, np.round(1.5 * np.sin(y * .8 + t * 5) * np.clip((y - hor) / 40, 0, 1)), 0).astype(int); o = A[yy, np.clip(x - w // 2 + 344 + gon - int(4 * t), 0, 687)].astype(float)
    mat_troi()
    b = np.array(_m['mt']).astype(float); R_ = b.shape[0]; len_ = min(92, 22 + hor - R_ / 2); cy = hor + 30 - len_ * q + (len_ - 30 + R_ / 2 + 4) * sup; top = round(cy - R_ / 2); hien = int(np.clip(hor - top, 0, R_))
    quang = np.clip(1 - np.hypot((x - sx) / 1.5, y - min(cy, hor)) / 150, 0, 1) * (1 - sup) * q; o += (np.array([255, 226, 140]) - o) * (quang ** 1.4 * .55)[..., None]
    if toi_ > 0:      # đêm xuống: trời tím than, còn dải than hồng ở chân trời
        l = o.mean(-1, keepdims=True) / 255; dem = np.array([26, 10, 40]) + l ** 1.5 * np.array([150, 40, 74]); k = np.exp(-np.abs(y - hor) / 13.)[..., None]; dem += (np.array([226, 84, 40]) - dem) * k * .75; o += (dem - o) * toi_ + np.array([20, -22, -24]) * toi_ * (1 - toi_) * 4; b[..., :3] += (b[..., :3] * [1, .52, .35] + [10, 0, 10] - b[..., :3]) * toi_
    if hien > 0:
        x0 = round(sx - R_ / 2); a0, a1 = max(0, -x0), min(R_, w - x0); t0 = max(0, -top); m = b[t0:hien, a0:a1, 3:] > 0; V = o[top + t0:top + hien, x0 + a0:x0 + a1]; V[:] = np.where(m, b[t0:hien, a0:a1, :3], V)
        for j in range(min(int(hien * .62), hh - hor - 2)):      # bóng mặt trời trên nước, nát thành vệt
            c = b[max(0, hien - 1 - int(j / .62))]; d = round((1 + j * .08) * np.sin(j * 1.1 + t * 8)); m = (c[:, 3] > 0) & ((np.arange(R_) * 1.3 + j * 37 + 12 * np.sin(j + t * 6)) % 19 > 2 + j * .12); X_ = x0 + np.arange(R_) + d; m &= (X_ >= 0) & (X_ < w); o[hor + 1 + j, X_[m]] += (c[m, :3] - o[hor + 1 + j, X_[m]]) * .55
    g = np.array(hu('nang', 'lac_nhat')[int(t * 12) % 10]); n_ = g.shape[0]; mo = q * (1 - sup) ** .7; hg = min(n_ - 10, hh - hor); x0 = round(sx - g.shape[1] / 2); V = o[hor:hor + hg, x0:x0 + g.shape[1]]; m = (g[10:10 + hg, :, 3] > 100) & (_rn[:hg, :g.shape[1]] < mo * 1.05); V[m] += (g[10:10 + hg, :, :3][m] - V[m]) * .85
    if loa > 0: o += (np.array([255, 212, 146]) - o) * loa
    return o


HUD_ = [(0, 0, 385, 125), (1135, 0, 1280, 165), (1028, 165, 1272, 278), (0, 590, 355, 712), (355, 635, 925, 720), (1075, 660, 1280, 720)]


def tren_ban_do(P, h, X, Y, t, ao):      # thử trên ảnh chụp bản đồ thật: có người thứ ba chạy tới. ao: True vũng hoàng hôn dưới chân, False phủ kín màn hình
    nen = _m.setdefault('nen_bd', Image.open('gen_ai/tong_hop/nen_thu_pvp.png').convert('RGBA')); P.paste(nen, (0, 0)); s = Image.open('nhan_vat/kim_kiem_di_chuyen.png').convert('RGBA') if 'k3' not in _m else None
    if s is not None: _m['k3'] = [s.crop((c_ * 112, 8 * 112, c_ * 112 + 112, 9 * 112)) for c_ in range(16)]; _m['k3d'] = [s.crop((c_ * 112, 2 * 112, c_ * 112 + 112, 3 * 112)) for c_ in range(16)]
    q = min(1, t / 1.5); c = _m['k3'][int(t * 20) % 16] if q < 1 else _m['k3d'][int(t * 8) % 16]; ve3 = lambda: dan(P, c, 1180 - 300 * q - 112, 592 - 176)
    if ao: lac_nhat(P, h, X, Y, t, dau=True, ao=True); ve3()
    else: ve3(); lac_nhat(P, h, X, Y, t, dau=True)
    for b in HUD_: P.paste(nen.crop(b), b[:2])


NGA_ = (0, 1, 2, 6, 7, 8)      # bỏ khung 3-5 dính vệt chém


def sach_vun(a):      # bỏ các đốm rời quanh người
    from scipy.ndimage import label
    A = np.array(a); L, n = label(A[..., 3] > 0, np.ones((3, 3))); k = np.bincount(L.ravel())[1:]; A[~np.isin(L, np.nonzero(k > 40)[0] + 1), 3] = 0; return Image.fromarray(A)


AO5 = {'east': (lambda X: round((X + 3.1 * NG) / 2), lambda Y: round((Y - 2) / 2), 146, 39), 'south': (lambda X: round(X / 2), lambda Y: round((Y + 3.7 * SA) / 2), 118, 60), 'north': (lambda X: round(X / 2), lambda Y: round((Y - 3.7 * SA) / 2), 118, 60)}      # vũng hoàng hôn (nửa cỡ): tâm, nửa rộng, nửa cao


def lac_nhat(P, h, X, Y, t, dau=False, ao=False):
    f, gg, s0 = B[h]; S = lambda k: s0[M5[k]]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; vat = []; RUNG[h] = 0; W_, H_ = P.size; w, hh = W_ // 2, H_ // 2
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * SA)
    C, N = S('chem'), S('no'); xa = 6.2 if dau and hx else 8.2 if hx or ao else 9.3; cx, cy = cho(xa * em((t - C) / .07)); v = t - C; n = t - N
    hor = {'east': Y - 128, 'south': 262, 'north': 262}[h] // 2; sx = w // 2 + (0 if hx else 0); yl = round(cho(0)[1] - 58 if hx else cho(4.0 if ao else 5.1)[1] - 46); tl = t if v < 0 else C + .14 * v if n < 0 else C + .14 * (N - C) + 1.3 * n      # tl: giờ của gió, lá, nước: gần như ngừng trôi sau nhát chém
    mo = em((t - .1) / .3); sup = em(v / .5) * .16 + .84 * np.clip((v - .3) / (N - C - .32), 0, 1) ** 2.2 if v > 0 else 0.; toi_ = np.clip((sup - .45) / .55, 0, 1) * .9; loa = max(0, .85 - abs(v - .035) / .055) if v > 0 else 0; dot = (n - .1) / .62
    y, x = np.mgrid[:hh, :w]; ns = _muot()[y % 400, x % 500]; con = np.ones((hh, w), bool); vien = np.zeros((hh, w), bool); con_lai = 0.
    if mo < 1: con = np.abs(y - hor) / hh < mo * 1.2 - .2 * ns; vien = con & (np.abs(y - hor) / hh > mo * 1.2 - .2 * ns - .02)
    if dot > 0: k = np.abs(y - yl / 2) / hh + .16 * np.abs(x - sx) / w + .2 * ns; con = k > dot * 1.15; vien = con & (k < dot * 1.15 + .035)
    ND5 = 3.1 if hx else 3.7; bg = mo * (1 - np.clip(dot * 1.5, 0, 1))      # người còn là bóng đen tới đâu
    if ao:      # bản trên bản đồ: vũng hoàng hôn dưới chân, hai cụm lau mọc ở mép, ánh nắng hắt nhẹ ra xung quanh
        ax, ay, rx, ry = AO5[h][0](X), AO5[h][1](Y), *AO5[h][2:]; ex = np.hypot((x - ax) / rx, (y - ay) / ry) + .14 * (ns - .5); con = ex < mo; vien = con & (ex > mo - .035)
        if dot > 0: k = np.abs(y - ay) / ry * .7 + .25 * np.abs(x - ax) / rx + .3 * ns; con &= k > dot * 1.3; vien = con & (k < dot * 1.3 + .07)
        if mo > 0 and dot < 1.1:
            o = canh_ao(w, hh, ax, ay, rx, ry, mo, sup, toi_, loa, tl); o[vien] = np.where((ns[vien] * 37 % 1 > .5)[:, None], (255, 224, 140), (244, 140, 50)); hat = np.clip(1.5 - np.hypot((x - ax) / rx, (y - ay) / (ry * 1.5)), 0, 1) * mo * (1 - np.clip(dot, 0, 1)); vat.append((-9.5e3, lambda m_=XUAT['dia'](2 * rx, 2 * ry * 1.5, (255, 120, 40), 78 / 255 * mo * (1 - np.clip(dot, 0, 1)) * (1 - .6 * toi_)), nd=ND5: giua(P, m_, 2 * ax, 2 * ay))) if GAME else None; G = np.zeros((hh, w, 4), np.uint8); G[..., :3] = (255, 120, 40); G[..., 3] = (np.floor(hat * 6) / 6 * 78 * (1 - .6 * toi_)).astype(np.uint8); G[con] = np.dstack([np.clip(o, 0, 255), np.full((hh, w), 255. if GAME else 238.)]).astype(np.uint8)[con]; vat.append((-9e3, lambda G=Image.fromarray(G), nd=ND5: dan(P, G, 0, 0, .93 if GAME else 1.)))
            a = co(hu('lau', 'lac_nhat')[int(tl * 9) % 10], .44); cao_l = round(a.height * em((t - .16) / .34) * (1 - np.clip(dot, 0, 1))); cat = np.clip(round(yl / 2) - (ay + 4 - a.height), 0, a.height)
            for tr_ in (0, 1):
                b = a.transpose(Image.FLIP_LEFT_RIGHT) if tr_ else a; bx = 2 * (ax + (rx - 16) * (1 if tr_ else -1)); by = 2 * ay + 8
                if cao_l > 3 and v < .02: vat.append((by, lambda b=b.crop((0, 0, b.width, cao_l)), bx=bx, by=by, nd=ND5: dan(P, b, bx - b.width, by - 2 * b.height)))
                elif cao_l > 3:
                    u = em((v - .1) / .5); r_ = max(0, v - .34); g_ = (8 * u + 60 * r_) * (1 if tr_ else -1); vat.append((by, lambda b=b.crop((0, cat, b.width, b.height)), bx=bx, by=by, nd=ND5: dan(P, b, bx - b.width, by - 2 * b.height)))
                    T_ = Image.new('RGBA', (240, 240)); T_.paste(b.crop((0, 0, b.width, cat)), (120 - b.width // 2, 120 - cat)); T_ = tan_min(T_.rotate(g_, resample=0), np.clip((r_ - .2) / .3, 0, 1)); vat.append((by + 1, lambda T_=T_, qx=bx + 16 * u * (-1 if tr_ else 1), qy=by - 2 * (a.height - cat) + 6 * u + min(90, 420 * r_ ** 2), nd=ND5: giua(P, T_, qx, qy)))
    elif mo > 0 and dot < 1.1:
        o = canh_ln(w, hh, hor, sx, mo, sup, toi_, loa, tl * 1.0); o[vien] = np.where((ns[vien] * 37 % 1 > .5)[:, None], (255, 214, 110), (240, 112, 34)); A = np.dstack([np.clip(o, 0, 255), con * 255.]).astype(np.uint8); vat.append((-9e3, lambda A=Image.fromarray(A): dan(P, A, 0, 0)))
        # lau sậy hai góc trước, bị chém đứt đúng ngang đường đao
        zl = .92 if hx else .8; moc = 1 - em((t - .16) / .34); Lp = Image.new('RGBA', (w, hh)); a = hu('lau', 'lac_nhat')[int(tl * 9) % 10]; a = a.crop((20, 0, 256, 176)); a = co(a, zl); yt = round(hh - a.height + 6 + a.height * moc); cat = np.clip(round(yl / 2) - yt, 0, a.height) if h != 'north' else round(a.height * .42)
        for tr_ in (0, 1):
            b = a.transpose(Image.FLIP_LEFT_RIGHT) if tr_ else a; x0 = w - b.width + round(b.width * .34) if tr_ else -round(b.width * .34)
            if v < .02 or cat <= 4: Lp.alpha_composite(b, (max(0, x0), yt), (max(0, -x0), 0)) if yt < hh else None
            else:
                Lp.alpha_composite(b.crop((max(0, -x0), cat, b.width, b.height)), (max(0, x0), yt + cat)); u = em((v - .1 - .05 * tr_) / .5); r_ = max(0, v - .34 - .06 * tr_); T_ = Image.new('RGBA', (w + 300, hh + 300)); T_.paste(b.crop((0, 0, b.width, cat)), (x0 + 150, yt + 150)); T_ = T_.rotate(-(5 * u + 46 * r_) * (1 if tr_ == 0 else -1), resample=0, center=(x0 + 150 + b.width / 2, yt + 150 + cat)); Lp.alpha_composite(T_.crop((150, 150, 150 + w, 150 + hh)).transform((w, hh), Image.AFFINE, (1, 0, -(1 if tr_ == 0 else -1) * 12 * u, 0, 1, -(3 * u + 230 * r_ ** 2))))
        A = np.array(Lp); A[~con, 3] = 0; vat.append((9e3, lambda A=Image.fromarray(A): dan(P, A, 0, 0)))
    # --- lá phong bay theo gió, đứng lại giữa không trung khi im lặng
    if t > .12 and n < .7:
        R_ = np.random.default_rng(5)
        for i in range(22 if hx else 16):
            p_, q_, z_, f_, w1, k_ = R_.random(6); gan = i % 5 == 0; zz = (.62 + .3 * z_) if gan else .2 + .24 * z_; px = ((p_ * 1.3 + tl * (.2 + .16 * z_) * (1.6 if gan else 1)) % 1.3 - .15) * W_; py = ((q_ * 1.2 + tl * (.07 + .06 * w1)) % 1.2 - .1) * H_ + 16 * np.sin(TAU * (tl * .6 + f_)); a = anh(LN + f'p_la_1_{(0, 3, 20, 22, 8, 24)[int(k_ * 6)]}.png'); zz *= min(1, (t - .12) / .2) * min(1, max(0, .7 - n) / .3)
            if ao: px, py = 2 * ax + (px / W_ - .5) * 660, 2 * ay - 190 + py / H_ * 230; zz *= .8
            if zz > .08: lat = .35 + .65 * abs(np.cos(TAU * (tl * .55 + w1))); c = co(a.rotate(tr15(360 * (f_ + tl * (.25 + .3 * w1) * (1 if i % 2 else -1))), resample=0), max(.04, nac(zz * lat)), max(.05, nac(zz))); c = diu(c, .42, (70, 8, 24)) if not gan else diu(c, .2, (90, 10, 20)); vat.append((9.1e3 if gan else -8e3, lambda c=c, px=px, py=py, nd=ND5: giua(P, c, px, py)))
    def ve(c, x, y, ch_, lech=0., lop=None, soi=True, mo_=1.):      # một người hoặc quái: bóng đen + bóng nước
        if GAME and c is f[cur] and soi:
            if bg > .1: r_ = np.array(soi_nuoc(bong(c, 1., 0).crop((0, 0, c.width, int(ch_[1]) + 2)), tl * 1.6, 1.)); r_[..., 3] = (r_[..., 3] > 255 * _rn[:r_.shape[0], :r_.shape[1]]) * 255; vat.append((-7e3 + y, lambda r_=Image.fromarray(r_), m_=.5 * bg: dan(P, r_, x - 2 * ch_[0], y - 4, m_)))
            vat.append((y, lambda: ng(x, y))); return
        if GAME: return
        d = bong(c, bg, 0 if abs(sx * 2 - x) < 60 else 1 if sx * 2 > x else -1) if bg > 0 else c
        if soi and bg > .1 and (ao or y > hor * 2): r_ = soi_nuoc(d.crop((0, 0, d.width, min(d.height, int(ch_[1]) + 2))), tl * 1.6, .5 * bg); vat.append((-7e3 + y, lambda r_=r_, x=x, y=y: dan(P, r_, x - 2 * ch_[0], y - 4)))
        vat.append((y if lop is None else lop, lambda d=d: dan(P, d, x + lech - 2 * ch_[0], y - 2 * ch_[1], mo_)))
    # --- đường chém: mảnh như sợi tóc, giữ nguyên trong im lặng rồi bùng lửa
    if 0 <= v and n < .14:
        a = anh('phac_dnu4/chi_0.png'); a = a.crop(a.getbbox()); q = min(1, .2 + v / .045); L_ = (640 if ao else W_ if hx else W_ * .96) / 2; day_ = (1.5 if v < .1 else max(.32, 1.5 - 8 * (v - .1))) if n < -.03 else 1.6; b = a.resize((max(4, round(L_ * q)), max(2, round(a.height * day_))), 0); lx = 2 * ax - L_ + L_ * q if ao else L_ * q if hx else W_ / 2; vat.append((cy + 1 if v < .12 else -6e3, lambda b=b, lx=lx, nd=ND5: giua(P, b, lx, yl, 1. if v < .16 or n > -.03 else max(.5, 1 - 2 * (v - .16)))))
    if n >= 0:
        for i, (ox, tre, z_) in enumerate(((0, 0, 1.12), (-200, .05, .86), (200, .05, .86), (-380, .1, .62), (380, .1, .62))):
            u = n - tre; b = hu('vet', 'lac_nhat')
            if 0 <= u < .5 and ((hx and not ao) or i < 3): tam = (cho(3.7 if dau or ao else 5.0)[0] if hx else X) + ox * (1 if not (dau or ao) else .8); c = tan_min(bo_den(b[min(8, int(u * 18))]), max(0, (u - .28) / .22)); c = co(c, z_ * (.7 + .3 * em(u / .06)) * (.82 if ao else 1)); vat.append((yl + (90 if u < .07 else -40) - i, lambda c=c, tam=tam, nd=ND5: giua(P, c, tam, yl)))
        if n < .26: RUNG[h] = round(10 * (1 - n / .26))
    # --- địch: đứng sững trong im lặng, lửa bùng mới ngã, mỗi con một kiểu
    Q = [(3, 3.5, 0.)] if dau else QUAI5['east' if hx else 'doc']
    for j, (loai, cd, cl) in enumerate(Q):
        d_, l_, lac, g_, ch_ = cd, cl, 0., 0., (48, 64); tr = max(0, .9 - 7 * (n - .02 * j)) if n - .02 * j >= 0 else 0; m_ = n - .06 - .05 * j
        if loai == 3:
            d_ = 7.2 - 3.7 * min(1, t / C); c, ch_ = nguoi('chay', int(min(t, C) * 22))
            if m_ >= 0: c, ch_ = nguoi('trung', 3 if m_ < .1 else 4) if m_ < .2 else (lambda q: (sach_vun(q[0]), q[1]))(nguoi('nga', NGA_[min(5, int((m_ - .2) / .075))])); d_ -= .5 * em(m_ / .3)
        else:
            d_ += .5 * (1 - min(1, t / C)); c = quai(loai, int(min(t, C) * 7 + j) % 3); kieu = (1, 0, 2, 1, 0)[j]
            if m_ >= 0:
                if kieu == 1: c = quai(loai, min(9, 5 + int(m_ / .08)), True)
                elif kieu == 0: c = quai(loai, 2 + int(m_ * 9) % 3, True) if m_ < .42 else quai(loai, min(8, 5 + int((m_ - .42) / .1)), True); lac = 3 * np.sin(m_ * 22) * (m_ < .42)
                else: c = quai(loai, int(m_ * 10) % 2, True) if m_ < .55 else quai(loai, min(9, 5 + int((m_ - .55) / .09)), True); d_ += .7 * em(m_ / .4) * (1 if hx else .6); g_ = -12 * em(m_ / .06) * (1 - em((m_ - .35) / .2))
        x_, y_ = cho(d_, l_); c = c.transpose(Image.FLIP_LEFT_RIGHT) if hx or x_ > X else c; ch_ = (c.width - ch_[0], ch_[1]) if (hx or x_ > X) else ch_; c = kim(c, tr) if tr > 0 and bg < .95 else c
        if abs(g_) > 3: Z_ = Image.new('RGBA', (300, 300)); Z_.paste(c, (round(150 - ch_[0]), round(200 - ch_[1]))); c = Z_.rotate(g_, resample=0, center=(150, 200)); ch_ = (150, 200)
        ve(c, x_, y_, ch_, lac)
    # --- cô: ba bóng lướt rồi đứng im ở phía sau địch
    if 0 <= v < .2:
        for i in range(7):
            q = (i + .5) / 7; mo_ = .75 * (1 - v / .2) * (.35 + .65 * q) - .25 * (1 - q) * v / .1
            if mo_ > .06: ve(f[M5['chem']], *cho(xa * q), CH, lop=cho(xa * q)[1] - .5, soi=False, mo_=mo_)
    ve(f[cur], cx, cy, CH)
    if hx or h == 'south':      # lưỡi đao lóe một ánh trước nhát chém
        T_, mx, my = duong_mui(h); u = t - (C - .2)
        if 0 <= u < .2: z_ = .95 * np.sin(np.pi * u / .2); b = co(anh(LN + 'p_loe_1_3.png'), max(.1, z_)); px, py = cx + np.interp(t, T_, mx), cy + np.interp(t, T_, my); vat.append((cy + 2, lambda: giua(P, b, px, py)))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


CHIEU = {'5': ('kn5_lac_nhat', 'Lạc Nhật', lac_nhat), '5_bd': ('kn5_lac_nhat', '', lambda *a: tren_ban_do(*a, ao=True)), '5_kin': ('kn5_lac_nhat', '', lambda *a: tren_ban_do(*a, ao=False)), '5_ao': ('kn5_lac_nhat', 'Lạc Nhật trên bản đồ', lambda *a: lac_nhat(*a, ao=True)), '5_dau': ('kn5_lac_nhat', 'Lạc Nhật, đấu 1 đối 1', lambda *a: lac_nhat(*a, dau=True)), '4': ('kn4_rang_do', 'Ráng Đỏ', rang_do), '4_dau': ('kn4_rang_do', 'Ráng Đỏ, đấu 1 đối 1', lambda *a: rang_do(*a, dau=True)), '1': ('kn1_hoa_sat', 'Hoa Sắt', hoa_sat), '2': ('kn2_co_lua', 'Cờ Lửa', co_lua), '2_dau': ('kn2_co_lua', 'Cờ Lửa, đấu 1 đối 1', lambda *a: co_lua(*a, dau=True)),
         '3': ('kn3_niet_ban', 'Niết Bàn', niet_ban), '3_dau': ('kn3_niet_ban', 'Niết Bàn, đấu 1 đối 1', lambda *a: niet_ban(*a, dau=True))}
NHIP5 = {h: [.05] + [.045] * 6 + [.055] * 8 + [.09] + [.052] * 8 + [.05] * 7 + [.36] + [.045] * 7 + [.6] for h in HU}; NHIP5_dau = NHIP5_ao = NHIP5_bd = NHIP5_kin = NHIP5
NHIP4 = {h: [.05] + [.04] * 5 + [.05, .06] + [.02] * 6 + [.055, .05] + [.02] * 5 + [.055, .05] + [.022] * 3 + [.018] * 16 + [.06, .06] + [.045] * 4 + [.05] * 8 + [.02] * 6 + [.1, .09, .1] + [.045] * 6 + [1.0] for h in HU}; NHIP4_dau = NHIP4
NHIP3 = {h: [.05] + [.034] * 4 + [.1] + [.028] * 5 + [.11, .09] + [.032] * 5 + [1.95] + [.045] * 6 + [.16] * 8 + [.035] * 6 + [.07] * 8 + [.04] * 7 + [.75] for h in HU}; NHIP3_dau = NHIP3
NHIP2 = {h: [.04] + [.038] * 6 + [.07] * 2 + [.045] + [.021] * 8 + [.055, .045, .04, .04] + [.0205] * 18 + [.055, .05, .04] + [.036] * 6 + [.04] * 2 + [.022] * 3 + [.055, .05, .05] + [.045] * 4 + [.045] * 6 + [1.85] for h in HU}; NHIP2_dau = NHIP2
NHIP1 = {h: [.05] + [.034] * 6 + [.045] * 5 + [.04, .036, .03, .026, .024, .024, .024, .024, .026, .03] + [.045] * 4 + [.055, .06] + [.02] * 5 + [.05, .045, .045, .04] + [.02] * 5 + [.05, .045, .045, .045] + [.032, .03, .028, .028, .034] + [.019] * 16 + [.0165] * 16 + [.055] * 4
         + [.034, .034, .04, .05] + [.06, .06, .05] + [.02] * 5 + [.06] * 8 + [.046] * 6 + [.05] * 8 + [.042] * 7 + [.4] for h in HU}
KH = {'5_ao': ([('east', 1000, 310, 400, 'ngang'), ('south', 700, 350, 260, 'xuống'), ('north', 700, 350, 520, 'lên')], 620), '5_bd': ([('east', 1280, 472, 480, '')], 720), '5_kin': ([('east', 1280, 472, 480, '')], 720),
      '5': ([('east', 1060, 310, 440, 'ngang'), ('south', 760, 380, 350, 'xuống'), ('north', 760, 380, 610, 'lên')], 660), '5_dau': ([('east', 1060, 330, 440, 'ngang')], 620),
      '4': ([('east', 1060, 345, 460, 'ngang'), ('south', 760, 380, 340, 'xuống'), ('north', 760, 380, 600, 'lên')], 680), '4_dau': ([('east', 1100, 390, 440, 'ngang')], 620),
      '1': ([('east', 900, 170, 450, 'ngang'), ('south', 800, 350, 330, 'xuống'), ('north', 800, 350, 600, 'lên')], 660),
      '2': ([('east', 1040, 400, 420, 'ngang'), ('south', 900, 380, 350, 'xuống'), ('north', 900, 500, 570, 'lên')], 680), '2_dau': ([('east', 1040, 330, 440, 'ngang')], 680),
      '3': ([('east', 940, 330, 480, 'ngang'), ('south', 860, 430, 440, 'xuống'), ('north', 860, 430, 590, 'lên')], 720), '3_dau': ([('east', 1040, 350, 500, 'ngang')], 700)}
DUOI = {'5_ao': .05, '5_bd': .05, '5_kin': .05, '5': .05, '5_dau': .05, '4': .05, '4_dau': .05, '1': .1, '2': .05, '2_dau': .05, '3': .05, '3_dau': .05}


def nap(so):
    don = CHIEU[so][0]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/hoa_dai_dao_nu/{don}/lan30/{h}/*.png'); f = f + [f[-1]]; gg = NH[h] + [.05]; assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    return int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)


def khung(a):      # một khung GIF
    so, k = a; _, ten, ve = CHIEU[so]; O, cao = KH[so]
    if not B: nap(so)
    W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
    for h, rg, X, Y, chu in O:
        P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = Image.fromarray(np.array(P)[np.clip(np.arange(cao) - round(r * .6 * (-1) ** (k // 3)), 0, cao - 1)][:, np.clip(np.arange(rg) - round(r * (-1) ** (k // 2)), 0, rg - 1)]) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (đao nữ), {chu}' if ten else '', font=F, fill='white'); ox += rg
    return W.convert('RGB')


if __name__ == '__main__':      # 1 (dựng GIF) | 1 soi 10,20,30 ảnh.png (chỉ dựng vài khung để soi)
    from concurrent.futures import ProcessPoolExecutor
    so = sys.argv[1]; n = nap(so); I = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(n); print(n, n * DT)
    with ProcessPoolExecutor(6) as ex: A = list(ex.map(khung, [(so, min(k, n - 1)) for k in I], chunksize=4))
    if len(sys.argv) > 3:
        r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(A): V.paste(a.resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[4])
    else:
        P = [a.quantize(230, dither=0) for a in A]
        for e, ms in (('', 20), ('_cham', 60)): P[0].save(f'gen_ai/tong_hop/dao_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
