"""Ảnh động chiêu quạt nữ (Lam Tuyền, Thủy), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_quat_nu.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Quạt = phái CẬN CHIẾN: cô tự tay đánh bằng quạt, đứng sát quái. Dùng chung máy dựng với quạt nam / trượng nam.
Hiệu ứng từ gen_ai/ket_qua/thuy/<bộ>/ (PixelLab), ở đây chỉ co giãn, lật, nhuộm, cắt theo mặt gương, đặt chỗ, mờ dần."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import gif_chieu_truong_nam as g
from gif_chieu_truong_nam import doc, dan, giua, co, em, hu, lo, day, F, DT, NG, SA, HU, HG, C, CH, _coc, _nap4, nua
B = {}; RUNG = {}

# chiêu 1 Soi Bóng Nước (duyệt phác B 20/12): 0-9 quỳ chạm quạt, mặt gương nước trải ra; 10-19 lướt thấp vỗ con thứ nhất; 20-31 xoay trọn vòng vỗ con thứ hai; 32-38 lướt vỗ con thứ ba;
# sau mỗi cái vỗ bóng cô dưới nước trượt tới dưới chân con đó, đánh bật nó lên; 39-42 múc quạt hất lên: cả mặt gương bật tung, 43-53 giữ, 54-59 về thủ
CHAM, HAT = 4, 42
TRUNG = {'east': (13, 25, 34), 'south': (13, 28, 34), 'north': (13, 26, 34)}
COC = {'east': [(2.15, -.5), (3.75, -.05), (5.35, -.2), (3.2, -1.7)], 'doc': [(2.3, -.75), (4.1, 1.0), (5.8, -.75), (3.7, -2.0)]}      # (m tới, m ngang); con thứ tư chỉ bị bóng đánh
DUONG = {'east': [(0, 0), (1.05, .0), (2.6, .5), (4.2, .45), (4.45, .45)], 'doc': [(0, 0), (1.3, .25), (3.1, .2), (4.75, .2), (4.95, .2)]}      # chỗ chân cô lúc: bắt đầu lướt, vỗ 1, 2, 3, hất
GIUA_G = {'east': (2.9, -.25, .92, .95), 'doc': (3.1, 0, .82, 1.28)}      # tâm gương (m), cỡ ngang, cỡ dọc


def soi(a, mo):      # bóng dưới nước: lật ngược, nhuộm xanh
    x = np.array(a.transpose(Image.FLIP_TOP_BOTTOM)).astype(float); L = (x[..., :3] @ [.3, .59, .11]) / 255
    x[..., :3] = np.array([6, 46, 122]) + np.array([215, 200, 135]) * L[..., None] ** .7; x[..., 3] *= mo; return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))


_tron = []


def guong():      # mặt gương gen ra bị cắt phẳng hai bên: co từng hàng ngang cho thành hình bầu dục trọn
    if not _tron:
        for a in hu('guong', 'soi_bong')[1:]:
            x = np.array(a); ys = np.nonzero((x[..., 3] > 0).any(1))[0]; y0, y1 = ys[0], ys[-1]; c, r_ = (y0 + y1) / 2, (y1 - y0) / 2 + .6; o = np.zeros_like(x); giua_ = x.shape[1] / 2; R_ = 124
            for y in ys:
                xs = np.nonzero(x[y, :, 3])[0]; w = max(1, R_ * np.sqrt(max(0, 1 - ((y - c) / r_) ** 2))); z = np.arange(int(np.ceil(giua_ - w)), int(giua_ + w)); k = xs[0] + (z + .5 - giua_ + w) / (2 * w) * (xs[-1] - xs[0]); o[y, z] = x[y, np.clip(k.astype(int), xs[0], xs[-1])]
            _tron.append(Image.fromarray(o))
    return _tron


def soi_bong(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; n = 'east' if hx else 'doc'
    cho = lambda d, l, c=0.: (X + d * NG, Y + l * SA - c * C) if hx else (X + l * NG * hy, Y + hy * d * 1.3 * SA - c * C)
    H = lambda ten: hu(ten, 'soi_bong'); tc, th = s0[CHAM], s0[HAT]; V = [s0[i] for i in TRUNG[h]]; vat = []
    # đường lướt: nhanh lúc lao tới, chậm lại sau cái vỗ
    ds = DUONG[n]; mt = [s0[11], V[0], V[1], V[2], th]; k = int(np.searchsorted(mt, t)) - 1
    if k < 0: d, l = ds[0]
    elif k >= 4: d, l = ds[4]
    else: u = (t - mt[k]) / (mt[k + 1] - mt[k]); u = 1 - (1 - u) ** 1.6 if k == 0 else (.35 * u + .65 * em(u)); d, l = (ds[k][0] + (ds[k + 1][0] - ds[k][0]) * u, ds[k][1] + (ds[k + 1][1] - ds[k][1]) * u)
    cx, cy = cho(d, l); a = f[cur]
    # mặt gương
    gd, gl, zx, zy = GIUA_G[n]; tam = cho(gd, gl); u = em((t - tc) / .42); tat = 1 - em((t - th - .02) / .16)
    G_ = Image.new('RGBA', P.size)
    if u > .02 and tat > 0:
        q = cho(.9, 0); w_ = guong(); b = co(w_[int(t * 10) % len(w_)], zx * u, zy * u); giua(G_, b, q[0] + (tam[0] - q[0]) * u, q[1] + (tam[1] - q[1]) * u, .86)
    R = Image.new('RGBA', P.size)
    # cóc
    for j, (cd, cl) in enumerate(COC[n]):
        p = cho(cd, cl); nay = 0; lac = 0; dau_ = False; lui = 0
        tr = V[j] if j < 3 else None; tb = V[j] + .16 if j < 3 else V[0] + .34      # bóng đánh từ dưới lên
        if tr and t >= tr:
            v = t - tr
            if v < .17: dau_ = True; lac = 6 * np.sin(v * 80); lui = 10 * em(v / .1)
            b = lo('cham_b', v, 22, 'soi_bong')
            if b is not None and v < .26:
                if hx: kc, gx, gy = co(b, .62), -20, -26
                else: kc, gx, gy = co(b.rotate(-90 * hy, expand=True), .62), 0, -30
                vat.append((p[1] + 3, lambda b=kc, p=p, mo=1 - em((v - .16) / .1), gx=gx, gy=gy: giua(P, b, p[0] + gx + 26 * (hx > 0), p[1] + gy, mo)))
        v = t - tb
        if v >= 0:
            dau_ = True; lui = 10 if tr else 0; nay = 62 * np.sin(np.pi * min(1, v / .42)); dau_ = v < .7 or t > th
            b = H('toe_' + 'ab'[j % 2]); k_ = int(v * 18)
            if k_ < 8: vat.append((p[1] - 1, lambda b=co(b[min(8, k_)], .8), p=p, v=v: day(P, b, p[0] + lui * (hx > 0), p[1] + 8, 1 - em((v - .3) / .14))))
        v = t - th - .05 - .035 * j
        if v >= 0:
            dau_ = True; cao = (150, 120, 135, 165)[j]; nay = cao * np.sin(np.pi * min(1, v / .62)); lui = 10 + (8, 30, 46, 22)[j] * em(v / .6)
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]
        ph = cho(d, l)[0] < p[0]
        if not ph: c = c.transpose(Image.FLIP_LEFT_RIGHT)
        cp = (p[0] + lac + (lui if hx else 0), p[1] + (lui * .5 * hy if not hx else 0)); mo = 1 - em((t - th - 1.0) / .4) if t > th else 1
        vat.append((cp[1], lambda c=c, cp=cp, nay=nay, mo=mo: day(P, c, cp[0], cp[1] - nay, mo, (24, 31, 69, 66))))
        s = soi(c, .62); dan(R, s, cp[0] - 93, cp[1] + nay - 2 * (72 - 66) - 2)      # bóng con cóc: lật ngược, khi nó bay lên thì bóng lùi xuống
    # bóng cô trượt tới dưới chân con vừa bị vỗ rồi quay về (chuyến đầu ghé luôn con thứ tư)
    for j, (moc, dai) in enumerate((([0, .12, .3, .5], .5), ([0, .12, .27], .27), ([0, .12, .32], .32))):
        v = t - V[j] - .04
        if not 0 <= v < dai: continue
        dich = [COC[n][j]] + ([COC[n][3]] if j == 0 else []); q = [(cx, cy)] + [(x_ - 34 * (hx > 0), y_) for x_, y_ in (cho(*z) for z in dich)] + [(cx, cy)]
        i = int(np.searchsorted(moc, v, 'right')) - 1; w = em((v - moc[i]) / (moc[i + 1] - moc[i])); bx, by = (q[i][e] + (q[i + 1][e] - q[i][e]) * w for e in (0, 1))
        dan(R, soi(f[TRUNG[h][j]], 1), bx - 2 * CH[0], by - 2 * (176 - CH[1]) - 2); R.info['di'] = 1
    if not R.info.get('di'): dan(R, soi(a, .9), cx - 2 * CH[0], cy - 2 * (176 - CH[1]) - 2)
    m = G_.split()[3]; m = m.point(lambda v: min(255, int(v * 1.17))); R.putalpha(ImageChops.multiply(R.split()[3], m)); G_.alpha_composite(R)
    if tat < 1: G_.putalpha(G_.split()[3].point(lambda v: int(v * tat)))
    P.alpha_composite(G_)
    # hất quạt: cả mặt gương bật tung lên
    w = t - th
    if w >= 0:
        k_ = int(w * 24); L_, T_ = H('len'), H('tan'); q = (L_[4:] + T_[1:]); kk = k_ if k_ < 5 else 5 + int((w - .21) * 17); vao = .55 + .45 * em((w + .03) / .12)
        if kk < len(q): b = co(q[kk], (.86 if hx else .8) * vao, (.86 if hx else .92) * vao); dan(P, b, tam[0] - b.width, tam[1] - 2 * b.height * 166 / 192, .92 * (1 - em((w - .5) / .3)))
        if w < .16: RUNG[h] = 5
    vat.append((cy + .5, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()



# chiêu 2 Vũ Y Nước (duyệt phác A 20/12, BUFF ~10 giây): 0-12 dang tay nước xoắn lên, 13-24 dệt vũ y (bung nước 18), 25-28 lơ lửng, 29-43 lướt tới, rồi đứng từ xa chưởng (user 20/12: xa, nhanh, uy lực như Kayle):
# chưởng 1 (phóng 48), chưởng 2 (phóng 56) bay 30 m/s xuyên cả hàng quái; 64-67 lấy đà, chưởng lớn (phóng 68) cuốn văng tất cả, cô bị giật lùi; 76-88 lơ lửng, 89-97 áo tan (cuối thời gian buff)
BUNG2 = 18; LUOT2 = (30, 43); CHEM = (48, 56, 68); TAN2 = 89
COC2 = [(6.1, -.5), (7.0, .65), (8.3, -.1)]; XA2, TOC = 10.5, 30.      # tầm bay (m), tốc độ (m/s)

_xanh = []


def xanh():      # chưởng lớn gen ra hơi ngả lục: nhuộm về cùng màu xanh với chưởng nhỏ
    if not _xanh:
        for a in hu('chuong_to', 'vu_y'): x = np.array(a).astype(float); x[..., :3] *= [.95, .93, 1.22]; _xanh.append(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)))
    return _xanh


def vu_y(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; NY = 1.3 * SA
    cho = lambda d, l: (X + d * NG, Y + l * SA) if hx else (X + l * NG * hy, Y + hy * d * NY)
    H = lambda ten: hu(ten, 'vu_y'); t1, t2 = s0[LUOT2[0]], s0[LUOT2[1]]; vat = []; TP = [s0[k] for k in CHEM]
    def di(v): u = min(1, max(0, (v - t1) / (t2 - t1))); return 1.5 * (u + .12 * np.sin(np.pi * u) * u) + sum(g_ * (em((v - a_) / .07) - em((v - a_ - .1) / .3)) for a_, g_ in zip(TP, (-.12, -.14, 0))) - .45 * em((v - TP[2]) / .16)
    cx, cy = cho(di(t), 0); a = f[cur]; nhac = 5 * em((t - s0[20]) / .4) * (1 - em((t - s0[TAN2]) / .3)) * (1 + .5 * np.sin(t * 4))
    for moc, z in ((s0[BUNG2], .62), (s0[TAN2 + 2], .46)):
        v = t - moc
        if 0 <= v < .36:
            k = int(v * 15); b = co(H('bung')[min(k, 4)], z * (.6 + .4 * em(v / .16)), z * (.6 + .4 * em(v / .16))); vat.append((cy + 1, lambda b=b, v=v: day(P, b, cx, cy + 22, 1 - em((v - .2) / .16))))
    u = em((t - t1) / .15) * (1 - em((t - t2 + .02) / .2)); ul = em((t - TP[2]) / .05) * (1 - em((t - TP[2] - .16) / .15))
    if u > .03:
        b = H('truot')[int(t * 14) % 8].transpose(Image.FLIP_LEFT_RIGHT)
        if hx: b = co(b.rotate(19, expand=True, resample=0), .7, .55); giua(P, b, cx - 62, cy - 2, .85 * u)
        else: b = co(b.rotate(19, expand=True, resample=0).rotate(-90 * hy, expand=True), .55, .42); giua(P, b, cx, cy - (46 * hy if hy > 0 else -34) - 4, .8 * u)
    for lui, mo in ((.13, .16), (.065, .3)):      # bóng mờ lúc lướt và lúc bị giật lùi vì chưởng lớn
        q_ = max(u, ul)
        if q_ > .03: x, y = cho(di(t - lui), 0); vat.append((cy - 1, lambda x=x, y=y, mo=mo * q_, k=max(0, cur - 1): dan(P, f[k], x - 2 * CH[0], y - 2 * CH[1] - nhac, mo)))
    # chưởng: mép trước của lưỡi ở chỗ q (m); lúc mới phóng đuôi còn ngắn rồi kéo dài ra
    D0 = di(TP[0] - .02) + .75
    for j, tp in enumerate(TP):
        v = t - tp; to = j == 2; ten = 'chuong_to' if to else 'chuong'; z = .74 if to else .6; cao = 58 if to else 44
        if 0 <= v < .3 + .12 * to:      # chớp ở mặt quạt
            b = H('no')[min(1 + int(v * 30), 8)]; x, y = cho(D0 + (.05 if hx else .3), 0); zz = .42 if to else .3; vat.append((cy + (50 if hx or hy > 0 else -.6), lambda b=co(b, zz), x=x, y=y, v=v, d_=.18 + .1 * to: giua(P, b, x, y - 40, 1 - em((v - .06) / d_))))
        for tre, mo in ((.05, .28), (.025, .5), (0, 1)):      # hai bóng kéo phía sau cho cảm giác tốc độ
            w = v - tre
            if not 0 <= w < (XA2 - D0) / TOC + .1: continue
            q = D0 + TOC * w; b = (xanh() if to else H(ten))[1 + int(t * 24) % 8]; zx = z * min(1, .28 + w * TOC / (2.6 if not to else 3.4)); m_ = mo * (1 - em((q - XA2 + .8) / 2.2)); x, y = cho(q, 0); zc = z * min(1, .6 + w * 6)
            if hx: b = co(b, zx, zc); gx, gy = x - b.width, y - cao
            else: b = co(b.rotate(-90 * hy, expand=True), zc, zx * .8); gx, gy = x, y - 30 - hy * b.height
            # chưởng chui ra từ mặt quạt: gần quạt thì hẹp, loe dần ra như nan quạt, mép mờ dần, không trùm lên người cô
            fx, fy = cho(D0 - .35, 0); fy -= 30; W_, H_ = b.size; xx = gx - W_ + 2 * np.arange(W_)[None, :]; yy = gy - H_ + 2 * np.arange(H_)[:, None]
            xa_, ng_ = (xx - fx, abs(yy - gy)) if hx else ((yy - fy - 22) if hy > 0 else (fy - 10 - yy), abs(xx - gx))
            mm = np.clip(xa_ / 46, 0, 1) * np.clip((26 + 1.25 * xa_ - ng_) / 26, 0, 1); x_ = np.array(b); x_[..., 3] = (x_[..., 3] * mm).astype(np.uint8); b = Image.fromarray(x_)
            vat.append((y + 60 if hx or hy > 0 else cy - .5 - (3 - j) * .01, lambda b=b, gx=gx, gy=gy, m_=m_: giua(P, b, gx, gy, m_)))
        if 0 <= v < (.12, .12, .36)[j]: RUNG[h] = (4, 4, 10)[j] * (1 - v / .5)
    for j, (cd, cl) in enumerate(COC2):
        p = cho(cd, cl); lui = nay = 0; dau_ = False; mo = 1; chum = []
        for i, tp in enumerate(TP):
            v = t - tp - (cd - .2 - D0) / TOC
            if v < 0: continue
            dau_ = v < .3 or i == 2
            if i < 2: lui += .28 * em(v / .1); nay = 20 * np.sin(np.pi * min(1, v / .22))
            else: e_ = 1 - (1 - min(1, v / .6)) ** 2; lui += (2.4, 3.0, 2.2)[j] * e_; nay = (120, 150, 95)[j] * np.sin(np.pi * min(1, v / .62)); mo = 1 - em((v - .55) / .3)
            k = 1 + (i == 2) + int(v * 26)
            if k < 13: chum.append((i, v, k, lui if i < 2 else .4))
        for i, v, k, l_ in chum:
            x, y = p[0] + (l_ * NG if hx else 0), p[1] + (0 if hx else l_ * 30 * hy); vat.append((y + (70 if hx or hy > 0 else 6), lambda b=co(H('no')[k], (.36, .4, .56)[i]), x=x, y=y, m_=1 - em((v - .26) / .18): giua(P, b, x, y - 34, m_)))
        c = _coc[3 if dau_ else [0, 1, 2][int(t * 5 + j) % 3]]; c = c if (hx or p[0] >= cx) else c.transpose(Image.FLIP_LEFT_RIGHT)
        x, y = p[0] + (lui * NG if hx else 0), p[1] + (0 if hx else lui * 30 * hy)
        if mo > .02: vat.append((y, lambda c=c, x=x, y=y, n=nay, mo=mo: day(P, c, x, y - n, mo, (24, 31, 69, 66))))
    vat.append((cy + .5, lambda: day(P, a, cx, cy - nhac, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 3 Bộ Bộ Sinh Liên (user chọn C 20/12, "hoa sen to đẹp hơn chút, hiệu ứng cũng to đẹp hơn chút"): bước đi trên không, mỗi bước một đóa sen nở đỡ chân; xuyên qua bầy, xoay vỗ quạt 2 lần (28, 49): vòng cánh sen bung ra,
# quái KHÔNG bay: đứng sững, một nụ sen đậu trên lưng; ra khỏi bầy, cô đứng lại phẩy quạt (75): luồng cánh sen lướt ngược về, nụ trên lưng từng con nở thành sen khổng lồ, quái khuỵu xuống rồi nằm rạp
VO3 = {'east': (28, 49), 'south': (29, 50), 'north': (29, 50)}; PHAY = 75
COC3 = [(2.15, -.75), (3.15, .75), (4.55, -.75), (5.55, .7)]      # hai con đầu trúng vòng 1, hai con sau trúng vòng 2
DI3 = [(0, 0), (4, 0), (9, .45), (20, 2.1), (28, 2.65), (32, 2.8), (41, 4.4), (49, 5.0), (53, 5.2), (67, 7.3), (70, 7.45), (95, 7.45)]      # (khung, m)
SEN3 = [(6, .45, .36), (14, 1.35, .4), (21, 2.65, .66), (36, 3.75, .4), (42, 5.0, .66), (58, 6.05, .4), (66, 7.45, .8)]      # (khung chạm chân, chỗ m, cỡ)
CAO3 = .58      # cô đi cách đất bao nhiêu m


def _mo_bien(a, r=14):      # mờ dần ở mép phải / trái ảnh để không lộ mép cắt
    x = np.array(a); w = x.shape[1]; i = np.arange(w); x[..., 3] = (x[..., 3] * np.clip(np.minimum(i + 1, w - i) / r, 0, 1)[None, :]).astype(np.uint8); return Image.fromarray(x)


_cs = []


def _canh():      # tách từng cánh sen rời từ ảnh cánh rơi
    if not _cs:
        from scipy import ndimage
        x = np.array(hu('mua', 'sinh_lien')[0]); l, n = ndimage.label(x[..., 3] > 0, np.ones((3, 3)))
        for i, (a, b) in enumerate(ndimage.find_objects(l)):
            k = l[a, b] == i + 1
            if k.sum() > 70: y = x[a, b].copy(); y[~k] = 0; _cs.append(Image.fromarray(y))
    return _cs


def sinh_lien(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; NY = 1.3 * SA
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG * hy, Y + hy * d * NY)
    H = lambda ten: hu(ten, 'sinh_lien'); vat = []; tp = s0[PHAY]; TV = [s0[k] for k in VO3[h]]; het = s0[86]
    di = lambda v: float(np.interp(v, [s0[min(k, len(s0) - 1)] for k, _ in DI3], [m_ for _, m_ in DI3]))
    d = di(t); cx, cy = cho(d); nhac = CAO3 * C * em((t - s0[2]) / .35) * (1 - em((t - het - .05) / .4)); a = f[cur]
    # sen đỡ bước chân: nụ nhú ra nở xòe, sáng lên khi chân chạm, cô đi khỏi một lúc thì khép lại tan đi
    for i, (k, m_, z) in enumerate(SEN3):
        cuoi = i == len(SEN3) - 1; v = t - s0[k] + .2; x, y = cho(m_); roi = (het + .1 if cuoi else s0[SEN3[i + 1][0]] + (.3 if z < .5 else .55)) - s0[k] + .2
        if v < 0: continue
        if v < .3: j = 8 - int(v * 30); b = H('buoc')[max(0, j)]; mo = min(1, v / .08)
        elif v < roi: w = v - .3; j = int(w * 16); b = H('buoc_lap')[j if j < 4 else (3, 2, 3, 0)[int(w * 6) % 4]]; mo = 1
        else: j = int((v - roi) * 22); b = H('buoc')[min(j, 12)]; mo = 1 - em((v - roi - .12) / .2)
        if mo <= .02: continue
        z_ = z * (.7 + .3 * em(v / .25)); b = co(b, z_); vat.append((y - 1.5 if not cuoi else cy - .2, lambda b=b, x=x, y=y, mo=mo, z=z: giua(P, b, x, y - CAO3 * C + 4, mo)))
    # vòng cánh sen bung ra theo nhát quạt
    for j, tv in enumerate(TV):
        v = t - tv + .05
        if 0 <= v < .5:
            k = max(0, 5 - int(v * 26)); b = co(H('canh')[k], .5 + .36 * em(v / .34)); mo = 1 - em((v - .24) / .14); x, y = cho(di(tv)); y -= CAO3 * C + 22
            vat += [(cy - 1, lambda b=nua(b, 0), x=x, y=y, mo=mo: giua(P, b, x, y, mo)), (cy + 34, lambda b=nua(b, 1), x=x, y=y, mo=mo: giua(P, b, x, y, mo))]
            b = co(H('mua')[1 + min(6, int(v * 14))], .62 + .5 * v); vat.append((cy + 35, lambda b=b, x=x, y=y, mo=mo: giua(P, b, x, y - 10, mo)))
        if 0 <= t - tv < .1: RUNG[h] = 3
    # luồng cánh sen lúc phẩy quạt: lướt ngược từ chỗ cô về đầu bầy
    v = t - tp; DL = .5
    if 0 <= v < DL:
        u = v / DL; q = 6.5 - 5.2 * u; k = int(v * 22) % 6; k = k if k < 4 else 6 - k; b = _mo_bien(H('luong')[k], 24); z = .62 * (.75 + .25 * em(u * 3)); mo = min(1, v / .07) * (1 - em((u - .8) / .16)); x, y = cho(q)
        b = co(b, z) if hx else co(b.rotate(-90 * hy, expand=True), z * .95, z * .8); vat.append((y + 40, lambda b=b, x=x, y=y, mo=mo: giua(P, b, x, y - 34, mo)))
    if 0 <= v < .16: RUNG[h] = 4
    # quái
    KH_, GU = H('coc_khung'), H('coc_guc')
    for j, (cd, cl) in enumerate(COC3):
        p = cho(cd, cl); tv = TV[j // 2] + .04 + .05 * (j % 2); tn = tp + .05 + DL * max(0, (6.5 - cd)) / 5.4 + .03; w = t - tv; n = t - tn; lac = 0; mo = 1
        if w < 0: c = _coc[[0, 1, 2][int(t * 5 + j) % 3]]
        elif n < 0: c = KH_[4 + int(w * 16) % 2] if w < .14 else GU[(7, 5, 4, 5, 6)[min(4, int((w - .14) * 12))] if w < .5 else 4 + int(t * 4 + j) % 3]; lac = 5 * np.sin(w * 70) * (1 - em(w / .25)) + 1.2 * np.sin(t * 46 + j)
        else: c = GU[min(12, 7 + int(n * 10))]; lac = 4 * np.sin(n * 70) * (1 - em(n / .3)); mo = 1 - em((n - 1.25) / .4)
        ph = di(min(t, tv))      # quay mặt về phía cô, sững lại thì thôi không quay nữa
        x_ = cho(ph)[0]; c = c if x_ < p[0] or (not hx and p[0] >= X) else c.transpose(Image.FLIP_LEFT_RIGHT)
        if 0 <= w < .22: vat.append((p[1] + 2, lambda b=co(H('no')[1 + int(w * 20)], .3), p=p, w=w: giua(P, b, p[0], p[1] - 30, 1 - em((w - .06) / .14))))
        if w > .05 and n < .1:      # cánh sen bay quấn quanh người con đã trúng: nửa vòng sau lưng, nửa vòng trước mặt
            mo_ = em((w - .05) / .15) * (1 - em(n / .1) if n > 0 else 1)
            for i in range(9):
                g_ = t * 3.4 + i * 2 * np.pi / 9 + j; cao = 26 + 15 * np.sin(i * 2.4 + t * 1.7); b = co(_canh()[(i + j) % len(_canh())], (.5, .62, .42)[i % 3]); gx, gy = p[0] + 50 * np.cos(g_), p[1] - cao + 13 * np.sin(g_)
                vat.append((p[1] + (1 if np.sin(g_) > 0 else -.5), lambda b=b, gx=gx, gy=gy, mo_=mo_: giua(P, b, gx, gy, mo_)))
        if n >= 0:
            z = (.66, .72, .72, .66)[j]; k = min(14, 1 + int(n * 17)) if n > .05 else 0; zz = z * (.35 + .65 * em(n / .16)); b = co(H('no')[k], zz); x, y = p[0], p[1] - 44
            if 1 + int(n * 17) < 13: vat.append((p[1] - .6, lambda b=b, x=x, y=y: giua(P, b, x, y, 1)))      # hai khung cuối chỉ còn một chấm: bỏ
            if n < .42: vat.append((p[1] + 1, lambda b=b, x=x, y=y, mo=.75 * (1 - em((n - .12) / .28)): giua(P, b, x, y, mo)))
            m_ = n - .3
            if 0 <= m_ < .85: b = co(H('mua')[1 + min(7, int(m_ * 9))], .78); b = b if j % 2 else b.transpose(Image.FLIP_LEFT_RIGHT); vat.append((p[1] + 2, lambda b=b, x=x, y=y - 26 + 46 * m_, mo=min(1, m_ / .1) * (1 - em((m_ - .55) / .3)): giua(P, b, x, y, mo)))
            if n < .12: RUNG[h] = 6
        if mo > .02: vat.append((p[1], lambda c=c, p=p, lac=lac, mo=mo: day(P, c, p[0] + lac, p[1], mo, (24, 31, 69, 66))))
    vat.append((cy + .5, lambda: day(P, a, cx, cy - nhac, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 4 Ngân Hà Vũ (user chọn B 20/12, "làm cái ru ngủ đi"): 0-11 dải Ngân Hà tuôn ra từ mép quạt; múa xuyên vào giữa bầy, dải sao quét 4 vòng (17, 28, 37, 48), trời tối dần, trời sao nở rộng dần trên đất dưới chân cả bầy;
# 53-64 hạ quạt, dải sao tan xuống đất; 65-88 đứng giữa bầy phe phẩy quạt ru 4 nhịp: quái KHÔNG bay: lảo đảo, díp mắt, nằm ngủ, mỗi nhịp sao bay lên khỏi người nó (mất máu); 89-96 về thủ
VO4 = (17, 28, 37, 48); HA4, RU4, HET4 = 55, 65, 89
COC4 = [(1.9, -.85), (2.85, .95), (5.15, -.8), (5.95, .7)]; DINH4 = [(0, 1, 3), (1, 3), (2, 3), (2, 3)]      # con nào trúng vòng nào
DI4 = [(0, 0), (11, .1), (18, 1.25), (22, 1.6), (28, 2.35), (33, 2.75), (38, 3.6), (42, 3.95), (97, 3.95)]


def ngan_ha(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; NY = 1.3 * SA
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG * hy, Y + hy * d * NY)
    H = lambda ten: hu(ten, 'ngan_ha'); vat = []; TV = [s0[k] for k in VO4]; th, tr, te = s0[HA4], s0[RU4], s0[HET4]; nhip = (te - tr) / 4
    di = lambda v: float(np.interp(v, [s0[min(k, len(s0) - 1)] for k, _ in DI4], [m_ for _, m_ in DI4])); cx, cy = cho(di(t)); a = f[cur]; tat = 1 - em((t - te - .25) / .45)
    # trời tối dần cho sao sáng lên
    toi = (.3 * em((t - s0[4]) / .6) + .3 * em((t - s0[22]) / 1.6)) * tat
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (9, 12, 44, int(255 * toi))))
    # trời sao rơi xuống đất: nở rộng thêm sau mỗi vòng quét, xoay chậm dưới chân cả bầy; mỗi nhịp quạt ru thì sáng bừng lên một chút
    u = float(np.interp(t, [s0[14], TV[0] + .25, TV[1], TV[1] + .3, TV[2], TV[2] + .3, TV[3], TV[3] + .4], [0, .34, .4, .58, .62, .8, .84, 1])); nay_ = max([em(v / .1) * (1 - em((v - .1) / .4)) for v in [t - tr - i * nhip - .1 for i in range(4)] if v > 0] or [0])
    if u > 0 and tat > 0:
        q = H('dem')[1:]; b = co(q[int(t * 10) % len(q)], (.98 if hx else .9) * u, (.86 if hx else 1.12) * u); x = np.array(b).astype(float); x[..., :3] *= 1 + .38 * nay_ + (.5 * (1 - em((t - TV[3] - .1) / .4)) if t > TV[3] else 0)
        yy, xx = np.mgrid[:b.height, :b.width]; rr = np.hypot((xx + .5) / b.width * 2 - 1, (yy + .5) / b.height * 2 - 1); x[..., 3] *= np.clip((1.04 - rr) / .22, 0, 1) * .94 * min(1, u * 3) * tat      # rìa tan dần vào đất
        g0 = cho(di(min(t, TV[3]))); g1 = cho(3.95); w_ = em((u - .4) / .6); giua(P, Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)), g0[0] + (g1[0] - g0[0]) * w_, g0[1] + (g1[1] - g0[1]) * w_, 1)
    # dải Ngân Hà quét trọn vòng quanh cô: nửa vòng sau lưng, nửa vòng trước mặt
    for j, tv in enumerate(TV):
        v = t - tv + .16; to = j == 3; dai = .52 if not to else .7
        if 0 <= v < dai:
            k = 1 + int(v / dai * 10); z = (.6, .64, .64, .84)[j] * (.45 + .55 * em(v / .2)); b = H('vong')[min(k, 10)]; b = b if j % 2 == 0 else b.transpose(Image.FLIP_LEFT_RIGHT); b = co(b, z); mo = min(1, v / .07) * (1 - em((v - dai + .2) / .2)); y_ = cy - 34
            vat += [(cy - 1, lambda b=nua(b, 0), y_=y_, mo=mo: giua(P, b, cx, y_, mo)), (cy + 30, lambda b=nua(b, 1), y_=y_, mo=mo: giua(P, b, cx, y_, mo))]
        if 0 <= t - tv < .1 + .08 * to: RUNG[h] = 3 + 2 * to
    # quái
    GU, NU, ngu_ = H_coc('coc_guc'), H_coc('coc_ngu'), th
    for j, (cd, cl) in enumerate(COC4):
        p = cho(cd, cl); tt = [TV[k] + .05 for k in DINH4[j]]; w = t - tt[0]; nn = t - ngu_ - .1 - .13 * j; lac = 0; zy = 1
        if w < 0: c = _coc[[0, 1, 2][int(t * 5 + j) % 3]]
        else:
            gan = min([t - q for q in tt if t >= q]); lao = em((gan - .12) / .3)
            if gan < .13: c = GU[4 + int(gan * 16) % 2]; lac = 5 * np.sin(gan * 70)
            elif nn < 0: c = NU[(7, 8, 9, 8)[int((t * 2.6 + j) % 4)]]; lac = 9 * lao * np.sin((t - tt[0]) * 5.2 + j)      # lảo đảo, mắt díp lại
            else: c = NU[min(12, 8 + int(nn * 6))]; c = GU[12] if nn > .85 else c; lac = 9 * np.sin((t - tt[0]) * 5.2 + j) * (1 - em(nn / .5)); zy = 1 + (.035 * np.sin((nn - .85) * 4.2) if nn > .85 else 0)      # ngủ: thở phập phồng
        x_ = cho(di(min(t, tt[0])))[0]; c = c if x_ < p[0] or (not hx and p[0] >= X) else c.transpose(Image.FLIP_LEFT_RIGHT); c = co(c, 1, zy) if zy != 1 else c
        for q in tt:
            v = t - q
            if 0 <= v < .33: vat.append((p[1] + 2, lambda b=co(H('cham')[1 + min(7, int(v * 24))], .4), p=p, v=v: giua(P, b, p[0], p[1] - 30, 1 - em((v - .2) / .13))))
        for i in range(5):      # sao lấp lánh bay nhẹ lên khỏi người con đang ngủ, mỗi nhịp quạt ru một đợt (mất máu)
            v = t - (tr - .5 if i == 0 else tr + (i - 1) * nhip + .1) - .07 * j
            if 0 <= v < 1.15: b = co(H('bui')[min(14, 1 + int(v * 12))], (.52, .6, .56, .62, .8)[i]); b = b if (i + j) % 2 else b.transpose(Image.FLIP_LEFT_RIGHT); vat.append((p[1] + 1 + i * .1, lambda b=b, p=p, v=v: giua(P, b, p[0], p[1] - 34 - 34 * v, min(1, v / .2) * (1 - em((v - .75) / .4)) * tat)))
        vat.append((p[1], lambda c=c, p=p, lac=lac, zy=zy: day(P, c, p[0] + lac, p[1], 1 - em((t - te - .55) / .3), (24, 31, 69, round(66 * zy)))))
    vat.append((cy + .2, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


# chiêu 5 Song Ngư Thái Cực (user chọn A 20/12, "tượng hình 1 chút"): 0-11 nâng quạt, cá trắng và cá xanh thẳm trồi lên bơi quanh cô; 12-21 thế đón đòn: cóc phun độc, cá trắng nuốt lấy (17);
# 22-29 đẩy quạt tới (26): cá xanh lao xuyên hàng địch, trả lại đòn vừa mượn; 30-41 xoay trọn vòng, hai cá quật rộng ra (34-40); 42-53 lướt vào giữa bầy, ôm cầu, hai cá lặn xuống đất lớn dần;
# 54-77 vòng thái cực quay dưới đất, cả bầy bị dòng nước đưa đi vòng quanh; 78-91 ấn xuống (81): thái cực khép, bầy địch khuỵu rạp, hai cá bay xoắn lên trời rồi tan; 92-99 về thủ
DON5, TRA5, XO5, OM5, QU5, AN5, TAN5 = 17, 26, (33, 41), 50, 54, 81, 92
COC5 = [(1.95, -.6), (3.0, 1.15), (4.7, -1.0), (5.3, .75)]; GIUA5 = 3.1
DI5 = [(0, 0), (22, 0), (26, .75), (30, .95), (38, 2.2), (42, 2.35), (50, GIUA5), (101, GIUA5)]
_ca = {}; DET = .66


def _thanh(ten, i, z):      # cá thu nhỏ theo cỡ, giữ nét gọn; cá trắng bớt ngả xanh lá
    z = round(z * 25) / 25
    if (ten, i, z) not in _ca:
        a = hu(ten, 'song_ngu')[i]; a = a.resize((round(a.width * z), round(a.height * z)), Image.BOX); x = np.array(a).astype(float); x[..., 3] = np.where(x[..., 3] > 105, 255, 0)
        if ten == 'ct': L = x[..., :3].mean(2, keepdims=True); x[..., :3] = x[..., :3] * .55 + (L * [.97, 1.0, 1.06] + 6) * .45
        _ca[(ten, i, z)] = np.clip(x, 0, 255).astype(np.uint8)
    return _ca[(ten, i, z)]


def boi(size, A, V, sau, mo=1., sang=0., bong=None):
    """Uốn cá (thân thẳng, đầu bên phải) theo vệt bơi V (điểm ảnh GIF, cũ -> mới, điểm cuối = mõm cá). sau = từng điểm ở trước mặt người (True) hay sau lưng. -> (lớp sau lưng, lớp trước mặt)"""
    W, H = size[0] // 2, size[1] // 2; V = np.asarray(V, float) / 2; R = np.zeros((2, H, W, 4), np.uint8); ds = np.hypot(np.diff(V[:, 0]), np.diff(V[:, 1]) / DET); L = np.concatenate([[0], np.cumsum(ds)])
    if L[-1] < 4: return [None, None]
    n = A.shape[1]; g = np.arange(max(0, L[-1] - n + 1), L[-1], .15); C_ = np.stack([np.interp(g, L, V[:, i]) for i in (0, 1)], 1); tr = np.interp(g, L, np.asarray(sau, float)) > .5
    T = np.gradient(C_, axis=0); k = 64; T = np.stack([np.convolve(np.pad(T[:, i], k, 'edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid') for i in (0, 1)], 1); T[:, 1] /= DET; T /= np.maximum(np.hypot(*T.T), 1e-4)[:, None]
    N = np.stack([-T[:, 1], T[:, 0] * DET], 1); u = np.clip(n - 1 - (L[-1] - g), 0, n - 1).astype(int); h = A.shape[0]
    for r in np.arange(0, h, .4):
        q = np.floor(C_ + N * (r - h / 2)).astype(int); px = A[int(r), u]; m = (px[:, 3] > 0) & (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H)
        for i in (0, 1): k_ = m & (tr == bool(i)); R[i][q[k_, 1], q[k_, 0]] = px[k_]
    R[0][R[1][..., 3] > 0] = 0; ra = []      # chỗ hai lớp chồng nhau chỉ vẽ một lần, không lộ vạch lúc cá mờ dần
    for i in (0, 1):
        x = R[i].astype(float)
        if bong is not None: x[..., :3] = (10, 18, 40)
        elif sang: x[..., :3] += (255 - x[..., :3]) * sang
        x[..., 3] *= mo if bong is None else bong; ra.append(Image.fromarray(x.astype(np.uint8)).resize((W * 2, H * 2), 0))
    return ra


def _dia(g, R, hx, sang, mo):      # mặt nước thái cực nhìn thẳng từ trên: xoay rồi ép dẹt theo mặt đất; rìa tan vào đất
    a = np.array(Image.open('gen_ai/ket_qua/thuy/song_ngu/p_dia_3_0.png').convert('RGBA')) if 'dia' not in _ca else _ca['dia']; _ca['dia'] = a if a.dtype != np.uint8 or 'dia' in _ca else np.where((a[..., :1] > 120) & (np.arange(4) < 3), np.clip(a * 1.16 + [4, 8, 14, 0], 0, 255), a).astype(np.uint8); a = _ca['dia']; w, hh = int(R * NG), int(R * (SA if hx else 1.3 * SA)); w2, h2 = max(2, w // 2), max(2, hh // 2)
    yy, xx = np.mgrid[-h2:h2, -w2:w2]; X_, Y_ = (xx + .5) / w2, (yy + .5) / h2; rr = np.hypot(X_, Y_); c, s_ = np.cos(g), np.sin(g); u = ((X_ * c + Y_ * s_) * 118 + 128).astype(int); v = ((-X_ * s_ + Y_ * c) * 118 + 128).astype(int)
    x = a[np.clip(v, 0, 255), np.clip(u, 0, 255)].astype(float); x[..., :3] += (255 - x[..., :3]) * sang; x[..., 3] *= np.clip((1.0 - rr) / .1, 0, 1) * mo; return Image.fromarray(x.astype(np.uint8))


def song_ngu(P, h, X, Y, t):
    _nap4(); f, gg, s0 = B[h]; cur = max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0); RUNG[h] = 0; hx, hy = HG[h]; NY = 1.3 * SA; H = lambda ten: hu(ten, 'song_ngu'); vat = []
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG * hy, Y + hy * d * NY)
    S = lambda k: s0[min(k, len(s0) - 1)]; di = lambda v: float(np.interp(v, [S(k) for k, _ in DI5], [m_ for _, m_ in DI5])); cx, cy = cho(di(t)); a = f[cur]
    t0, td, tt, tx0, tx1, to, tq, ta, te = S(3), S(DON5), S(TRA5), S(XO5[0]), S(XO5[1]), S(OM5), S(QU5), S(AN5), S(TAN5); KY = SA if hx else NY; tam = cho(GIUA5)
    gf = {'east': 0., 'south': np.pi / 2, 'north': -np.pi / 2}[h]      # hướng đánh tới trên mặt đất
    # góc cá trắng: lúc đón đòn (td) đầu cá ở ngay trước mặt cô
    tm = [0, td, tx0, tx1, to, tq, ta, ta + 2.]; vt = [4.6, 5.0, 8.5, 9.5, 4.2, 3.2, 5.2, 7.5]; _g = np.concatenate([[0], np.cumsum(np.interp(np.arange(0, 12, .01), tm, vt)) * .01]); gx = np.arange(len(_g)) * .01; g0 = np.interp(td, gx, _g); goc = lambda v: gf + np.interp(v, gx, _g) - g0
    ban = lambda v: float(np.interp(v, [t0, t0 + .4, tt + .25, tx0 + .12, tx1, to, tq, ta - .15, ta + .12, ta + .7], [.35, 1.3, 1.3, 2.35, 2.45, 2.15, 2.15, 2.25, 1.5, 1.15]))
    cao = lambda v, g, j: (.95 + .42 * np.sin(g * 1. + .8 + j * 2.4)) * em((v - t0) / .45) * (1 - .6 * em((v - tx0) / .2)) * (1 - em((v - tx1) / (to - tx1))) + 4.6 * max(0, (v - ta - .12) / .95) ** 1.4
    ky = lambda v: float(np.interp(v, [tx1, to], [SA, KY]))
    def vi(v, j):      # mõm cá ở lúc v: (x, y trên màn, y trên đất)
        g = goc(v) + np.pi * j; r = ban(v); c = cao(v, g, j); hc = cho(di(v)); x, y = hc[0] + r * np.cos(g) * NG, hc[1] + r * np.sin(g) * ky(v)
        if j == 1:      # cá xanh lao theo tay quạt xuyên hàng địch rồi vòng về
            w = em((v - S(22)) / (tt - S(22))) * (1 - em((v - tt - .2) / .3))
            if w > 0: u = (v - S(23)) / (tt + .28 - S(23)); p = cho(.4 + 4.9 * em(u), -.35 + .5 * np.sin(u * 3)); x, y, c = x + (p[0] - x) * w, y + (p[1] - y) * w, c + (.5 - c) * w
        return x, y - c * C, y
    zc = float(np.interp(t, [t0, tt, tx0 + .1, tx1, to, ta, ta + .9], [.46, .48, .54, .6, .88, .88, .56])); dat = t >= to - .12 and t < ta + .2
    tan = 1 - em((t - ta - 1.0) / .35)
    # mặt nước thái cực trên đất
    u = em((t - tx1 - .12) / (tq - tx1)); tat = 1 - em((t - ta - .45) / .5)
    if u > .01 and tat > 0: b = _dia(goc(t) - gf + .6, 3.7 * u, hx, .75 * max(0, 1 - abs(t - ta - .04) / .16), min(1, u * 2) * .93 * tat); giua(P, b, *tam, 1)
    if tan > 0 and t > t0:
        lop = []
        for j, ten in ((0, 'ct'), (1, 'cx')):
            vs = np.arange(max(t0, t - 1.7), t + 1e-6, .012); Q_ = np.array([vi(v, j) for v in vs])
            if len(Q_) < 4: continue
            A = _thanh(ten, 1 + int(t * 13 + j * 4) % (len(H(ten)) - 1), zc); sg = .7 * max(0, 1 - abs(t - td - .06) / .14) if j == 0 else (.55 * max(0, 1 - abs(t - tt + .08) / .12)); sg = max(sg, .8 * max(0, 1 - abs(t - ta - .04) / .14))
            hy_ = cy; l0, l1 = boi(P.size, A, Q_[:, :2], Q_[:, 2] > hy_, tan * min(1, (t - t0) / .12), sg)
            if l0 is None: continue
            if dat: P.alpha_composite(l0); P.alpha_composite(l1)
            else:
                for b in boi(P.size, A, Q_[:, [0, 2]], Q_[:, 2] > 1e9, 1, 0, .26 * tan)[:1]: P.alpha_composite(b)
                lop.append((l0, l1)); vat += [(cy - 1 - j * .1, lambda b=l0: P.alpha_composite(b)), (cy + (26 if t < tx0 else 44), lambda b=l1: P.alpha_composite(b))]
        if len(lop) == 2 and t > ta:      # lúc cuộn lên sát người: một con luôn bơi trước con kia, không cắt chéo vào nhau
            tr_ = 0 if h == 'north' else 1; K = (np.array(lop[tr_][0])[..., 3] > 0) | (np.array(lop[tr_][1])[..., 3] > 0)
            for b in lop[1 - tr_]: x = np.array(b.getchannel('A')); x[K] = 0; b.putalpha(Image.fromarray(x))
    # nước tóe lúc hai cá trồi lên
    if 0 <= t - t0 < .36:
        for j in (0, 1): g = goc(t0) + np.pi * j; b = co(H('trung')[1 + min(8, int((t - t0) * 25))], .34); vat.append((cy + (6 if np.sin(g) > 0 else -2), lambda b=b, g=g: giua(P, b, cx + .5 * np.cos(g) * NG, cy + .5 * np.sin(g) * SA - 14)))
    # cóc phun độc, cá trắng nuốt lấy
    p0 = cho(*COC5[0]); ts = td - .34; den = vi(td, 0)
    if ts <= t < td: u = (t - ts) / (td - ts); q = hu('doc_bay', BO_DOC)[1 + int(t * 14) % 8]; q = co(q, .62); q = q.transpose(Image.FLIP_LEFT_RIGHT) if hx else q.rotate(90 * hy, expand=True, resample=0); x_, y_ = p0[0] + (den[0] - p0[0]) * u, p0[1] - 30 + (den[1] - p0[1] + 30) * u; vat.append((p0[1] + 3, lambda q=q, x_=x_, y_=y_: giua(P, q, x_, y_)))
    if 0 <= t - td < .34: b = co(H('trung')[1 + min(8, int((t - td) * 26))], .32); vat.append((cy + (30 if hy >= 0 else -2), lambda b=b: giua(P, b, den[0], den[1])))
    # quái
    KH_, GU = H_coc('coc_khung'), H_coc('coc_guc'); TR5 = []
    for j, (cd, cl) in enumerate(COC5):
        p = cho(cd, cl); u0 = (cd - .4 + .25) / 4.9; tc = S(23) + (tt + .28 - S(23)) * (.5 - np.sin(np.arcsin(1 - 2 * min(.97, u0)) / 3)); tr = [tc] if j != 1 else []
        pc = cho(di(tx0 + .2)); gj = np.arctan2((p[1] - pc[1]) / SA, (p[0] - pc[0]) / NG); qs = [v for v in np.arange(tx0 + .04, tx1 + .05, .01) if min(abs((goc(v) + np.pi * i - gj + np.pi) % (2 * np.pi) - np.pi) for i in (0, 1)) < .12]; tr += [qs[0] if qs else tx1 - .1]; TR5 += tr
        # vòng thái cực đưa địch đi: từ chỗ đứng trượt ra vành r = 2.95 m rồi quay theo
        dx, dy = (p[0] - tam[0]) / NG, (p[1] - tam[1]) / KY; r0, a0 = np.hypot(dx, dy), np.arctan2(dy, dx); w = em((t - tx1 - .15) / (tq - tx1)); aq = 2 * np.pi * j / 4 + [.9, .9, .9, .9][j]; tv = min(t, ta + .1); qu = np.interp(tv, gx, _g) - np.interp(tx1 + .2, gx, _g) if tv > tx1 + .2 else 0
        r = r0 + (2.95 - r0) * w; g = a0 + qu * .8 * em((t - tx1 - .2) / .5) if t > tx1 else a0
        x, y = (tam[0] + r * np.cos(g) * NG, tam[1] + r * np.sin(g) * KY) if t > tx1 else p; gan = min([t - q for q in tr if t >= q] or [9]); lac = 0; trai = x > cx
        if t < tr[0]: c = _coc[[0, 1, 2][int(t * 5 + j) % 3]]; c = co(c, 1, 1.12) if j == 0 and abs(t - ts) < .08 else c; trai = x > cx if hx or abs(x - cx) > 4 else False
        elif t < ta + .05 + .04 * j:
            c = KH_[4 + int(t * 9 + j) % 2]; lac = 5 * np.sin(t * 8 + j)
            if gan < .42: trai = int(gan / .07) % 2 == 0; c = GU[4] if int(gan / .07) % 3 == 1 else KH_[5]      # bị quật xoay tròn người
            elif t > to: trai = np.sin(g) < 0 if True else trai      # quay theo dòng nước
        else: w_ = t - ta - .05 - .04 * j; c = GU[min(12, 8 + int(w_ * 11))]; trai = np.sin(g) < 0
        c = c if not trai else c.transpose(Image.FLIP_LEFT_RIGHT); c = c.transpose(Image.FLIP_LEFT_RIGHT) if LAT5 else c
        for q in tr:
            v = t - q
            if 0 <= v < .34: vat.append((y + 2, lambda b=co(H('trung')[1 + min(8, int(v * 28))], .34), x=x, y=y: giua(P, b, x, y - 30)))
            if 0 <= v < .08: RUNG[h] = 3
        vat.append((y, lambda c=c, x=x, y=y, lac=lac: day(P, c, x + lac, y, 1 - em((t - te - .2) / .3), (24, 31, 69, 66))))
    # thái cực khép: vòng nước bung ra
    v = t - ta
    if 0 <= v < .4:
        k = 1 + min(4, int(v * 13)); zk = .6 + (.75 if hx else .42) * em(v / .34); b = co(H('khep')[k], zk, zk * (.86 if hx else 1.12)); mo = 1 - em((v - .2) / .2); vat.append((cy - 2, lambda b=b: giua(P, b, tam[0], tam[1] - 14, mo)))      # một lớp liền, không chia đôi nên không lộ đường cắt ngang
        if v < .22: RUNG[h] = 6
    vat.append((cy + .2, lambda: day(P, a, cx, cy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v in sorted(vat, key=lambda z: z[0]): v()


BO_DOC = 'den_long'; LAT5 = False
H_coc = lambda ten: hu(ten, 'sinh_lien')
CHIEU = {'1': ('kn1_soi_bong', 'Soi Bóng Nước', soi_bong), '2': ('kn2_vu_y', 'Vũ Y Nước', vu_y), '3': ('kn3_sinh_lien', 'Bộ Bộ Sinh Liên', sinh_lien), '4': ('kn4_ngan_ha', 'Ngân Hà Vũ', ngan_ha), '5': ('kn5_song_ngu', 'Song Ngư Thái Cực', song_ngu)}
NHIP1 = {h: [.06, .05, .05, .05, .07] + [.06] * 4 + [.06] + [.05, .05, .06, .06] + [.05] * 6 + [.045] * 12 + [.05, .05, .055] + [.05] * 4 + [.05, .05, .05, .06, .06, .06] + [.06] * 3 + [.07] * 6 + [.06] * 6 + [.4] for h in HU}
NHIP2 = {h: [.07, .06, .06] + [.055] * 10 + [.055] * 12 + [.06] * 4 + [.045] * 7 + [.05] * 8 + [.045, .045, .05, .06] + [.035] + [.04] * 5 + [.04, .04, .035] + [.04] * 7 + [.05, .06, .08, .1] + [.04, .045, .05] + [.06] * 5 + [.055] * 5 + [.06] * 8 + [.055] * 6 + [.07] * 3 + [.4] for h in HU}
NHIP3 = {h: [.06] * 4 + [.05] * 5 + [.045] * 12 + [.042] * 12 + [.045] * 9 + [.042] * 12 + [.045] * 3 + [.045] * 12 + [.05, .05, .06, .09, .1, .1, .045, .045, .06, .07] + [.11] * 8 + [.06] * 8 + [.4] for h in HU}
NHIP4 = {h: [.06] * 12 + [.05, .05, .045, .04, .04, .04, .045, .05, .05, .05] + [.045] * 12 + [.045] * 8 + [.045] * 11 + [.065] * 12 + [.085] * 24 + [.065] * 8 + [.5] for h in HU}
NHIP5 = {h: [.06] * 12 + [.055] * 10 + [.05, .05, .045, .04, .045, .05, .06, .06] + [.05] * 12 + [.06] * 12 + [.065] * 24 + [.07, .06, .045, .045, .05, .06, .07, .08] + [.1] * 6 + [.065] * 8 + [.5] for h in HU}
KH = {'1': ([('east', 700, 120, 320, 'ngang'), ('south', 450, 225, 215, 'xuống'), ('north', 450, 225, 480, 'lên')], 600)}
KH['2'] = ([('east', 780, 105, 350, 'ngang'), ('south', 430, 215, 170, 'xuống'), ('north', 430, 215, 560, 'lên')], 620)
KH['3'] = ([('east', 720, 130, 330, 'ngang'), ('south', 430, 215, 190, 'xuống'), ('north', 430, 215, 520, 'lên')], 620)
KH['4'] = ([('east', 640, 120, 320, 'ngang'), ('south', 460, 230, 190, 'xuống'), ('north', 460, 230, 480, 'lên')], 580)
KH['5'] = ([('east', 680, 130, 340, 'ngang'), ('south', 460, 230, 210, 'xuống'), ('north', 460, 230, 470, 'lên')], 580)
DUOI = {'5': .1, '1': .2, '2': .1, '3': .1, '4': .1}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/thuy_quat/{don}/lan30/{h}/*.png'); f = f + [f[-1]]; gg = NH[h]; assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, [sum(gg[:i]) for i in range(len(gg))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (quạt nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(230, dither=0) for a in A]; print(len(A), len(A) * DT)
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/quat_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
