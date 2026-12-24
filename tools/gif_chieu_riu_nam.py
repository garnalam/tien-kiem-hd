"""Ảnh động chiêu rìu nam (Nghiêm Thạch, Thổ), 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_riu_nam.py 1 [khung,khung,... ảnh soi]
Dùng chung máy dựng với trượng nam / đao nam. Hiệu ứng từ gen_ai/ket_qua/tho/<bộ>/ (PixelLab), ở đây chỉ co giãn, lật, xoay, cắt, đặt chỗ, mờ dần.
1. Xem Vân: chống rìu, đứng nhìn rất lâu; vân sáng hiện dần trên thân từng con (con nào thấy vân thì cứng đờ); giơ rìu, một nhát bổ xuống đất:
   vân trên mọi con lóe lên, con nào cũng tách đôi theo đường vân của nó, hai nửa trượt lệch rồi rã thành bụi. (user chê "quá quê mùa" 22/12, thay bằng Trọng Sơn; giữ làm 1x)
1. Trọng Sơn (thay Xem Vân 22/12): từ từ nâng rìu như nâng núi, quầng trọng lực tím bốc quanh người; đá thiên thạch đen và cả bầy quái mất trọng lượng nổi lơ lửng,
   giãy giụa; nện rìu xuống: cột trọng lực tím ập xuống từng con, quái và đá rơi sầm, bị ép bẹp vào hố viền nứt vàng, quái khuỵu rạp rồi rã; đá vỡ vụn.
2. Tứ Diện Phủ (user chọn 23/12; làm lại cùng ngày cho có lực: lướt vào, dải vàng theo lưỡi, khựng hình, quái văng lộn, bốn dấu cùng nổ): bị vây bốn phía, dùng đủ bốn phần cây rìu: thúc chuôi ra sau (con sau lưng gập người, lùi), tát bản lưỡi (con bên này choáng, trượt ra),
   móc râu rìu vào chân (con bên kia ngã khuỵu), rồi giơ rìu chặt con trước mặt (ép bẹp, rung). Hiệu ứng chỉ là vệt vàng theo lưỡi và tia va chạm (vfx_tu_dien)."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from gif_chieu_truong_nam import doc, dan, giua, co, em, F, DT, NG, SA, HU, HG, C, CH
from gif_chieu_dao_nam import quai, _tan, dai_lua, nam
import chieu_riu_nam as cr, chieu_riu_tay as crt
def dan(W, im, x, y, mo=1.):      # như dan của kiem_nam nhưng chỉ ghép vùng có hình (cùng kết quả, nhanh hơn nhiều)
    bb = im.getbbox() if im.mode == 'RGBA' else None
    if bb is None: return
    im = im.crop(bb); im = im.resize((im.width * 2, im.height * 2), 0); x, y = round(x) + 2 * bb[0], round(y) + 2 * bb[1]
    if mo < 1: im.putalpha(im.split()[3].point(lambda v: int(v * mo)))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W.width, x + im.width), min(W.height, y + im.height)
    if x1 > x0 and y1 > y0: W.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


def giua(P, im, x, y, mo=1.): dan(P, im, x - im.width, y - im.height, mo)


B = {}; RUNG = {}; _h = {}; K1 = 'gen_ai/ket_qua/tho/'
G = 'gen_ai/don_moi/tho_riu/'


def hu(ten, bo):
    if (bo, ten) not in _h: _h[(bo, ten)] = doc(f'{K1}{bo}/{ten}/*.png')
    return _h[(bo, ten)]


def anh(p):
    if p not in _h: _h[p] = Image.open(K1 + p).convert('RGBA')
    return _h[p]


# thời lượng mỗi khung theo đoạn (giây); b là lúc đứng nhìn
GIO1 = {'a': .055, 'b': .07, 'c': .055, 'd': .034, 'e': .065, 'f': .05}
QUAI1 = {'east': [(0, 2.5, -1.35), (1, 3.3, 1.25), (2, 4.3, -.2), (1, 1.7, 2.1), (0, 4.0, 2.4)],
         'doc': [(0, 2.6, -1.6), (1, 3.4, 1.4), (2, 4.4, -.1), (1, 1.8, 2.3), (0, 4.0, -2.6)]}
GOC1 = [-9, 7, -4, 11, -6]      # vân mỗi con nghiêng bao nhiêu độ
RIU1 = {'east': (100, 14), 'south': (0, 46), 'north': (4, -40)}      # chỗ lưỡi rìu chạm đất (điểm màn so với chân người); chỉnh theo khung boN


GIO2 = {'a': .075, 'b': .07, 'c': .034, 'd': .06, 'e': .05}
GIO3 = {'a': .045, 'b': .04, 'c': .045, 'd': .05, 'e': .03, 'f': .05, 'g': .05}
SO = {'kn1_xem_van': (GIO1, 'd'), 'kn1_trong_son': (GIO2, 'c'), 'kn2_tu_dien': (GIO3, 'e')}      # thời lượng, đoạn có nhát chạm đất
_so = ['kn1_trong_son']


def _moc(h, don=None):      # giờ bắt đầu từng đoạn + giờ chạm đất (M['het'])
    don = don or _so[0]; GI, dc = SO[don]; gg = [.05]; ten = ['the']
    for i, (d, v, ks) in enumerate(cr.BO[don][h]): d = 'abcdefg'[i]; gg += [GI[d]] * len(ks); ten += [d] * len(ks)
    gg += [.45]; ten += ['the']; s0 = [sum(gg[:i]) for i in range(len(gg))]
    M = {d: s0[ten.index(d)] for d in GI if d in ten}; M['het'] = M['het_d'] = s0[len(ten) - 1 - ten[::-1].index(dc)] + GI[dc]; return gg, s0, M


_v = {}


def van(z, goc):      # đường vân (ảnh gốc 64x128, lõi sáng ở giữa), co theo cỡ quái, nghiêng; trả (ảnh, mảng x lõi theo hàng)
    k = (round(z, 3), goc)
    if k not in _v:
        a = anh('xem_van/p_van_3_0.png').crop((12, 0, 48, 128)); a = co(a, z).rotate(goc, Image.NEAREST, expand=True); A = np.array(a).astype(int)
        lum = A[..., :3].sum(-1) * (A[..., 3] > 0); lo = np.array([np.argmax(r) if r.max() > 0 else -1 for r in lum]); _v[k] = (a, lo)
    return _v[k]


def dat_van(c, j, lo_t, sang):      # dán vân lên thân quái c (96x72), chỉ trong bóng quái; lo_t: phần trăm đã hiện từ trên xuống
    al = np.array(c)[..., 3]; ys, xs = np.nonzero(al > 0); y0, y1 = ys.min(), ys.max(); x0, x1 = xs.min(), xs.max(); z = (y1 - y0 + 6) / 128
    a, lo = van(z, GOC1[j]); A = np.array(a).astype(float); H_, W_ = A.shape[:2]; ox = (x0 + x1) // 2 - W_ // 2; oy = y0 - 3 - (H_ - round(128 * z)) // 2
    A[int(H_ * lo_t):, :, 3] = 0
    if sang > 0: A[..., :3] += (255 - A[..., :3]) * sang
    o = np.zeros((72, 96, 4)); yy0, xx0 = max(0, oy), max(0, ox); yy1, xx1 = min(72, oy + H_), min(96, ox + W_)
    o[yy0:yy1, xx0:xx1] = A[yy0 - oy:yy1 - oy, xx0 - ox:xx1 - ox]; o[..., 3] *= (al > 0)
    b = Image.fromarray(o.astype(np.uint8)); out = c.copy(); out.alpha_composite(b)
    duong = np.full(72, -1.); yr = np.arange(72) - oy; ok = (yr >= 0) & (yr < H_); duong[ok] = np.where(lo[yr[ok]] >= 0, lo[yr[ok]] + ox, -1); return out, duong


def tach(c, duong, w):      # hai nửa theo đường vân: trượt lệch nhau, nghiêng ra, rã dần
    A = np.array(c); al = A[..., 3] > 0; ys = np.nonzero(al.any(1))[0]; d = duong.copy(); ok = d >= 0
    d[~ok] = np.interp(np.arange(72)[~ok], np.arange(72)[ok], d[ok]) if ok.any() else 48
    trai = np.arange(96)[None, :] < d[:, None]; p = em(w / .32); o = Image.new('RGBA', (96 * 2, 72 * 2))
    for m_, s in ((trai, -1), (~trai, 1)):
        h_ = A.copy(); h_[~m_] = 0; h_ = Image.fromarray(h_)
        h_ = h_.rotate(-s * 16 * p, Image.NEAREST, center=(48 + s * 4, ys.max() if len(ys) else 64)); h_ = _tan(h_, max(0, (w - .35) / .5), 1)
        o.alpha_composite(h_, (48 + round(s * 12 * p), 36 + round(2 * p + (7 if s > 0 else 3) * p * p)))
    return o.crop((48, 36, 144, 108))


def xem_van(P, h, X, Y, t):
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; _, _, M = _moc(h); RUNG[h] = 0
    def cho(d, l=0.): return (X + d * NG, Y + l * SA) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA * 1.4)      # dọc: giãn sâu cho bầy khỏi dính thành một dải
    vat = []; tb, tc, tI = M['b'] + .15, M['c'], M['het_d']
    # 1. vân hiện dần trên từng con, con gần trước; 2. chạm đất: lóe, tách
    for j, (loai, d, l) in enumerate(QUAI1['east' if hx else 'doc']):
        x, y = cho(d, l); trai = x > X if hx else (j % 2 == 0); tv = tb + (tc - tb) * j / len(QUAI1['east']); tt = tI + .03 + .035 * j
        lo_t = em((t - tv) / .55); lac = 0
        if t < tv: c = quai(loai, int(t * 6 + j) % 3)
        elif t < tv + .3: c = quai(loai, int(t * 14) % 2, True); lac = 3 * np.sin((t - tv) * 70) * (1 - (t - tv) / .3)
        else: c = quai(loai, 0 if int(t * 3 + j) % 4 else 1, True)
        if t < tt:
            sang = .9 if tI <= t else .45 + .2 * np.sin(t * 9 + j) if t > tv + .55 else .2
            c2, duong = dat_van(c, j, lo_t, sang) if t >= tv else (c, None); c2 = c2.transpose(Image.FLIP_LEFT_RIGHT) if trai else c2
            vat.append((y, lambda c=c2, x=x, y=y, lac=lac: dan(P, c, x + lac - 96, y - 2 * 64)))
        else:
            w = t - tt; _, duong = dat_van(c, j, 1., 0)
            if w < 1.: o = tach(c, duong, w); o = o.transpose(Image.FLIP_LEFT_RIGHT) if trai else o; vat.append((y, lambda o=o, x=x, y=y: dan(P, o, x - 96, y - 2 * 64)))
            k = int(w * 26)
            if k < 8:
                b = co(hu('tach', 'xem_van')[1 + k], (np.array(c)[..., 3].any(1).sum() + 10) / 120); vat.append((y + 1, lambda b=b, x=x, y=y: giua(P, b, x, y - 50)))
    # 3. rìu chạm đất: bụi cát bung, rung
    w = t - tI + .02
    if 0 <= w < .5:
        k = min(7, int(w * 18)); b = co(hu('bui', 'xem_van')[1 + k], .55); rx, ry = RIU1[h]; vat.append((Y + ry + (1 if hy > 0 else -1), lambda b=b: dan(P, b, X + rx - b.width, Y + ry - 2 * b.height + 22)))
        if w < .14: RUNG[h] = 6
    vat.append((Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ---- Trọng Sơn ----
QUAI2 = {'east': [(0, 2.4, -1.3), (1, 3.2, 1.2), (2, 4.2, -.1), (1, 1.6, 2.0), (0, 4.1, 2.3)],
         'doc': [(0, 2.5, -1.7), (1, 3.3, 1.5), (2, 4.3, 0.), (1, 1.7, 2.4), (0, 4.0, -2.6)]}
DA2 = [(1.4, -2.0, 1, .9), (1.9, 1.9, 3, .7), (-1.2, 1.9, 2, .8), (2.9, .6, 1, .6), (-1.0, -2.1, 3, .65), (3.7, -1.9, 2, .75), (5.0, .9, 1, .55)]      # xa người để đá không che anh      # (m tới, m ngang, mẫu, cỡ)


HO2, VO2 = (3, 5), 4      # khung dùng được: dấu lún quái 0-3, dấu lún rìu 0-5 (sau đó AI đổi thành đĩa hồng), mảnh vỡ 1-4 (sau đó còn vụn đen)


def _bong(c, k=.55):      # bóng dưới chân: chính hình đó tô đen, ép dẹt (biến đổi ảnh, không vẽ)
    a = np.array(c); a[..., :3] = 0; a[..., 3] = (a[..., 3] > 0) * 255 * k; b = Image.fromarray(a.astype(np.uint8)); return co(b, 1, .22)


def trong_son(P, h, X, Y, t):
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; _, _, M = _moc(h); RUNG[h] = 0
    def cho(d, l=0.): return (X + d * NG, Y + l * SA) if hx else (X + l * NG * (hy or 1), Y + hy * d * SA * 1.4)
    tA, tB, tI = M['a'], M['b'], M['het']; L = em((t - tA - .25) / (tB + .5 - tA)); dat, vat = [], []
    # 1. quầng trọng lực tím quanh người: bốc lên từ lúc nâng rìu, tắt sau nhát nện
    mo = em((t - tA) / .5) * (1 - em((t - tI - .05) / .3))
    if mo > 0:
        q = co(hu('quang', 'trong_son')[1 + int(t * 12) % 8], .8 + .12 * L); vat.append((Y - 1, lambda q=q, mo=mo * .8: dan(P, q, X - q.width, Y - 2 * q.height + 22, mo)))
    # 2. đá thiên thạch: nổi lên, xoay chậm; nện xuống thì rơi sầm, vỡ vụn
    for k, (d, l, mau, z) in enumerate(DA2):
        x, y = cho(d, l); tr = tI + .015 * k; cao = (80 + 26 * (k % 3)) * L + 6 * np.sin(t * 2.6 + k) * L
        if t >= tr: cao = cao * (1 - em((t - tr) / .06))
        a = co(anh(f'trong_son/p_da2_{mau}_0.png'), z * .85).rotate((t * (18 + 6 * k)) % 360 if L > .05 else 0, Image.NEAREST, expand=True)
        if t < tr + .06:
            dat.append(lambda a=a, x=x, y=y, cao=cao: giua(P, _bong(a, .14 + .14 * (1 - min(1, cao / 80))), x, y + 4))
            vat.append((y, lambda a=a, x=x, y=y, cao=cao: giua(P, a, x, y - cao - a.height // 2)))
        else:
            w = t - tr - .06; b = hu('vo2', 'trong_son')
            if w < .34: v_ = co(b[(1, 1, 4, 4, 4, 4)[min(5, int(w * 16))]], z * .5)      # bỏ khung 2-3 (khối trắng đặc); vat.append((y, lambda v_=v_, x=x, y=y, mo=1 - em((w - .16) / .18): giua(P, v_, x, y - v_.height // 2 + 6, mo)))
    # 3. quái: nổi lên giãy giụa; cột trọng lực ập xuống, rơi sầm, ép bẹp, khuỵu rạp trong hố, rã
    for j, (loai, d, l) in enumerate(QUAI2['east' if hx else 'doc']):
        x, y = cho(d, l); trai = x > X if hx else (j % 2 == 0); tr = tI + .03 + .04 * j; cao = (66 + 18 * (j % 3)) * L + 7 * np.sin(t * 2.2 + j * 1.7) * L
        lat = (lambda c: c.transpose(Image.FLIP_LEFT_RIGHT)) if trai else (lambda c: c)
        if t < tr + .05:
            if t >= tr: cao *= 1 - em((t - tr) / .05)
            c = quai(loai, int(t * 6 + j) % 3) if L < .15 else quai(loai, 2 + int(t * 5 + j) % 3, True)
            c = lat(c).rotate(9 * np.sin(t * 1.9 + j) * L, Image.NEAREST, center=(48, 44))
            dat.append(lambda c=c, x=x, y=y, cao=cao: giua(P, _bong(c, .16 + .16 * (1 - min(1, cao / 70))), x, y + 6))
            vat.append((y, lambda c=c, x=x, y=y, cao=cao: dan(P, c, x - 96, y - 128 - cao)))
        else:
            w = t - tr - .05; hh = hu('ho2', 'trong_son'); kh = min(HO2[0], int(w * 12))
            dat.append(lambda b=co(hh[kh], .42), x=x, y=y, mo=1 - em((w - 1.1) / .5): giua(P, b, x, y + 10, mo))
            if w < .14: c = co(lat(quai(loai, 5, True)), 1.3, .55); vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - c.width, y - 2 * c.height)))
            elif w < 1.4: c = _tan(lat(quai(loai, 5 + min(4, int((w - .14) * 10)), True)), max(0, (w - .8) / .6), 1); vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - 96, y - 128)))
        cw = t - tr + .02
        if 0 <= cw < .4:
            cc = co(hu('cot', 'trong_son')[1 + min(5, int(max(0, cw - .05) * 16))], .5, .62)
            if cw < .05: a_ = np.array(cc); a_[int(cc.height * cw / .05):, :, 3] = 0; cc = Image.fromarray(a_)
            vat.append((y + .5, lambda cc=cc, x=x, y=y: dan(P, cc, x - cc.width, y - 2 * cc.height + 10)))
    # 4. lưỡi rìu nện đất: hố lớn + rung
    w = t - tI
    if w >= 0:
        rx, ry = RIU1[h]; hh = hu('ho2b', 'trong_son'); dat.append(lambda b=co(hh[min(HO2[1], int(w * 12))], .75), mo=1 - em((w - 1.1) / .5): giua(P, b, X + rx, Y + ry + 8, mo))
        if w < .2: RUNG[h] = 7
    for d_ in dat: d_()
    vat.append((Y, lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# chiêu 2 Tứ Diện Phủ, bản 3 (user 23/12: "rất đơ, so với đao là hiểu"): làm như Múa Hoa Đao: AI chỉ vẽ thân người tay không múa (tools/chieu_riu_tay.py), cây rìu thật (p_riu_1) xoay liền mạch theo tay trong không gian ba chiều.
# a lao tới, rìu kéo lê sau lưng; b phanh lại, rìu lộn vòng qua đầu ra trước, chuôi thúc con sau lưng; c rìu vòng quanh người lấy đà; x xoay người một vòng, tát bản lưỡi; y hạ thấp xoay vòng nữa, móc chân hất lên;
# e bật nhảy, rìu vút qua đầu; f bổ xuống; g ghì; h đứng dậy
GOI = {'a': .036, 'b': .034, 'c': .04, 'x': .045, 'y': .04, 'e': .042, 'f': .03, 'g': .055, 'h': .05}
ZR = .86; KVR = SA / NG; TAU = 2 * np.pi; DOC2 = 1.25      # cỡ rìu; độ ép mặt đất; giãn chiều sâu khi nhìn dọc
FH = {'east': 0., 'south': 90., 'north': 270.}
# chỗ hai nắm tay theo hướng mặt (0 = phải, 90 = về người xem, ...), từ chân, điểm ảnh khung
TAYX = np.array([(21, -29), (20, -21), (0, -16), (-20, -21), (-21, -29), (-19, -38), (0, -34), (20, -38)], float)
TAYY = np.array([(19, -27), (17, -19), (0, -15), (-17, -19), (-19, -27), (-20, -32), (0, -29), (20, -32)], float)
TAY2 = {'east': dict(the=(9, -25), chay=(-19, -20), gio=(-9, -20), nhay=(-13, -46), bo=(17, -12)), 'south': dict(the=(0, -20), chay=(-21, -23), gio=(-15, -18), nhay=(0, -47), bo=(0, -9)),
        'north': dict(the=(0, -20), chay=(20, -21), gio=(14, -22), nhay=(0, -51), bo=(0, -13))}
QUAI3 = [(0, 1.0, -.5, 'chuoi'), (1, 3.7, -2.1, 'tat'), (2, 2.7, 1.9, 'tat'), (0, 6.7, 1.7, 'moc'), (1, 6.6, -1.9, 'moc'), (2, 8.4, 0., 'bo')]
BUOC = [('a', 0, 0.), ('a', 1, 2.3), ('b', 1, 2.7), ('c', 1, 3.1), ('x', 1, 4.1), ('y', 1, 5.5), ('e', .3, 5.6), ('f', .7, 6.8), ('h', 1, 6.8)]
_r2 = {}


def _tay8(T, g): k = (g / 45.) % 8; i = int(k) % 8; u = k - int(k); return T[i] * (1 - u) + T[(i + 1) % 8] * u


def riu_that():      # cây rìu nằm ngang, cắt bớt 24 điểm cán trơn cho dài đúng như lúc cầm
    if 'r' not in _r2:
        from cung_nhin import khoi_lon
        a = khoi_lon(anh('tu_dien/p_riu_1_0.png')); b = Image.new('RGBA', (a.width - 24, a.height)); b.paste(a.crop((0, 0, 50, a.height)), (0, 0)); b.paste(a.crop((74, 0, a.width, a.height)), (50, 0)); _r2['r'] = b.crop(b.getbbox())
    return _r2['r']


def _gio2(h):      # khung -> đoạn; giờ đầu/cuối từng đoạn
    ds = crt.BANG[h]; gg = [.06] + [GOI[d] for d, _ in ds] + [.5]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _duong(h):      # bảng 2 ms: tay (x, y), chỗ cầm G, hướng az (độ, trên mặt đất), ngẩng el (độ), độ cao người
    if h in _r2: return _r2[h]
    gg, s0, M = _gio2(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; F_ = FH[h]; T = TAY2[h]; ts = np.arange(0, s0[-1] + 1, .002)
    e0 = 50.
    N = 0 if h == 'east' else 32      # nhìn dọc: nghiêng mặt phẳng vung cho vệt mở thành cung, không thành tấm ván thẳng
    # (giờ, G, az, el): az giảm = xoay ngược chiều kim đồng hồ nhìn từ trên
    a00 = {'east': F_, 'south': 0., 'north': 360.}[h]
    K = [(0, 34, a00, e0), (S('a', .0), 34, a00, e0), (S('a', .22), 30, (a00 + F_) / 2 if h != 'east' else F_, 88), (S('a', .6), 24, F_ + N, 176), (S('a', .8), 22, F_ + N, 191), (S('b', .12), 24, F_ + N, 189), (S('b', .45), 34, F_ + N, 100), (S('b', .8), 52, F_ + N, 14), (S('b', 1), 56, F_ + N, 4),
         (S('c', .15), 40, F_ - 14, 2), (S('c', 1), 12, F_ - 318, 2), (S('x', 1), 10, F_ - 678, 0), (S('y', .15), 10, F_ - 735, -12), (S('y', 1), 10, F_ - 1050, -16),
         (S('e', .1), 12, F_ - 1080 + max(2, N * .8), -14), (S('e', .22), 14, F_ - 1080 + N * .7, 10), (S('e', .6), 18, F_ - 1080 + N, 100), (S('e', 1), 20, F_ - 1080 + N, 146), (S('f', .3), 18, F_ - 1080 + N, 132), (S('f', .75), 14, F_ - 1080, -18), (S('f', .8), 14, F_ - 1080, -20), (S('g', 1), 14, F_ - 1080, -20),
         (S('h', .3), 22, F_ - 1080, -8), (S('h', .85), 34, a00 - 1080, e0), (ts[-1], 34, a00 - 1080, e0)]
    K = np.array(K, float); from scipy.interpolate import PchipInterpolator; ix = np.r_[True, np.diff(K[:, 0]) > 1e-4]; K = K[ix]; ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]
    # tay: theo dáng khóa; lúc xoay thì theo hướng mặt
    H_ = [(0, T['the']), (S('a', .1), T['the']), (S('a', .75), T['chay']), (S('b', .2), T['chay']), (S('b', .8), T['gio']), (S('c', .25), T['gio']), (S('c', .85), tuple(_tay8(TAYX, F_))), (S('e', .1), tuple(_tay8(TAYY, F_))), (S('e', .8), T['nhay']), (S('f', .2), T['nhay']), (S('f', .75), T['bo']), (S('h', .15), T['bo']), (S('h', .9), T['the']), (ts[-1], T['the'])]
    ht = [x[0] for x in H_]; tay = np.stack([np.interp(ts, ht, [x[1][i] for x in H_]) for i in (0, 1)], -1)
    for j, v in enumerate(ts):
        if M['x'][0] <= v < M['y'][1]:
            x_ = v < M['x'][1]; d = 'x' if x_ else 'y'; g = F_ - 360 * (v - M[d][0]) / (M[d][1] - M[d][0]); q = 0 if x_ else em((v - M['y'][0]) / .08); tay[j] = _tay8(TAYX, g) * (1 - q) + _tay8(TAYY, g) * q
    q = np.clip((ts - S('e', .28)) / (S('f', .7) - S('e', .28)), 0, 1); cao = 34 * np.sin(np.pi * q ** .8); _r2[h] = (ts, tay, *ga, cao); return _r2[h]


def _nhip4(h):      # giờ mỗi con trúng đòn (giờ người) + các lần khựng hình
    if ('n', h) in _r2: return _r2[('n', h)]
    _, _, M = _gio2(h); ts, _, _, az, _, _ = _duong(h); TH = []; hx, hy = HG[h]; di = _di2(M)
    for (_, d, l, phan) in QUAI3:
        if phan == 'chuoi': TH.append(M['b'][0] + .92 * (M['b'][1] - M['b'][0])); continue
        if phan == 'bo': TH.append(M['f'][0] + .75 * (M['f'][1] - M['f'][0])); continue
        a, b = M['x' if phan == 'tat' else 'y']; ds = []
        for v in np.arange(a, b - .01, .004):
            dd, ll = d - di(v), l; go = np.degrees(np.arctan2(ll if hx else hy * dd, dd if hx else ll)); ds.append((abs((az[int(v / .002)] - go + 180) % 360 - 180), v))
        TH.append(min(ds)[1])
    PA = sorted([(x, p) for x, p in zip(TH, (.07, .035, .035, .035, .035, .14))]); _r2[('n', h)] = (M, TH, PA); return _r2[('n', h)]


def _di2(M):
    A = [M[d][0] + p * (M[d][1] - M[d][0]) for d, p, _ in BUOC]; D_ = [x for _, _, x in BUOC]
    from scipy.interpolate import PchipInterpolator
    P_ = PchipInterpolator(A, D_); return lambda v: float(P_(min(max(v, A[0]), A[-1])))


def _warp(t, P):      # giờ thật -> giờ người (đứng khựng ở mỗi nhát); trả (giờ, đang khựng)
    for th, p in P:
        if t <= th: return t, False
        if t < th + p: return th, True
        t -= p
    return t, False


def _dai(size, Q, sau, t, z, mo=1., bo='tu_dien'):      # dải vàng uốn theo đường lưỡi rìu, chỉ dùng khung 0-3 (khung sau ngả nâu đen); trả [lớp xa, lớp gần]
    a = np.array(hu('dai', bo)[int(t * 16) % (4 if bo == 'tu_dien' else 3)]); a = a if bo == 'tu_dien' else a[:, :214]; hc = np.nonzero(a[..., 3].any(1))[0]; cc = np.nonzero(a[..., 3].any(0))[0]; a = a[hc[0]:hc[-1] + 1, cc[0]:cc[-1] + 1]
    Q = np.array(Q) / 2; d = np.hypot(*np.diff(Q, axis=0).T); s_ = np.r_[0, np.cumsum(d)]; L = s_[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 14: return None
    ss = np.arange(0, L, .4); X_ = np.interp(ss, s_, Q[:, 0]); Y_ = np.interp(ss, s_, Q[:, 1]); xa = np.interp(ss, s_, np.array(sau, float)) > .5; tx, ty = np.gradient(X_), np.gradient(Y_); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n
    z = z * min(1, .3 + L / 60); hh = a.shape[0] / 2 * z; uu_ = np.clip((ss / L * a.shape[1]).astype(int), 0, a.shape[1] - 1)
    for w in np.arange(-hh, hh, .4):
        px, py = np.round(X_ + nx * w).astype(int), np.round(Y_ + ny * w).astype(int); c = a[np.clip(int(w / z + a.shape[0] / 2), 0, a.shape[0] - 1), uu_]; k = (c[:, 3] > 120) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], k & xa), (o[1], k & ~xa)): x[py[mk], px[mk]] = c[mk]
    for x in o: x[..., 3] = (x[..., 3] * mo).astype(np.uint8)
    return [Image.fromarray(x) for x in o]


def _nhuom(a, mau, k=.55):
    A = np.array(a).astype(float); A[..., :3] = A[..., :3] * (1 - k) + np.array(mau) * k; return Image.fromarray(A.astype(np.uint8))


def _vang(a, k=.55):      # bóng mờ lúc lướt: ngả màu vàng (tô màu, không vẽ)
    A = np.array(a).astype(float); A[..., :3] = A[..., :3] * (1 - k) + np.array([255, 205, 110]) * k; return Image.fromarray(A.astype(np.uint8))


def tu_dien(P, h, X, Y, t):
    f = B[h][0]; hx, hy = HG[h]; gg, s0, M = _gio2(h); _, TH, PA = _nhip4(h); tau, khung_lai = _warp(t, PA); RUNG[h] = 0; ts, TAY, GR, AZ, EL, CAO = _duong(h); di = _di2(M); tI = TH[-1]; tF = tI + .05
    kd = 1 if hx else DOC2
    def cho(d, l=0.): return (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * kd * SA)
    ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0)
    vat, dat = [], []; Xh, Yh = cho(di(tau)); cur = khung_(tau); cao = 2 * CAO[ix(tau)]; that = cur == 0 or cur >= len(f) - 1
    def huong(v): i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG])
    def lop(v, dy):      # 1 trước người, -1 sau lưng
        if abs(dy) > .12: return 1 if dy > 0 else -1
        return 1 if h != 'north' else -1
    def diem(v, q): i = ix(v); d = huong(v); p = TAY[i] + chieu(d) * (q - GR[i]) * ZR; x, y = cho(di(v)); return (x + 2 * p[0], y + 2 * p[1] - 2 * CAO[i]), lop(v, d[1])
    # 1. người + bóng mờ vàng lúc lao tới, lúc nhảy
    for k, mo in ((2, .16), (1, .3)):
        u = tau - .04 * k
        if M['a'][0] < u < M['b'][0] + .1 or M['e'][0] + .1 < u < tI: xa, ya = cho(di(u)); vat.append((Yh - 2, lambda c=_vang(f[khung_(u)]), xa=xa, ya=ya - 2 * CAO[ix(u)], mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    dat.append(lambda: giua(P, _bong(f[cur], .26 - .1 * cao / 70), Xh, Yh + 4))
    vat.append((Yh, lambda: dan(P, f[cur], Xh - CH[0] * 2, Yh - CH[1] * 2 - cao)))
    # 2. dải vàng bám lưỡi rìu; chuôi có dải mảnh
    if not that:
        for q_, dai_, z, mo in ((4, .1, .3, .7), (84, .24, .95, 1.)):
            vs = np.arange(max(M['a'][0] + .1, tau - dai_), min(tau, tI) + 1e-6, .003)
            if len(vs) > 4 and tau < tI + .12 and (q_ > 9 or tau < M['y'][1]):
                Q, lp = zip(*[diem(v, q_) for v in vs]); b_ = _dai(P.size, Q, [l < 0 for l in lp], t, z, mo * (1 - em((tau - tI) / .12)))
                if b_: vat += [(Yh - .6, lambda b=b_[0]: dan(P, b, 0, 0)), (Yh + .6, lambda b=b_[1]: dan(P, b, 0, 0))]
        i = ix(tau); d = huong(tau); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; y0 = R_.height / 2
        a_ = np.radians(AZ[i]); e_ = np.array([-np.sin(a_), np.cos(a_), 0]) if M['c'][0] < tau < M['e'][0] else np.array([-np.sin(np.radians(EL[i])) * np.cos(a_), -np.sin(np.radians(EL[i])) * np.sin(a_), np.cos(np.radians(EL[i]))]); w = max(.72, abs(float(chieu(e_) @ p)))
        MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1); t_ = TAY[i]
        for x0, x1, sg in ((0, int(G_), -1), (int(G_), R_.width, 1)):
            z_ = np.array(R_); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx, by = nam(Image.fromarray(z_), Xh + 2 * t_[0], Yh + 2 * t_[1] - cao, 0, 1, 1, (G_, y0), M=MT); vat.append((Yh + .7 * lop(tau, sg * d[1]), lambda im=im, bx=bx, by=by: dan(P, im, bx, by)))
        if M['a'][0] + .14 < tau < M['b'][0] + .03:      # lưỡi rìu kéo lê tóe lửa trên đất
            (qx, qy), _ = diem(tau, 84); tt = co(hu('tia', 'tu_dien')[int(t * 30) % 3], .3); vat.append((Yh + .8, lambda tt=tt: giua(P, tt, qx, qy + 18, .9)))
    # 3. bầy quái
    for j, (loai, d, l, phan) in enumerate(QUAI3):
        x0, y0 = cho(d, l); w = tau - TH[j]; qx, qy = cho(di(TH[j])); rx, ry = (x0 - qx) / NG, (y0 - qy) / SA; r_ = np.hypot(rx, ry) + 1e-6; rx, ry = rx / r_, ry / r_; tx, ty = ry, -rx      # văng ra ngoài + theo chiều rìu xoay
        lat = x0 > (Xh if w < 0 else qx) + 2; bay = goc = 0.; nam_ = False; x, y = x0, y0
        if w < 0: c = quai(loai, int(tau * 7 + j) % 3); g_ = .25 * em(tau / .5); x, y = x0 + (qx - x0) * .05 * g_, y0 + (qy - y0) * .05 * g_
        else:
            T_ = {'chuoi': .4, 'tat': .5, 'moc': .5, 'bo': .3}[phan]; p = min(1., w / T_); q = 1 - (1 - p) ** 2
            v_ = {'chuoi': (rx * 1.7, ry * 1.7), 'tat': (rx * 1.2 + tx * 1.5, ry * 1.2 + ty * 1.5), 'moc': (rx * .5 + tx * .5, ry * .5 + ty * .5), 'bo': (rx * .5, ry * .5)}[phan]; x, y = x0 + v_[0] * q * NG, y0 + v_[1] * q * SA
            cao_ = {'chuoi': 26, 'tat': 52, 'moc': 92, 'bo': 0}[phan]; bay = cao_ * (4 * p * (1 - p) if phan != 'moc' else np.sin(min(1., p * 1.7) * np.pi / 2) * (1 - em((p - .6) / .4))); goc = 360 * {'chuoi': 0, 'tat': 1, 'moc': 1, 'bo': 0}[phan] * em(p)
            if p < 1: c = quai(loai, {'chuoi': 0, 'tat': 2 + int(w * 12) % 3, 'moc': 5, 'bo': 5}[phan], True)
            else: c = quai(loai, 9, True); nam_ = True
            if phan == 'bo' and w < .12: c = co(quai(loai, 5, True), 1.3, .55)
        v = tau - tF - .03 * abs(j - 5)
        if phan != 'bo' and 0 <= v < .26: bay += 30 * np.sin(v / .26 * np.pi); c = quai(loai, 7, True) if nam_ else c
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c
        if goc and not nam_: c = c.rotate(goc * (1 if v_[0] < 0 else -1), Image.NEAREST, center=(48, 44))
        if tau > tF + .25: c = _tan(c, (tau - tF - .25) / .5, 1)
        if tau > tF + .75: continue
        dat.append(lambda c=c, x=x, y=y, bay=bay: giua(P, _bong(c, .14 + .12 * (1 - min(1, bay / 60))), x, y + 6))
        if c.size == (96, 72): vat.append((y, lambda c=c, x=x, y=y, bay=bay: dan(P, c, x - 96, y - 128 - bay)))
        else: vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - c.width, y - 2 * c.height)))
        ty_ = y - bay - (26 if nam_ else 44)
        if 0 <= w < .16:
            tt = co(hu('tia2' if phan == 'bo' else 'tia', 'tu_dien')[min(2, int(w * 22))], .95 if phan == 'bo' else .72); vat.append((max(y, Yh) + .9, lambda tt=tt, x=x, ty_=ty_, mo=1 - em((w - .08) / .08): giua(P, tt, x, ty_, mo)))
        if phan == 'moc' and .5 <= w < .62: RUNG[h] = max(RUNG[h], 3)
        if .12 <= w and tau < tF: dd = co(hu('tia', 'tu_dien')[0], .24); vat.append((y + .7, lambda dd=dd, x=x, ty_=ty_, mo=.55 + .45 * np.sin(t * 22 + j): giua(P, dd, x, ty_, mo)))
        v = tau - tF - .03 * abs(j - 5)      # nhát bổ dội ra: chỉ con bị bổ có vệt bổ lớn; các con kia dấu sáng nổ bung, người nảy lên
        if phan != 'bo' and 0 <= v < .2: tt = co(hu('tia2', 'tu_dien')[min(2, int(v * 18))], 1.05); vat.append((y + .8, lambda tt=tt, x=x, ty_=ty_, mo=1 - em((v - .1) / .1): giua(P, tt, x, ty_ - 6, mo)))
        if phan == 'bo' and 0 <= tau - tI < .45: v = tau - tI; cc = co(hu('cha', 'tu_dien')[min(2, int(v * 22))], .6, .8); vat.append((y + .8, lambda cc=cc, x=x, y=y, mo=1 - em((v - .16) / .24): dan(P, cc, x - cc.width, y - 2 * cc.height + 26, mo)))
    if khung_lai: RUNG[h] = 9 if tau >= tI - 1e-6 else 4
    if 0 <= tau - tF < .22: RUNG[h] = max(RUNG[h], 6)
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ---- chiêu 1 Trọng Sơn làm lại thân người (user duyệt cách tay không của Tứ Diện Phủ 23/12: "Đạt, sửa chiêu 1"); giữ nguyên quầng tím, pha lê, cột trọng lực đã duyệt ----
# a cắm rìu xuống đất, ghì xuống; b gồng nhấc (cả bầy mất trọng lượng); c hất rìu lên vai; d e f quay rìu bánh xe đứng vòng một; k l vòng hai, mỗi vòng một bước, lưỡi rìu hất tung con đang lơ lửng; g dựng rìu lên đỉnh đầu; h giữ; i nện; j ghì; m đứng dậy
GOS = {'a': .042, 'b': .06, 'c': .042, 'd': .036, 'e': .032, 'f': .03, 'k': .03, 'l': .027, 'g': .036, 'h': .055, 'i': .026, 'j': .06, 'm': .05}
TAY1 = {'east': dict(nhac=(12, -11), vai=(-9, -37), cao=(-3, -58)), 'south': dict(nhac=(0, -7), vai=(-14, -33), cao=(0, -58)), 'north': dict(nhac=(0, -12), vai=(16, -41), cao=(0, -60))}
QUAIS = [(0, 2.7, -.75, 1), (1, 3.1, 1.1, 1), (2, 4.9, -1.3, 2), (1, 5.3, 1.3, 2), (0, 7.8, .1, 0)]      # (loại, m tới, m ngang, bị vòng rìu thứ mấy hất)
DAS = [(.5, -2.5, 1, .8), (-1.2, 2.7, 2, .75), (6.6, 3.1, 3, .65), (-1.2, -1.8, 3, .6), (3.9, -3.0, 2, .7), (7.6, -2.4, 1, .6)]      # để xa đường đi của anh và lưỡi rìu
BUOC1 = [('a', 0, 0.), ('c', .3, 0.), ('c', 1, .4), ('d', 1, .9), ('e', 1, 1.2), ('f', 1, 1.5), ('k', 1, 2.3), ('l', 1, 2.6), ('g', 1, 2.7), ('h', 1, 2.7), ('i', .75, 3.6), ('m', 1, 3.6)]


def _gios(h):
    ds = crt.BANG1[h]; gg = [.06] + [GOS[d] for d, _ in ds] + [.5]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _do_tay(a, g, h):      # dò nắm tay thật trong khung (đốm màu da), lấy đốm gần chỗ dự tính g nhất; bỏ mặt (đốm lớn nhất)
    from scipy import ndimage as nd
    A = np.array(a).astype(int); R_, G_, B_ = A[..., 0], A[..., 1], A[..., 2]; k = (A[..., 3] > 0) & (R_ > 215) & (G_ > 120) & (G_ < 200) & (B_ > 95) & (B_ < 175) & (R_ - B_ > 60); L, n = nd.label(k, np.ones((3, 3))); D_ = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(L == i); x, y = xs.mean() - CH[0], ys.mean() - CH[1]
        if len(xs) >= 7 and not (h == 'south' and abs(x) < 10 and len(xs) > 30): D_.append((len(xs), x, y))
    if h == 'east' and len(D_) > 1: D_ = [d for d in D_ if d is not max(D_)] if max(D_)[0] > 32 else D_
    D_ = [(np.hypot(x - g[0], y - g[1]), x, y) for _, x, y in D_]; b = min(D_, default=(99, 0, 0)); return np.array(b[1:]) if b[0] < 17 else None


def _duong1(h):      # như _duong: tay, chỗ cầm, hướng, ngẩng (giảm dần = rìu quay tới trước, xuống, ra sau, lên), độ cao
    if ('d1', h) in _r2: return _r2[('d1', h)]
    from scipy.interpolate import PchipInterpolator
    gg, s0, M = _gios(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; F_ = FH[h]; T = {**TAY2[h], **TAY1[h]}; ke = tuple(_tay8(TAYX, F_)); ts = np.arange(0, s0[-1] + 1, .002); N = 0 if h == 'east' else 34; V = 42 if h == 'north' else 0; a00 = {'east': F_, 'south': 0., 'north': 360.}[h]
    K = [(0, 34, a00, 50), (S('a', .05), 34, a00, 50), (S('a', .35), 36, (a00 + F_) / 2, 80), (S('a', .85), 34, F_ + V, -12), (S('a', 1), 34, F_ + V, -17), (S('b', 1), 34, F_ + V, -17), (S('c', .25), 32, F_ + V, -10), (S('c', .7), 26, F_ + N, 80), (S('c', 1), 22, F_ + N, 138),
         (S('d', .15), 22, F_ + N, 134), (S('d', .6), 16, F_ + N, 60), (S('d', 1), 16, F_ + N, -5), (S('e', .5), 38, F_ + N, -90), (S('e', 1), 30, F_ + N, -165), (S('f', .6), 20, F_ + N, -215), (S('f', 1), 18, F_ + N, -240),
         (S('k', .5), 14, F_ + N, -300), (S('k', 1), 16, F_ + N, -368), (S('l', .5), 38, F_ + N, -450), (S('l', 1), 30, F_ + N, -525), (S('g', .5), 22, F_ + N, -585), (S('g', 1), 16, F_ + N * .5, -622), (S('h', 1), 16, F_ + N * .5, -616), (S('i', .15), 16, F_ + N * .4, -620), (S('i', .75), 14, F_ + V, -738), (S('j', 1), 14, F_ + V, -740),
         (S('m', .3), 22, F_ + V, -728), (S('m', .85), 34, a00, -670), (ts[-1], 34, a00, -670)]
    K = np.array(K, float); ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]
    H_ = [(0, T['the']), (S('a', .15), T['the']), (S('a', .85), T['nhac']), (S('c', .1), T['nhac']), (S('c', .85), T['vai']), (S('d', .1), T['vai']), (S('d', .42), ke), (S('e', .1), ke), (S('e', .8), T['gio']), (S('f', .1), T['gio']), (S('f', .9), T['vai']), (S('k', .1), T['vai']), (S('k', .42), ke), (S('l', .1), ke), (S('l', .8), T['gio']), (S('g', .1), T['gio']), (S('g', .85), T['cao']), (S('i', .1), T['cao']), (S('i', .75), T['bo']), (S('m', .15), T['bo']), (S('m', .9), T['the']), (ts[-1], T['the'])]
    tay = np.stack([np.interp(ts, [x[0] for x in H_], [x[1][i] for x in H_]) for i in (0, 1)], -1)
    if h != 'north' and B:      # kéo về nắm tay dò được ở giữa mỗi khung
        tm, le = [0.], [np.zeros(2)]
        for i, (d, _) in enumerate(crt.BANG1[h]):
            v = (s0[i + 1] + s0[i + 2]) / 2; g = tay[int(v / .002)]; q = _do_tay(B[h][0][i + 1], g, h) if d in 'cdefklgij' else None
            if q is not None: tm.append(v); le.append(q - g)
            elif d in 'abhm': tm.append(v); le.append(np.zeros(2))
        tay = tay + np.stack([np.interp(ts, tm + [ts[-1]], [x[i] for x in le] + [0.]) for i in (0, 1)], -1)
    from scipy.ndimage import gaussian_filter1d as gf; tay = gf(tay, 11, axis=0, mode='nearest')
    b = (ts > S('a', 1)) & (ts < S('c', .1)); tay[b, 0] += .8 * np.sin(ts[b] * 75); b = (ts > S('g', .9)) & (ts < S('i', 0)); tay[b, 0] += .6 * np.sin(ts[b] * 60)
    _r2[('d1', h)] = (ts, tay, *ga, np.zeros(len(ts))); return _r2[('d1', h)]


def trong_son2(P, h, X, Y, t):
    from scipy.interpolate import PchipInterpolator
    f = B[h][0]; hx, hy = HG[h]; gg, s0, M = _gios(h); D_ = _duong1(h); ts, TAY, GR, AZ, EL, _ = D_; S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; kd = 1 if hx else DOC2; RUNG[h] = 0
    W_ = {1: S('d', .85), 2: S('k', .85)}; tI = S('i', .75); PA = [(W_[1], .05), (W_[2], .06), (tI, .15)]; tau, lai = _warp(t, PA)
    A_ = [S(d, p) for d, p, _ in BUOC1]; pdi = PchipInterpolator(A_, [x for _, _, x in BUOC1]); di = lambda v: float(pdi(min(max(v, A_[0]), A_[-1])))
    def cho(d, l=0.): return (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * kd * SA)
    ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); cur = max([i for i in range(len(f)) if s0[i] <= tau + 1e-6], default=0); that = cur == 0 or cur >= len(f) - 1
    vat, dat = [], []; Xh, Yh = cho(di(tau)); tB = M['b'][0]; L = em((tau - tB) / .75)
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG])
    def huong(v): i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    lop = lambda dy: (1 if dy > 0 else -1) if abs(dy) > .12 else (1 if h != 'north' else -1)
    def diem(v, q): i = ix(v); d = huong(v); p = TAY[i] + chieu(d) * (q - GR[i]) * ZR; x, y = cho(di(v)); return (x + 2 * p[0], y + 2 * p[1]), lop(d[1])
    # 1. quầng tím: bốc từ lúc gồng nhấc, mạnh nhất lúc rìu dựng trên đỉnh đầu
    mo = em((tau - tB) / .14) * (.6 + .4 * em((tau - M['g'][0]) / .3)) * (1 - em((tau - tI - .02) / .1))
    if mo > 0: q = co(hu('quang', 'trong_son')[1 + int(t * 12) % 8], .78 + .22 * em((tau - M['g'][0]) / .4)); vat.append((Yh - 1.5, lambda q=q, mo=mo * .85: dan(P, q, Xh - q.width, Yh - 2 * q.height + 22, mo)))
    # 2. người
    for k, mo_ in ((2, .16), (1, .3)):
        u = tau - .04 * k
        if M['d'][0] < u < M['l'][1] or M['i'][0] < u < tI: xa, ya = cho(di(u)); cu = max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0); vat.append((Yh - 1, lambda c=_nhuom(f[cu], (170, 120, 255)), xa=xa, ya=ya, mo_=mo_: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo_)))
    dat.append(lambda: giua(P, _bong(f[cur], .26), Xh, Yh + 4)); vat.append((Yh, lambda: dan(P, f[cur], Xh - CH[0] * 2, Yh - CH[1] * 2)))
    # 3. dải tím + cây rìu
    if not that:
        vs = np.arange(max(M['c'][0] + .05, tau - (.11 if tau > M['i'][0] and not hx else .22)), min(tau, tI) + 1e-6, .003)
        if len(vs) > 4 and tau < tI + .12 and not M['g'][1] + .2 < tau < M['i'][0] + .02:
            from scipy.ndimage import gaussian_filter1d as gf
            Q, lp = zip(*[diem(v, 84) for v in vs]); Q = np.array(Q); Q_ = gf(Q, 4 if tau > M['i'][0] else 13, axis=0, mode='nearest'); Q = Q_ + (Q[-1] - Q_[-1]) * np.linspace(0, 1, len(Q))[:, None] ** 3      # vuốt cong dải, đầu dải vẫn dính lưỡi rìu
            b_ = _dai(P.size, Q, [l < 0 or h == 'south' and tau > M['i'][0] for l in lp], t, .95, 1 - em((tau - tI) / .12), 'trong_son')
            if b_: vat += [(Yh - .6, lambda b=b_[0]: dan(P, b, 0, 0)), (Yh + .6, lambda b=b_[1]: dan(P, b, 0, 0))]
        i = ix(tau); d = huong(tau); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; a_, e0 = np.radians(AZ[i]), np.radians(EL[i])
        e_ = np.array([-np.sin(e0) * np.cos(a_), -np.sin(e0) * np.sin(a_), np.cos(e0)]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1); t_ = TAY[i]
        for x0, x1, sg in ((0, int(G_), -1), (int(G_), R_.width, 1)):
            z_ = np.array(R_); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx, by = nam(Image.fromarray(z_), Xh + 2 * t_[0], Yh + 2 * t_[1], 0, 1, 1, (G_, R_.height / 2), M=MT); vat.append((Yh + .7 * (-1 if h == 'north' and lop(d[1]) < 0 else lop(sg * d[1])), lambda im=im, bx=bx, by=by: dan(P, im, bx, by)))
    # 4. pha lê đen nổi lên, rơi vỡ
    for k, (d, l, mau, z) in enumerate(DAS):
        x, y = cho(d, l); tr = tI + .015 * k; cao = (80 + 26 * (k % 3)) * L + 6 * np.sin(t * 2.6 + k) * L; cao *= 1 - em((tau - tr) / .06)
        a = co(anh(f'trong_son/p_da2_{mau}_0.png'), z * .85).rotate((t * (18 + 6 * k)) % 360 if L > .05 else 0, Image.NEAREST, expand=True)
        if tau < tr + .06: dat.append(lambda a=a, x=x, y=y, cao=cao: giua(P, _bong(a, .14 + .14 * (1 - min(1, cao / 80))), x, y + 4)); vat.append((y, lambda a=a, x=x, y=y, cao=cao: giua(P, a, x, y - cao - a.height // 2)))
        elif tau < tr + .15: v_ = co(hu('vo2', 'trong_son')[0], z * (.45 + 2 * (tau - tr - .06))); vat.append((y, lambda v_=v_, x=x, y=y: giua(P, v_, x, y - v_.height // 2 + 6)))
    # 5. bầy quái: mất trọng lượng nổi lên, bị vòng rìu hất tung lộn vòng, rồi cột trọng lực dập xuống
    for j, (loai, d, l, vong_) in enumerate(QUAIS):
        if h == 'south': l = (-1.3, 1.4, -1.4, 1.5, .8)[j]      # hướng xuống: dạt sang bên để không che anh
        x, y = cho(d, l); tr = tI + .06 + .035 * j; cao = (54 + 16 * (j % 3)) * L + 6 * np.sin(t * 2.2 + j * 1.7) * L; goc = 9 * np.sin(t * 1.9 + j) * L; w = tau - W_[vong_] - .02 * (j % 2) if vong_ else -1
        if w >= 0: q = 1 - (1 - min(1, w / .5)) ** 2; ex, ey = cho(d + (2.4 if vong_ == 1 else 1.7) * q, l * (1 + (1.2 if vong_ == 1 else .3) * q)); x, y = ex, ey; cao += (58 + 14 * (j % 2)) * q; goc += -400 * q * (1 if hx >= 0 else -1)
        trai = x > Xh if hx else (j % 2 == 0); lat = (lambda c: c.transpose(Image.FLIP_LEFT_RIGHT)) if trai else (lambda c: c)
        if 0 <= w < .16: tt = co(_nhuom(hu('tia', 'tu_dien')[min(2, int(w * 22))], (190, 130, 255), .5), .85); vat.append((max(y, Yh) + .9, lambda tt=tt, x=x, yy=y - cao - 44, mo=1 - em((w - .08) / .08): giua(P, tt, x, yy, mo)))
        if tau < tr + .05:
            cao *= 1 - em((tau - tr) / .05); c = quai(loai, int(t * 6 + j) % 3) if L < .15 else quai(loai, 5 if 0 <= w < .2 else 2 + int(t * 5 + j) % 3, True); c = lat(c).rotate(goc, Image.NEAREST, center=(48, 44))
            dat.append(lambda c=c, x=x, y=y, cao=cao: giua(P, _bong(c, .16 + .16 * (1 - min(1, cao / 90))), x, y + 6)); vat.append((y, lambda c=c, x=x, y=y, cao=cao: dan(P, c, x - 96, y - 128 - cao)))
        else:
            w = tau - tr - .05; dat.append(lambda b=co(hu('ho2', 'trong_son')[min(HO2[0], int(w * 12))], .42), x=x, y=y, mo=1 - em((w - .7) / .4): giua(P, b, x, y + 10, mo))
            if w < .14: c = co(lat(quai(loai, 5, True)), 1.3, .55); vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - c.width, y - 2 * c.height)))
            elif w < 1.1: c = _tan(lat(quai(loai, 5 + min(4, int((w - .14) * 10)), True)), max(0, (w - .55) / .5), 1); vat.append((y, lambda c=c, x=x, y=y: dan(P, c, x - 96, y - 128)))
        cw = tau - tr + .02
        if 0 <= cw < .4:
            cc = co(hu('cot', 'trong_son')[1 + min(5, int(max(0, cw - .05) * 16))], .5, .62)
            if cw < .05: z_ = np.array(cc); z_[int(cc.height * cw / .05):, :, 3] = 0; cc = Image.fromarray(z_)
            vat.append((y + .5, lambda cc=cc, x=x, y=y: dan(P, cc, x - cc.width, y - 2 * cc.height + 10)))
    # 6. dấu lún chỗ rìu chạm đất: lúc cắm rìu (nhỏ), lúc nện (lớn)
    for t0, z, giu in ((S('a', .9), .34, .45), (tI, .8, .9)):
        w = tau - t0
        if 0 <= w < giu + .4: (rx, ry), _ = diem(t0, 78); dat.append(lambda b=co(hu('ho2b', 'trong_son')[min(HO2[1], int(w * 12))], z), rx=rx, ry=ry, mo=1 - em((w - giu) / .4): giua(P, b, rx, ry + 14, mo))
        if 0 <= w < .15: RUNG[h] = max(RUNG[h], 7 if z > .5 else 3)
    if lai: RUNG[h] = 10 if tau >= tI - 1e-6 else 4
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ---- chiêu 3 Từ Thạch (user chọn hướng D bảng phác lần 2, 23/12) ----
# a kéo rìu lao vào; x xoay một vòng, cát sắt dưới đất dựng dậy theo lưỡi rìu; p nện rìu cắm đất: hai cánh từ trường bằng cát sắt mọc ra, cả bầy bị nhấc bổng dính vào đường sức; r ghì; q gồng nhổ rìu dựng lên;
# b u f / d v múa rìu số 8, mỗi nhát đảo cực một lần: cả bầy bị quật từ cánh này sang cánh kia; g h dựng rìu lên cao, hai cánh căng hết cỡ; i nện: từ trường sập, cả bầy đập vào nhau thành hoa kim sắt; j ghì; m đứng dậy
GO3 = {'a': .036, 'x': .036, 'p': .028, 'r': .07, 'q': .05, 'b': .036, 'u': .034, 'f': .036, 'd': .036, 'v': .034, 'g': .04, 'h': .055, 'i': .026, 'j': .06, 'm': .05}
BUOC3 = [('a', 0, 0.), ('a', 1, 1.5), ('x', 1, 2.4), ('p', .8, 2.9), ('u', 1, 2.9), ('f', 1, 3.1), ('d', 1, 3.3), ('h', 1, 3.3), ('i', .75, 4.1), ('m', 1, 4.1)]
QUAI_3 = [(0, 2.9, -1.35, 1), (1, 3.7, 1.5, -1), (2, 4.9, -1.7, 1), (0, 5.5, 1.0, -1), (1, 6.2, -.5, 1), (2, 3.3, 2.6, -1)]      # (loại, m tới, m ngang, bị hút sang cánh nào trước)
TREO = [(1., 38, .0), (1., 42, .5), (.62, 74, .3), (.64, 80, .8), (1., 78, .6), (1., 96, .15)]      # chỗ treo trên đường sức: (cỡ, góc đi từ cực trên 0 xuống cực dưới 180, nhịp lắc)
HC3 = 118      # nửa khoảng cách hai cực (điểm màn)
_r3 = {}


def _gio3(h):
    ds = crt.BANG3[h]; gg = [.06] + [GO3[d] for d, _ in ds] + [.6]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _duong3(h):
    if h in _r3: return _r3[h]
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    gg, s0, M = _gio3(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; F_ = FH[h]; T = {**TAY2[h], **TAY1[h]}; ke, th = tuple(_tay8(TAYX, F_)), tuple(_tay8(TAYY, F_)); ts = np.arange(0, s0[-1] + 1, .002)
    N = 0 if h == 'east' else 34; V = {'east': 0, 'south': 38, 'north': 42}[h]; a00 = {'east': F_, 'south': 0., 'north': 360.}[h]; W = F_ - 540; n1, n2 = (24, -24) if h == 'east' else (44, 14)      # số 8: hai nhát nghiêng hai bên
    K = [(0, 34, a00, 50), (S('a', .22), 28, (a00 + F_ + N) / 2, 88), (S('a', .6), 24, F_ + N, 176), (S('a', 1), 22, F_ + N, 189), (S('x', .12), 20, F_ - 60, 188), (S('x', .5), 11, F_ - 310, 187), (S('x', 1), 10, W, 186),
         (S('p', .3), 14, W + V * .4, 118), (S('p', .8), 14, W + V, 198), (S('r', 1), 14, W + V, 199), (S('q', .3), 14, W + V, 190), (S('q', 1), 16, W + N * .5, 88), (S('b', .15), 16, W + n1 * .6, 96), (S('b', 1), 14, W + n1, 198), (S('u', .5), 34, W + n1, 272), (S('u', 1), 28, W + (n1 + n2) / 2, 345), (S('f', 1), 20, W + n2, 415),
         (S('d', .3), 16, W + n2, 455), (S('d', 1), 14, W + n2, 556), (S('v', .5), 34, W + n2, 632), (S('v', 1), 28, W + N, 702), (S('g', 1), 16, W + N * .5, 806), (S('h', 1), 16, W + N * .5, 800), (S('i', .15), 16, W + N * .5, 804), (S('i', .75), 14, W + V, 919), (S('j', 1), 14, W + V, 920), (S('m', .3), 22, W + V * .8, 905), (S('m', .85), 34, a00 - 540, 850), (ts[-1], 34, a00 - 540, 850)]
    K = np.array(K, float); ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]
    H_ = [(0, T['the']), (S('a', .1), T['the']), (S('a', .75), T['chay'])] + [(S('x', (k + .5) / 8), tuple(_tay8(TAYX, F_ - 45 * (k + 1)))) for k in range(8)] + [(S('p', .15), ke), (S('p', .8), T['bo']), (S('r', 1), T['bo']), (S('q', .95), T['cao']), (S('b', .1), T['cao']), (S('b', .9), th), (S('u', .15), th), (S('u', .9), T['gio']), (S('f', .1), T['gio']), (S('f', .9), T['vai']), (S('d', .1), T['vai']), (S('d', .9), th),
         (S('v', .15), th), (S('v', .9), T['gio']), (S('g', .1), T['gio']), (S('g', .9), T['cao']), (S('i', .1), T['cao']), (S('i', .75), T['bo']), (S('m', .15), T['bo']), (S('m', .9), T['the']), (ts[-1], T['the'])]
    tay = np.stack([np.interp(ts, [x[0] for x in H_], [x[1][i] for x in H_]) for i in (0, 1)], -1)
    if h != 'north' and B:
        tm, le = [0.], [np.zeros(2)]
        for i, (d, _) in enumerate(crt.BANG3[h]):
            v = (s0[i + 1] + s0[i + 2]) / 2; g = tay[int(v / .002)]; q = _do_tay(B[h][0][i + 1], g, h) if d in 'pqbufdvgij' else None; tm.append(v); le.append(np.zeros(2) if q is None else q - g)
        tay = tay + np.stack([np.interp(ts, tm + [ts[-1]], [x[i] for x in le] + [0.]) for i in (0, 1)], -1)
    tay = gf(tay, 9, axis=0, mode='nearest')
    for a_, b_ in ((S('r', .1), S('q', .5)), (S('g', .9), S('i', 0))): b = (ts > a_) & (ts < b_); tay[b, 0] += .8 * np.sin(ts[b] * 75)
    _r3[h] = (ts, tay, *ga); return _r3[h]


def _cat(size, Q, sau, t, z, sang=0., mo=1., deu=False, ten='p_cat_2_0.png'):      # dải cát sắt chạy dọc đường Q (điểm màn 2x): ảnh lặp gương, cuộn dần theo thời gian; thuôn hai đầu; trả [lớp xa, lớp gần]
    if ('cat', ten) not in _h: a = np.array(anh('tu_thach/' + ten)); y = np.nonzero((a[..., 3] > 0).mean(1) > .3)[0]; x = np.nonzero((a[..., 3] > 0).any(0))[0]; _h[('cat', ten)] = a[max(0, y[0] - 2):y[-1] + 3, x[0] + 12:x[-1] - 11]
    a = _h[('cat', ten)]; Q = np.array(Q) / 2; d = np.hypot(*np.diff(Q, axis=0).T); s_ = np.r_[0, np.cumsum(d)]; L = s_[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 8: return [Image.fromarray(x) for x in o]
    ss = np.arange(0, L, .45); X_, Y_ = np.interp(ss, s_, Q[:, 0]), np.interp(ss, s_, Q[:, 1]); xa = np.interp(ss, s_, np.array(sau, float)) > .5; tx, ty = np.gradient(X_), np.gradient(Y_); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n
    W_ = a.shape[1]; u = np.floor(ss / max(z, .45) - t * 210).astype(int) % (2 * W_); u = np.where(u < W_, u, 2 * W_ - 1 - u); p = ss / L; be = np.minimum(1, .25 + (1.1 * p if not deu else 2.2 * np.sin(np.pi * p)))      # be: bề dày theo dọc đường
    hh = a.shape[0] / 2 * z
    for w in np.arange(-hh, hh, .45):
        k = np.abs(w) < hh * be; v = np.clip((w / (z * be) + a.shape[0] / 2).astype(int), 0, a.shape[0] - 1); px, py = np.round(X_ + nx * w).astype(int), np.round(Y_ + ny * w).astype(int); c = a[v, u]; k &= (c[:, 3] > 120) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], k & xa), (o[1], k & ~xa)): x[py[mk], px[mk]] = c[mk]
    for x in o:
        if sang > 0: c = x[..., :3].astype(float); m_ = np.clip((c.max(-1, keepdims=True) - 50) / 90, 0, 1); x[..., :3] = np.clip(c + m_ * sang * (np.array([255, 226, 140]) - c) * .8, 0, 255).astype(np.uint8)      # chỉ nét vàng sáng lên, cát vẫn đen
        x[..., 3] = (x[..., 3] * mo).astype(np.uint8)
    return [Image.fromarray(x) for x in o]


def _that_gio(u, PA): return u + sum(p for th, p in PA if th < u - 1e-6)      # giờ người -> giờ thật


def _ra_cat(a, q, dat_):      # mất từ tính: từng mẩu 3x3 của hoa kim sắt rơi thẳng xuống, mẩu ngoài rơi trước, chạm đất (dat_ dưới tâm) là tan (chỉ dời điểm ảnh)
    if q <= 0: return a
    A = np.array(a); H_, W_ = A.shape[:2]; o = np.zeros((H_ + 40, W_, 4), np.uint8); n = 3; rg = np.random.RandomState(3)
    for y in range(H_ - n, -1, -n):
        for x in range(0, W_ - n + 1, n):
            m = A[y:y + n, x:x + n]
            if not m[..., 3].any(): rg.rand(2); continue
            rr = np.hypot(x - W_ / 2, y - H_ / 2) / (W_ / 2); u1, u2 = rg.rand(2); v = (q - .5 * (1 - min(1, rr)) - .18 * u1) / .4
            if v >= 1.: continue
            yy = y if v <= 0 else int(y + v ** 2 * (H_ * .9 + 30 * u2))
            if v > 0 and yy > max(y, H_ / 2 + dat_ + 26 * (u2 - .35)): continue
            if yy + n > H_ + 40: continue
            k = m[..., 3] > 0; o[yy:yy + n, x:x + n][k] = m[k]
    b = Image.new('RGBA', (W_, H_ + 80)); b.paste(Image.fromarray(o), (0, 40)); return b


def _lon(c, g):      # xoay quái quanh giữa thân, chừa lề 40 để không cắt mép
    b = Image.new('RGBA', (c.width + 80, c.height + 80)); b.paste(c, (40, 40)); return b.rotate(g, Image.NEAREST, center=(88, 84))


def tu_thach(P, h, X, Y, t):
    f = B[h][0]; hx, hy = HG[h]; gg, s0, M = _gio3(h); ts, TAY, GR, AZ, EL = _duong3(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; kd = 1 if hx else DOC2; RUNG[h] = 0
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    tP, t1, t2, tI = S('p', .8), S('b', .95), S('d', .95), S('i', .75); PA = [(tP, .1), (t1, .05), (t2, .06), (tI, .15)]; tau, lai = _warp(t, PA)
    A_ = [S(d, p) for d, p, _ in BUOC3]; pdi = PchipInterpolator(A_, [x for _, _, x in BUOC3]); di = lambda v: float(pdi(min(max(v, A_[0]), A_[-1])))
    cho = lambda d, l=0.: (X + d * NG, Y + l * SA) if hx else (X + l * NG, Y + hy * d * kd * SA)
    ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0); cur = khung_(tau); that = cur == 0 or cur >= len(f) - 1; vat, dat = [], []; Xh, Yh = cho(di(tau))
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG])
    def huong(v): i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    lop = lambda dy: (1 if dy > 0 else -1) if abs(dy) > .12 else (1 if h != 'north' else -1)
    def diem(v, q): i = ix(v); d = huong(v); p = TAY[i] + chieu(d) * (q - GR[i]) * ZR; x, y = cho(di(v)); return (x + 2 * p[0], y + 2 * p[1]), lop(d[1])
    # gốc từ trường = chỗ rìu cắm; điểm va = chỗ rìu nện cuối
    (bx, by), _ = diem(tP, 80); by += 8; (fx, fy), _ = diem(tI, 82); fy -= {'east': 62, 'south': 40, 'north': 74}[h]
    lon = em((tau - tP) / .3); cang = 1 + .1 * em((tau - M['q'][0]) / .4) + .2 * em((tau - M['g'][0]) / .3); xung = max([np.exp(-((tau - u) / .09) ** 2) if tau > u - .02 else 0 for u in (tP + .02, t1, t2)] + [0]); rong = 1. if hx else .86; R0 = 300 * rong * cang * (1 + .08 * xung); sap = np.clip((tau - (tI - .11)) / .11, 0, 1) ** 2
    kc = em((tau - M['g'][0]) / .25); (ax, ay), _ = diem(min(tau, tI), 88); tx, ty = bx + (ax - bx) * kc * .5, by - 2 * HC3 * (.3 + .7 * lon) + (ay - by + 2 * HC3) * kc * .5      # cực trên: lúc dựng rìu lên thì ngả về đầu rìu
    def canh(ben, R, g):      # đường sức: từ cực trên tỏa ra, vòng xuống cực dưới (chỗ rìu cắm); nửa dưới ép lại vì có mặt đất
        a = np.radians(g); c = np.cos(a); x = tx + (bx - tx) * (1 - c) / 2 + ben * R * np.sin(a) ** 2.4; y = ty + (by - ty) * (1 - c) / 2 - R * np.where(c > 0, .72, .16) * np.sin(a) ** 2 * c; return x, y
    # 0. trời tối nhẹ lúc từ trường mở
    toi = .34 * lon * (1 - em((tau - tI - .1) / .3))
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (8, 10, 24, int(255 * toi))))
    # 1. hai cánh từ trường: đường sức lồng nhau, nửa trong vòng ra sau người, nửa ngoài ở phía trước
    if lon > 0 and tau < tI + .02:
        for ben in (-1, 1):
            for m_, (kr, z, pha) in enumerate(((1., .8, 0), (.62, .5, .9), (.3, .34, 1.7))):
                ps = np.linspace(180, 180 - 180 * em((tau - tP - .04 * m_) / .34), 70); xs, ys = canh(ben, R0 * kr * (1 + .025 * np.sin(t * 7 + pha + ben)), ps + 2.5 * np.sin(t * 5 + pha) * np.sin(np.radians(ps)))
                Q = np.stack([xs + (fx - xs) * sap, ys + (fy - ys) * sap], -1)
                if len(Q) > 2: b_ = _cat(P.size, Q, ps < 90, t * (1 if ben > 0 else 1.1) + pha, z, min(1., .9 * xung + .8 * sap), 1, True); vat += [(min(by, Yh) - 60 + m_, lambda b=b_[0]: dan(P, b, 0, 0)), (min(by, Yh) - 58 + m_, lambda b=b_[1]: dan(P, b, 0, 0))]
        c = hu('chan', 'tu_thach')[2 if xung > .45 else (4, 5, 6, 5)[int(t * 11) % 4]]; z = (.5 + .2 * xung) * em((tau - tP) / .1); c = co(c, max(.05, z)); mo = 1 - sap; vat.append((by - .5 if h != 'south' else by + 2, lambda c=c, mo=mo: dan(P, c, bx - c.width, by - 2 * c.height + 26, mo)))
    # 2. hạt cát sắt: bò dưới đất về phía rìu lúc xoay, rồi bốc theo cánh
    rg = np.random.RandomState(5); ct = _h[('cat', 'p_cat_2_0.png')] if ('cat', 'p_cat_2_0.png') in _h else None
    if ct is None: _cat((40, 40), [(0, 0), (39, 39)], [0, 0], 0, .5); ct = _h[('cat', 'p_cat_2_0.png')]
    for k in range(80):
        r, g, u0, ux, uy = rg.uniform(1.2, 4.6), rg.uniform(0, 6.28), rg.uniform(M['a'][0] + .1, tP + .1), rg.randint(0, ct.shape[1] - 5), rg.randint(3, ct.shape[0] - 7); w = (tau - u0) / .5
        if 0 < w < 1: x = bx + np.cos(g) * r * NG * (1 - w ** 2); y = by + np.sin(g) * r * SA * (1 - w ** 2) - 22 * np.sin(np.pi * w); s_ = Image.fromarray(ct[uy:uy + 2, ux:ux + 3]); dat.append(lambda s_=s_, x=x, y=y, mo=min(1, 4 * w): dan(P, s_, x, y, mo))
    # 3. người + bóng mờ vàng
    for k, mo in ((2, .16), (1, .3)):
        u = tau - .04 * k
        if M['a'][0] < u < tP or M['b'][0] < u < M['v'][1] or M['i'][0] < u < tI: xa, ya = cho(di(u)); vat.append((Yh - 2, lambda c=_vang(f[khung_(u)]), xa=xa, ya=ya, mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    dat.append(lambda: giua(P, _bong(f[cur], .26), Xh, Yh + 4)); vat.append((Yh, lambda: dan(P, f[cur], Xh - CH[0] * 2, Yh - CH[1] * 2)))
    # 4. dải vàng + dải cát sắt bám lưỡi rìu, cây rìu
    if not that:
        vung = M['x'][0] < tau < tP + .1 or M['b'][0] < tau < M['v'][1] + .05 or M['i'][0] < tau < tI + .1
        moc_ = tP if tau < M['q'][0] else tI if tau > M['h'][0] else 9; vs = np.arange(max({True: M['a'][0] + .1}.get(tau < M['q'][0], M['b'][0] if tau < M['h'][0] else M['h'][1]), tau - (.2 if tau < M['h'][0] else .11)), min(tau, moc_) + 1e-6, .003)
        if vung and len(vs) > 5:
            for q_, z, kieu in ((92, .5, 'cat'), (82, .85, 'vang')):
                Q, lp = zip(*[diem(v, q_) for v in vs]); Q = np.array(Q); Q_ = gf(Q, 5 if tau > M['i'][0] else 11, axis=0, mode='nearest'); Q = Q_ + (Q[-1] - Q_[-1]) * np.linspace(0, 1, len(Q))[:, None] ** 3; sa_ = [l < 0 or h == 'south' and tau > M['i'][0] for l in lp]; mo = 1 - em((tau - moc_) / .1)
                b_ = _cat(P.size, Q, sa_, t, z, 0, mo) if kieu == 'cat' else _dai(P.size, Q, sa_, t, z, mo)
                if b_: vat += [(Yh - .6 - (kieu == 'cat') * .05, lambda b=b_[0]: dan(P, b, 0, 0)), (Yh + .6 - (kieu == 'cat') * .05, lambda b=b_[1]: dan(P, b, 0, 0))]
        i = ix(tau); d = huong(tau); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; a_, e0 = np.radians(AZ[i]), np.radians(EL[i])
        e_ = np.array([-np.sin(a_), np.cos(a_), 0]) if M['x'][0] < tau < M['x'][1] else np.array([-np.sin(e0) * np.cos(a_), -np.sin(e0) * np.sin(a_), np.cos(e0)]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1); t_ = TAY[i]
        for x0, x1, sg in ((0, int(G_), -1), (int(G_), R_.width, 1)):
            z_ = np.array(R_); z_[:, :x0] = 0; z_[:, x1:] = 0; im, bx_, by_ = nam(Image.fromarray(z_), Xh + 2 * t_[0], Yh + 2 * t_[1], 0, 1, 1, (G_, R_.height / 2), M=MT); vat.append((Yh + .7 * (-1 if h == 'north' and lop(d[1]) < 0 else lop(sg * d[1])), lambda im=im, bx_=bx_, by_=by_: dan(P, im, bx_, by_)))
        for a0, a1, z in ((tP + .05, M['b'][0], .72), (M['g'][0], tI - .06, .95)):      # vòng cát sắt quay quanh đầu rìu lúc ghì, lúc dựng lên
            if a0 < tau < a1:
                (qx, qy), _ = diem(tau, 88); mo = em((tau - a0) / .12) * em((a1 - tau) / .06); vq = co(hu('quan', 'tu_thach')[(2, 3, 4, 5, 4, 3)[int(t * 14) % 6]], z); nu = vq.height // 2; tr_, du_ = vq.copy(), vq.copy(); tr_.paste((0, 0, 0, 0), (0, nu, vq.width, vq.height)); du_.paste((0, 0, 0, 0), (0, 0, vq.width, nu))
                vat += [(Yh - .9, lambda q=tr_, x=qx, y=qy, mo=mo: giua(P, q, x, y, mo)), (Yh + .9, lambda q=du_, x=qx, y=qy, mo=mo: giua(P, q, x, y, mo))]
    # 5. bầy quái: bị hút lên cánh, mỗi nhát đảo cực bị quật sang cánh kia, cuối cùng đập vào nhau
    def treo(j, v):      # chỗ quái j ở giờ v (sau tP)
        kr, g0, pha = TREO[j]; ben = QUAI_3[j][3]; R_ = 300 * rong * (1 + .1 * em((v - M['q'][0]) / .4) + .2 * em((v - M['g'][0]) / .3)) * kr; g = g0 + 5 * np.sin(v * 2.4 + pha * 6.28); x, y = canh(1, R_, g); r = x - bx; cao = by - y; s = 1.
        for k, u in enumerate((t1, t2)):
            q = em((v - u + .02 - .025 * (j % 3)) / .3); s *= 1 - 2 * q; cao += np.sin(np.pi * q) * (120 - 34 * (j % 3))
        x, y = bx + ben * s * r, by - cao; x0, y0 = cho(*QUAI_3[j][1:3]); q = em((v - tP - .02 * j) / .34); q = 1 - (1 - q) ** 2; x, y = x0 + (x - x0) * q, y0 - 40 * np.sin(np.pi * q) + (y - y0) * q
        q = np.clip((v - (tI - .12)) / .12, 0, 1) ** 2; return x + (fx - x) * q, y + (fy - y) * q
    for j, (loai, d, l, ben) in enumerate(QUAI_3):
        x0, y0 = cho(d, l); mat = lambda c, x: c.transpose(Image.FLIP_LEFT_RIGHT) if x > (Xh if hx else bx) else c
        if tau < tP: g_ = em((tau - M['x'][0]) / .5); x, y = x0 + (bx - x0) * .05 * g_, y0 + (by - y0) * .05 * g_; run = 1.5 * np.sin(tau * 60 + j) * g_; c = mat(quai(loai, int(tau * 7 + j) % 3) if g_ < .5 else quai(loai, 2 + int(t * 9 + j) % 3, True), x); dat.append(lambda c=c, x=x, y=y: giua(P, _bong(c, .3), x, y + 6)); vat.append((y, lambda c=c, x=x + run, y=y: dan(P, c, x - 96, y - 128)))
        elif tau < tI:
            x, y = treo(j, tau); xt, yt = treo(j, tau - .02); v_ = np.hypot(x - xt, y - yt); goc = 10 * np.sin(t * 3 + j * 2) + sum(360 * em((tau - u) / .3) * (1 if j % 2 else -1) for u in (t1, t2)); c = _lon(mat(quai(loai, int(t * 14 + j) % 2, True), x), goc); yy = Yh + (22 if j % 2 else -20) + .1 * j
            dat.append(lambda c=c, x=x: giua(P, _bong(c, .16), x, by + 14)); vat.append((yy, lambda c=c, x=x, y=y: dan(P, c, x - 176, y - 168)))
            if v_ > 9:      # đuôi cát sắt kéo theo lúc bị quật
                Q = [treo(j, u) for u in np.arange(max(tP, tau - .1), tau + 1e-6, .006)]; b_ = _cat(P.size, Q, [0] * len(Q), t, .36); vat.append((yy - .02, lambda b=b_[1]: dan(P, b, 0, 0)))
        else:
            w = tau - tI; g = np.radians(j * 60 + 20); x1, y1 = fx + np.cos(g) * 1.75 * NG, (fy + {'east': 62, 'south': 40, 'north': 74}[h]) + np.sin(g) * 1.5 * SA; p = np.clip((w - .1 - .015 * j) / .34, 0, 1); x, y = fx + (x1 - fx) * p, fy + (y1 - fy) * p ** 2 - 46 * np.sin(np.pi * p)
            if w < .12: c = _lon(quai(loai, 0, True), j * 60); vat.append((Yh + 40, lambda c=c, x=fx + 26 * np.cos(g), y=fy + 20 * np.sin(g): dan(P, c, x - 176, y - 168)))
            elif w < 1.35:
                c = mat(quai(loai, 2 if p < .7 else 5 + min(4, int((w - .35) * 14)), True), x); c = _tan(c, max(0, (w - .85) / .45), 1); dat.append(lambda c=c, x=x, y1=y1, p=p: giua(P, _bong(c, .12 + .16 * p), x, y1 + 6)); vat.append((y1 if p >= 1 else Yh + 41, lambda c=c, x=x, y=y + (128 - 88) * p * 0: dan(P, c, x - 96, y - (88 + 40 * p))))
    # 6. chớp đảo cực, chớp cắm rìu; hoa kim sắt
    for u, (x, y) in ((tP, (bx, by - 10)), (t1, (bx, by - 150)), (t2, (bx, by - 150))):
        w = tau - u + .01
        if 0 <= w < .28: c = co(anh('tu_thach/p_chop_2_0.png'), .7 + 2.1 * em(w / .22)); u == tP and vat.append((min(by, Yh) - 50, lambda c=c, x=x, y=y, mo=1 - em((w - .08) / .2): giua(P, c, x, y, mo))); tt = co(hu('tia', 'tu_dien')[min(2, int(w * 22))], 1.5); (qx, qy), _ = diem(min(tau, u), 84); vat.append((Yh + 2, lambda tt=tt, qx=qx, qy=qy, mo=1 - em((w - .08) / .08): giua(P, tt, qx, qy, mo)))
        if 0 <= w < .13: RUNG[h] = max(RUNG[h], 6)
    w = tau - tI + .015
    if w >= 0:
        wt = t - (_that_gio(tI, PA)); z = .5 + .7 * em(wt / .1) + .06 * em((wt - .1) / .4)      # wt: giờ thật từ lúc va (tính cả lúc khựng)
        c = co(hu('hoa', 'tu_thach')[min(6, 1 + int(wt * 14))], z); q = (wt - .42) / .7
        if q < 1: c = _ra_cat(c, q, {'east': 62, 'south': 40, 'north': 74}[h] / 2); vat.append(((Yh + 42 if wt < .1 else min(Yh, fy + 62) - 30), lambda c=c: giua(P, c, fx, fy)))
        if w < .22: RUNG[h] = max(RUNG[h], 9)
    if lai: RUNG[h] = 11 if tau >= tI - 1e-6 else 5
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ---- chiêu 4 Trống Đồng (user chọn A bảng riu_nam_chieu4_phac.png, 23/12) ----
# a kéo rìu lao tới, trống đồng trồi lên dưới chân cả bầy; n o nhảy lên mặt trống, dộng chuôi: TÙNG; c s co gối rồi giậm, dộng chuôi: TÙNG; v b vác rìu tát bản lưỡi xuống mặt trống: TÙNG;
# y xoay thấp một vòng quanh ngôi sao, lưỡi rìu gõ vành trống: cắc cắc cắc; k z bật lên co gối, giậm: TÙNG; w h dựng rìu, lặng một nhịp; i bổ vào ngôi sao: cột sáng, chim Lạc bay vụt; j m trống tan thành hạt vàng, anh đứng dậy
# Khống chế: mặt trống hất cả bầy nảy tung theo từng nhịp
GO4 = {'a': .034, 'n': .04, 'o': .032, 'c': .042, 's': .03, 'v': .038, 'b': .034, 'y': .036, 'k': .042, 'z': .03, 'w': .038, 'h': .055, 'i': .026, 'j': .07, 'm': .05}
QUAI_4 = [(218, .74, 0), (308, .74, 1), (345, .4, 2), (22, .8, 0), (56, .66, 1), (130, .74, 2)]      # chỗ đứng trên mặt trống: (góc độ, xa tâm, loại)
RT = (242, 120)      # nửa bề ngang, nửa chiều sâu mặt trống (điểm màn)
NHO = 74      # trống trồi lên cao bao nhiêu
TAY4 = {'east': dict(co=(16, -47), dom=(12, -36)), 'south': dict(co=(-2, -38), dom=(0, -28)), 'north': dict(co=(0, -44), dom=(0, -34))}
_r4 = {}


def _gio4(h):
    ds = crt.BANG4[h]; gg = [.06] + [GO4[d] for d, _ in ds] + [.6]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _duong4(h):
    if h in _r4: return _r4[h]
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    gg, s0, M = _gio4(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; F_ = FH[h]; T = {**TAY2[h], **TAY1[h], **TAY4[h]}; th = tuple(_tay8(TAYY, F_)); ts = np.arange(0, s0[-1] + 1, .002)
    N = 0 if h == 'east' else 34; V = {'east': 0, 'south': 38, 'north': 42}[h]; a00 = {'east': F_, 'south': 0., 'north': 360.}[h] + 180; W = F_ + 180; n2 = -24 if h == 'east' else 14
    dz, ez, cz = {'east': (180, 108, 100), 'south': (360, 52, 60), 'north': (540, 128, 120)}[h]; d2, e2, c2 = {'east': (180, 108, 100), 'south': (180, 128, 120), 'north': (540, 128, 120)}[h]; d2 -= 1440; gd = {'east': 38, 'south': 36, 'north': 30}[h]      # dáng dựng rìu: chuôi xuống, lưỡi lên, ngả sang bên cho khỏi che mặt
    K = [(0, 34, a00, 130), (S('a', .22), 28, (a00 + W + N) / 2, 92), (S('a', .6), 24, W + N, 4), (S('a', 1), 22, W + N, -9), (S('n', .3), 20, W + N, 0), (S('n', 1), 22, W + N, 72), (S('o', .3), 28, (W + N + dz) / 2, (72 + ez) / 2), (S('o', .8), gd, dz, ez), (S('c', .15), gd, dz, ez), (S('c', 1), 28, dz, cz), (S('s', .2), 28, dz, cz), (S('s', .7), gd, dz, ez), (S('v', .15), gd - 4, dz, ez),
         (S('v', 1), 20, W + n2, 52), (S('b', .15), 18, W + n2, 60), (S('b', .8), 13, W + n2, 197), (S('b', 1), 13, W + n2 - 4, 197), (S('y', .1), 11, W - 30, 190), (S('y', 1), 11, W - 1435, 188), (S('k', .3), 16, (W - 1440) * .7 + d2 * .3, 160), (S('k', 1), 28, d2, c2), (S('z', .2), 28, d2, c2), (S('z', .7), gd, d2, e2), (S('w', .1), gd - 4, d2, e2),
         (S('w', 1), 16, W - 1440 + N * .5, 86), (S('h', 1), 16, W - 1440 + N * .5, 78), (S('i', .15), 16, W - 1440 + N * .5, 84), (S('i', .75), 14, W - 1440 + V, 199), (S('j', 1), 14, W - 1440 + V, 200), (S('m', .3), 22, W - 1440 + V * .8, 185), (S('m', .85), 34, a00 - 1440, 130), (ts[-1], 34, a00 - 1440, 130)]
    K = np.array(K, float); ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]
    ny = sum(d == 'y' for d, _ in crt.BANG4[h])
    H_ = [(0, T['the']), (S('a', .1), T['the']), (S('a', .75), T['chay']), (S('n', .2), T['chay']), (S('n', .9), T['nhay']), (S('o', .15), T['nhay']), (S('o', .8), T['dom']), (S('c', .1), T['dom']), (S('c', .9), T['co']), (S('s', .1), T['co']), (S('s', .7), T['dom']), (S('v', .1), T['dom']), (S('v', .9), T['vai']), (S('b', .1), T['vai']), (S('b', .85), th)] \
        + [(S('y', (k + .5) / ny), tuple(_tay8(TAYY, F_ - 45 * (k + 1)))) for k in range(ny)] + [(S('k', .2), th), (S('k', .9), T['co']), (S('z', .1), T['co']), (S('z', .7), T['dom']), (S('w', .1), T['dom']), (S('w', .9), T['cao']), (S('i', .1), T['cao']), (S('i', .75), T['bo']), (S('m', .15), T['bo']), (S('m', .9), T['the']), (ts[-1], T['the'])]
    tay = np.stack([np.interp(ts, [x[0] for x in H_], [x[1][i] for x in H_]) for i in (0, 1)], -1)
    if h != 'north' and B:
        tm, le = [0.], [np.zeros(2)]
        for i, (d, _) in enumerate(crt.BANG4[h]):
            v = (s0[i + 1] + s0[i + 2]) / 2; g = tay[int(v / .002)]; q = _do_tay(B[h][0][i + 1], g, h) if d in 'ocsvbkzwij' else None; tm.append(v); le.append(np.zeros(2) if q is None else q - g)
        tay = tay + np.stack([np.interp(ts, tm + [ts[-1]], [x[i] for x in le] + [0.]) for i in (0, 1)], -1)
    tay = gf(tay, 9, axis=0, mode='nearest'); b = (ts > S('w', .9)) & (ts < S('i', 0)); tay[b, 0] += .8 * np.sin(ts[b] * 75)
    _r4[h] = (ts, tay, *ga); return _r4[h]


def _mat_trong(a, w, manh):      # mặt trống rung: dời điểm ảnh lên xuống theo gợn tròn lan từ ngôi sao; w: giờ từ lúc gõ
    if w > .5 or manh < .1: return a
    A = np.array(a); H_, W_ = A.shape[:2]; cx, cy, rx, ry = TAMT; yy, xx = np.mgrid[0:H_, 0:W_]; r = np.hypot((xx - cx) / rx, (yy - cy) / ry); k = r < .97; d = 5 * manh * np.exp(-w * 7) * np.sin(13 * r - 34 * w) * np.maximum(0, 1 - r) ** .5 * np.minimum(1, (w * 5 + .25) / (r + .05)) if k.any() else 0
    sy = np.clip(yy + np.where(k, np.nan_to_num(d), 0).round().astype(int), 0, H_ - 1); ok = np.hypot((xx - cx) / rx, (sy - cy) / ry) < .98; return Image.fromarray(np.where((k & ok)[..., None], A[sy, xx], A))


TAMT = (0, 0, 1, 1)


def _trong(k):      # khung trống k, kèm tâm và bán trục mặt trống (đo từ ảnh)
    global TAMT
    f = hu('trong', 'trong_dong')[k]
    if TAMT[2] == 1: A = np.array(hu('trong', 'trong_dong')[0])[..., 3] > 0; xs = np.nonzero(A.any(0))[0]; w = A.sum(1); ry_ = int(np.argmax(w > w.max() * .995)); ys = np.nonzero(A.any(1))[0]; TAMT = ((xs[0] + xs[-1]) / 2, (ys[0] + (xs[-1] - xs[0]) * .5 / 2), (xs[-1] - xs[0]) / 2, (xs[-1] - xs[0]) * .5 / 2)
    return f


def _hat_len(a, q):      # tan thành hạt vàng bay lên: từng mẩu 2x2 rời ra, mẩu gần ngôi sao đi trước (chỉ dời điểm ảnh)
    if q <= 0: return a, 0
    A = np.array(a); H_, W_ = A.shape[:2]; LE = 90; o = np.zeros((H_ + LE, W_, 4), np.uint8); rg = np.random.RandomState(7); n = 2; cx, cy, rx, ry = TAMT
    gy, gx = np.mgrid[0:H_ // n, 0:W_ // n]; u1, u2 = rg.rand(2, *gy.shape); rr = np.hypot((gx * n - cx) / rx, (gy * n - cy) / ry); v = (q - .45 * np.minimum(1.2, rr) - .2 * u1) / .3; co_ = A[gy * n + 1, gx * n + 1, 3] > 0; song = co_ & (v < 1) & ((v <= 0) | (u2 < .55))
    for y, x in zip(*np.nonzero(song)):
        p = max(0, v[y, x]); yy = int(y * n + LE - p ** 1.5 * 80 * (.4 + u1[y, x])); xx = min(W_ - n, max(0, int(x * n + 6 * p * np.sin(9 * u2[y, x] + 5 * p))))
        if yy >= 0: b = A[y * n:y * n + n, x * n:x * n + n]; o[yy:yy + n, xx:xx + n] = b
    return Image.fromarray(o), LE


def _nua(im):      # nửa xa, nửa gần của một vòng nằm ngang
    nu = im.height // 2; a, b = im.copy(), im.copy(); a.paste((0, 0, 0, 0), (0, nu, im.width, im.height)); b.paste((0, 0, 0, 0), (0, 0, im.width, nu)); return a, b


def trong_dong(P, h, X, Y, t):      # X, Y: tâm trống trên mặt đất
    f = B[h][0]; hx, hy = HG[h]; gg, s0, M = _gio4(h); ts, TAY, GR, AZ, EL = _duong4(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; RUNG[h] = 0
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    t1, t2, t3, t5, tI = S('o', .8), S('s', .7), S('b', .8), S('z', .7), S('i', .75); PA = [(t1, .07), (t2, .06), (t3, .07), (t5, .08), (tI, .15)]; tau, lai = _warp(t, PA)
    GO_ = [S('y', (k + .5) / 8) for k in range(8)]      # tám tiếng gõ vành trống lúc xoay
    NHIP = sorted([(t1, 104, 1.), (t2, 150, 1.), (t3, 130, 1.), (t5, 210, 1.2)] + [(u, 16, .3) for u in GO_])      # (giờ, cao nảy, mạnh)
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG]); ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0)
    def huong(v): i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    lop = lambda dy: (1 if dy > 0 else -1) if abs(dy) > .12 else (1 if h != 'north' else -1)
    # trống trồi lên: vượt đà một chút rồi lắng; tan sau cú kết
    ta, tb = S('a', .45), S('n', .55); nh = lambda v: NHO * (em((v - ta) / (tb - ta)) * (1 + .1 * np.sin(np.pi * np.clip((v - tb + .04) / .16, 0, 1))) if v > ta else 0.); tan = lambda v: np.clip((v - tI - .5) / .5, 0, 1); cao_mt = lambda v: nh(v) * (1 - em((v - tI - .5) / .3))
    # đường đi của người: (x, y) mặt đất quanh ngôi sao + độ cao
    i = ix(tI); q = TAY[i] + chieu(huong(tI)) * (80 - GR[i]) * ZR; ket = np.array([-2 * q[0], -2 * q[1]]); el_ = np.array([max(abs(ket[0]), 150), max(abs(ket[1]), 78)]); g0 = {'east': np.pi, 'south': -np.pi / 2, 'north': np.pi / 2}[h]; vong = lambda g, k=1.: el_ * k * np.array([np.cos(g), np.sin(g)])
    dau = {'east': (-352, 0), 'south': (0, -236), 'north': (0, 206)}[h]; p1 = vong(g0, 1.12); A_ = [(S('a', 0), dau), (S('a', 1), np.array(dau) * .8 + p1 * .2), (S('n', .3), np.array(dau) * .7 + p1 * .3), (S('o', .75), p1), (S('s', .7), vong(g0, 1.04)), (S('y', 0), vong(g0))]
    fx = [PchipInterpolator([x[0] for x in A_], [x[1][i] for x in A_]) for i in (0, 1)]
    def nguoi(v):
        if v < M['y'][0]: v_ = max(v, A_[0][0]); x, y = float(fx[0](v_)), float(fx[1](v_))
        elif v < M['y'][1]: p = (v - M['y'][0]) / (M['y'][1] - M['y'][0]); x, y = vong(g0 - 2 * np.pi * (p * p * (3 - 2 * p)))
        else: q = em((v - M['k'][0]) / (S('i', .5) - M['k'][0])); x, y = vong(g0) * (1 - q) + ket * q
        u = np.clip((v - S('n', .25)) / (S('o', .75) - S('n', .25)), 0, 1); return X + x, Y + y, cao_mt(v) * em((u - .1) / .6) + 104 * np.sin(np.pi * u) ** .8 * (0 < u < 1)
    Xh, Yh, Zh = nguoi(tau); cur = khung_(tau); that = cur == 0 or cur >= len(f) - 1; vat, dat = [], []; mt = cao_mt(tau)
    def diem(v, q): i = ix(v); d = huong(v); p = TAY[i] + chieu(d) * (q - GR[i]) * ZR; x, y, z = nguoi(v); return (x + 2 * p[0], y - z + 2 * p[1]), lop(d[1])
    # 0. trời tối
    toi = .36 * em((tau - ta) / .3) * (1 - em((tau - tI - .75) / .3))
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (8, 10, 24, int(255 * toi))))
    # 1. trống
    if tau > ta and tan(tau) < 1:
        qua = [(u, m_) for u, _, m_ in NHIP + [(tI, 0, 1.6)] if u <= tau + 1e-6]; u0, m0 = qua[-1] if qua else (-9, 0); w = tau - u0; ds = SANG; k = 0 if not qua else ds[min(len(ds) - 1, int((w + (.02 if lai else 0)) * 22))] if m0 > .5 else (ds[1] if w < .04 else 0)
        if tau > tI and tau < tI + .5: k = (3, 4, 3, 1, 5, 6, 7)[min(6, int((tau - tI) * 13))]
        im = _mat_trong(_trong(k), w, m0); cx, cy, rx, ry = TAMT; 
        A = np.array(im); yy, xx = np.mgrid[0:im.height, 0:im.width]; day = cy + nh(tau) / 2 + ry * np.sqrt(np.clip(1 - ((xx - cx) / rx) ** 2, 0, 1)); A[yy > day] = 0; im, le = _hat_len(Image.fromarray(A), tan(tau))
        x0, y0 = X - 2 * cx, Y - nh(tau) - 2 * cy - 2 * le; bg = Image.fromarray((np.dstack([np.zeros((A.shape[0], A.shape[1], 3)), (A[..., 3] > 0) * 80])).astype(np.uint8)); dat += [lambda x0=x0: dan(P, bg, x0 + 8, Y - nh(tau) - 2 * cy + 12, 1 - tan(tau)), lambda im=im, x0=x0, y0=y0: dan(P, im, x0, y0)]
        if tau < tb + .1:      # vành sáng chỗ trống tách khỏi mặt đất
            c = co(anh('trong_dong/p_song_2_0.png'), 1.0 * RT[0] / 246); z_ = em((tau - ta) / .08) * (1 - em((tau - tb) / .1)); dat.insert(0, lambda c=c, z_=z_: giua(P, c, X, Y, z_))
    # 2. nhịp: ngôi sao chớp, vành hoa văn răng cưa bật lên và nở ra
    for u, cao_, m_ in NHIP + [(tI, 0, 1.7)]:
        w = tau - u + .012
        if 0 <= w < .5:
            if m_ > .5:
                if w < .3: c = co(hu('sao', 'trong_dong')[SAO[min(len(SAO) - 1, int(w * 20))]], .8 + .5 * m_); dat.append(lambda c=c, mo=1 - em((w - .18) / .12): giua(P, c, X, Y - mt, mo))
                for tr, kz in ((0, 1.),) + (((.08, .7),) if m_ > 1.5 else ()):
                    q = (w - tr) / .4
                    if 0 < q < 1: e_ = 1 - (1 - q) ** 2; a_, b_ = _nua(co(anh('trong_dong/p_song_2_0.png'), (.35 + .95 * e_) * kz * (1 + .12 * (m_ > 1.5)) * RT[0] / 246)); z_ = mt + 46 * e_ * (1 if tr == 0 else 2.6) * m_ ** .5; mo = .9 * (1 - em((q - .35) / .6)); vat += [(Y - 400, lambda c=a_, z_=z_, mo=mo: giua(P, c, X, Y - z_, mo)), (Y + 400, lambda c=b_, z_=z_, mo=mo * .9: giua(P, c, X, Y - z_, mo))]
                if w < .12: RUNG[h] = max(RUNG[h], 6 if m_ < 1.5 else 10)
            elif w < .1: (qx, qy), _ = diem(u, 90); c = co(hu('tia', 'tu_dien')[min(2, int(w * 26))], .8); vat.append((Yh + 3, lambda c=c, qx=qx, qy=qy: giua(P, c, qx, qy))); RUNG[h] = max(RUNG[h], 2)
    for u, q_ in ((t1, 2), (t2, 2), (t3, 86), (t5, 2)):      # tia chỗ chuôi / lưỡi chạm mặt trống
        w = tau - u + .012
        if 0 <= w < .14: c = co(hu('tia', 'tu_dien')[min(2, int(w * 22))], 1.25); (qx, qy), _ = diem(u, q_); vat.append((Yh + 2 if h != 'north' else Yh - 2, lambda c=c, qx=qx, qy=qy: giua(P, c, qx, qy)))
    # 3. người
    for k, mo in ((2, .16), (1, .3)):
        u = tau - .04 * k
        if M['a'][0] < u < t1 or M['b'][0] < u < M['y'][1] or M['i'][0] < u < tI: xa, ya, za = nguoi(u); vat.append((Yh - 2, lambda c=_vang(f[khung_(u)]), xa=xa, ya=ya - za, mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    nen = lambda x, y, v: cao_mt(v) if ((x - X) / RT[0]) ** 2 + ((y - Y) / RT[1]) ** 2 < 1.02 else 0.
    dat.append(lambda: giua(P, _bong(f[cur], .3), Xh, Yh - nen(Xh, Yh, tau) + 4)); vat.append((Yh, lambda: dan(P, f[cur], Xh - CH[0] * 2, Yh - Zh - CH[1] * 2)))
    if not that:
        vung = [(M['n'][0], t1 + .02), (M['v'][0], M['y'][1] + .04), (M['i'][0], tI + .1)]; mk = next((a for a, b in vung if a < tau < b), None)
        if mk is not None:
            moc_ = tI if mk == M['i'][0] else 9; vs = np.arange(max(mk, tau - (.11 if mk == M['i'][0] else .17)), min(tau, moc_) + 1e-6, .003)
            if len(vs) > 5:
                Q, lp = zip(*[diem(v, 84) for v in vs]); Q = np.array(Q); Q_ = gf(Q, 5 if moc_ < 9 else 11, axis=0, mode='nearest'); Q = Q_ + (Q[-1] - Q_[-1]) * np.linspace(0, 1, len(Q))[:, None] ** 3; b_ = _dai(P.size, Q, [l < 0 or h == 'south' and moc_ < 9 for l in lp], t, .85, 1 - em((tau - moc_) / .1))
                if b_: vat += [(Yh - .6, lambda b=b_[0]: dan(P, b, 0, 0)), (Yh + .6, lambda b=b_[1]: dan(P, b, 0, 0))]
        i = ix(tau); d = huong(tau); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; a_, e0 = np.radians(AZ[i]), np.radians(EL[i])
        e_ = np.array([-np.sin(a_), np.cos(a_), 0]) if M['y'][0] < tau < M['y'][1] else np.array([-np.sin(e0) * np.cos(a_), -np.sin(e0) * np.sin(a_), np.cos(e0)]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1); t_ = TAY[i]
        for x0, x1, sg in ((0, int(G_), -1), (int(G_), R_.width, 1)):
            z_ = np.array(R_); z_[:, :x0] = 0; z_[:, x1:] = 0; im_, bx_, by_ = nam(Image.fromarray(z_), Xh + 2 * t_[0], Yh - Zh + 2 * t_[1], 0, 1, 1, (G_, R_.height / 2), M=MT); vat.append((Yh + .7 * (-1 if h == 'north' and lop(d[1]) < 0 else lop(sg * d[1])), lambda im_=im_, bx_=bx_, by_=by_: dan(P, im_, bx_, by_)))
    # 4. bầy quái nảy theo nhịp
    for j, (g, r, loai) in enumerate(QUAI_4):
        g = np.radians(g); x0, y0 = X + RT[0] * r * np.cos(g), Y + RT[1] * r * np.sin(g); ck = .82 + .09 * ((j * 5) % 4); mat = lambda c, x: c.transpose(Image.FLIP_LEFT_RIGHT) if x > Xh else c
        if tau < tI:
            z, goc, c, x = 0., 0., None, x0; qua = [(i, n_) for i, n_ in enumerate(NHIP) if n_[0] <= tau]
            if tau < ta: c = quai(loai, int(tau * 7 + j) % 3)
            elif not qua: u = (tau - tb) / .3; z = 26 * ck * 4 * u * (1 - u) if 0 < u < 1 else 0; c = quai(loai, (j + int(t * 9)) % 2 if u < 1 else 2 + (int(t * 9) + j) % 3, True); x = x0 + 1.6 * np.sin(t * 60 + j) * (tau < tb)
            else:
                i, (u0, hc, m_) = qua[-1]; ke_ = NHIP[i + 1][0] if i + 1 < len(NHIP) else tI + .03; T_ = min(ke_ - u0, {16: .1}.get(hc, .28 + hc / 560)) * (.9 + .1 * ((j * 7) % 3) / 2); u = (tau - u0) / T_
                if u < 1: z = hc * ck * 4 * u * (1 - u); goc = (14 * np.sin(np.pi * u) * (1 if j % 2 else -1)) if m_ < 1.1 else 360 * em(u) * (1 if j % 2 else -1); c = quai(loai, 5 if u < .08 and m_ > .5 else (int(t * 14) + j) % 2 if u < .55 else 2 + (int(t * 12) + j) % 3, True)
                else: c = quai(loai, 5 if (tau - u0 - T_) < .06 else 2 + (int(t * 9) + j) % 3, True)
                if m_ < .5: goc = 7 * np.sin(t * 40 + j); c = quai(loai, 2 + (int(t * 12) + j) % 3, True)
            y = y0; zz = nen(x0, y0, tau) + z; c = mat(c, x); dat.append(lambda c=c, x=x, y=y, z=z: giua(P, _bong(c, .3 - min(.18, z / 700)), x, y - nen(x0, y0, tau) + 6)); vat.append((y, lambda c=_lon(c, goc), x=x, y=y - zz: dan(P, c, x - 176, y - 208)))
        else:      # cú kết: bay xoáy lên trong cột sáng cùng chim Lạc, rồi rơi xuống nằm rạp
            w = tau - tI; q = em(w / .55); g_ = g + 5.2 * em(w / .85) ** 1.2; r_ = r * (1 - .35 * q) if w < .62 else r * (.65 + .45 * em((w - .62) / .3)); x, y = X + RT[0] * r_ * np.cos(g_), Y + RT[1] * r_ * np.sin(g_); ro = np.clip((w - .62 - .02 * j) / .3, 0, 1); z = (cao_mt(tau) + (170 + 26 * (j % 3)) * q) * (1 - ro ** 2)
            if w < 1.75:
                c = quai(loai, (int(t * 14) + j) % 2 if ro < .1 else 2 if ro < 1 else 5 + min(4, int((w - .94) * 16)), True); c = _tan(mat(c, x), max(0, (w - 1.2) / .45), 1); goc = 300 * em(w / .8) * (1 if j % 2 else -1) * (ro < 1) + 60 * ro * (1 if j % 2 else -1) * (ro < 1); dat.append(lambda c=c, x=x, y=y, z=z: giua(P, _bong(c, .28 - min(.2, z / 900)), x, y - (nen(x, y, tau) if w < .6 else 0) + 6)); vat.append((y, lambda c=_lon(c, goc), x=x, y=y - z: dan(P, c, x - 176, y - 208)))
    # 5. chim Lạc: mỗi nhịp lớn thả thêm hai con bay quanh vành trống, cú kết cả đàn vút lên theo cột sáng
    tha = [t1, t1, t2, t2, t3, t3, t5, t5] + [tI] * 6
    for j, u in enumerate(tha):
        w = tau - u
        if w <= 0: continue
        g = j * 2.4 + 2.6 * w + (3.2 * (tau - tI) if tau > tI else 0); bay = max(0, tau - tI - .02 * j); r = 1.04 - .5 * em(bay / .4) * (bay > 0) + .75 * em((bay - .35) / .7); z = cao_mt(min(tau, tI)) + (34 + 22 * (j % 3)) * em(w / .3) + 9 * np.sin(5 * w + j) + 640 * max(0, bay) ** 1.35; mo = em(w / .12) * (1 - em((bay - .75) / .25))
        if mo <= .02: continue
        c = hu('chim', 'trong_dong')[CHIM[int(t * 15 + j * 3) % len(CHIM)]]; c = co(c, .5 + .06 * (j % 3)); c = c if -np.sin(g) > 0 else c.transpose(Image.FLIP_LEFT_RIGHT); sg = np.sin(g); c = c.rotate(np.degrees(em(bay / .2)) * .5 * (1 if -sg > 0 else -1), Image.NEAREST, expand=True) if bay > 0 else c
        x, y = X + RT[0] * r * np.cos(g), Y + RT[1] * r * sg; vat.append((y if bay <= 0 else y + 3, lambda c=c, x=x, y=y - z, mo=mo: giua(P, c, x, y, mo)))
    # 6. cột sáng cú kết
    w = tau - tI + .012
    if 0 <= w < 1.:
        c = _cot(int(t * 14)); wt = t - _that_gio(tI, PA) + .02; zx = (.1 + 1.45 * em(wt / .17)) * (1 - .8 * em((w - .6) / .3)); c = c.resize((max(2, int(c.width * zx)), int(c.height * 1.5)), Image.NEAREST)
        vat.append((min(Y - 1, Yh - 3), lambda c=c, mo=.92 * (1 - em((w - .72) / .22)): dan(P, c, X - c.width, Y - mt - 2 * c.height + 14, mo)))
    if lai: RUNG[h] = 11 if tau >= tI - 1e-6 else 5
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


SANG = [1, 3, 4, 5, 6, 7, 0]; SAO = [0, 1, 2, 3, 4]; CHIM = [1, 2, 3, 4, 5, 6, 7]


def _cot(k):      # cột sáng, bỏ mặt trống nhỏ AI vẽ ở chân: cắt cong theo mặt trống
    k = (1, 2, 3, 4, 3, 2)[k % 6]
    if ('cot', k) not in _h:
        a = np.array(hu('cot', 'trong_dong')[k]); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; cx, cy = COT; a[(yy > cy + 9 * np.sqrt(np.clip(1 - ((xx - cx) / 30) ** 2, 0, 1)))] = 0; a[(yy > cy - 26) & (np.abs(xx - cx) > 30)] = 0; a[..., 3] = (a[..., 3] * np.clip(yy / 70, 0, 1)).astype(np.uint8); d = a.shape[1] / 2 - cx; _h[('cot', k)] = Image.fromarray(np.roll(a, round(d), 1)[:cy + 10])
    return _h[('cot', k)]


COT = (79, 228)


# ---- chiêu 5 Lạn Kha (user chọn 23/12, phác r_co1..3) ----
# Điển Lạn Kha: người đốn củi xem tiên đánh cờ, xong một ván thì cán rìu đã mục. a quỳ, úp tay đặt quân cờ: bàn cờ trải ra, THỜI GIAN DỪNG, cả bầy đứng sững trong trụ sáng; r giữ
# b c x nước XE: lướt thẳng, chém ngang hai con; d e f nước MÃ: đi một quẹo hai, bổ chéo; y n k p nước PHÁO: nhảy qua đầu một con, bổ con sau; q xoáy về giữa cung; u h co gối, lặng;
# z chống chuôi rìu, cộc một tiếng: THỜI GIAN CHẠY LẠI, mọi nhát chém và mọi bóng vàng của anh cùng nổ; v w vác rìu lên vai
# Khống chế: dừng thời gian. Mỗi vết chém và bóng của chính anh đứng nguyên trong không khí cho tới lúc nổ
GO5 = {'a': .045, 'r': .07, 'b': .036, 'c': .034, 'x': .03, 'd': .036, 'e': .03, 'f': .034, 'y': .03, 'n': .038, 'k': .03, 'p': .045, 'q': .03, 'u': .042, 'h': .08, 'z': .034, 'v': .075, 'w': .06}
OX, OY = 66, 36      # cỡ một ô trên màn
# (tới, ngang) tính bằng ô, gốc ở giữa sông; quái đứng ở giao điểm
QUAI_5 = [(-1.5, -2, 0), (1.5, 0, 1), (2.5, 2.3, 2), (.5, 1, 1), (-3.4, 1, 0), (-2.5, 2.2, 2)]
NUOC = [('a', 0, -4.5, -1), ('r', 1, -4.5, -1), ('c', .5, -1.3, -1), ('x', .7, 1.5, -1), ('d', .2, 1.7, -1), ('d', .6, 2.5, -.6), ('f', .3, 2.5, .8), ('y', 1, 2.5, 1), ('n', .3, 2.4, 1), ('k', .75, -1.5, 1), ('p', 1, -1.5, 1), ('q', .95, -.5, 0), ('w', 1, -.5, 0)]
QUAN = [('quan_tuong', 'a', .8, None), ('quan_xe', 'b', .2, 'd'), ('quan_ma', 'd', .2, 'y'), ('quan_phao', 'n', .2, 'q')]
_r5 = {}


def _phia(h):      # tới, phải, lùi, trái của hướng ngắm h
    V4 = ('east', 'south', 'west', 'north'); i = V4.index(h); return [V4[(i + k) % 4] for k in range(4)]


def _huong_doan(h): F, R, L_, T = _phia(h); return {**{d: F for d in 'arbcxuhzvw'}, 'd': R, 'e': R, 'f': R, 'y': L_, 'n': L_, 'k': L_, 'p': L_, 'q': F}


def _gio5(h):
    ds = crt.BANG5[h]; gg = [.06] + [GO5[d] for d, _ in ds] + [.6]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _duong5(h):
    if h in _r5: return _r5[h]
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    gg, s0, M = _gio5(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; ts = np.arange(0, s0[-1] + 1, .002); F, R, L_, _ = _phia(h); FG = {'east': 0., 'south': 90., 'west': 180., 'north': 270.}
    NN = {'east': 0, 'west': 0, 'south': 34, 'north': 34}; VV = {'east': 0, 'west': 0, 'south': 38, 'north': 42}; n2 = lambda g: -24 if g in ('east', 'west') else 14
    DAT5 = {'east': (4, -40), 'south': (-16, -36), 'north': (16, -38)}
    def T(g, k):
        g_ = 'east' if g == 'west' else g; a = {**TAY2[g_], **TAY1[g_], **TAY4[g_], 'dat': DAT5[g_], 'ke': tuple(_tay8(TAYX, FG[g_])), 'th': tuple(_tay8(TAYY, FG[g_]))}[k]; return (-a[0], a[1]) if g == 'west' else a
    def A(g, az, el): return ((180 - az) % 360 if g == 'west' else FG[g] + az, el)      # az tính từ hướng mặt; nhìn sang trái thì lật gương của nhìn sang phải
    a00 = {'east': 0., 'south': 0., 'north': 0.}[h]; dz, ez, cz = {'east': (0, 72, 80), 'south': (0, 52, 60), 'north': (0, 52, 60)}[F]; gd = {'east': 38, 'south': 36, 'north': 30}[F]; f0 = FG[F]; r0 = FG[R]; b0 = FG[L_]
    K = [(0, 34, a00, 50), (S('a', .15), 34, a00, 50), (S('a', .8), 40, f0 + 40, 88), (S('r', 1), 40, f0 + 40, 88), (S('b', .5), 28, *A(F, NN[F], 135)), (S('b', 1), 22, *A(F, NN[F], 184)), (S('c', .15), 20, *A(F, 178, -4)), (S('c', .35), 16, *A(F, 100, 0)), (S('c', .6), 13, *A(F, 35, 2)), (S('c', 1), 11, f0 - 20, 2)]
    K += [(S('x', p), 11, f0 - 20 - 250 * p, 2) for p in (.2, .4, .6, .8, 1)] + [(S('d', .5), 20, *A(R, n2(R), 60)), (S('d', 1), 20, *A(R, n2(R), 105)), (S('e', 1), 20, *A(R, n2(R), 125)), (S('f', .3), 16, *A(R, n2(R), 80)), (S('f', .75), 13, *A(R, n2(R), -17)), (S('f', 1), 13, *A(R, n2(R), -17))]
    K += [(S('y', .5), 14, r0 + 50, -14), (S('y', 1), 16, b0, -12), (S('n', .5), 20, *A(L_, NN[L_], 50)), (S('n', 1), 20, *A(L_, NN[L_], 118)), (S('k', .3), 18, *A(L_, NN[L_] * .6, 95)), (S('k', .75), 14, *A(L_, VV[L_], -19)), (S('p', 1), 14, *A(L_, VV[L_], -20))]
    K += [(S('q', .05 + .95 * p), 11, b0 - 540 * p, -10) for p in np.linspace(.08, 1, 10)] + [(S('u', .3), 16, *A(F, 0, 25)), (S('u', 1), 28, dz, cz), (S('h', 1), 28, dz, cz), (S('z', .2), 28, dz, cz), (S('z', .7), gd, dz, ez), (S('v', .2), gd, dz, ez), (S('v', 1), 26, f0 + 180 + n2(F), 55), (S('w', .9), 34, a00, 50), (ts[-1], 34, a00, 50)]
    G_ = [K[0]]      # chọn cách viết góc gần nhất với mốc trước để nối liền
    for k in K[1:]:
        pa, pe = G_[-1][2:]; ung = [(az + 360 * i, el + 360 * j) for az, el in ((k[2], k[3]), (k[2] + 180, 180 - k[3])) for i in range(-6, 7) for j in (-1, 0, 1)]; az, el = min(ung, key=lambda c: abs(c[0] - pa) * (.35 + .65 * abs(np.cos(np.radians((c[1] + pe) / 2)))) + abs(c[1] - pe)); G_.append((k[0], k[1], az, el))
    K = np.array(G_, float); assert (np.diff(K[:, 0]) > 0).all(), np.diff(K[:, 0]).min(); ga = [PchipInterpolator(K[:, 0], K[:, i])(np.minimum(ts, K[-1, 0])) for i in (1, 2, 3)]
    nq = sum(d == 'q' for d, _ in crt.BANG5[h]); nx = sum(d == 'x' for d, _ in crt.BANG5[h])
    H_ = [(0, T(F, 'the')), (S('a', .1), T(F, 'the')), (S('a', .8), T(F, 'dat')), (S('b', .1), T(F, 'dat')), (S('b', .9), T(F, 'chay')), (S('c', .1), T(F, 'gio')), (S('c', .85), T(F, 'ke'))] + [(S('x', (k + .5) / nx), tuple(_tay8(TAYX, f0 - 45 * (k + 1)))) for k in range(nx)] \
        + [(S('d', .5), T(R, 'ke')), (S('e', .2), T(R, 'vai')), (S('f', .1), T(R, 'vai')), (S('f', .85), T(R, 'th')), (S('y', .5), tuple(_tay8(TAYY, r0 + 45))), (S('y', 1), T(L_, 'th')), (S('n', .4), T(L_, 'gio')), (S('n', .9), T(L_, 'nhay')), (S('k', .15), T(L_, 'nhay')), (S('k', .75), T(L_, 'bo')), (S('p', .9), T(L_, 'bo'))] \
        + [(S('q', (k + .5) / nq), tuple(_tay8(TAYY, b0 - 45 * (k + 1)))) for k in range(nq)] + [(S('u', .2), T(F, 'th')), (S('u', .9), T(F, 'co')), (S('z', .1), T(F, 'co')), (S('z', .7), T(F, 'dom')), (S('v', .1), T(F, 'dom')), (S('v', .9), T(F, 'vai')), (S('w', .1), T(F, 'vai')), (S('w', .9), T(F, 'the')), (ts[-1], T(F, 'the'))]
    tay = np.stack([np.interp(ts, [x[0] for x in H_], [x[1][i] for x in H_]) for i in (0, 1)], -1); HD = _huong_doan(h)
    if B:
        tm, le = [0.], [np.zeros(2)]
        for i, (d, _) in enumerate(crt.BANG5[h]):
            v = (s0[i + 1] + s0[i + 2]) / 2; g = tay[int(v / .002)]; q = _do_tay(B[h][0][i + 1], g, 'east' if HD[d] == 'west' else HD[d]) if d in 'arcefkpuhzv' and HD[d] != 'north' else None; tm.append(v); le.append(np.zeros(2) if q is None else q - g)
        tay = tay + np.stack([np.interp(ts, tm + [ts[-1]], [x[i] for x in le] + [0.]) for i in (0, 1)], -1)
    _r5[h] = (ts, gf(tay, 9, axis=0, mode='nearest'), *ga); return _r5[h]


def _ban_co(h):      # bàn cờ của hướng h: nền sơn mài + đường kẻ dán từ dải sáng `day`; trả (ảnh nền, ảnh đường kẻ), tâm ảnh = giữa sông
    if ('bc', h) in _h: return _h[('bc', h)]
    doc_ = h != 'east'; W_, H_ = (8 * OX, 9 * OY) if doc_ else (9 * OX, 8 * OY); w, hh = W_ // 2 + 28, H_ // 2 + 18; w += w % 2; hh += hh % 2; n = _khung_co(w, hh); L = Image.new('RGBA', (w, hh))
    a = np.array(Image.open(K1 + 'lan_kha/p_day_1_0.png').convert('RGBA')); ys = np.nonzero((a[..., 3] > 0).mean(1) > .5)[0]; d0 = Image.fromarray(a[ys[0]:ys[-1] + 1, 8:-8]); cx, cy = w / 2, hh / 2
    def ke(f0, r0, f1, r1, day=1):      # đoạn thẳng giữa hai giao điểm (tới, ngang)
        P0, P1 = [np.array([(-r if h == 'south' else r) * OX, (f if h == 'south' else -f) * OY] if doc_ else [f * OX, r * OY]) / 2 + (cx, cy) for f, r in ((f0, r0), (f1, r1))]; v = P1 - P0; n_ = max(2, int(np.hypot(*v) * 1.6)); D = np.array(d0.resize((n_, day), Image.BILINEAR)); o = np.array(L); u = v / np.hypot(*v); q = np.array([-u[1], u[0]])
        D[..., :3] = D[..., :3] * np.array([1., .84, .46]); rong = 2 * day + 1
        for k in range(rong): kc = abs(k - rong // 2) - (day - 1) / 2; Dk = D[day // 2].copy(); Dk[:, 3] = 255 if kc <= 0 else [95, 40, 14][min(2, int(kc - .1))]; p = np.floor(P0 + .501 + np.outer(np.linspace(0, 1, n_), v) + q * (k - rong // 2)).astype(int); m = (p[:, 0] >= 0) & (p[:, 0] < w) & (p[:, 1] >= 0) & (p[:, 1] < hh); o[p[m, 1], p[m, 0]] = np.where(Dk[m][:, 3:] >= o[p[m, 1], p[m, 0]][:, 3:], Dk[m], o[p[m, 1], p[m, 0]])
        L.paste(Image.fromarray(o))
    for f in np.arange(-4.5, 5): ke(f, -4, f, 4)
    for r in range(-4, 5): [ke(a_, r, b_, r) for a_, b_ in (((-4.5, 4.5),) if abs(r) == 4 else ((-4.5, -.5), (.5, 4.5)))]
    for s_ in (-1, 1): ke(s_ * 4.5, -1, s_ * 2.5, 1); ke(s_ * 4.5, 1, s_ * 2.5, -1)
    e = .34      # viền ngoài đậm
    for s_ in (-1, 1): ke(s_ * (4.5 + e), -4 - e, s_ * (4.5 + e), 4 + e, 3); ke(-4.5 - e, s_ * (4 + e), 4.5 + e, s_ * (4 + e), 3)
    _h[('bc', h)] = (n, L); return n, L


def _khung_co(w, h):      # mặt sơn mài đen xanh: lấy khoảng trơn (không vệt bóng) của nen_2, viền do đường sáng lo
    b = Image.open(K1 + 'lan_kha/p_nen_2_0.png').convert('RGBA').crop((196, 100, 226, 120)); return b.resize((w, h), Image.BILINEAR)


def _dut(a, q, goc=24):      # quân cờ nứt đôi: hai nửa tách ra, chìm và mờ
    A = np.array(a); H_, W_ = A.shape[:2]; yy, xx = np.mgrid[0:H_, 0:W_]; k = (xx - W_ / 2) + .5 * (yy - H_ / 2) + 1.5 * ((yy // 3) % 2) < 0; o = []
    for m_ in (k, ~k): z = A.copy(); z[~m_] = 0; o.append(Image.fromarray(z))
    return o


def _ngoc(a):      # bóng của chính anh đứng lại: ngả vàng, giữ nguyên nét sáng tối để còn đọc ra dáng (tô màu, không vẽ)
    A = np.array(a).astype(float); L = np.clip(A[..., :3].mean(-1, keepdims=True) / 150, 0, 1); A[..., :3] = np.where(L < .5, np.array([92, 48, 8]) + (np.array([232, 158, 44]) - np.array([92, 48, 8])) * L * 2, np.array([232, 158, 44]) + (np.array([255, 246, 200]) - np.array([232, 158, 44])) * (L * 2 - 1)); return Image.fromarray(A.astype(np.uint8))


def _tru():      # trụ khóa: vòng sáng dưới chân, các tia mờ dần lên cao, bỏ miệng ống
    if 'tru' not in _h: A = np.array(anh('lan_kha/p_khoa_2_0.png')).astype(float); y = np.arange(A.shape[0]) / A.shape[0]; A[..., 3] *= np.clip((y - .3) / .4, 0, 1)[:, None]; _h['tru'] = Image.fromarray(A.astype(np.uint8))
    return _h['tru']


def _ra(L, q):      # điểm ảnh của đường kẻ rời ra bay lên rồi tắt; ảnh trả về cao thêm 80 điểm ở trên
    H_, W_ = L.shape[:2]; o = np.zeros((H_ + 80, W_, 4), np.uint8); n = np.repeat(np.repeat(_ra_nh, 2, 0), 2, 1)[:H_, :W_]; v = np.clip((q - .55 * n) / .45, 0, 1); yy, xx = np.nonzero((L[..., 3] > 60) & (v < 1)); v_ = v[yy, xx]; giu = (v_ == 0) | (n[yy, xx] * 97 % 1 < .4 * (1 - v_)); yy, xx, v_ = yy[giu], xx[giu], v_[giu]
    y2 = (yy + 80 - 70 * v_ ** 1.4).astype(int); x2 = np.clip(xx + (6 * np.sin(yy * .3 + 5 * v_) * v_).astype(int), 0, W_ - 1); c = L[yy, xx].copy(); c[v_ > 0, 3] = 255; o[y2, x2] = c; return Image.fromarray(o)


_ra_nh = np.random.RandomState(12).rand(260, 260)


def _nut(z, lo=None):      # vết nứt sáng trên bàn; lo 0..1: đang toác từ giữa ra
    k = ('nut', round(z, 2))
    if k not in _h: _h[k] = co(anh('lan_kha/p_nut_1_0.png'), z)
    if lo is None: return _h[k]
    A = np.array(_h[k]); yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]; A[np.hypot((xx - A.shape[1] / 2) / A.shape[1], (yy - A.shape[0] / 2) / A.shape[0]) > .72 * lo] = 0; return Image.fromarray(A)


def _phut(w, z):      # luồng vàng bùng lên dưới con vừa trúng (neo ở đáy), bỏ các mảnh gần đen
    if 'phut_s' not in _h:
        _h['phut_s'] = []
        for a in hu('phut', 'lan_kha')[:7]: A = np.array(a); A[A[..., :3].max(-1) < 92, 3] = 0; _h['phut_s'].append(Image.fromarray(A))
    return co(_h['phut_s'][min(6, int(w * 18))], z, z * (.45 + .55 * em(w / .07)))


def _xx(w, h):      # chữ X khổng lồ: bung to, rồi gọt dần từ mép vào cho mảnh lại tới khi tắt (chỉ co giãn và ăn mòn, không vẽ)
    from scipy.ndimage import distance_transform_edt as kc
    if 'xx' not in _h: A = np.array(anh('lan_kha/p_xx_2_0.png')); A = np.pad(A, ((1, 1), (1, 1), (0, 0))); _h['xx'] = (A, kc(A[..., 3] > 0))
    A, D = _h['xx']; A = A.copy(); g_ = 40 * max(0, (w - .1) / .36) ** 1.2
    if g_ > 0:
        for d_, m_ in ((7, (255, 214, 84)), (4, (244, 150, 26)), (2, (150, 74, 8))): A[(D > g_) & (D <= g_ + d_), :3] = m_      # viền vàng chạy theo mép mới
    A[D <= g_, 3] = 0; return co(Image.fromarray(A), (.82 if h == 'east' else .78) * (.62 + .4 * em(w / .08) + .25 * w))


def lan_kha(P, h, X, Y, t):      # X, Y: giữa bàn cờ
    f = B[h][0]; gg, s0, M = _gio5(h); ts, TAY, GR, AZ, EL = _duong5(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; RUNG[h] = 0; HD = _huong_doan(h)
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    tD, tR = S('a', .85), S('z', .7); CH_ = [(S('c', .5), 0), (S('x', .55), 1), (S('f', .7), 2), (S('q', .45), 3), (S('k', .75), 4), (S('k', .75), 5)]; PA = sorted({(tD, .16), (CH_[0][0], .09), (CH_[1][0], .09), (CH_[2][0], .12), (CH_[4][0], .16), (CH_[3][0], .1), (tR, .6)}); T2 = .42; tau, lai = _warp(t, PA); that_ = lambda u: _that_gio(u, PA); wR = t - that_(tR); wD = t - that_(tD)
    man = lambda a, b: (X + a * OX, Y + b * OY) if h == 'east' else (X - b * OX, Y + a * OY) if h == 'south' else (X + b * OX, Y - a * OY)
    N_ = [(S(d, p), a, b) for d, p, a, b in NUOC]; pf, pr = [PchipInterpolator([n[0] for n in N_], [n[i] for n in N_]) for i in (1, 2)]; ban = lambda v: (float(pf(min(max(v, N_[0][0]), N_[-1][0]))), float(pr(min(max(v, N_[0][0]), N_[-1][0]))))
    def nguoi(v): u = np.clip((v - S('n', .3)) / (S('k', .75) - S('n', .3)), 0, 1); x, y = man(*ban(v)); return x, y, 150 * np.sin(np.pi * u) ** .85 if 0 < u < 1 else 0.
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG]); ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0); mat = lambda v: HD[crt.BANG5[h][min(len(f) - 3, max(0, khung_(v) - 1))][0]]
    def huong(v): i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    def lop(dy, v): return (1 if dy > 0 else -1) if abs(dy) > .12 else (1 if mat(v) != 'north' else -1)
    def diem(v, q): i = ix(v); d = huong(v); p = TAY[i] + chieu(d) * (q - GR[i]) * ZR; x, y, z = nguoi(v); return (x + 2 * p[0], y - z + 2 * p[1]), lop(d[1], v)
    vat, dat, chop = [], [], 0.; dung = tD < tau < tR
    def ve(v, them, bong=None):      # người + rìu ở giờ v; them(sâu, hàm vẽ); bong: (đổi màu, độ rõ) cho bóng vàng đứng lại
        k = khung_(v); x, y, z = nguoi(v); c = f[k]; c = bong[0](c) if bong else c; mo = bong[1] if bong else 1.; them(y, lambda: dan(P, c, x - CH[0] * 2, y - z - CH[1] * 2, mo))
        if k == 0 or k >= len(f) - 1: return
        i = ix(v); d = huong(v); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; a_, e0 = np.radians(AZ[i]), np.radians(EL[i])
        e_ = np.array([-np.sin(a_), np.cos(a_), 0]) if M['c'][0] < v < M['x'][1] or M['q'][0] < v < M['q'][1] else np.array([-np.sin(e0) * np.cos(a_), -np.sin(e0) * np.sin(a_), np.cos(e0)]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1); t_ = TAY[i]
        for x0, x1, sg in ((0, int(G_), -1), (int(G_), R_.width, 1)):
            z_ = np.array(R_); z_[:, :x0] = 0; z_[:, x1:] = 0; im_, bx_, by_ = nam(Image.fromarray(z_), x + 2 * t_[0], y - z + 2 * t_[1], 0, 1, 1, (G_, R_.height / 2), M=MT); im_ = bong[0](im_) if bong else im_; them(y + .7 * (-1 if mat(v) == 'north' and lop(d[1], v) < 0 else lop(sg * d[1], v)), lambda im_=im_, bx_=bx_, by_=by_: dan(P, im_, bx_, by_, mo))
    # 0. trời tối, thời gian đứng
    toi = .66 * em(wD / .25) * (1 - em((wR - 1.) / .4))
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (6, 10, 40, int(255 * toi))))
    # 1. bàn cờ: loang ra từ chỗ úp tay; tới lúc nổ thì chớp trắng rồi từng ô bay lên tan
    if wD > 0 and wR < 1.55:
        n, L = _ban_co(h); xo, yo = man(-4.1, -1); lx, ly = X - n.width, Y - n.height; loang = 60 + 1500 * em(wD / .5) * (wD / .5 if wD < .5 else 1); rung_ = max([np.exp(-(t - that_(u)) / .09) for u, _ in CH_ if tau >= u] + [0.])
        yy, xx = np.mgrid[0:n.height, 0:n.width]; r = np.hypot(lx + 2 * xx - xo, (ly + 2 * yy - yo) / KVR); lo = r < loang; NA, LA = np.array(n).astype(float), np.array(L).astype(float); s_ = np.clip(1 - np.abs(r - loang) / 70, 0, 1) * (loang < 1400) + .35 * rung_ + (np.exp(-max(0, wR) / .16) if wR > -.02 else 0); LA[..., :3] += (np.array([255, 250, 225]) - LA[..., :3]) * np.clip(s_, 0, 1)[..., None]; LA[..., 3] *= .78 + .22 * np.sin(t * 5 - r / 60) * (not dung) + .1 * dung; NA[..., 3] *= .9
        NA[~lo] = 0; LA[~lo] = 0; anh_ = Image.fromarray(np.clip(NA, 0, 255).astype(np.uint8)); anh_.alpha_composite(Image.fromarray(np.clip(LA, 0, 255).astype(np.uint8)))
        if wR < .8: dat.append(lambda: dan(P, anh_, lx, ly))
        else:
            q = min(1, (wR - .8) / .7); LA = np.clip(LA, 0, 255).astype(np.uint8); nen_ = Image.fromarray(np.clip(NA, 0, 255).astype(np.uint8)); dat.append(lambda: dan(P, nen_, lx, ly, (1 - em(q / .7))))
            RA_ = _ra(LA, q); dat.append(lambda: dan(P, RA_, lx, ly - 160))
    # 2. quân cờ: nước nào thì quân ấy trượt dưới chân, xong nước thì nằm lại; lúc nổ thì nứt đôi
    for ten, d0, p0, d1 in QUAN:
        ta = S(d0, p0); tb = M[d1][0] if d1 else 99
        if tau < ta or wR > .55: continue
        a_, b_ = ban(min(tau, tb)) if d1 else (-4.1, -1); x, y = man(a_, b_); roi = 26 * (1 - em((tau - ta) / .08)); c = co(anh(f'lan_kha/p_{ten}_1_0.png'), .5 if d1 else .46)
        if wR < .04: dat.append(lambda c=c, x=x, y=y, roi=roi, mo=em((tau - ta) / .05): giua(P, c, x, y + 6 - roi, mo))
        else: q = em(wR / .5); [dat.append(lambda n_=n_, s_=s_, x=x, y=y, q=q: giua(P, n_, x + s_ * 26 * q, y + 6 - 30 * np.sin(np.pi * min(1, q * 1.1)), 1 - q ** 2)) for n_, s_ in zip(_dut(c, 0), (-1, 1))]
    if tau > S('u', .2) and wR < .55:      # quân tướng dưới chân ở giữa cung
        x, y = man(-.5, 0); c = co(anh('lan_kha/p_quan_tuong_1_0.png'), .62)
        if wR < .04: dat.append(lambda: giua(P, c, x, y + 8 - 40 * (1 - em((tau - S('u', .2)) / .12)), em((tau - S('u', .2)) / .06)))
        else: q = em(wR / .5); [dat.append(lambda n_=n_, s_=s_, q=q: giua(P, n_, x + s_ * 34 * q, y + 8, 1 - q ** 2)) for n_, s_ in zip(_dut(c, 0), (-1, 1))]
    # 3. đường đi của từng nước: vệt sáng nằm lại trên bàn cờ
    for d0, d1 in (('b', 'x'), ('d', 'y'), ('n', 'k')):
        if tau > M[d0][0] and wR < .25:
            vs = np.linspace(M[d0][0], min(tau, M[d1][1]), 50); Q = [man(*ban(v)) for v in vs]
            if np.hypot(Q[-1][0] - Q[0][0], Q[-1][1] - Q[0][1]) > 20: b_ = _cat(P.size, np.array(Q, float), [0] * 50, 0 if tau > M[d1][1] else t, .42, 0, .85 * (1 - em(wR / .2)), ten='../lan_kha/p_day_1_0.png'); dat.append(lambda b=b_[1]: dan(P, b, 0, 0))
    # 3b. vết nứt sáng: nhỏ dưới mỗi con vừa trúng; lúc chống chuôi thì toác từ giữa cung ra khắp bàn
    dN = lambda x, y, dx, dy, z, mo, lo=None: dat.append(lambda: giua(P, _nut(z, lo), x + dx, y + dy, mo))
    if wR < .8:
        for u, j in CH_:
            v = t - that_(u)
            if 0 < v < .5: a_, b_, _ = QUAI_5[j]; x, y = man(a_, b_); dN(x, y, 0, 8, .42, 1, em(v / .07) if v < .2 else 1 - em((v - .2) / .3))
        if wR > 0: x, y = man(-.5, 0); X2, Y2 = man(0, 0); dN((x + X2) / 2, (y + Y2) / 2, 0, 4, .98, 1, em(wR / .2) if wR < .2 else None if wR < .55 else 1 - em((wR - .55) / .24))
    # 4. bóng vàng của chính anh đứng lại ở mỗi nhát, lúc nổ thì lóe rồi tan
    for u in (CH_[0][0], CH_[2][0], CH_[4][0]):
        xa, ya, _ = nguoi(u); xb, yb, _ = nguoi(tau); gan = np.clip((np.hypot(xa - xb, (ya - yb) * 1.6) - 50) / 70, 0, 1)
        if tau > u + .05 and wR < .3 and gan > 0: mo = .6 * gan * em((tau - u - .05) / .06) * (1 - em(wR / .28)); s_ = max(0, wR) / .1; ve(u, lambda y, g: vat.append((y - 2000, g)), (lambda c, s_=s_: _nhuom(_ngoc(c), (255, 248, 220), min(1, s_)) if s_ > 0 else _ngoc(c), mo))
    # 5. người, dải vàng
    Xh, Yh, Zh = nguoi(tau); cur = khung_(tau)
    for k, mo in ((3, .1), (2, .16), (1, .26)):
        u = tau - .035 * k
        if M['b'][0] < u < M['f'][1] or M['n'][0] < u < S('k', .75) or M['q'][0] < u < M['q'][1]: xa, ya, za = nguoi(u); vat.append((ya - 2, lambda c=_ngoc(f[khung_(u)]), xa=xa, ya=ya - za, mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    dat.append(lambda: giua(P, _bong(f[cur], .3), Xh, Yh + 4)); ve(tau, lambda y, g: vat.append((y, g)))
    for d0, a, d1, b, moc_ in (('c', 0, 'x', 1, 9), ('e', .5, 'f', .7, S('f', .7)), ('n', .5, 'k', .75, S('k', .75)), ('q', 0, 'q', 1, 9)):
        ta, tb = S(d0, a), S(d1, b)
        if ta < tau < tb + .1:
            vs = np.arange(max(ta, tau - .2), min(tau, tb) + 1e-6, .003)
            if len(vs) > 5:
                Q, lp = zip(*[diem(v, 84) for v in vs]); Q = np.array(Q); Q_ = gf(Q, 8, axis=0, mode='nearest'); Q = Q_ + (Q[-1] - Q_[-1]) * np.linspace(0, 1, len(Q))[:, None] ** 3; b_ = _dai(P.size, Q, [l < 0 for l in lp], t, 1.12, 1 - em((tau - tb) / .1))
                if b_: vat += [(Yh - .6, lambda b=b_[0]: dan(P, b, 0, 0)), (Yh + .6, lambda b=b_[1]: dan(P, b, 0, 0))]
    # 6. bầy quái: bị khóa đứng sững; vết chém treo; thời gian chạy lại thì nổ
    tg = {j: u for u, j in CH_}
    for j, (a, b, loai) in enumerate(QUAI_5):
        x, y = man(a, b); lat = lambda c: c.transpose(Image.FLIP_LEFT_RIGHT) if x > man(-4.5, -1)[0] and h == 'east' or h != 'east' and b < 0 and h == 'south' or h == 'north' and b > 0 else c; k0 = (j * 2 + 1) % 3; g_ = -38 + 34 * ((j * 3) % 4) + (90 if j % 2 else 0)
        if wR < T2 + .02 * j:
            if wD < 0: c = lat(quai(loai, int((tau - tD) * 7 + k0 + 30) % 3))
            else: c = lat(quai(loai, k0)); lanh = .42 * em((wD - .05 * j) / .2); c = _nhuom(c, (96, 124, 210), lanh); q = em((wD - .1 - .04 * j) / .22); kh = _tru(); kh = co(kh, .92, .92 * max(.05, q)); vat.append((y - .3, lambda kh=kh, x=x, y=y, q=q: dan(P, kh, x - kh.width, y + 22 - 2 * kh.height, .8 * q)))
            dat.append(lambda c=c, x=x, y=y: giua(P, _bong(c, .3), x, y + 6)); rj = 3.5 * np.sin(t * 190 + j) if wR > 0 else 0; vat.append((y, lambda c=c, x=x, y=y, rj=rj: dan(P, c, x - 96 + rj, y - 128)))
            w = tau - tg[j]; wt = t - that_(tg[j]); wn = wR - .06 - .045 * j
            if w > -.01 and wn < 0:
                ve_ = co(hu('vet', 'lan_kha')[0 if w > .3 else VET[min(len(VET) - 1, int(max(0, w) * 20))]], 1. * (1 + .5 * np.exp(-max(0, wt) / .06))).rotate(g_, Image.NEAREST, expand=True); vat.append((y + .4, lambda ve_=ve_, x=x, y=y: giua(P, ve_, x, y - 44, .95)))
                if wt < .14: tt = co(hu('tia', 'tu_dien')[min(2, int(max(0, wt) * 20))], 1.7); vat.append((y + .5, lambda tt=tt, x=x, y=y: giua(P, tt, x, y - 44))); RUNG[h] = max(RUNG[h], (13 if j > 3 else 9) * np.exp(-max(0, wt) / .09)); chop = max(chop, .14 * np.exp(-max(0, wt) / .035))
            for w_, z_ in ((wt if w > -.01 else -1, .5), (wn, .62)):
                if 0 <= w_ < .4: pc = _phut(w_, z_); vat.append((y - .35, lambda pc=pc, x=x, y=y: dan(P, pc, x - pc.width, y + 26 - 2 * pc.height)))
            if 0 <= wn < .3: k = NO[min(len(NO) - 1, int(wn * 18))]; c = co(hu('no', 'lan_kha')[k], (.5 + .2 * em(wn / .08)) * max(.06, 1 - np.clip((wn - .14) / .16, 0, 1) ** 1.5)).rotate(g_ * .4, Image.NEAREST, expand=True); vat.append((y + .5, lambda c=c, x=x, y=y: giua(P, c, x, y - 46))); RUNG[h] = max(RUNG[h], 7)
        else:
            w = wR - T2 - .02 * j; gx, gy = man(-.5, 0); vx = np.sign(x - gx) or 1; p = np.clip(w / .62, 0, 1); x2 = x + vx * 62 * p; z = (120 + 22 * (j % 3)) * np.sin(np.pi * p); c = lat(quai(loai, 1 if p < .8 else 5 + min(4, int((w - .5) * 15)), True)); c = _tan(c, max(0, (w - 1.) / .45), 1)
            if w < .07: c = _nhuom(c, (255, 244, 205), .8)
            if w < 1.5: dat.append(lambda c=c, x2=x2, y=y: giua(P, _bong(c, .26), x2, y + 6)); vat.append((y, lambda c=_lon(c, -vx * (40 * np.sin(np.pi * p) + (360 if j % 2 else 0) * em(p) * (p < 1))), x2=x2, y=y, z=z: dan(P, c, x2 - 176, y - z - 208)))
    # 6b. nhát chém của cả ván cờ: một chữ X khổng lồ xé ngang bàn
    w = wR - T2
    if 0 <= w < .5:
        X2, Y2 = man(0, 0); c = _xx(w, h); vat.append((Yh - .8, lambda c=c: giua(P, c, X2, Y2 - 30))); RUNG[h] = max(RUNG[h], 20 * np.exp(-w / .13)); chop = max(chop, .8 * np.exp(-w / .035))
    # 7. hạt vàng: đang rơi thì đứng lại giữa trời, thời gian chạy lại thì rơi tiếp
    if wD > -.1 and wR < 1.3:
        _cat((40, 40), [(0, 0), (39, 39)], [0, 0], 0, .5, ten='../lan_kha/p_day_1_0.png'); dy = _h[('cat', '../lan_kha/p_day_1_0.png')]; rg = np.random.RandomState(9); tt_ = min(wD, .22) + max(0, wR - T2) * 1.2
        for k in range(70):
            a, b, z0, v0, ux = rg.uniform(-4.8, 4.8), rg.uniform(-4.3, 4.3), rg.uniform(30, 250), rg.uniform(60, 160), rg.randint(0, dy.shape[1] - 4); x, y = man(a, b); z = z0 - v0 * tt_ * (1 if wR < T2 else 1 + 2 * (wR - T2))
            if z > 0: s_ = Image.fromarray((dy[dy.shape[0] // 2 - 1:dy.shape[0] // 2 + 1, ux:ux + 2] * np.array([1, .8, .36, 1])).astype(np.uint8)); vat.append((y, lambda s_=s_, x=x, y=y - z, mo=em((wD + .1) / .15) * (1 - em((wR - 1.) / .3)): dan(P, s_, x, y, mo)))
    # 8. chỗ úp tay, chỗ chống chuôi rìu
    for w, (x, y) in ((wD, man(-4.1, -1)), (wR, man(-.5, 0))):
        if 0 <= w < .3: c = co(hu('sao', 'trong_dong')[min(4, int(w * 18))], .9 if w == wD else 1.9); dat.append(lambda c=c, x=x, y=y, mo=1 - em((w - .2) / .1): giua(P, c, x, y + 4, mo)); RUNG[h] = max(RUNG[h], 7 if w == wD else 12 * np.exp(-w / .15))
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()
    if chop > .02: P.alpha_composite(Image.new('RGBA', P.size, (255, 248, 226, int(255 * chop))))


VET = [1, 1, 0]; NO = [0, 1, 1, 2, 2, 0, 0, 0, 0]      # bỏ khung no 3+ (khói nâu bẩn) và vet 2+ (đốm đen)


# ---- chiêu 2 làm lại Thiên Địa Quy Nhất (BUFF; user duyệt phác 23/12, r_khi1..4) ----
# a cắm rìu, đặt tay lên chuôi, nhắm mắt; m đứng yên hấp thụ: khí bạc từ trời xoáy xuống, khí vàng từ mạch đất dâng lên, quái lại gần thì chậm hẳn; rồi mọi ánh sáng thu vào người, lặng một nhịp
# b mở mắt thức tỉnh: hào quang trắng bạc bùng lên, tóc hóa bạc, vòng sóng đẩy quái lùi; t đứng; c d D C bốn lần né, mỗi lần để lại bóng bạc hứng đòn; w lặng; x đã đứng phía sau bầy, vệt chém bạc khổng lồ hiện ra MUỘN rồi quái mới đổ; e đứng dậy; T hào quang còn cháy (buff vẫn đang chạy)
GO2B = {'a': .055, 'm': .165, 'b': .04, 't': .07, 'c': .054, 'd': .054, 'D': .054, 'C': .054, 'w': .05, 'x': .07, 'e': .055, 'T': .08}
NE = [('c', 0), ('d', 1), ('D', 2), ('C', 3)]      # đoạn né thứ mấy -> con quái lao vào
NUOC2 = [('m', 1, -1.9, 0.), ('t', 1, -1.9, 0.), ('c', .7, -1.0, -1.5), ('d', .12, -.95, -1.5), ('d', .75, -.1, 1.3), ('D', .12, -.05, 1.3), ('D', .75, .95, -1.35), ('C', .12, 1., -1.35), ('C', .75, 1.75, .7), ('w', 1, 1.8, .7), ('x', .001, 4.1, 0.), ('T', 1, 4.1, 0.)]
QUAI_2 = [(1, -.2, 1.5), (0, .9, -1.6), (1, 2.3, .9), (0, 2.6, -.9), (2, 1.6, 1.9)]      # (loại, tới, ngang) lúc đầu; 0..3 lần lượt lao vào ở bốn lần né, 4 (cóc) ngồi khè
GMX, GMY = 72, 44      # một mét trên màn
_r2b = {}


def _toc_bac(a, k=1., sau=False):      # tóc nâu đỏ hóa bạc (đổi màu theo sáng tối của chính điểm đó, không vẽ)
    if k <= 0: return a
    A = np.array(a).astype(float); R_, G_, B_ = A[..., 0], A[..., 1], A[..., 2]; m_ = (A[..., 3] > 0) & (R_ > G_ * 1.5) & (B_ > G_ * .82) & (R_ > 40) & (R_ < 175); m_[np.nonzero(A[..., 3].any(1))[0][-1] - 29:] = False; L = np.clip((R_ - 45) / 85, 0, 1)[..., None]; o = np.array([84, 98, 132]) * (1 - L) + np.array([250, 252, 255]) * L
    if sau:      # nhìn từ sau gáy: mẩu băng đô và khe tối giữa tóc trông như đôi mắt, cho theo màu tóc luôn
        y0 = np.nonzero((A[..., 3] > 0).sum(1) > 3)[0][0]; t_ = np.zeros_like(m_); t_[y0:y0 + 27] = True; from scipy.ndimage import binary_erosion as be
        q = t_ & (A[..., 3] > 0) & (R_ >= B_) & (R_ < 235) & ~((G_ > 150) & (R_ > 190)) & (be(A[..., 3] > 0, iterations=2)) & ~m_; lan = be(~((G_ > 150) & (R_ > 190)), iterations=2); q &= lan; L = np.where(q[..., None], np.clip(L, .42, .8), L); o = np.array([84, 98, 132]) * (1 - L) + np.array([250, 252, 255]) * L; m_ = m_ | q
    A[..., :3] = np.where(m_[..., None], A[..., :3] * (1 - k) + o * k, A[..., :3]); return Image.fromarray(A.astype(np.uint8))


def _bac(a, k=.95):      # bóng bạc để lại: giữ nét sáng tối (tô màu, không vẽ)
    A = np.array(a).astype(float); L = np.clip(A[..., :3].mean(-1, keepdims=True) / 165, 0, 1); A[..., :3] = A[..., :3] * (1 - k) + (np.array([88, 104, 146]) * (1 - L) + np.array([248, 252, 255]) * L) * k; return Image.fromarray(A.astype(np.uint8))


def _vien_sang(a, k):      # viền người ngả bạc lúc có hào quang (tô màu điểm viền sẵn có)
    if k <= 0: return a
    from scipy.ndimage import binary_erosion as be
    A = np.array(a).astype(float); m_ = A[..., 3] > 0; v = m_ & ~be(m_); A[v, :3] = A[v, :3] * (1 - k) + np.array([206, 222, 255]) * k; return Image.fromarray(A.astype(np.uint8))


def _gio2b(h):
    ds = crt.BANG2B[h]; gg = [.06] + [GO2B[d] for d, _ in ds] + [.5]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, _) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


# (tay, chỗ cầm, góc quay quanh người so với hướng mặt, ngẩng) cho từng thế
THE2B = {'east': dict(the=((9, -25), 34, 0, 50), cam=((21, -31), 40, 0, 89), tinh=((-2, -17), 26, 18, -24), ne1=((3, -16), 24, 30, -30), ne2=((19, -21), 22, 24, -14), chem=((17, -24), 13, -14, 2)),
         'south': dict(the=((0, -20), 34, 0, 50), cam=((-14, -16), 22, 90, 86), tinh=((-15, -17), 9, 42, -20), ne1=((-17, -20), 9, 48, -24), ne2=((21, -22), 9, -52, -12), chem=((14, -24), 13, -40, 2)),
         'north': dict(the=((0, -20), 34, 0, 50), cam=((15, -17), 22, 90, 86), tinh=((15, -18), 26, 42, -20), ne1=((14, -20), 24, 46, -24), ne2=((-22, -18), 22, -50, -12), chem=((12, -25), 13, 30, 2))}


def _duong2b(h):
    if h in _r2b: return _r2b[h]
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    gg, s0, M = _gio2b(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; ts = np.arange(0, s0[-1] + 1, .002); FG = {'east': 0., 'south': 90., 'north': 270.}[h]; Z = THE2B[h]
    K = [(0, 'the'), (S('a', .1), 'the'), (S('a', .85), 'cam'), (S('b', .1), 'cam'), (S('b', .9), 'tinh'), (S('c', .1), 'tinh'), (S('c', .9), 'ne1'), (S('d', .1), 'ne1'), (S('d', .9), 'ne2'), (S('D', .1), 'ne2'), (S('D', .9), 'ne1'), (S('C', .1), 'ne1'), (S('C', .9), 'ne2'), (M['w'][1] - .004, 'ne2'), (M['x'][0] + .002, 'chem'), (S('e', .1), 'chem'), (S('e', .95), 'tinh'), (ts[-1], 'tinh')]
    V_ = np.array([[k[0], *Z[k[1]][0], Z[k[1]][1], FG + Z[k[1]][2], Z[k[1]][3]] for k in K], float); assert (np.diff(V_[:, 0]) > 0).all()
    _r2b[h] = (ts, *[PchipInterpolator(V_[:, 0], V_[:, i])(ts) for i in range(1, 6)]); return _r2b[h]


def _tan(a, q, o=2):      # như _tan của đao nam, nhiễu lát lại cho ảnh lớn
    if q <= 0: return a
    from gif_chieu_dao_nam import _nh
    a = np.array(a); n = np.repeat(np.repeat(_nh, o, 0), o, 1); n = np.tile(n, (a.shape[0] // n.shape[0] + 1, a.shape[1] // n.shape[1] + 1))[:a.shape[0], :a.shape[1]]; a[n < q * 1.02, 3] = 0; return Image.fromarray(a)


def _dai_khi(size, Q, sau, t, z, vang, k0=0):      # dải khí bạc hoặc vàng dán theo đường xoáy, chảy về phía người; từng sợi có đầu và đuôi nhọn so le như nét lụa; trả [lớp xa, lớp gần]
    if 'khi' not in _h:
        a = np.array(anh('thien_dia/p_lua_1_0.png')); a[a[..., :3].max(-1) < 96, 3] = 0; y = np.nonzero((a[..., 3] > 0).mean(1) > .12)[0]; a = a[y[0]:y[-1] + 1, 14:-14]; _h['khi'] = a; g = a.astype(float); L = g[..., :3].mean(-1, keepdims=True) / 255; g[..., :3] = np.array([150, 82, 12]) * (1 - L) + np.array([255, 240, 165]) * L; _h['khiv'] = g.astype(np.uint8)
    a = _h['khiv' if vang else 'khi']; Q = np.array(Q) / 2; s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; L = s_[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 8: return [Image.fromarray(x) for x in o]
    ss = np.arange(0, L, .45); p = ss / L; X_, Y_ = np.interp(ss, s_, Q[:, 0]), np.interp(ss, s_, Q[:, 1]); xa = np.interp(ss, s_, np.array(sau, float)) > .5; tx, ty = np.gradient(X_), np.gradient(Y_); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n
    W_ = a.shape[1]; u = np.floor(ss / max(z, .5) - t * 230).astype(int) % (2 * W_); u = np.where(u < W_, u, 2 * W_ - 1 - u); be = np.clip(np.sin(np.pi * np.clip(p * .92 + .02, 0, 1)) ** .55, .12, 1) * (1 - .45 * p) * min(1, L / 110); hh = a.shape[0] / 2 * z; cong = np.abs(tx * np.gradient(ty) - ty * np.gradient(tx)) / n ** 3 + 1e-6; be = np.minimum(be, np.convolve(np.pad(np.minimum(1, .8 / cong / hh), 30, 'edge'), np.ones(61) / 61, 'valid')); rg = np.random.RandomState(7 + k0); lech = rg.rand(2, a.shape[0] // 3 + 2)
    for w in np.arange(-hh, hh, .45):
        i = int((w / z + a.shape[0] / 2) // 3); m = abs(w) / hh; k = (p > .02 + .3 * lech[0, i] * (.3 + m)) & (p < 1 - .02 - .22 * lech[1, i] * (.3 + m)); v = min(a.shape[0] - 1, max(0, int(w / z + a.shape[0] / 2))); c = a[v, u]; px, py = np.round(X_ + nx * w * be).astype(int), np.round(Y_ + ny * w * be).astype(int)
        k &= (c[:, 3] > 120) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], k & xa), (o[1], k & ~xa)): x[py[mk], px[mk]] = c[mk]
    return [Image.fromarray(x) for x in o]


def _hao(t, z, n=0):      # hào quang cháy; n: phần trước mặt (chỉ các lưỡi thấp ở đáy)
    f = hu('hao', 'thien_dia'); a = f[HAO[int(t * 13) % len(HAO)]]
    if n: a = a.crop((0, a.height - 46, a.width, a.height))
    return co(a, z)


def _mon(a, g):      # mảnh dần từ hai rìa vào giữa rồi tắt (chỉ xóa điểm)
    if g <= 0: return a
    from scipy.ndimage import distance_transform_edt as kc
    A = np.array(a); A[kc(A[..., 3] > 0) <= g, 3] = 0; return Image.fromarray(A)


def _bo_mep(a):      # hình gốc chạm mép ảnh nên cạnh bị phẳng: gọt cong lại (chỉ xóa điểm)
    A = np.array(a)
    for q in range(4):
        x = np.nonzero(A[0, :, 3] > 0)[0]
        if len(x) > 6: c, r_ = (x[0] + x[-1]) / 2, (x[-1] - x[0]) / 2 * 1.9; d = np.clip(5 * ((np.arange(A.shape[1]) - c) / r_) ** 2, 0, 5).round().astype(int); k = np.abs(np.arange(A.shape[1]) - c) < r_; A[(np.arange(A.shape[0])[:, None] < d[None]) & k[None], 3] = 0
        A = np.rot90(A).copy()
    return Image.fromarray(A)


def _chem(w, h):      # vệt chém bạc khổng lồ: lộ dần theo đường cong, rồi gọt mảnh tới khi tắt (chỉ xoay, co giãn, ăn mòn)
    from scipy.ndimage import distance_transform_edt as kc
    if ('chem', h) not in _h:
        a = _bo_mep(Image.open(K1 + 'thien_dia/p_chem_2_0.png').convert('RGBA')); a = a if h == 'east' else a.rotate(-90 if h == 'south' else 90, expand=True); a = a.resize((int(a.width * (.92 if h == 'east' else 1.05)), int(a.height * (.86 if h == 'east' else .66))), Image.NEAREST); A = np.pad(np.array(a), ((1, 1), (1, 1), (0, 0))); D = kc(A[..., 3] > 0); yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
        g = np.degrees(np.arctan2((yy - A.shape[0] / 2) / A.shape[0], (xx - A.shape[1] / 2) / A.shape[1])); g0 = {'east': 0, 'south': 90, 'north': -90}[h]; _h[('chem', h)] = (A, D, ((g - g0) % 360) / 360)
    A, D, u = _h[('chem', h)]; A = A.copy(); A[u > em(w / .09) * 1.02, 3] = 0; g_ = 40 * max(0, (w - .2) / .4) ** 1.3
    if g_ > 0:
        for d_, m_ in ((5, (196, 210, 240)), (2, (238, 196, 110))): A[(D > g_) & (D <= g_ + d_), :3] = m_
        A[D <= g_, 3] = 0
    return Image.fromarray(A)


HAO = [0, 1, 2, 3, 4, 5, 6, 7]


def thien_dia(P, h, X, Y, t):      # X, Y: giữa trận
    f = B[h][0]; gg, s0, M = _gio2b(h); ts, TX, TY, GR, AZ, EL = _duong2b(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; RUNG[h] = 0; ds = [d for d, _ in crt.BANG2B[h]]
    from scipy.interpolate import PchipInterpolator
    tT, tC = S('b', .45), S('x', .62); tau = t; HUT = S('m', .82)      # tT thức tỉnh, tC vệt chém hiện, HUT mọi ánh sáng thu vào
    man = lambda a, b: (X + a * GMX, Y + b * GMY) if h == 'east' else (X - b * GMX, Y + a * GMY * 1.15) if h == 'south' else (X + b * GMX, Y - a * GMY * 1.15)
    N_ = [(0, -1.9, 0.)] + [(S(d, p), a, b) for d, p, a, b in NUOC2]; tn = np.array([n[0] for n in N_]); ix_ = int(M['x'][0] / 1e-9 > 0)
    def ban(v):
        if v >= M['x'][0]: return 4.1, 0.
        k = [n for n in N_ if n[0] < M['x'][0]]; pf, pr = [PchipInterpolator([n[0] for n in k], [n[i] for n in k]) for i in (1, 2)]; v = min(max(v, 0), k[-1][0]); return float(pf(v)), float(pr(v))
    nguoi = lambda v: man(*ban(v)); chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG]); ix = lambda v: min(len(ts) - 1, max(0, int(round(v / .002)))); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0)
    vat, dat = [], []; wT, wC = tau - tT, tau - tC; kb = em(wT / .12) if wT > 0 else 0.; chop = 0.; gx, gy = nguoi(tau)
    def ve(v, them, kieu=None, mo=1.):
        k = khung_(v); x, y = nguoi(v); c = f[k]; c = kieu(c) if kieu else _vien_sang(_toc_bac(c, kb, h == 'north'), .75 * kb); them(y, lambda: dan(P, c, x - CH[0] * 2, y - CH[1] * 2, mo))
        if k == 0: return
        i = ix(v); a, e = np.radians(AZ[i]), np.radians(EL[i]); d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)]); D = chieu(d); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; R_ = riu_that(); G_ = GR[i]; e_ = np.array([-np.sin(a), np.cos(a), 0]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1)
        im_, bx, by = nam(R_, x + 2 * TX[i], y + 2 * TY[i], 0, 1, 1, (G_, R_.height / 2), M=MT)
        im_ = kieu(im_) if kieu else im_; truoc = d[1] > -.12 and h != 'north' or h == 'north' and d[1] > .3; them(y + (.7 if truoc else -.7), lambda: dan(P, im_, bx, by, mo))
    # 0. trời tối lúc hấp thụ, tối nhất ở nhịp lặng; có hào quang thì dịu lại
    toi = .5 * em((tau - S('a', .5)) / .5) + .2 * em((tau - HUT) / .15) - .22 * em(wT / .4) - .14 * em(wC / .8)
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (8, 12, 32, int(255 * toi))))
    # 1. hấp thụ: mạch vàng dưới đất, dải khí bạc từ trời, dải khí vàng từ đất
    if M['a'][0] + .2 < tau < tT + .05:
        v = tau - S('a', .8); hu_ = np.clip((tau - HUT) / .24, 0, 1); lo = em(v / .5) * (1 - hu_)
        if v > 0 and lo > .02: nu = _nut(.82, lo if lo < .98 else None); dat.append(lambda: giua(P, nu, gx, gy + 6, .86 + .14 * np.sin(t * 6)))
        ng = np.array([gx, gy - 58.])
        for k in range(7):      # bạc: hai dải xoáy phải, hai dải xoáy trái, luôn đi xuống nên không bị gập
            vang = k >= 4; v0 = S('a', .7) + .09 * k; dau = em((tau - v0) / .55); duoi = np.clip((tau - HUT - .012 * k) / .2, 0, 1) ** .8
            if dau - duoi < .06: continue
            u = np.linspace(duoi, dau, 90); r0 = (330, 250, 300, 190, 270, 235, 200)[k]; a0 = (215, 325, 190, 350, 20, 150, 275)[k]; vg = (.95, -.8, .85, -.9, .8, .75, .9)[k]; r = r0 * (1 - u) ** .8 + 5; a = np.radians(a0) + TAU * vg * u ** 1.15 + .12 * np.sin(t * 2 + k)
            cao = (-(400, 330, 440, 300)[k] * (1 - u) ** 1.25) if not vang else (52 * (1 - u) ** .9 - 46 * np.sin(np.pi * u))
            Q = np.stack([ng[0] + r * np.cos(a), ng[1] + r * np.sin(a) * .42 + cao], -1); z = (1.15, .62, .8, .5, .5, .42, .36)[k] * (1 - .25 * hu_); b_ = _dai_khi(P.size, Q, [np.sin(q) < 0 or (not vang and v_ > .5) for q, v_ in zip(a, u)], t, z, vang, k); vat += [(gy - 1.5 - .01 * k, lambda b=b_[0]: dan(P, b, 0, 0)), (gy + 1.5 + .01 * k, lambda b=b_[1]: dan(P, b, 0, 0))]
    # 2. thức tỉnh: vòng sóng quét ra
    if 0 <= wT < .5:
        z = .3 + 1.15 * em(wT / .4); c = co(anh('thien_dia/p_vong_1_0.png'), z); c = _mon(c, 26 * max(0, (wT - .16) / .34) ** 1.2 * z); dat.append(lambda c=c: giua(P, c, gx, gy + 4)); chop = .75 * np.exp(-wT / .05); RUNG[h] = 13 * np.exp(-wT / .12)
    # 3. hào quang: bùng cao lúc thức tỉnh, rồi ôm sát người khi đi; lúc biến mất thì tắt, hiện ra lại cháy
    if wT > 0:
        bien = tau > M['w'][0] and tau < M['x'][0]; z = (.6 + .62 * np.exp(-((wT - .22) / .3) ** 2)) * em(wT / .12); z = z if not bien else z * (1 - em((tau - M['w'][0]) / .08)); z *= .55 + .45 * em((tau - M['x'][0]) / .25) if tau >= M['x'][0] else 1
        if z > .06: h0, h1 = _hao(t, z), _hao(t, z, 1); vat += [(gy - 1.2, lambda: dan(P, h0, gx - h0.width, gy + 14 + 46 * max(0, z - .6) - 2 * h0.height, .92)), (gy + 1.2, lambda: dan(P, h1, gx - h1.width, gy + 16 + 46 * max(0, z - .6) - 2 * h1.height, .55))]
    # 4. bóng bạc: một bóng đứng lại hứng đòn ở mỗi lần né, vài bóng mờ dọc đường đi
    for n, (d, j) in enumerate(NE):
        u = M[d][0] + .012; w = tau - u; tr = u + .15
        if .1 < w < .62:
            tan_ = min(1, max(0, (tau - tr) / .42)); ve(u, lambda y, g: vat.append((y - 1, g)), _bac, .92 * (1 - tan_) ** 1.3)
            xa, ya = nguoi(u)
            if 0 <= tau - tr < .14: tt = co(_bac(hu('tia', 'tu_dien')[min(2, int((tau - tr) * 21))], .8), 1.15); vat.append((ya + 2, lambda tt=tt, xa=xa, ya=ya: giua(P, tt, xa, ya - 60)))
    for k, mo in ((3, .2), (2, .3), (1, .42)):
        u = tau - .034 * k
        if M['c'][0] < u < M['C'][1] and tau < M['w'][1]:
            xa, ya = nguoi(u)
            if np.hypot(xa - gx, ya - gy) > 9: vat.append((min(ya, gy) - 2, lambda c=_bac(f[khung_(u)]), xa=xa, ya=ya, mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    # 5. người
    bien_ = 1 - em((tau - M['w'][0]) / .09) if M['w'][0] < tau < M['x'][0] else 1.; dat.append(lambda: giua(P, _bong(f[khung_(tau)], .3 * bien_), gx, gy + 4)); ve(tau, lambda y, g: vat.append((y, g)), mo=bien_)
    # 6. bầy quái
    for j, (loai, a0, b0) in enumerate(QUAI_2):
        ax, bx = -1.9, 0.; v = np.array([a0 - ax, b0 - bx]); dn = v / np.hypot(*v); p0 = np.array([a0, b0]) + dn * 1.35; p1 = np.array([a0, b0]) + dn * .1      # tới gần rồi bị đẩy lùi
        qm = np.clip(tau / tT, 0, 1); p = p0 + (p1 - p0) * (1 - (1 - qm) ** 1.7); k = int(tau * (7 if tau < .4 else 2.2) + j) % 3; pu = False; nghieng = 0; z = 0; mo = 1.
        lanh = .32 * em((tau - .4) / .4) * (tau < tT)
        if wT > 0:
            q = em(wT / .3); p = p1 + dn * .62 * q
            if wT < .42: k, pu = int(wT * 14) % 2, True
            tro = np.clip((tau - (tT + .42)) / .3, 0, 1); p = p - dn * .5 * tro
            if j < 4:
                t0 = M[NE[j][0]][0] - .13; w = tau - t0; dich = np.array(ban(M[NE[j][0]][0])); ph = dich - p; lp = np.hypot(*ph) + 1e-6; cuoi = dich - ph / lp * .42
                if w > 0: qq = em(w / .22); p = p + (cuoi - p) * qq; z = 26 * np.sin(np.pi * min(1, w / .22)) * (loai == 1); k = 3 + min(5, int(w / .055)) if w < .34 else k
            elif tau > M['D'][0] - .1 and tau < M['D'][0] + .45: k = 3 + min(2, int((tau - M['D'][0] + .1) / .15))
        x, y = man(*p); hx = nguoi(min(tau, M['w'][1] - .01))[0]; quay = lambda c: c.transpose(Image.FLIP_LEFT_RIGHT) if x > hx else c      # quái gốc nhìn sang phải: quay mặt về phía anh
        w = wC - .05 * j - .05
        if tau > M['w'][0] and w < 0: k, pu = 1, False      # đứng sững, chưa biết mình đã trúng
        if w >= 0:
            pu = True; hg = 1 if x > X else -1
            if j in (1, 2, 3): q = np.clip(w / .55, 0, 1); x += hg * 70 * q; z = (112 - 14 * j) * np.sin(np.pi * q); k = 1 if q < .85 else 5 + min(4, int((w - .47) * 14)); nghieng = -hg * 32 * np.sin(np.pi * q)
            else: k = 2 + min(2, int(w * 9)) if w < .34 else 5 + min(4, int((w - .34) * 11))
            mo = 1.
        c = quay(quai(loai, min(k, 9 if pu else 8), pu)); c = _nhuom(c, (96, 124, 210), lanh) if lanh > .01 else c
        if 0 <= w < .09: c = _nhuom(c, (246, 250, 255), .8)
        if w > 1.05: c = _tan(c, (w - 1.05) / .45, 1)
        if w < 1.5: dat.append(lambda c=c, x=x, y=y: giua(P, _bong(c, .28), x, y + 6)); vat.append((y, lambda c=_lon(c, nghieng), x=x, y=y, z=z: dan(P, c, x - 176, y - z - 208)))
        if 0 <= w < .16: tt = co(hu('tia', 'tu_dien')[min(2, int(w * 18))], 1.05); vat.append((y + .6, lambda tt=_bac(tt, .6), x=x, y=y, z=z: giua(P, tt, x, y - z - 46)))
    # 7. một nhát: vệt chém bạc khổng lồ hiện muộn
    if 0 <= wC < .62: xm, ym = man(1.35, 0); c = _chem(wC, h); vat.append((ym + 40, lambda c=c: giua(P, c, xm, ym - 34))); chop = max(chop, .55 * np.exp(-wC / .04)); RUNG[h] = max(RUNG[h], 17 * np.exp(-wC / .13))
    # 8. đốm sáng bay lên quanh người
    if tau > S('a', .8):
        dy = _h.get(('cat', '../thien_dia/p_khi_1_0.png')); rg = np.random.RandomState(5)
        if dy is not None:
            for k in range(46):
                a, r, v0, u0, ux = rg.rand() * TAU, 30 + 190 * rg.rand() ** .8, .7 + .8 * rg.rand(), rg.rand(), rg.randint(0, dy.shape[1] - 4); q = (u0 + t * v0 * .8) % 1; gom = wT < 0; rr = r * (1 - q) if gom else r * .55; zz = (20 + 190 * (1 - q) * (k % 2) + 50) if gom else 10 + 230 * q; mo = np.sin(np.pi * q) * (em((tau - S('a', .8)) / .3) if gom else 1) * (0 if HUT + .2 < tau < tT else 1)
                if mo > .05: s_ = np.array(dy[dy.shape[0] // 2 - 1:dy.shape[0] // 2 + 1, ux:ux + 2]); s_[..., :3] = (255, 226, 140) if k % 4 == 0 else (236, 244, 255); s_[..., 3] = 255; im = Image.fromarray(s_); vat.append((gy + rr * np.sin(a) * .4, lambda im=im, x=gx + rr * np.cos(a), y=gy + rr * np.sin(a) * .4 - zz, mo=mo: dan(P, im, x, y, mo)))
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()
    if chop > .02: P.alpha_composite(Image.new('RGBA', P.size, (246, 250, 255, int(255 * chop))))



# ---- chiêu 2 bản đấu tay đôi (user chê bản trên đơ, không thực tế khi PvP; 23/12) ----
# A bước tới kéo rìu; x xoay rìu một vòng rưỡi, khí trời đất cuốn vào ngay lúc đang múa; E đứng thẳng dậy: thức tỉnh (0,6 giây từ lúc bấm phím)
# c ngả né nhát chém của đối thủ; d luồn thấp; y quét xoay trả đòn; u f b bổ chéo; v F B bổ chéo lần hai; w giữ; U lướt vòng ra sau lưng; g dựng rìu; i bổ chí mạng; j giữ; e đứng dậy; T tóc áo bay, hào quang còn cháy
GO2C = {'A': .034, 'x': .034, 'E': .034, 'c': .032, 'd': .028, 'y': .03, 'u': .026, 'f': .026, 'b': .03, 'v': .026, 'F': .024, 'B': .03, 'w': .045, 'U': .03, 'g': .03, 'i': .024, 'j': .055, 'e': .042, 'T': .075}
NUOC2C = [('A', 0, -2.4, 0.), ('A', 1, -2.0, 0.), ('x', 1, -1.25, 0.), ('E', 1, -1.0, 0.), ('c', .85, -1.6, -.6), ('d', .15, -1.62, -.6), ('d', .9, -1.0, .55), ('y', .9, -.75, .1), ('u', 1, -.6, 0.), ('b', .8, .25, 0.), ('v', .9, .4, 0.), ('B', .8, 1.05, 0.), ('w', 1, 1.0, 0.), ('U', .55, 2.1, -1.6), ('g', .25, 4.1, -.5), ('g', 1, 4.3, 0.), ('i', .75, 3.7, 0.), ('T', 1, 3.7, 0.)]
NUA = 'UgijeT'      # từ đây anh ở sau lưng đối thủ, quay ngược lại
DOC2C = 68          # một mét theo chiều dọc màn (hướng xuống, lên)
_r2c = {}


def _gio2c(h):
    ds = crt.BANG2C[h]; gg = [.06] + [GO2C[d] for d, *_ in ds] + [.4]; s0 = [sum(gg[:i]) for i in range(len(gg))]; M = {}
    for i, (d, *_) in enumerate(ds): M.setdefault(d, [s0[i + 1], 0]); M[d][1] = s0[i + 2]
    return gg, s0, M


def _duong2c(h):      # như _duong3: vòng rìu nối liền không ngắt từ đầu đến cuối
    if h in _r2c: return _r2c[h]
    from scipy.interpolate import PchipInterpolator
    from scipy.ndimage import gaussian_filter1d as gf
    gg, s0, M = _gio2c(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; F_ = FH[h]; Z = THE2B[h]; T = {**TAY2[h], **TAY1[h]}; ke, th = tuple(_tay8(TAYX, F_)), tuple(_tay8(TAYY, F_)); ts = np.arange(0, s0[-1] + 1, .002)
    N = 0 if h == 'east' else 34; V = {'east': 0, 'south': 38, 'north': 42}[h]; a00 = {'east': F_, 'south': 0., 'north': 360.}[h]; n1, n2 = (24, -24) if h == 'east' else (44, 14); W = F_ - 900; Y_ = W - 360; o1, o2, o3 = Z['tinh'][2], Z['ne1'][2], Z['ne2'][2]
    K = [(0, 34, a00, 50), (S('A', .25), 28, (a00 + F_ + N) / 2, 88), (S('A', .65), 24, F_ + N, 176), (S('A', 1), 22, F_ + N, 189), (S('x', .12), 20, F_ - 50, 188), (S('x', .5), 11, F_ - 300, 187), (S('x', 1), 10, F_ - 540, 186), (S('E', .35), 12, F_ - 720, 192), (S('E', .9), Z['tinh'][1], W + o1, 204),
         (S('c', .8), Z['ne1'][1], W + o2, 211), (S('d', .8), 14, W + o3, 194), (S('y', .12), 12, W + min(0, o3) - 12, 192), (S('y', .9), 10, Y_ + 14, 191), (S('u', .1), 14, Y_ + n1, 200), (S('u', .6), 34, Y_ + n1, 272), (S('u', 1), 28, Y_ + n1, 335), (S('f', 1), 20, Y_ + n2, 415), (S('b', .3), 16, Y_ + n2, 455), (S('b', 1), 14, Y_ + n2, 556),
         (S('v', .55), 34, Y_ + n2, 632), (S('v', 1), 28, Y_ + (n1 + n2) / 2, 700), (S('F', 1), 20, Y_ + n1, 775), (S('B', .3), 16, Y_ + n1, 815), (S('B', 1), 14, Y_ + n1, 915), (S('w', 1), 16, Y_ + n1, 921), (S('U', .6), 34, Y_ + N * .5, 992), (S('U', 1), 28, Y_ + N * .5, 1060), (S('g', .9), 16, Y_ + N * .5, 1160), (S('i', .1), 16, Y_ + N * .5, 1166), (S('i', .75), 13, Y_ + V, 1278), (S('j', 1), 13, Y_ + V, 1279), (S('e', .95), Z['tinh'][1], Y_ + o1, 1284), (ts[-1], Z['tinh'][1], Y_ + o1, 1284)]
    K = np.array(K, float); assert (np.diff(K[:, 0]) > 0).all(), K[:-1][np.diff(K[:, 0]) <= 0]; ga = [PchipInterpolator(K[:, 0], K[:, i])(ts) for i in (1, 2, 3)]
    H_ = [(0, T['the']), (S('A', .1), T['the']), (S('A', .75), T['chay'])] + [(S('x', (k + .5) / 8), tuple(_tay8(TAYX, F_ - 45 * (k + 1)))) for k in range(8)] + [(S('E', .15), ke), (S('E', .8), Z['tinh'][0]), (S('c', .1), Z['tinh'][0]), (S('c', .8), Z['ne1'][0]), (S('d', .1), Z['ne1'][0]), (S('d', .8), Z['ne2'][0])] + [(S('y', (k + .5) / 8), tuple(_tay8(TAYY, F_ - 45 * (k + 1)))) for k in range(8)]
    H_ += [(S('u', .15), th), (S('u', .9), T['gio']), (S('f', .1), T['gio']), (S('f', .9), T['vai']), (S('b', .1), T['vai']), (S('b', .85), th), (S('v', .15), th), (S('v', .9), T['gio']), (S('F', .1), T['gio']), (S('F', .9), T['vai']), (S('B', .1), T['vai']), (S('B', .85), th), (S('U', .1), th), (S('U', .9), T['gio']), (S('g', .1), T['gio']), (S('g', .9), T['cao']), (S('i', .1), T['cao']), (S('i', .75), T['bo']), (S('j', 1), T['bo']), (S('e', .85), Z['tinh'][0]), (ts[-1], Z['tinh'][0])]
    tay = np.stack([np.interp(ts, [x[0] for x in H_], [x[1][i] for x in H_]) for i in (0, 1)], -1); _r2c[h] = (ts, gf(tay, 6, axis=0, mode='nearest'), *ga); return _r2c[h]


def _dt():      # đối thủ: đao nam, lấy thẳng từ tấm khung trong game (nhìn trái); (hàng, khung) -> ảnh, chân ở (132, y chân)
    if 'dt' not in _h:
        a = Image.open('chien_dau/hoa_dai_dao_combo.png').convert('RGBA'); m = Image.open('nhan_vat/hoa_dai_dao_di_chuyen.png').convert('RGBA'); w = a.width // 20
        chan = lambda c, xa, xb: int(np.nonzero((np.array(c)[:, xa:xb, 3] > 0).any(1))[0][-1]) + 1
        c = a.crop((0, 0, w, w)); d = m.crop((0, 8 * 112, 112, 9 * 112)); _h['dt'] = (a, m, w, chan(c, w // 2 - 12, w // 2 + 12), chan(d, 44, 68))
    return _h['dt']


def _khung_dt(kieu, k, hh):      # kieu: chay | j1 | j2 | dau (trúng đòn 0-1, ngã 2-3); hh: hướng đối thủ nhìn ('west' là gốc, 'east' lật)
    a, m, w, ya, ym = _dt(); r = {'west': 0, 'east': 0, 'south': 1, 'north': 2}[hh]
    if kieu == 'chay': c = m.crop((k % 16 * 112, {0: 8, 1: 7, 2: 6}[r] * 112, k % 16 * 112 + 112, {0: 8, 1: 7, 2: 6}[r] * 112 + 112)); p = (56, ym)
    else: q = 18 if kieu == 'dau' else r * 3 + (kieu == 'j2'); c = a.crop((k * w, q * w, k * w + w, q * w + w)); p = (w // 2, ya)
    if hh == 'east': c = c.transpose(Image.FLIP_LEFT_RIGHT); p = (c.width - p[0], p[1])
    return c, p


def _dau(don, k, hh):      # đối thủ trúng đòn (trung2) hoặc ngã (nga2): khung gốc của đao nam, bỏ tia máu rời; gốc nhìn phải
    if (don, k) not in _h:
        from scipy import ndimage as nd
        doc_ = lambda i: np.array(Image.open(f'gen_ai/don_moi/hoa_dai_dao/{don}/lan1/east/{i:02d}.png').convert('RGBA')); A = doc_(k); L, n = nd.label(A[..., 3] > 0, np.ones((3, 3))); v = np.bincount(L.ravel(), minlength=n + 1); v[0] = 0; A[L != v.argmax()] = 0
        z = doc_(0); y = np.nonzero(z[..., 3].any(1))[0][-1]; q = np.nonzero(z[y - 5:y + 1, :, 3].any(0))[0]; _h[(don, k)] = (Image.fromarray(A), (int((q[0] + q[-1]) / 2), int(y) + 1))
    c, p = _h[(don, k)]; return (c, p) if hh == 'east' else (c.transpose(Image.FLIP_LEFT_RIGHT), (c.width - p[0], p[1]))


TRUNG = [3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; NGA = [(0, 3), (.09, 4), (.18, 5), (.29, 6), (.4, 7), (.5, 8), (.58, 9)]


def thien_dia2(P, h, X, Y, t):      # X, Y: giữa trận (mốc 0 của đường tới)
    from scipy.interpolate import PchipInterpolator
    f = B[h][0]; gg, s0, M = _gio2c(h); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; h2 = {'east': 'east', 'south': 'north', 'north': 'south'}[h]; hw = {'east': 'west', 'south': 'north', 'north': 'south'}[h]; RUNG[h] = 0
    A1, A2 = _duong2c(h), _duong2c(h2); ts = A1[0]; tU = M['U'][0]; dao = h == 'east'
    def bang(v):      # tay, chỗ cầm, hướng, ngẩng của rìu; nửa sau anh quay ngược lại
        i = min(len(ts) - 1, max(0, int(round(v / .002))))
        if v < tU: return A1[1][i, 0], A1[1][i, 1], A1[2][i], A1[3][i], A1[4][i]
        return (-A2[1][i, 0] if dao else A2[1][i, 0]), A2[1][i, 1], A2[2][i], (180 - A2[3][i] if dao else A2[3][i]), A2[4][i]
    T1, T2, T3, TK = S('y', .88), S('b', .72), S('B', .72), S('i', .7); PA = [(T1, .055), (T2, .06), (T3, .075), (TK, .17)]; tau, khung_hinh = _warp(t, PA); that = lambda v: _that_gio(v, PA)
    tT = S('E', .4); wT = tau - tT; kb = em(wT / .1) if wT > 0 else 0.; wK = t - that(TK); C1, C2 = S('c', .45), S('U', .45)      # C1, C2: lúc nhát chém của đối thủ tới nơi
    man = lambda a, b: (X + a * GMX, Y + b * GMY) if h == 'east' else (X - b * GMX, Y + a * DOC2C) if h == 'south' else (X + b * GMX, Y - a * DOC2C)
    tn = [0] + [S(d, p) for d, p, _, _ in NUOC2C]; ph = [PchipInterpolator(tn, [NUOC2C[0][i]] + [n[i] for n in NUOC2C]) for i in (2, 3)]; nguoi = lambda v: man(*[float(p(min(max(v, 0), tn[-1]))) for p in ph])
    od = [(0, 3.9), (C1 - .27, .95), (C1, .28), (T1, .5), (T1 + .13, 1.35), (T2, 1.42), (T2 + .13, 2.2), (T3, 2.25), (T3 + .12, 2.75), (C2 - .06, 2.75), (C2, 2.35), (TK, 2.38), (TK + .5, .5), (99, .5)]; po = PchipInterpolator([q[0] for q in od], [q[1] for q in od]); doi = lambda v: man(float(po(min(max(v, 0), 90))), 0)
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG]); khung_ = lambda u: max([i for i in range(len(f)) if s0[i] <= u + 1e-6], default=0); vat, dat = [], []; chop = 0.; gx, gy = nguoi(tau); R_ = riu_that(); lung = lambda v: (h == 'north') != (v >= tU and h != 'east') and h != 'east'      # lung: đang quay lưng về người xem
    i8 = crt.H8.index(h); gay = lambda v: M['y'][0] <= v < M['y'][1] and 'north' in crt.H8[(i8 - int((v - M['y'][0]) / (M['y'][1] - M['y'][0]) * 8) - 1) % 8]
    def riu(v, x, y):
        tx, ty, g, az, el = bang(v); a, e = np.radians(az), np.radians(el); d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)]); D = chieu(d); return x + 2 * tx, y + 2 * ty, g, d, D, a
    def ve(v, them, kieu=None, mo=1., dao_=True):
        k = khung_(v); x, y = nguoi(v); c = f[k]; c = kieu(c) if kieu else _vien_sang(_toc_bac(c, kb, lung(v) or gay(v)), .6 * kb); them(y, lambda: dan(P, c, x - CH[0] * 2, y - CH[1] * 2, mo))
        if k == 0 or not dao_: return
        rx, ry, g, d, D, a = riu(v, x, y); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; e_ = np.array([-np.sin(a), np.cos(a), 0]); w = max(.72, abs(float(chieu(e_) @ p))); MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1)
        im_, bx, by = nam(R_, rx, ry, 0, 1, 1, (g, R_.height / 2), M=MT); im_ = kieu(im_) if kieu else im_; them(y + (.7 if d[1] > (.3 if lung(v) else -.12) else -.7), lambda: dan(P, im_, bx, by, mo))
    # 0. trời tối thoáng qua lúc hút khí
    toi = .42 * em(tau / .25) * (1 - em(wT / .3))
    if toi > .01: P.alpha_composite(Image.new('RGBA', P.size, (8, 12, 32, int(255 * toi))))
    # 1. khí trời đất cuốn vào người ngay lúc đang múa rìu
    if tau < tT + .02:
        ng = np.array([gx, gy - 56.])
        for k in range(7):
            vang = k >= 4; v0 = .03 + .028 * k; dau = em((tau - v0) / .3); duoi = np.clip((tau - v0 - .2) / (tT - v0 - .2), 0, 1) ** 1.1
            if dau - duoi < .06: continue
            u = np.linspace(duoi, dau, 80); r0 = (290, 230, 260, 180, 240, 210, 190)[k]; a0 = (215, 325, 190, 350, 20, 150, 275)[k]; vg = (.95, -.8, .85, -.9, .8, .75, .9)[k]; r = r0 * (1 - u) ** .8 + 5; a = np.radians(a0) + TAU * vg * u ** 1.15; cao = (-(330, 280, 360, 260)[k] * (1 - u) ** 1.25) if not vang else (52 * (1 - u) ** .9 - 46 * np.sin(np.pi * u))
            b_ = _dai_khi(P.size, np.stack([ng[0] + r * np.cos(a), ng[1] + r * np.sin(a) * .42 + cao], -1), [np.sin(q) < 0 or (not vang and v_ > .5) for q, v_ in zip(a, u)], t * 1.6, (1., .6, .75, .5, .5, .42, .36)[k], vang, k); vat += [(gy - 1.5 - .01 * k, lambda b=b_[0]: dan(P, b, 0, 0)), (gy + 1.5 + .01 * k, lambda b=b_[1]: dan(P, b, 0, 0))]
    # 2. thức tỉnh: vòng sóng ngắn gọn, hào quang bùng rồi thu lại ôm người
    if 0 <= wT < .34: z = .25 + .72 * em(wT / .26); c = _mon(co(anh('thien_dia/p_vong_1_0.png'), z), 26 * max(0, (wT - .1) / .24) ** 1.2 * z); xv, yv = nguoi(tT); dat.append(lambda c=c: giua(P, c, xv, yv + 4, 1 - em((wT - .14) / .14))); chop = .5 * np.exp(-wT / .04); RUNG[h] = 9 * np.exp(-wT / .09)
    an = em((tau - tU) / .03) * (1 - em((tau - S('g', .2)) / .05))      # an: đang lướt vòng, thân chỉ còn là bóng bạc
    if wT > 0:
        z = (.5 + .5 * np.exp(-((wT - .1) / .13) ** 2)) * em(wT / .07) * (1 - .8 * an)
        if z > .08: h0, h1 = _hao(t, z), _hao(t, z, 1); vat += [(gy - 1.2, lambda: dan(P, h0, gx - h0.width, gy + 14 + 46 * max(0, z - .5) - 2 * h0.height, .8)), (gy + 1.2, lambda: dan(P, h1, gx - h1.width, gy + 16 + 46 * max(0, z - .5) - 2 * h1.height, .45))]
    # 3. bóng bạc: đứng lại hứng đòn, và đuôi bóng lúc chạy nhanh
    for u, tr in ((S('c', .02), C1), (S('w', .9), C2)):
        w = tau - u
        if .05 < w and tau < tr + .34: q = max(0, (tau - tr) / .34); ve(u, lambda y, g: vat.append((y - 1, g)), _bac, .92 * (1 - q) ** 1.3)
        if 0 <= tau - tr < .13: xa, ya = nguoi(u); tt = co(_bac(hu('tia', 'tu_dien')[min(2, int((tau - tr) * 22))], .8), 1.05); vat.append((ya + 2, lambda tt=tt, xa=xa, ya=ya: giua(P, tt, xa, ya - 60)))
    if wT > 0:
        for k, mo in ((4, .14), (3, .2), (2, .28), (1, .38)):
            u = tau - .026 * k
            if u > tT:
                xa, ya = nguoi(u)
                if np.hypot(xa - gx, ya - gy) > 7 + 4 * k: vat.append((min(ya, gy) - 2 - .1 * k, lambda c=_bac(f[khung_(u)]), xa=xa, ya=ya, mo=mo: dan(P, c, xa - CH[0] * 2, ya - CH[1] * 2, mo)))
    if tU < tau < S('g', .75):      # vệt lướt vòng ra sau lưng
        u = np.linspace(max(tU, tau - .15), min(tau, S('g', .35)), 40)
        if u[-1] - u[0] > .01: Q = np.array([nguoi(v) for v in u]) - (0, 58); mid = doi(tau)[1]; b_ = _dai_khi(P.size, Q, [q[1] + 58 < mid for q in Q], t, .75, False, 3); vat += [(gy - 3, lambda b=b_[0]: dan(P, b, 0, 0)), (max(gy, mid) + 2, lambda b=b_[1]: dan(P, b, 0, 0))]
    # 4. vệt rìu bạc theo đúng đường lưỡi rìu đi
    u0 = tau - (.12 if tau < M['i'][0] else .15); us = np.linspace(max(u0, .06, tU if tau >= tU else 0), tau, 46)
    if us[-1] - us[0] > .02 and an < .5:
        Q, sau, gc = [], [], []
        for v in us: x, y = nguoi(v); rx, ry, g, d, D, a = riu(v, x, y); q = 2 * ZR * (R_.width - 15 - g); Q.append((rx + D[0] * q, ry + D[1] * q)); sau.append(d[1] < -.12); gc.append(d)
        toc = np.degrees(np.arccos(np.clip(gc[-1] @ gc[-9], -1, 1))) / (us[-1] - us[-9]); L = np.hypot(*np.diff(np.array(Q), axis=0).T).sum()
        if L > 60: b_ = _dai_khi(P.size, Q, sau, t, (.95 if tau < M['i'][0] else 1.35) * min(1, L / 220), tau < tT, 5); mo = min(1., max(.25, toc / 900)) if not khung_hinh else 1.; vat += [(gy - 1.4, lambda b=b_[0], mo=mo: dan(P, b, 0, 0, mo)), (max(gy, doi(tau)[1]) + 1.6, lambda b=b_[1], mo=mo: dan(P, b, 0, 0, mo))]
    # 5. người
    dat.append(lambda: giua(P, _bong(f[khung_(tau)], .3 * (1 - .8 * an)), gx, gy + 4)); ve(tau, lambda y, g: vat.append((y, g)), _bac if an > .5 else None, 1. if an < .5 else .55)
    # 6. đối thủ
    ox, oy = doi(tau); hh = hw; n_ = 0.; mau = None
    if tau < C1 - .27: kieu, k = 'chay', int(tau * 26)
    elif tau < T1: kieu, k = 'j1', min(11, max(0, int(round(6 + (tau - C1) / .045))))
    elif tau < T3 + .1: kieu = 'dau'; w = tau - max(v for v in (T1, T2, T3) if v <= tau); k = TRUNG[min(len(TRUNG) - 1, int(w / .034))]
    elif tau < TK - .1: kieu, k = 'j2', min(12, max(4, int(round(8 + (tau - C2) / .04))))
    else:
        hh = {'west': 'east', 'north': 'south', 'south': 'north'}[hw]; w = tau - TK; kieu, k = 'nga', max([q for v, q in NGA if v <= max(w, 0)])
        n_ = 46 * np.sin(np.pi * np.clip(w / .44, 0, 1)) if w > 0 else 0; hh = 'east' if h == 'east' else hh
    c, p = _khung_dt(kieu, k, hh) if kieu not in ('dau', 'nga') else _dau('trung2' if kieu == 'dau' else 'nga2', k, 'east' if h == 'east' and kieu == 'nga' else 'west')
    for th in (T1, T2, T3, TK):
        if 0 <= t - that(th) < .07: c = _nhuom(c, (246, 250, 255), .75)
        w = t - that(th); lon = th == TK
        if 0 <= w < .17: hx, hy = doi(th); tt = co(_bac(hu('tia', 'tu_dien')[min(2, int(w * 17))], .5), 1.35 if lon else 1.05); vat.append((max(oy, gy) + 3, lambda tt=tt, hx=hx, hy=hy: giua(P, tt, hx, hy - 62))); RUNG[h] = max(RUNG[h], (17 if lon else 5) * np.exp(-w / .08))
    rung_ = 3 * (-1) ** int(t * 40) if khung_hinh else 0; dat.append(lambda: giua(P, _bong(c, .25), ox, oy + 4)); vat.append((oy, lambda: dan(P, c, ox + rung_ - 2 * p[0], oy - n_ - 2 * p[1])))
    # 7. nhát chí mạng: vệt trăng khuyết bạc viền vàng ngay chỗ lưỡi rìu bổ xuống
    if 0 <= wK < .52: hx, hy = doi(TK); c7 = _chem(min(wK, .62), h2) if h != 'east' else _chem(wK, 'east').transpose(Image.FLIP_LEFT_RIGHT); c7 = co(c7, .74); vat.append((max(oy, gy) + 4, lambda: giua(P, c7, hx, hy - 50))); chop = max(chop, .6 * np.exp(-wK / .035))
    for d_ in dat: d_()
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()
    if chop > .02: P.alpha_composite(Image.new('RGBA', P.size, (246, 250, 255, int(255 * chop))))



CHIEU = {'1': ('kn1_trong_son2', 'Trọng Sơn', trong_son2), '1c': ('kn1_trong_son', 'Trọng Sơn', trong_son), '1x': ('kn1_xem_van', 'Xem Vân', xem_van), '2': ('kn2_thien_dia2', 'Thiên Địa Quy Nhất', thien_dia2), '2y': ('kn2_thien_dia', 'Thiên Địa Quy Nhất', thien_dia), '2x': ('kn2_tu_dien2', 'Tứ Diện Phủ', tu_dien), '3': ('kn3_tu_thach', 'Từ Thạch', tu_thach), '4': ('kn4_trong_dong', 'Trống Đồng', trong_dong), '5': ('kn5_lan_kha', 'Lạn Kha', lan_kha)}
KH = {'1': ([('east', 620, 150, 340, 'ngang'), ('south', 540, 270, 225, 'xuống'), ('north', 540, 270, 430, 'lên')], 520)}; KH['1x'] = KH['1c'] = KH['1']
KH['1'] = ([('east', 760, 150, 390, 'ngang'), ('south', 560, 280, 270, 'xuống'), ('north', 560, 280, 570, 'lên')], 660)
KH['2x'] = ([('east', 800, 170, 390, 'ngang'), ('south', 560, 280, 230, 'xuống'), ('north', 560, 280, 550, 'lên')], 640)
KH['2y'] = ([('east', 860, 380, 540, 'ngang'), ('south', 700, 350, 470, 'xuống'), ('north', 700, 350, 560, 'lên')], 760)
KH['2'] = ([('east', 820, 270, 470, 'ngang'), ('south', 600, 300, 340, 'xuống'), ('north', 600, 300, 520, 'lên')], 720)
KH['3'] = ([('east', 1000, 240, 500, 'ngang'), ('south', 800, 430, 330, 'xuống'), ('north', 800, 370, 650, 'lên')], 760)
KH['4'] = ([('east', 840, 450, 580, 'ngang'), ('south', 640, 320, 580, 'xuống'), ('north', 640, 320, 580, 'lên')], 830)
KH['5'] = ([('east', 800, 410, 440, 'ngang'), ('south', 700, 350, 440, 'xuống'), ('north', 700, 350, 440, 'lên')], 700)
DUOI = {'5': 1.32 + .75, '4': .43 + .8, '3': .36 + .75, '1': .35 + .3, '1c': .5, '1x': .5, '2': .36, '2y': .3, '2x': .35 + .4}      # chiêu 2: cộng các lần khựng hình


def nap(so):
    don = CHIEU[so][0]; B.clear(); _so[0] = don
    for h in HU:
        if so in '12345' or so in ('2x', '2y'): f = doc(f'{G}{don}/lan30/{h}/*.png'); gg, s0, _ = {'1': _gios, '2': _gio2c, '2y': _gio2b, '2x': _gio2, '3': _gio3, '4': _gio4, '5': _gio5}[so](h); assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, s0); continue
        f = doc(f'{G}{don}/lan30/{h}/*.png'); gg, s0, _ = _moc(h); assert len(gg) == len(f), (h, len(gg), len(f)); B[h] = (f, gg, s0)
    return int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)


def khung(a):
    so, k = a; _, ten, ve = CHIEU[so]; O, cao = KH[so]
    if not B: nap(so)
    W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
    for h, rg, X, Y, chu in O:
        P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P
        W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (rìu nam), {chu}', font=F, fill='white'); ox += rg
    return W.convert('RGB')


def khung_gif(a): return khung(a).quantize(230, dither=0)


def luu(a): P, f, ms = a; P[0].save(f, save_all=True, append_images=P[1:], duration=ms, loop=0)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = sys.argv[1]; n = nap(so); I = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 3 else range(n); print(n, n * DT)
    with ProcessPoolExecutor(9) as ex: A = list(ex.map(khung if len(sys.argv) > 3 else khung_gif, [(so, min(k, n - 1)) for k in I], chunksize=1))
    if len(sys.argv) > 3:
        r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(A): V.paste(a.resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(luu, [(A, f'gen_ai/tong_hop/riu_nam_chieu{so}{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
