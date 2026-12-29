"""Ảnh động chiêu rìu nữ (Kiều Mãn, Thổ). python tools/gif_chieu_riu_nu.py 1 [khung,khung,... ảnh soi]
Thân người tay không do pixminimax múa liền 40 khung (tools/chieu_riu_nu.py mua), rìu thật (tay/riu_ngang4.png) xoay liền mạch theo bảng BAI; hiệu ứng: gen_ai/ket_qua/tho/mua_riu/ (PixelLab), ở đây chỉ co giãn, uốn, đặt chỗ, mờ dần.
1. Múa Rìu (user 23/12: "múa rìu đẳng cấp mượt mà, nhanh gọn đẹp, nhưng không quá ngắn"): một mạch không dừng: vòng mở gạt đao đối thủ, vòng xoáy hai tay, hạ thấp quét chân, đảo chiều bật lên xoay trên không hất người ta bay, bổ chốt đáp chùng gối; đúng lúc bổ trâu vàng lao qua."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d as gf
import gif_chieu_riu_nam as rn
from gif_chieu_riu_nam import dan, giua, co, em, nam, F, DT, NG, SA, C, KVR, _bong, _nhuom, _tan, _khung_dt, _dau
G = 'gen_ai/don_moi/tho_riu_nu/'; K = 'gen_ai/ket_qua/tho/mua_riu/'; ZR = .92; Z4 = 4; DAI_RIU = 91; GOC_X, GOC_Y = 68, 104; RUNG = [0]
M1, M2 = f'{G}kn1/m1/east_5/', f'{G}kn1/m2/east_6/'
# (nguồn, khung, giây, tay cầm (điểm trong khung), az hướng rìu trên mặt đất (0 phải, 90 về phía người xem, tăng = xuôi kim đồng hồ), el ngẩng, chỗ cầm tính từ chuôi, mặt lưỡi (1 xuôi, -1 ngược), chỉnh (x, y))
BAI = [(M1, 0, .05, (81, 80), 0, 52, 38, 1, (0, 0)), (M1, 2, .05, (82, 80), -45, 40, 34, 1, (0, 0)), (M1, 3, .05, (86, 78), -115, 18, 26, 1, (0, 0)), (M1, 4, .045, (91, 78), -90, 6, 18, 1, (-2, 0)),
       (M1, 5, .042, (98, 81), -8, 3, 14, 1, (-4, 0)), (M1, 6, .04, (86, 85), 48, 5, 12, 1, (-4, 0)), (M1, 7, .04, (60, 84), 100, 8, 12, 1, (-1, 0)), (M1, 8, .04, (44, 74), 145, 10, 12, 1, (2, 0)), (M1, 9, .04, (47, 73), 190, 12, 12, 1, (2, 0)), (M1, 10, .04, (56, 73), 236, 12, 12, 1, (2, 0)), (M1, 11, .04, (74, 72), 280, 8, 12, 1, (0, 0)), (M1, 12, .04, (86, 71), 328, 6, 12, 1, (0, 0)),
       (M2, 14, .038, (64, 78), 380, 10, 14, 1, (0, 0)), (M2, 15, .038, (59, 75), 430, 14, 14, 1, (0, 0)), (M2, 16, .038, (57, 75), 480, 18, 14, 1, (0, 0)), (M2, 17, .038, (62, 75), 530, 18, 14, 1, (0, 0)), (M2, 18, .038, (68, 76), 582, 14, 14, 1, (0, 0)), (M2, 19, .038, (77, 76), 632, 6, 14, 1, (0, 0)),
       (M1, 13, .042, (88, 77), 676, -2, 12, 1, (0, 0)), (M1, 14, .045, (91, 83), 712, -8, 12, 1, (-2, 0)), (M1, 15, .045, (93, 86), 748, -10, 12, 1, (-4, 0)), (M1, 16, .042, (70, 94), 800, -8, 12, 1, (2, -6)), (M1, 17, .042, (46, 89), 858, -6, 12, 1, (2, 0)), (M1, 18, .045, (45, 84), 905, 2, 12, .7, (4, 0)),
       (M1, 19, .05, (52, 80), 932, 16, 12, .3, (3, 0)), (M1, 20, .045, (50, 68), 905, 20, 12, -.6, (3, 0)), (M1, 21, .042, (52, 59), 850, 10, 12, -1, (2, 0)), (M1, 22, .042, (77, 59), 772, 4, 12, -1, (2, 0)), (M1, 23, .042, (80, 58), 694, 4, 12, -1, (2, 0)), (M1, 24, .042, (50, 61), 592, 4, 12, -1, (2, 0)), (M1, 25, .042, (50, 56), 500, 6, 12, -1, (2, 0)), (M1, 26, .045, (77, 60), 418, 26, 13, -.4, (2, 0)),
       (M1, 27, .05, (77, 59), 372, 84, 14, .6, (2, 0)), (M1, 28, .055, (77, 74), 360, 128, 14, 1, (0, 0)), (M1, 29, .035, (91, 84), 360, 48, 14, 1, (-2, 0)), (M1, 30, .035, (102, 86), 360, -13, 14, 1, (-4, 0)), (M1, 31, .06, (102, 86), 360, -15, 14, 1, (-4, 0)), (M1, 32, .06, (102, 86), 360, -15, 14, 1, (-4, 0)), (M1, 33, .06, (102, 86), 360, -15, 14, 1, (-4, 0)), (M1, 34, .06, (102, 86), 360, -14, 14, 1, (-4, 0)),
       (M1, 35, .05, (99, 86), 360, -4, 18, 1, (-3, 0)), (M1, 36, .05, (90, 84), 360, 22, 28, 1, (-2, 0)), (M1, 37, .05, (84, 81), 360, 44, 36, 1, (0, 0)), (M1, 40, .35, (81, 80), 360, 52, 38, 1, (0, 0))]
S0 = np.r_[0, np.cumsum([b[2] for b in BAI])]
def gio(n, k, p=0.): i = next(i for i, b in enumerate(BAI) if b[0] == n and b[1] == k); return S0[i] + p * BAI[i][2]


T1, T2, T3, T4, TK = gio(M1, 5, .3), gio(M2, 14, 0), gio(M1, 14, .6), gio(M1, 22, .9), gio(M1, 30, .1); PA = [(T1, .06), (T2, .05), (T3, .055), (T4, .05), (TK, .17)]
DOI_C, BO = gio(M1, 19, .5), gio(M1, 28, .4)      # lúc rìu đổi chiều, lúc bắt đầu bổ
DI = PchipInterpolator([0, S0[3], T1, T2, gio(M1, 13), gio(M1, 17), gio(M1, 21), gio(M1, 27), TK, 99], [0, .1, .45, 1.35, 2.1, 2.6, 2.75, 3.15, 3.95, 3.95])      # cô đi tới (mét)
DOI = PchipInterpolator([0, T1 - .05, T1, T1 + .12, T2, T2 + .14, T3, T3 + .12, T4, T4 + .2, TK, TK + .5, 99], [5.3, 2.85, 2.8, 3.2, 3.4, 3.95, 4.35, 4.6, 4.85, 5.6, 6.0, 9.6, 9.8])      # đối thủ
CAO = PchipInterpolator([0, T3, T3 + .1, T4 - .06, T4, T4 + .14, TK, TK + .16, TK + .5, TK + .6, TK + .7, 99], [0, 0, 30, 26, 30, 92, 78, 128, 0, 14, 0, 0])      # đối thủ bay cao (điểm màn 2x)
_a = {}


def anh(p):
    if p not in _a: _a[p] = Image.open(p).convert('RGBA')
    return _a[p]


def nguoi_khung(i):      # khung người đã dọn vệt trắng AI vẽ thừa; ảnh gốc 128x128
    if ('n', i) in _a: return _a[('n', i)]
    n, k = BAI[i][:2]; a = np.array(anh(f'{n}{k:02d}.png'))
    if n == M1 and k == 7: a = np.roll(np.array(anh(f'{M1}20.png')), (8, 3), (0, 1))      # khung 7 bị vòng trắng đè lên người -> cùng dáng ở khung 20, hạ xuống đất
    if n == M1 and k in (6, 30, 31):
        c = a.astype(int); yy, xx = np.mgrid[:128, :128]; vung = (xx > 88) & (yy > 54) & (yy < 94) if k == 6 else (xx > 105) | (xx > 92) & (yy > 91) & (yy < 97)
        a[vung & (c[..., :3].min(-1) > 205), 3] = 0
        if k != 6: a[(xx > 107), 3] = 0
    from scipy import ndimage as nd
    L, m = nd.label(a[..., 3] > 0, np.ones((3, 3))); v = np.bincount(L.ravel(), minlength=m + 1); v[0] = 0; a[L != v.argmax()] = 0; _a[('n', i)] = Image.fromarray(a); return _a[('n', i)]


def _tan_trau(a, q):      # trâu tan như khói vàng: từ đuôi tới sừng, mép tan cong mượt
    if q <= 0: return a
    from gif_chieu_dao_nu import _muot
    n = _muot(); a = np.array(a); h, w = a.shape[:2]; n = np.tile(n, (h // n.shape[0] + 1, w // n.shape[1] + 1))[:h, :w]; g = np.linspace(0, 1, w)[None] * .55 + n * .45; a[g < q * 1.05, 3] = 0; k = (g < q * 1.05 + .07) & (a[..., 3] > 0); a[k, :3] = (a[k, :3] * .35 + np.array((255, 236, 170)) * .65).astype(np.uint8); return Image.fromarray(a)


def _bang():      # bảng 2 ms: tay (điểm so với chân), hướng, ngẩng, chỗ cầm, mặt lưỡi; nối trơn qua giữa từng khung
    if 'b' not in _a:
        ts = np.arange(0, S0[-1] + .5, .002); tm = (S0[:-1] + S0[1:]) / 2; tm[0] = 0; V = np.array([(b[3][0] - GOC_X + b[8][0], b[3][1] - GOC_Y + b[8][1], b[4], b[5], b[6], b[7]) for b in BAI], float); q = np.minimum(ts, tm[-1])
        tay = np.stack([gf(np.interp(q, tm, V[:, i]), 7, mode='nearest') for i in (0, 1)], -1); _a['b'] = (ts, tay, *[PchipInterpolator(tm, V[:, i])(q) for i in (2, 3, 4, 5)])
    return _a['b']


def _rieu(v):      # rìu ở giờ v: tay, chỗ cầm, hướng 3 chiều, hướng trên màn, hướng mặt lưỡi trên màn
    ts, tay, AZ, EL, GR, ML = _bang(); i = min(len(ts) - 1, max(0, int(round(v / .002)))); a, e = np.radians(AZ[i]), np.radians(EL[i]); d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    chieu = lambda d: np.array([d[0], d[1] * KVR - d[2] * C / NG]); return tay[i], GR[i], d, chieu(d), ML[i], EL[i], chieu(np.array([-np.sin(a), np.cos(a), 0]))


def lua(size, Q, sau, z, mo=1.):      # dải sợi đồng đỏ -> vàng -> trắng ngà uốn theo đường lưỡi rìu (đầu trắng ở lưỡi). Trả [lớp xa, lớp gần], nửa cỡ
    a = np.array(anh(K + 'dai.png')); Q = np.array(Q) / 2; s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; L = s_[-1]; o = [np.zeros((size[1] // 2, size[0] // 2, 4), np.uint8) for _ in (0, 1)]
    if L < 12: return None
    ss = np.arange(0, L, .35); X_, Y_ = np.interp(ss, s_, Q[:, 0]), np.interp(ss, s_, Q[:, 1]); xa = np.interp(ss, s_, np.array(sau, float)) > .5; tx, ty = gf(np.gradient(X_), 6), gf(np.gradient(Y_), 6); n = np.hypot(tx, ty) + 1e-6; nx, ny = -ty / n, tx / n
    u = ss / L; day_ = (.12 + .88 * u ** .8) * np.minimum(1, (1 - u) / .03 + .55); hh = a.shape[0] / 2 * z; cot = np.clip((u * a.shape[1]).astype(int), 0, a.shape[1] - 1)
    for w in np.arange(-1, 1, .7 / hh):
        px, py = np.round(X_ + nx * w * hh * day_).astype(int), np.round(Y_ + ny * w * hh * day_).astype(int); c = a[np.clip(int((w + 1) / 2 * a.shape[0]), 0, a.shape[0] - 1), cot]; k = (c[:, 3] > 120) & (px >= 0) & (px < o[0].shape[1]) & (py >= 0) & (py < o[0].shape[0])
        for x, mk in ((o[0], k & xa), (o[1], k & ~xa)): x[py[mk], px[mk]] = c[mk]
    for x in o: x[..., 3] = (x[..., 3] * mo).astype(np.uint8)
    return [Image.fromarray(x) for x in o]


def mua_riu(P, X, Y, t):
    RUNG[0] = 0; tau, dung = rn._warp(t, PA); that = lambda v: rn._that_gio(v, PA); vat, dat = [], []; i = min(len(BAI) - 1, int(np.searchsorted(S0, tau, 'right')) - 1); c = nguoi_khung(i); lx, ly = BAI[i][8]
    cho = lambda v: X + float(DI(v)) * NG; gx = cho(tau); wK = t - that(TK)
    def toi_man(v, q):      # điểm cách chuôi q (điểm ảnh) của cây rìu ở giờ v, trên màn
        tay, g, d, D, *_ = _rieu(v); return (cho(v) + 2 * tay[0] + 2 * D[0] * (q - g) * ZR, Y + 2 * tay[1] + 2 * D[1] * (q - g) * ZR), d[1]
    # 0. nền tối nhẹ lúc bổ chốt cho trâu và vệt rìu nổi lên
    k_ = em((tau - gio(M1, 26)) / .12) * (1 - em((wK - .35) / .3))
    if k_ > .01: P.alpha_composite(Image.new('RGBA', P.size, (22, 10, 20, int(120 * k_))))
    # 1. dải lụa đồng bám lưỡi rìu, dải mảnh bám chuôi
    for q_, dai_, z, mo in ((84, .2, 1.12, 1.), (62, .15, .5, .85), (3, .1, .3, .7)):
        vs = np.arange(max(S0[2] + .02, tau - dai_), tau + 1e-6, .003)
        if len(vs) < 5 or tau > gio(M1, 34) or (q_ < 9 and tau > gio(M1, 27)): continue
        tan_ = 1 - em((wK - .2) / .14)
        if tan_ <= .02: continue
        if wK > 0: vs = np.arange(TK - dai_ * tan_, TK + 1e-6, .003)
        for v0, v1 in ((0, DOI_C), (DOI_C, BO), (BO, 99)):
            u = vs[(vs >= v0) & (vs < v1)]
            if len(u) < 5 or wK > 0 and v0 != BO: continue
            A = [toi_man(v, q_) for v in u]; b_ = lua(P.size, [a[0] for a in A], [a[1] < -.1 for a in A], z * (1 if wK < 0 else .4 + .6 * tan_), mo)
            if b_: vat += [(Y - .6, lambda b=b_[0]: dan(P, b, 0, 0)), (Y + 1.6, lambda b=b_[1]: dan(P, b, 0, 0))]
    # 2. người
    dat.append(lambda: giua(P, _bong(c, .28), gx + 2 * (c.width / 2 - GOC_X) + 2 * lx, Y + 4))
    vat.append((Y, lambda: dan(P, c, gx - 2 * GOC_X + 2 * lx, Y - 2 * GOC_Y + 2 * ly)))
    # 3. rìu thật
    tay, g, d, D, ml, el, E = _rieu(tau); n = np.hypot(*D) + 1e-6; p = np.array([-D[1], D[0]]) / n; w = max(.62, abs(float(E @ p))) if abs(el) < 45 else 1.; w = np.sign(ml or 1) * max(.3, abs(ml)) * w; R = anh(G + 'tay/riu_ngang4.png'); MT = np.stack([D / n * max(n, .42) * ZR, p * w * ZR], -1) / Z4
    im, bx, by = nam(R, gx + 2 * tay[0], Y + 2 * tay[1], 0, 1, 1, (g * Z4, 77), M=MT); truoc = d[1] > -.1 or el > 60 and i < 5; vat.append((Y + (.8 if truoc else -.8), lambda: dan(P, im, bx, by)))
    if truoc:      # nắm tay nằm trên cán: đặt lại đúng mấy điểm nắm tay của khung lên trên rìu
        a = np.array(c); hx, hy = BAI[i][3]; yy, xx = np.mgrid[:128, :128]; a[(xx - hx) ** 2 + (yy - hy) ** 2 > 14, 3] = 0; h_ = Image.fromarray(a); vat.append((Y + .9, lambda: dan(P, h_, gx - 2 * GOC_X + 2 * lx, Y - 2 * GOC_Y + 2 * ly)))
    # 4. trâu vàng lao qua cùng nhát bổ chốt
    v = t - that(TK - .075)
    if 0 <= v < .74:
        f = min(8, int(v / .062)); b = anh(f'{K}trau/{f:02d}.png'); x_ = cho(TK) + NG * (-2. + 5.4 * (1 - (1 - min(1, v / .74)) ** 1.7)); z = .85 + .15 * em(v / .15); b = _tan_trau(_nhuom(co(b, z), (255, 226, 140), .16 + .5 * (1 - em(v / .14))), em((v - .34) / .38)); hien = em(v / .06) * .94
        vat.append((Y - 1.2, lambda: dan(P, b, x_ - b.width, Y + 22 - 2 * b.height, hien)))
    # 5. đối thủ (đao nam, là người chơi khác)
    ox = X + float(DOI(tau)) * NG; bay = float(CAO(tau)); don, k = None, 0
    if tau < T1 - .27: a, q = _khung_dt('chay', int(tau * 26), 'west')
    elif tau < T1: a, q = _khung_dt('j1', min(6, max(0, int(round(6 + (tau - T1) / .045)))), 'west')
    elif tau < T3: w_ = tau - (T2 if tau >= T2 else T1); a, q = _dau('trung2', rn.TRUNG[min(len(rn.TRUNG) - 1, int(w_ / .036))], 'west')
    elif tau < TK: a, q = _dau('nga2', (3 if tau < T3 + .06 else 4) if tau < T4 else 5 if tau < T4 + .08 else 6, 'west')
    else: a, q = _dau('nga2', 6 if tau < TK + .3 else 7 if tau < TK + .42 else 8 if tau < TK + .52 else 9, 'west')
    for th in (T1, T2, T3, T4, TK):
        w_ = t - that(th); lon = th == TK
        if 0 <= w_ < .07: a = _nhuom(a, (255, 244, 214), .75)
        if 0 <= w_ < .18: hx = X + float(DOI(th)) * NG - (26 if th == T1 else 8); hy = Y - 58 - float(CAO(th)) * (th != T3) + (40 if th == T3 else 0); tt = co(rn.hu('tia2' if lon else 'tia', 'tu_dien')[min(2, int(w_ * 17))], 1.9 if lon else 1.0); vat.append((Y + 3, lambda tt=tt, hx=hx, hy=hy, mo=1 - em((w_ - .1) / .08): giua(P, tt, hx, hy, mo))); RUNG[0] = max(RUNG[0], (18 if lon else 5) * np.exp(-w_ / .08))
    r_ = 3 * (-1) ** int(t * 40) if dung else 0; dat.append(lambda: giua(P, _bong(a, .26 - .12 * min(1, bay / 80)), ox, Y + 5)); vat.append((Y + .3, lambda: dan(P, a, ox + r_ - 2 * q[0], Y + 3 - bay - 2 * q[1])))
    for x in dat: x()
    for _, x in sorted(vat, key=lambda z: z[0]): x()
    if 0 <= wK < .1: P.alpha_composite(Image.new('RGBA', P.size, (255, 240, 205, int(130 * np.exp(-wK / .035)))))


RONG, CAO_ = 900, 420; HET = S0[-1] + sum(p for _, p in PA)


def khung(k):
    W = Image.new('RGBA', (RONG, CAO_), (64, 78, 60, 255)); P = Image.new('RGBA', W.size); mua_riu(P, 170, 350, k * DT); r = RUNG[0]; P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r >= 1 else P
    W.alpha_composite(P); ImageDraw.Draw(W).text((12, 8), 'Múa Rìu (rìu nữ, chiêu 1), đấu 1 đối 1', font=F, fill='white'); return W.convert('RGB')


def khung_gif(k): return khung(k).quantize(230, dither=0)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    n = int(HET / DT); soi = len(sys.argv) > 3; I = [int(x) for x in sys.argv[2].split(',')] if soi else range(n); print(n, 'khung', round(HET, 2), 'giây; trúng đòn ở khung', [round(rn._that_gio(v, PA) / DT) for v in (T1, T2, T3, T4, TK)])
    with ProcessPoolExecutor(8) as ex: A = list(ex.map(khung if soi else khung_gif, [min(k, n - 1) for k in I]))
    if soi:
        cot = 3; w, h = RONG * 2 // 3, CAO_ * 2 // 3; V = Image.new('RGB', (cot * w, -(-len(I) // cot) * h))
        for j, a in enumerate(A): V.paste(a.resize((w, h), Image.LANCZOS), (j % cot * w, j // cot * h)); ImageDraw.Draw(V).text((j % cot * w + 6, j // cot * h + 26), str(I[j]), fill='yellow')
        V.save(sys.argv[3])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(A, f'gen_ai/tong_hop/riu_nu_chieu1{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
