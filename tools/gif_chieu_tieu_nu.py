"""Ảnh động chiêu phi tiêu nữ (Nhật Sa, Hỏa), 3 hướng + đấu 1 người, số đo theo máy quay thật. python tools/gif_chieu_tieu_nu.py 1 [soi khung,khung... ảnh soi]
Hiệu ứng từ gen_ai/ket_qua/hoa/<bộ>/ (PixelLab), phi tiêu = hình gốc tieu4_tran.png / tieu4_xoay.png, đeo lưng = tieu_<hướng>.png; ở đây chỉ co giãn, xoay, lật, đặt chỗ, che dần, mờ dần.
1. Lưu Ly Vũ (kn1_luu_ly, chốt phác 22/12): rút tiêu trên lưng, múa xoay ba vòng xuyên bầy, đường đi là dải cát nung; mỗi vòng quét một nhát, vệt chém trắng rực rồi nguội thành
   lưỡi thủy tinh hổ phách kẹp quanh con bị chém (gồng cứng, run); tung tiêu lên trời, co chân khoanh tay, giậm gót: vòng cát loang ra, tiêu rơi đúng về lưng,
   lưỡi gần cô vỡ trước, lần lượt ngược về đầu hàng, cả bầy khuỵu. Đấu 1 người: ba lưỡi kẹp quanh một người từ ba phía."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from gif_chieu_dao_nam import quai, _tan, _nh, doc, dan, giua, co, em, day, F, NG, SA, HG, CH
from gif_chieu_dao_nu import nguoi, nghieng, trang
import gif_chieu_dao_nu as gdu
from gif_chieu_tieu_nam import cho, hu, cham, C
nguoi('dung', 0); NGA_K = [0, 1, 2, 2] + list(range(7, len(gdu._ng['nga'])))
DT = .02; B = {}; RUNG = {}; _m = {}; HUONG = ('east', 'south', 'north'); GN = 'gen_ai/don_moi/hoa_tieu4/'
LUNG = {'east': (-17.5, -31.5), 'south': (0, -33.5), 'north': (0, -31)}      # tâm phi tiêu đeo lưng so với chân (điểm ảnh khung)


def tieu(k=0, lua=False):      # phi tiêu gốc, 16 khung xoay
    n = 'xoay' if lua else 'tran'
    if n not in _m: a = Image.open(f'chien_dau/tieu4_{n}.png').convert('RGBA'); _m[n] = [a.crop((i * 72, 0, i * 72 + 72, 72)) for i in range(16)]
    return _m[n][int(k) % 16]


def deo(hh):
    if ('deo', hh) not in _m: _m[('deo', hh)] = Image.open(f'{GN}tieu_{hh}.png').convert('RGBA')
    return _m[('deo', hh)]


def ts(hh, i):      # giờ ở khung (lẻ) i
    f, gg, s0 = B[hh]; i = min(max(i, 0), len(s0) - 1); k = int(i); return s0[k] + (i - k) * gg[min(k, len(gg) - 1)]


def kh(hh, t): f, gg, s0 = B[hh]; return max([i for i in range(len(gg)) if s0[i] <= t + 1e-6], default=0)


def quet(a, u, lat=False):      # vệt chém hiện dần theo góc quét (u 0..1), chỉ che bớt phần chưa quét tới
    if u >= 1: return a
    b = np.array(a); h, w = b.shape[:2]; y, x = np.mgrid[:h, :w]; g = (np.degrees(np.arctan2(y - h / 2, x - w / 2)) - 40) % 360; g = 360 - g if lat else g; b[..., 3] = (b[..., 3] * np.clip((40 + 340 * u - g) / 60, 0, 1)).astype(np.uint8); return Image.fromarray(b)


# ===== 1. Lưu Ly Vũ =====
# khung: 1-8 bước lên xoay, 9-17 xoay vòng một hạ tấn, 18-25 đứng lên vòng hai, 26-35 vòng ba rồi co chân khoanh tay, 36-47 giậm gót, đứng khoanh tay, 48-53 về thủ
TAY1 = {'east': [(10, -20), (26, -30), (20, -37), (-10, -36), (-14, -36), (-26, -30), (-19, -25), (-14, -21), (-26, -43), (-20, -39), (-29, -48), (0, -40), (22, -46), (27, -32), (22, -19), (22, -19), (22, -19),
                 (21, -27), (14, -31), (-6, -36), (-12, -34), (-20, -30), (-24, -24), (-14, -19), (-12, -18), (-26, -32), (-15, -42), (-28, -25), (-21, -40)],
        'south': [(22, -26), (25, -31), (22, -45), (0, -40), (24, -29), (23, -28), (24, -29), (24, -28), (-22, -37), (-34, -42), (29, -42), (14, -50), (27, -43), (25, -11), (-7, -6), (0, -8), (0, -8),
                  (9, -27), (21, -22), (16, -22), (-10, -30), (-17, -22), (-19, -20), (-18, -18), (-19, -19), (-15, -20), (-24, -44), (-20, -44), (-12, -44)],
        'north': [(-18, -22), (-28, -31), (-28, -38), (-28, -37), (-28, -32), (-26, -30), (-26, -28), (-26, -28), (18, -48), (27, -43), (-20, -38), (-34, -42), (33, -30), (31, -10), (25, -10), (21, -14), (18, -20),
                  (-28, -33), (-12, -34), (-17, -22), (8, -28), (21, -22), (20, -23), (18, -22), (18, -20), (10, -28), (26, -32), (-12, -30), (-24, -44)]}      # bàn tay cầm tiêu ở khung 1..29
KHUAT = {'east': {4, 12, 20, 27}, 'south': {4, 21}, 'north': {19, 21, 26, 28}}      # khung tay khuất sau người
CHEM = (14, 22, 28); TUNG = 29; GIAM = {'east': 39, 'south': 38, 'north': 38}
QUAI1 = [(1, 3.0, -.6), (0, 5.4, .55), (2, 7.8, -.5), (1, 4.2, 1.35), (0, 6.6, -1.4)]      # 0-2 mỗi con một lưỡi, 3-4 đứng sát bên, bị mảnh vỡ cắt
DUONG1 = [(0, 0., 0.), (2, .1, 0.), (14, 2.2, .35), (18, 4.0, .1), (22, 5.6, -.45), (28, 8.4, .3), (33, 9.7, .1)]      # (khung, xa, ngang)
DUONGD = [(0, 0., 0.), (2, .1, 0.), (14, 1.9, .3), (18, 2.7, 1.0), (22, 3.9, .8), (28, 4.7, -.2), (33, 5.7, 0.)]
GIAN = {'east': (1., 1.), 'dau': (1., 1.), 'south': (1.35, 1.5), 'north': (1.35, 1.5)}
KIEU = [(-.15, .72, .66, False, 28), (.15, .78, .7, True, 25), (0., .6, .68, False, 100)]      # lưỡi thủy tinh: lệch xa, cao, cỡ, lật, xoay (độ)
KIEUD = [(-.62, .72, .56, False, 20), (.62, .85, .56, True, 20), (0., .28, .6, False, 98)]
ZT = 1.


def ng1(h, t):      # chỗ cô: (xa, ngang), đường múa uốn mềm
    if ('ng', h) not in _m:
        hh = 'east' if h == 'dau' else h; kd, kl = GIAN[h]; D = DUONGD if h == 'dau' else DUONG1; T = [ts(hh, k) for k, _, _ in D]
        _m[('ng', h)] = (T[-1], PchipInterpolator(T, [q[1] * kd for q in D]), PchipInterpolator(T, [q[2] * kl for q in D]))
    e, d, l = _m[('ng', h)]; t = min(max(t, 0), e); return float(d(t)), float(l(t))


def luu_ly(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = kh(hh, t); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'luu_ly'); W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z); kd, kl = GIAN[h]
    TC = [ts(hh, k) for k in CHEM]; TG = ts(hh, GIAM[hh]); TB = [TG + .05 + .07 * (2 - j) for j in range(3)]; TT = ts(hh, TUNG)
    pn = ng1(h, t); hx, hy, hg = W(pn)
    if h == 'dau': dq = 2.75 + 4 * max(0, TC[0] - t) + .15 * em((t - TC[0]) / .1); Q = [(dq, 0.)]; VT = [Q[0]] * 3; KU = KIEUD
    else: Q = [(d * kd, l * kl) for _, d, l in QUAI1]; VT = Q[:3]; KU = KIEU
    # dải cát nung dọc đường múa: cắt từng lát của một hình, nằm trên đất; nguội dần, tan khi lưỡi thủy tinh vỡ
    Ca = H('cat'); n = 46; t0_, t1_ = ts(hh, 2), ts(hh, 33); me = em((t - TB[0] - .1) / .2)
    for i in range(n):
        ti = t0_ + (t1_ - t0_) * i / n; v = t - ti
        if v < 0 or me >= 1 or v > 1.1: continue
        x, _, y = W(ng1(h, ti)); x2, _, y2 = W(ng1(h, ti + (t1_ - t0_) / n)); d = np.hypot(x2 - x, y2 - y) / 2
        if d < .5: continue
        a = Ca[min(2, int(v * 5))]; bb = a.getbbox(); w_ = int(np.ceil(d)) + 3; s_ = (i * 17) % (a.width - w_ - 2); L = a.crop((s_, bb[3] - 11, s_ + w_, bb[3])).resize((w_, 5), Image.NEAREST)      # một vệt mảnh, xoay theo đường múa
        L = L.rotate(-np.degrees(np.arctan2(y2 - y, x2 - x)), resample=Image.NEAREST, expand=True); vat.append((min(y, y2) - 40, lambda L=L, x=(x + x2) / 2, y=(y + y2) / 2, v=v: giua(P, L, x, y, (1 - me) * (1 - em((v - .55) / .5)))))
    # lưỡi thủy tinh: vệt chém trắng rực quét ra -> nguội thành thủy tinh -> ánh sáng chạy dọc mép -> chớp trắng rồi vỡ
    Hi, La, Vo, No = H('hinh'), H('lap'), H('vo'), H('no')
    for j in range(3):
        v = t - TC[j]; w = t - TB[j]; dx, z, cz, lat, goc = KU[j]; x, ys, yg = W((VT[j][0] + dx, VT[j][1]), z)
        if v < 0: continue
        if w < 0:
            a = Hi[min(8, int(v * 28))] if v < .32 else La[(0, 1, 2, 3, 7, 0, 0, 0)[int((v - .32) * 14 + j * 3) % 8]]
            a = quet(a, (v + .02) / .09); a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a; a = a.rotate(-goc if lat else goc, resample=Image.NEAREST); a = trang(a, .85) if t > TG and w > -.05 else a
            vat.append((yg + 4, lambda a=a, x=x, ys=ys, cz=cz: giua(P, co(a, cz), x, ys)))
        else:
            k = int(w * 22)
            if k < 4: a = Vo[6 + k]; vat.append((yg + 4, lambda a=a, x=x, ys=ys, cz=cz, k=k: giua(P, co(a, cz * (1 + .12 * k)), x, ys)))
            K = (1, 2, 4, 5, 6, 7, 8); k = int(w * 20)
            if k < len(K): lon = .62 if j != 1 or h == 'dau' else .95; lon = .85 if h == 'dau' and j == 0 else lon; a = No[K[k]]; vat.append((yg + 5, lambda a=a, x=x, ys=ys, lon=lon, w=w: giua(P, co(a, lon * (.75 + .25 * em(w / .08))), x, ys, 1 - em((w - .25) / .1))))
            if w < .1: RUNG[h] = max(RUNG[h], 6 if j == 1 else 4)
        if 0 <= v < .06: RUNG[h] = max(RUNG[h], 3)
    # vòng cát bật ra dưới gót
    v = t - TG; Da = H('dam')
    if 0 <= v < .45:
        a = Da[min(4, int(v * 14))]; z = .3 + .75 * em(v / .4); mo = 1 - em((v - .15) / .28); vat.append((hg - 6, lambda a=a, z=z, mo=mo: giua(P, co(a, z), hx, hg, mo)))
        if v < .08: RUNG[h] = max(RUNG[h], 5)
    # phi tiêu gốc: đeo lưng -> trong tay (cháy, xoay) -> tung lên trời -> rơi về lưng đúng lúc giậm gót
    def lung(x, y, truoc): a = deo(hh); vat.append((hg + (1 if truoc else -1), lambda: giua(P, a, x + 2 * LUNG[hh][0], y + 2 * LUNG[hh][1])))
    if cur == 0 or t >= TG: lung(hx, hy, hh == 'north')
    elif t < TT:
        tx, ty = TAY1[hh][cur - 1]; a = tieu(t * 45, cur >= 9); vat.append((hg + (-1 if cur in KHUAT[hh] or abs(tx) < 16 else 2), lambda a=a: giua(P, co(a, ZT), hx + 2 * tx, hy + 2 * ty)))
    else:
        u = (t - TT) / (TG - TT); a0 = TAY1[hh][-1]; x0, y0 = hx + 2 * a0[0], hy + 2 * a0[1]; x1, y1 = hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1]
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 175 * 4 * u * (1 - u); a = tieu(t * 45, u < .6); vat.append((hg + (1 if hh == 'north' or u < .6 else -1), lambda a=a, x=x, y=y: giua(P, co(a, ZT), x, y)))
    # quái / đối thủ
    if h == 'dau':
        x, _, yg = W(Q[0])
        if t >= TB[0]: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - TB[0]) * 14))])
        elif t >= TC[0]: c, (fx, fy) = nguoi('trung', int(t * 25) % 2); x += 2 * (int(t * 40) % 2) - 1
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        c = trang(c, .5) if any(0 <= t - g < .04 for g in TC + TB) else c; vat.append((yg, lambda: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, ((loai, _, _), q) in enumerate(zip(QUAI1, Q)):
            x, _, y = W(q); lat = x > hx + 4 if hh == 'east' else j % 2 == 0; dx = 0; tb = TB[j] if j < 3 else TB[(0, 1)[j - 3]] + .08; tc = TC[j] if j < 3 else 9
            if t >= tb: v = t - tb; c = quai(loai, 5 + min(4, int(v * 15)), True); dx = 5 * np.sin(v * 60) * (v < .12); lat = lat if j > 2 else True
            elif t >= tc: c = quai(loai, int(t * 22) % 2, True); dx = 2 * (int(t * 40) % 2) - 1; lat = True      # bị lưỡi thủy tinh kẹp: gồng cứng, run
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = trang(c, .55) if 0 <= t - tc < .05 or 0 <= t - tb < .05 else c
            vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 2 * 64)))
    vat.append((hg, lambda: day(P, f[cur], hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 2. Lướt Cồn =====
# khung: 1-8 với tay rút tiêu, cúi đặt xuống cát; 9-16 bật lên đứng lướt; 17-45 lướt, nghiêng ôm cua hai lần; 46-53 đạp tiêu lộn ngược; 54-61 lộn vòng hai, đáp quỳ (chạm ở 59); 62-65 giữ quỳ; 66-73 đứng dậy
TAY2 = {'east': {3: (-25, -35), 4: (22, -9)}, 'south': {3: (-23, -35), 4: (4, 2)}, 'north': {3: (-20, -33), 4: (25, 7)}}      # bàn tay lúc rút tiêu / đưa xuống đất
DB = .7; LUOT0, DAP, LUOT1, KICK, DAT2, VE = 15, 5, 17, 46, 59, 69
DUONG2 = [(0, 0., 0.), (10, 0., 0.), (14, DB, 0.), (17, DB + .25, 0.), (24, 2.3, .55), (32, 3.9, -.45), (38, 5.0, .4), (45, 6.3, -.05), (46, 6.45, -.05), (50, 5.4, 0.), (54, 3.9, 0.), (59, 2.5, 0.)]
DUONG2D = [(0, 0., 0.), (10, 0., 0.), (14, DB, 0.), (17, DB + .25, 0.), (24, 1.9, .55), (32, 3.4, .95), (38, 4.7, .45), (45, 5.4, -.1), (46, 5.5, -.1), (50, 4.3, 0.), (54, 3.0, 0.), (59, 1.8, 0.)]
QUAI2 = [(1, 3.4, -.8), (0, 4.6, .8), (2, 5.7, -.75), (1, 7.4, .35), (0, 8.5, -.45)]
DCR = {'east': 7.6, 'south': 7.6, 'north': 7.6, 'dau': 4.6}      # chỗ ngọn cồn đổ ập (m)
ZC = .72      # cỡ ngọn cồn lúc cao nhất
ZL = 1.1      # m: lộn cao thêm ngoài cú bật có sẵn trong hình


def ng2(h, t):
    if ('ng2', h) not in _m:
        hh = 'east' if h == 'dau' else h; kd, kl = GIAN[h]; D = DUONG2D if h == 'dau' else DUONG2; T = [ts(hh, k) for k, _, _ in D]
        _m[('ng2', h)] = (T[-1], PchipInterpolator(T, [q[1] * kd for q in D]), PchipInterpolator(T, [q[2] * kl for q in D]))
    e, d, l = _m[('ng2', h)]; t = min(max(t, 0), e); return float(d(t)), float(l(t))


def van(k, lua=True):      # phi tiêu nằm trên cát: hình gốc, chỉ ép dọc theo góc nhìn
    a = tieu(k, lua); return a.resize((a.width, round(a.height * .42)), Image.NEAREST)


def hien(a, mo):
    if mo >= 1: return a
    b = a.copy(); b.putalpha(a.getchannel('A').point(lambda v: int(v * max(0, mo)))); return b


def luot_con(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = kh(hh, t); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'luot_con'); kd, kl = GIAN[h]
    W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z)
    TL, TK, TD, TV = ts(hh, LUOT1), ts(hh, KICK), ts(hh, DAT2), ts(hh, VE); TB = ts(hh, DAP)
    d_, l_ = ng2(h, t); u = (t - TK) / (TD - TK); z = ZL * np.sin(np.pi * u) if 0 < u < 1 else 0.
    tren = LUOT0 <= cur < KICK; hx, hy, hg = W((d_, l_), z); hy -= 6 if tren else 0
    # ngọn cồn cát cháy: dâng theo sau lưng cô, cuộn trên đầu; đạp tiêu thì nó lao tới, đổ ập, loang thành bụi cát rồi tan
    Dy, Do, Ta, Ph = H('cday'), H('cdo'), H('ctan'), H('toe'); _v = H('cvo'); Cc = [None] + H('cchay')[1:] + _v[1:5] + _v[3:0:-1]; dcr = DCR[h] * kd; TCR = TK + .25      # Cc: vòng 15 khung, mép trào đổ rồi dâng lại, rồi cả cồn phồng lên và xẹp (bỏ đoạn cuối cvo có vũng lửa)
    O0, O1 = {'east': (2.8, 1.3), 'dau': (2.8, 1.3), 'south': (2.2, 1.0), 'north': (-.9, -.2)}[h]; OFS = (O0 + O1) / 2      # cồn sau lưng cô bao xa: lúc mới dâng / lúc đạp tiêu (đuổi dần tới)
    if t >= TL:
        w = t - TL; nhun = 1 + .05 * np.sin(w * 11); goc = 0.
        if t < TK:      # dâng dần suốt lúc lướt, đuổi theo cô, nghiêng theo đường lượn, nhấp nhô
            uu = w / (TK - TL); dc = ng2(h, t)[0] - (O0 + (O1 - O0) * em(uu)) * kd
            a = Dy[min(8, int(w * 15))] if w < .55 else Cc[1 + int((w - .55) * 18) % 15]; zc = .3 + (ZC * 1.06 - .3) * em(uu * 1.4); mo = 1.; key = -300
            vl = (ng2(h, t + .02)[1] - ng2(h, t - .02)[1]) / .04; goc = (max(-7., min(7., 2.2 * vl)) if hh == 'east' else 0.) + 2.5 * np.sin(w * 7)
        elif t < TCR:      # đạp tiêu: cồn chúi về trước, lao tới chỗ đổ
            v = em((t - TK) / .25); dc0 = ng2(h, TK)[0] - O1 * kd; dc = dc0 + (dcr - dc0) * v; a = Cc[1 + int((w - .55) * 18) % 15]; zc = ZC * 1.06 * (1 + .08 * v); mo = 1.; key = -300 + 330 * v; goc = -9 * v
        else:
            v = t - TCR; dc = dcr; zc = ZC * 1.14; key = 60; mo = 1.; nhun = 1.
            if v < .45: a = Do[min(8, int(v * 20))]
            else: a = Ta[min(8, int((v - .45) * 15))]; a = _tan(a, em((v - .62) / .3)) if v > .62 else a
            if v < .1: RUNG[h] = max(RUNG[h], 7 if v < .05 else 4)
        if mo > 0 and a.getbbox():
            x, _, yg = W((dc, 0.)); a = co(a, zc * nhun, zc * (2 - nhun)); a = a.rotate(goc, Image.NEAREST, expand=True) if goc else a; lat = h == 'north'
            a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a
            vat.append((yg + key, lambda a=a, x=x, yg=yg: day(P, a, x, yg)))
            if t < TCR and w > .55:      # cát lửa văng khỏi mép cuộn (bộ cát tóe, lật chiều, thu nhỏ)
                b = a.getbbox(); lx = x - (b[0] + b[2]) + 2 * (b[0] + (.2 if lat else .8) * (b[2] - b[0])); ly = yg - 2 * b[3] + 2 * (b[1] + .16 * (b[3] - b[1]))
                s_ = co(Ph[1 + int(w * 18) % 8], .34 * zc / ZC); s_ = s_ if lat else s_.transpose(Image.FLIP_LEFT_RIGHT); bs = s_.getbbox()
                sx = lx - 2 * (bs[2] - 4) if lat else lx - 2 * (bs[0] + 4); sy = ly - 2 * bs[3] + 10
                vat.append((yg + key + 1, lambda s_=s_, sx=sx, sy=sy, w=w: dan(P, s_, sx, sy)))
    # cát cháy tóe sau tiêu lúc lướt
    if LUOT0 + 1 <= cur < KICK:
        w = t - ts(hh, LUOT0 + 1); a = H('toe')[1 + int(w * 18) % 8]; zt = .3 + .3 * em(w / .25); a = co(a, zt); b = a.getbbox()
        ax, ay = (b[2] - 14 * zt) * 2, b[3] * 2
        if hh == 'east': x0, y0 = hx - 50, hg + 4; vat.append((hg - 2, lambda a=a, x0=x0, y0=y0, ax=ax, ay=ay: dan(P, a, x0 - ax, y0 - ay)))
        elif hh == 'south': x0, y0 = hx + 40, hg - 6; vat.append((hg - 3, lambda a=a, x0=x0, y0=y0, ax=ax, ay=ay: dan(P, a, x0 - ax, y0 - ay, .9)))
        else: a = a.transpose(Image.FLIP_LEFT_RIGHT); x0, y0 = hx - 40, hg + 16; vat.append((hg - 3, lambda a=a, x0=x0, y0=y0, ay=ay, b=b, zt=zt: dan(P, a, x0 - (a.width - b[2] + 14 * zt) * 2 + a.width * 0, y0 - ay, .8)))
    # bụi cát: lúc đặt tiêu xuống, lúc đáp
    for tb_, zb in ((TB, .35), (TD, .6)):
        v = t - tb_
        if 0 <= v < .4: a = co(H('bui')[min(8, int(v * 22))], zb); bx, _, by = W(ng2(h, tb_)) if tb_ == TD else W((DB * kd, 0.)); vat.append((by + 2, lambda a=a, bx=bx, by=by, v=v: day(P, a, bx, by, 1 - em((v - .25) / .15))))
        if tb_ == TD and 0 <= v < .06: RUNG[h] = max(RUNG[h], 3)
    # phi tiêu gốc: lưng -> tay -> nằm trên cát -> dưới chân lúc lướt -> đạp đi, chui vào chân ngọn cồn -> bay ra từ chỗ cồn đổ, rơi về lưng
    def lung(x, y, truoc): a = deo(hh); vat.append((hg + (1 if truoc else -1), lambda: giua(P, a, x + 2 * LUNG[hh][0], y + 2 * LUNG[hh][1])))
    bx, _, by = W((DB * kd, 0.)); TR0 = TCR + .5
    if cur < 3 or t >= TV: lung(hx, hy, hh == 'north')
    elif cur < DAP: tx, ty = TAY2[hh][cur]; a = tieu(t * 30, cur == 4); vat.append((hg + (-1 if cur == 3 else 2), lambda a=a, tx=tx, ty=ty: giua(P, a, hx + 2 * tx, hy + 2 * ty)))
    elif cur < LUOT0: a = van(t * 40); vat.append((by - 1, lambda a=a: giua(P, a, bx, by - 3)))
    elif t < TK: a = van(t * 55); vat.append((hg - 1, lambda a=a: giua(P, a, hx, hg - 3)))
    elif t < TCR + .05:
        v = t - TK; dk = ng2(h, TK)[0] + 7 * v * kd; x, _, y = W((dk, ng2(h, TK)[1])); a = hien(van(t * 55), 1 - em((v - .15) / .12)); vat.append((y + 1, lambda a=a, x=x, y=y: giua(P, a, x, y - 3)))
    elif t >= TR0:
        u = min(1, (t - TR0) / (TV - TR0)); x0, y0, _ = W((dcr, 0.), 1.2); x1, y1 = hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1]
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 190 * 4 * u * (1 - u); a = tieu(t * 45, u < .7); vat.append((hg + 400, lambda a=a, x=x, y=y: giua(P, a, x, y)))
    # quái / đối thủ: tóe cát lúc cô lướt ngang -> choáng; ngọn cồn trùm qua hay đổ ập -> khuỵu rạp
    TT = np.linspace(TL, TK, 60); DD_ = [ng2(h, x)[0] for x in TT]
    def qua(d):      # lúc cô lướt ngang qua chỗ d
        i = np.searchsorted(DD_, d); return TT[min(i, 59)] if i < 60 else 9
    def trum(d):      # lúc ngọn cồn trùm tới
        dc0 = d + OFS * kd
        if dc0 <= DD_[-1]: return qua(dc0) + .05
        return TCR + .04 * max(0, d - dcr + 1.5) + .02
    if h == 'dau':
        dq = 4.3; x, _, yg = W((dq, 0.)); ta, tb = qua(dq), trum(dq)
        if t >= tb: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tb) * 14))])
        elif t >= ta: c, (fx, fy) = nguoi('trung', int(t * 25) % 2); x += 3 * np.sin(t * 90) * (t - ta < .3)
        else: c, (fx, fy) = nguoi('chay', int(t * 12))
        c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; vat.append((yg, lambda: dan(P, c, x - 2 * fx, yg - 2 * fy)))
    else:
        for j, (loai, d, l) in enumerate(QUAI2):
            x, _, y = W((d * kd, l * kl)); ta, tb = qua(d * kd), trum(d * kd); lat = x > hx + 4 if hh == 'east' else j % 2 == 0; dx = 0
            if t >= tb: v = t - tb; c = quai(loai, 5 + min(4, int(v * 14)), True); dx = 4 * np.sin(v * 70) * (v < .15); lat = True
            elif t >= ta and abs(l * kl - ng2(h, ta)[1]) < 1.8: v = t - ta; c = quai(loai, 2 + int(v * 9) % 3, True); dx = 4 * np.sin(v * 90) * (v < .3); lat = True
            else: c = quai(loai, int(t * 6 + j) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = c
            vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 2 * 64)))
    vat.append((hg + (500 if z > 0 else 0), lambda: day(P, f[cur], hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 2. Tứ Phương Tiếp Tiêu =====
# Cô chạy vòng quanh bầy (theo chiều kim đồng hồ nhìn từ trên), bốn lần ném xuyên bầy, mỗi lần chạy vòng sang chỗ tiêu đang xoáy chờ, bật lên bắt rồi xoay người ném tiếp ngay trên không.
# Các điểm trên vòng elip quanh bầy theo góc (độ): ném 180 -> 45, 45 -> -90, -90 -> -225, -225 -> -360 (vạch bốn đường cắt chéo), cuối cùng trượt gối bắt tiêu ở góc -360.
# Hướng người lấy theo hướng chạy / hướng ném trên màn hình (ngang, xuống, lên, ngang lật), khung ở gen_ai/don_moi/hoa_tieu4/kn2_tu_phuong/sach/ (tools/chieu_tieu_nu.py sach2).
TP = {'east': (3.8, 2.8), 'south': (3.8, 2.8), 'north': (3.8, 2.8), 'dau': (3.0, 1.0)}      # bán kính elip theo chiều tới, chiều ngang (m); tâm bầy ở cách chỗ đứng đúng bán kính chiều tới
GOC2 = [180, 45, -90, -225, -360]
DTF = {'a': .03, 'b': .026, 'c': .024, 'd': .042, 'e': .028, 'f': .026, 'g': .036, 'h': .045}      # giây mỗi khung từng đoạn
TCH = .42      # giây chạy mỗi chặng (chưa kể lúc bật lên)
ZB = .7       # m: bật cao thêm ngoài cú bật có sẵn trong hình
ZT = 1.25     # m: tiêu xoáy chờ ở độ cao này
QUAI4 = [(1, 1.9, .58), (0, 3.8, 1.16), (2, 5.7, .58), (0, 3.8, -1.85), (1, 3.1, -1.0)]      # (loại, tới, ngang) m, ở các chỗ bốn đường cắt nhau


def tp_nap():
    if 'tp' in _m: return _m['tp']
    S = {}
    for d in list(DTF) + ['the']:
        for hh in HUONG: S[(d, hh)] = doc(f'{GN}kn2_tu_phuong/sach/{d}/{hh}/*.png')
    # dòng thời gian: mỗi mục (đầu, cuối, đoạn, kiểu, chặng)
    L = []; t = 0.
    def them(d, kieu, j, n=None):
        nonlocal t; k = n or len(S[(d, 'east')]); L.append((t, t + k * DTF[d], d, kieu, j)); t += k * DTF[d]
    them('a', 'nem', 0); them('b', 'nem', 0)
    for j in range(4):
        t0 = t; them('c', 'chay', j); L.append((t, t0 + TCH, 'd', 'chay', j)); t = t0 + TCH
        if j < 3: them('e', 'bat', j); them('f', 'nem', j + 1)
        else: them('g', 'truot', j); L.append((t, t + .12, 'g', 'giu', j)); t += .12; them('h', 'dung', j)
    _m['tp'] = (S, L, t); return _m['tp']


def tp_moc(L):      # giờ thả tay ném (lần 0-3), giờ bắt (lần 1-4), giờ bắt đầu chạy từng chặng
    tha, bat, chay = [], [], []
    for t0, t1, d, kieu, j in L:
        if d == 'b': tha.append(t0 + 3 * DTF['b'])
        if d == 'f': tha.append(t0 + 3 * DTF['f'])
        if d == 'e': bat.append(t0 + 6 * DTF['e'])
        if d == 'g' and kieu == 'truot': bat.append(t0 + 5 * DTF['g'])
        if d == 'c': chay.append(t0)
    return tha, bat, chay


def tp_huong(h, dd, dl):      # vectơ (tới, ngang) -> (hướng khung, lật)
    wx, wy = {'east': (dd, dl), 'dau': (dd, dl), 'south': (dl, dd), 'north': (dl, -dd)}[h]
    if abs(wx) >= abs(wy) * .8: return 'east', wx < 0
    return ('south' if wy > 0 else 'north'), False


def tu_phuong(P, h, X, Y, t):
    S, L, TE = tp_nap(); tha, bat, chay = tp_moc(L); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'tu_phuong'); kd, kl = GIAN[h]
    R, Rl = TP[h]; DC = R
    pt = lambda g: (DC + R * np.cos(np.radians(g)), Rl * np.sin(np.radians(g)))
    W = lambda q, z=0.: cho(h, X, Y, q[0] * kd, q[1] * kl, z)
    # chỗ đứng theo giờ
    def vi_tri(t):
        for t0, t1, d, kieu, j in L:
            if t0 - 1e-9 <= t < t1 or (t1 == TE and t >= TE): break
        g0 = GOC2[min(j, 4)]; 
        if kieu == 'nem' and d in ('a', 'b'): return pt(180), 0., d, t0, (pt(GOC2[1])[0] - pt(180)[0], pt(GOC2[1])[1] - pt(180)[1]), 0
        tc = chay[j] if j < len(chay) else t0; tb = bat[j] if j < len(bat) else TE; ga, gb = GOC2[j], GOC2[j + 1]
        if kieu == 'chay' or kieu == 'bat' or kieu == 'truot':
            u = min(1, max(0, (t - tc) / (tb - tc))); u = u * u * (3 - 2 * u) * .25 + u * .75; g = ga + (gb - ga) * u
            q = pt(g); e = 1.
            dq = (-R * np.sin(np.radians(g)) * np.sign(gb - ga), Rl * np.cos(np.radians(g)) * np.sign(gb - ga))
            q = (DC + (R + .35 * np.sin(np.pi * u)) * np.cos(np.radians(g)), (Rl + .35 * np.sin(np.pi * u)) * np.sin(np.radians(g)))      # chạy hơi phình ra ngoài bầy
            z = 0.
            if kieu == 'bat': v = (t - t0) / (t1 - t0); z = ZB * np.sin(np.pi * .5 * v)
            return q, z, d, t0, dq, j
        if kieu == 'nem':      # xoay người ném trên không rồi đáp (đoạn f)
            q = pt(ga); v = (t - t0) / (t1 - t0); z = ZB * np.cos(np.pi * .5 * v); nx = pt(GOC2[j + 1]) if j + 1 <= 4 else q
            return q, z, d, t0, (nx[0] - q[0], nx[1] - q[1]), j
        q = pt(GOC2[4]); return q, 0., d, t0, (0., -1.) if kieu == 'giu' else (DC - q[0], -q[1]), j      # giữ dáng trượt rồi đứng dậy quay về phía bầy
    q, z, d, t0, dq, j = vi_tri(t); hh, lat = tp_huong(h, *dq)
    if d in ('g', 'h') or (d == 'g'): pass
    fr = S[(d, hh)]; k = min(len(fr) - 1, int((t - t0) / DTF[d])) if d != 'd' else int((t - t0) / DTF[d]) % len(fr)
    if d == 'h' and k == len(fr) - 1: fr = S[('the', hh)]; k = 0
    a = fr[k].transpose(Image.FLIP_LEFT_RIGHT) if lat else fr[k]
    hx, hy, hg = W(q, z)
    b = a.getbbox() or (88, 100, 89, 131)
    def tay_tren(): return hx + 2 * ((b[0] + b[2]) / 2 - CH[0]) * .3 + 2 * (np.argmax(np.array(a)[b[1], :, 3] > 0) - CH[0]) * .7, hy + 2 * (b[1] - CH[1]) + 6
    # ảnh tàn lúc chạy
    if d in ('c', 'd'):
        for lui, mo in ((.035, .32), (.07, .16)):
            q2, z2, d2, t02, dq2, j2 = vi_tri(max(0, t - lui)); h2, l2 = tp_huong(h, *dq2)
            if d2 in ('c', 'd'):
                f2 = S[(d2, h2)]; k2 = min(len(f2) - 1, int((t - lui - t02) / DTF[d2])) if d2 != 'd' else int((t - lui - t02) / DTF[d2]) % len(f2); a2 = f2[k2].transpose(Image.FLIP_LEFT_RIGHT) if l2 else f2[k2]
                x2, y2, g2 = W(q2, z2); vat.append((g2 - .5, lambda a2=a2, x2=x2, y2=y2, mo=mo: day(P, a2, x2, y2, mo, (CH[0], 0, CH[0], CH[1]))))
    # bụi chân: mỗi bước chạy, lúc đáp, lúc trượt
    for tb_ in [x for x in np.arange(0, TE, .11) if any(t0_ <= x < t1_ and d_ in ('c', 'd') for t0_, t1_, d_, _, _ in L)] + [x - .0 for x in tha[1:]] + [bat[-1] - .1]:
        v = t - tb_
        if 0 <= v < .36: qb = vi_tri(tb_)[0]; bx, _, by = W(qb); ab = co(hu('bui', 'luot_con')[min(8, int(v * 24))], .3); ab = _tan(ab, em((v - .16) / .2)); vat.append((by + 1, lambda ab=ab, bx=bx, by=by: day(P, ab, bx, by)))
    # phi tiêu: lưng -> tay sau -> bay -> xoáy chờ -> tay (bắt) -> bay ... -> tay -> lưng
    TB = 1.2; QUA = .3      # giờ tiêu bay hết đường
    def lung_tieu(): 
        a_ = deo(hh); a_ = a_.transpose(Image.FLIP_LEFT_RIGHT) if lat else a_; lx = LUNG[hh][0] * (-1 if lat else 1); vat.append((hg + (1 if hh == 'north' else -1), lambda: giua(P, a_, hx + 2 * lx, hy + 2 * LUNG[hh][1])))
    duong = []      # (giờ thả, điểm đầu màn hình, điểm cuối, đường trên mặt đất)
    for i in range(4):
        qa = vi_tri(tha[i])[0]; za = vi_tri(tha[i])[1]; qb = pt(GOC2[i + 1]); n_ = np.hypot(qb[0] - qa[0], qb[1] - qa[1])
        qa = (qa[0] + .7 * (qb[0] - qa[0]) / n_, qa[1] + .7 * (qb[1] - qa[1]) / n_); pa = W(qa, za + 1.1); pb = W(qb, ZT)      # tiêu rời tay ở trước người, không che cô
        duong.append((tha[i], pa, pb, qa, qb))
    tk = None
    if t < tha[0]:
        if d == 'a' and k < 3: lung_tieu()
        else: x_ = hx + 2 * (b[0] - CH[0] if not lat else b[2] - CH[0]) + (-24 if not lat else 24) * (hh != 'south'); y_ = hy + 2 * (b[1] - CH[1]) + 30; tk = (x_, y_, hg - 2, t * 40, False)      # tay vung ra sau: tiêu nằm sau người
    elif t >= bat[-1] and (d == 'h' and k >= 3): lung_tieu()
    else:
        i = max(x for x in range(4) if tha[x] <= t)
        bi = bat[i] if i < len(bat) else 9
        if t >= bi:      # đang cầm sau khi bắt
            x_, y_ = tay_tren(); tk = (x_, y_, hg + 2, t * 40, True)
        else:
            t0_, pa, pb, qa, qb = duong[i]; u = min(1, (t - t0_) / QUA); u = 1 - (1 - u) ** 2.2
            x_, y_ = pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u
            if u >= 1: y_ += 5 * np.sin((t - t0_) * 18)
            w_ = (t - (bi - .12)) / .12      # 0,12 giây trước khi bắt: tiêu lượn lên đúng bàn tay cô đang với
            if 0 < w_ < 1: tx_, ty_ = tay_tren(); w_ = w_ * w_ * (3 - 2 * w_); x_, y_ = x_ + (tx_ - x_) * w_, y_ + (ty_ - y_) * w_
            gy = W((qa[0] + (qb[0] - qa[0]) * u, qa[1] + (qb[1] - qa[1]) * u))[2]; tk = (x_, y_, gy + 30, t * 60, True)
    if tk: a_ = tieu(tk[3], tk[4]); vat.append((tk[2], lambda a_=a_, tk=tk: giua(P, a_, tk[0], tk[1])))
    # chớp lúc bắt tiêu
    for tb_ in bat:
        v = t - tb_
        if 0 <= v < .3: x_, y_ = tay_tren() if abs(v) < .02 else _m.get(('chop', h, tb_), tay_tren()); _m[('chop', h, tb_)] = (x_, y_); ab = co(H('bat')[min(8, 1 + int(v * 30))], .32); vat.append((hg + 3, lambda ab=ab, x_=x_, y_=y_: giua(P, ab, x_, y_)))
    # bốn vệt cát lửa: dài ra theo tiêu, rồi cháy tại chỗ, cuối chiêu rã thành hạt
    TAN = bat[-1] + .2
    for i, (t0_, pa, pb, qa, qb) in enumerate(duong):
        if t < t0_: continue
        u = min(1, (t - t0_) / QUA); u = 1 - (1 - u) ** 2.2; L_ = np.hypot(pb[0] - pa[0], pb[1] - pa[1]) * u
        if L_ < 12: continue
        v = t - TAN
        if v < 0: a_ = H('vsong')[1 + int((t - t0_) * 16 + i * 3) % 8]
        else: a_ = H('vtan')[min(4, 1 + int(v * 14))]; a_ = _tan(a_, em(v / .45))
        if v > .5: continue
        a_ = a_.crop(a_.getbbox()); a_ = a_.resize((max(2, int(L_ / 2)), max(3, int(a_.height * .4))), Image.NEAREST)
        a_ = a_.rotate(np.degrees(np.arctan2(-(pb[1] - pa[1]), pb[0] - pa[0])), Image.NEAREST, expand=True)
        ex, ey = pa[0] + (pb[0] - pa[0]) * u / 2, pa[1] + (pb[1] - pa[1]) * u / 2; gy = (W(qa)[2] + W(qb)[2]) / 2
        vat.append((gy - 5, lambda a_=a_, ex=ex, ey=ey: giua(P, a_, ex, ey)))
    # quái / đối thủ: trúng lần 1 choáng, lần 2 khuỵu rạp (đối thủ ngã); mỗi lần trúng một tia cắt tóe cát
    def lan_trung(qq):      # giờ các lần đường bay qua sát chỗ qq
        r = []
        for t0_, pa, pb, qa, qb in duong:
            vx, vy = qb[0] - qa[0], qb[1] - qa[1]; s = max(0, min(1, ((qq[0] - qa[0]) * vx + (qq[1] - qa[1]) * vy) / (vx * vx + vy * vy)))
            if np.hypot(qa[0] + vx * s - qq[0], qa[1] + vy * s - qq[1]) < (.95 if h == 'dau' else .75): r.append((t0_ + QUA * (1 - (1 - s) ** (1 / 2.2)), (vx, vy)))
        return r
    ds = [(None, DC, .35)] if h == 'dau' else QUAI4
    for jq, (loai, dd, ll) in enumerate(ds):
        qq = (dd, ll); x, _, y = W(qq); r = [x_ for x_ in lan_trung(qq) if x_[0] <= t]; n = len(r); dx = 0
        lat_q = hx > x      # quay mặt theo cô
        if n:
            v = t - r[-1][0]; dx = 5 * np.sin(v * 80) * (v < .25)
            if v < .32: ab = H('trung')[min(8, 1 + int(v * 28))]; ab = ab.transpose(Image.FLIP_LEFT_RIGHT) if (r[-1][1][0] < 0) ^ (jq % 2 == 1) else ab; vat.append((y + 2, lambda ab=ab, x=x, y=y: giua(P, co(ab, .8), x, y - 45)))
        if h == 'dau':
            if n >= 2: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - r[-1][0]) * 14))]); lat_q = r[-1][1][0] < 0
            elif n: c, (fx, fy) = nguoi('trung', int(t * 25) % 2); lat_q = r[-1][1][0] < 0
            else: c, (fx, fy) = nguoi('dung', 0); lat_q = not lat_q
            if lat_q: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
            vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy, dx=dx: dan(P, c, x - 2 * fx + dx, y - 2 * fy)))
            continue
        if n >= 2: c = quai(loai, 5 + min(4, int((t - r[1][0]) * 12)), True)
        elif n: c = quai(loai, 2 + int(t * 9 + jq) % 3, True); lat_q = r[-1][1][0] > 0
        else: c = quai(loai, int(t * 6 + jq) % 3)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat_q else c
        vat.append((y, lambda c=c, x=x, y=y, dx=dx: dan(P, c, x - 96 + dx, y - 2 * 64)))
    vat.append((hg + (300 if z > .15 else 0), lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 3. Ảo Ảnh Hoàng Sa =====
# đoạn: a tung tiêu lên trời; b c múa (thành ảo ảnh hiện, quái mê đi xếp hàng về phía thành); d e đi tới; f bật bắt tiêu rơi; g vung tay ra sau; h ném dọc lưng cả hàng; i khoanh tay nhìn thành sụp; j về thủ
SEG3 = 'abcdefghij'
DAI3 = {'east': [8, 8, 8, 8, 8, 8, 8, 8, 12, 8], 'south': [8, 8, 8, 8, 8, 8, 8, 8, 12, 8], 'north': [8, 8, 8, 4, 8, 8, 8, 5, 12, 8]}
TOT3 = [.28, .4, .48, .4, .44, .28, .28, .24, 1.0, .4]      # giây mỗi đoạn, mọi hướng như nhau
GIO3 = [x / 8 for x in TOT3]
DTH = {'east': 8.4, 'south': 9.0, 'north': 7.5, 'dau': 6.6}      # m: thành ảo ảnh
ZTH = {'east': 1.15, 'south': 1.0, 'north': 1.0, 'dau': 1.0}      # cỡ thành

DI3 = 1.6; BAT3 = 1.95; ZL3 = .5      # m: đi tới, chỗ bật bắt tiêu, bật cao thêm
QUAI3 = [(1, 3.3, -1.3), (0, 4.4, 1.25), (2, 5.5, -.7), (1, 6.4, 1.1), (0, 7.3, -1.05)]      # (loại, tới, ngang) lúc đầu
DOI3 = [(3.7, -1.2), (4.5, 1.1), (5.4, -.3), (6.1, 1.35), (6.7, -1.4)]      # chỗ rơi xuống khi thành sụp nhả ra (tới, ngang), co theo DTH
QUA3 = .3      # giây tiêu bay từ tay tới cổng thành


def nhip3(h):
    g = [.06]
    for d, n in zip(SEG3, DAI3[h]):
        if d == 'i': g += [.05] * 8 + [(TOT3[8] - .4) / (n - 8)] * (n - 8)      # khoanh tay xong thì đứng yên nhìn thành sụp
        else: g += [TOT3[SEG3.index(d)] / n] * n
    return g + [.5]


def moc3():      # giờ bắt đầu mỗi đoạn (giống nhau ở mọi hướng)
    g = nhip3('east'); T = {}; s = g[0]
    for d, n in zip(SEG3, DAI3['east']): T[d] = s; s += TOT3[SEG3.index(d)]
    T['het'] = s; return T


def ao_anh(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = kh(hh, t); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'ao_anh'); kd, kl = GIAN[h]
    W = lambda q, z=0.: cho(h, X, Y, q[0] * kd, q[1] * kl, z); T = moc3()
    TUNG = T['a'] + 5 * GIO3[0]; TBAT = T['f'] + 4 * GIO3[5]; TNEM = T['h'] + .08; TMO = T['b'] + .15; TCAM = TNEM + QUA3; TSUP = TCAM + .15; TVE = T['j'] + .05
    # chỗ cô
    u = em((t - T['d']) / (T['f'] - T['d'])); dq = DI3 * (u * .8 + .2 * u * u); zq = 0.
    if T['f'] <= t < T['g']: v = (t - T['f']) / (T['g'] - T['f']); dq = DI3 + (BAT3 - DI3) * v; zq = ZL3 * np.sin(np.pi * v)
    elif t >= T['g']: dq = BAT3
    hx, hy, hg = W((dq, 0.), zq); a = f[cur]; b = a.getbbox() or (88, 100, 89, 131)
    def tay_tren(): return hx + 2 * ((b[0] + b[2]) / 2 - CH[0]) * .3 + 2 * (np.argmax(np.array(a)[b[1], :, 3] > 0) - CH[0]) * .7, hy + 2 * (b[1] - CH[1]) + 6
    # thành ảo ảnh: to, rõ; mọc lên từ hơi nóng, rung rinh; bị chém thì sụp thành cát cháy, đống cát rã dần
    qt = (DTH[h], 0.); tx, _, ty = W(qt); zt = ZTH[h]; cao = 2 * 150 * zt      # chiều cao phần thành (điểm ảnh màn hình)
    tr_ = (tx, ty - cao * .55); gz = (cao * .28) / C      # tâm thành; cổng cao chừng ấy mét
    v = t - TMO
    if v >= 0:
        w = t - TSUP
        if w < 0: c = H('tsong')[1 + int(t * 11) % 8]; zy = .25 + .75 * em(v / .55); mo = .95 * em(v / .45)
        else: c = H('sup2')[min(8, 1 + int(w / .08))]; zy = 1.; mo = .95 + .05 * em(w / .3)
        if 0 <= t - TCAM < .05: c = trang(c, .6)
        r = t - TVE
        if r > 0: mo *= 1 - em((r - .25) / .3); c = _tan(c, em(r / .55))
        if mo > .01:
            c = co(c, zt, zt * zy); k_ = 20 * zt; vat.append((-999, lambda c=c, mo=mo, k_=k_: day(P, c, tx, ty + k_, mo)))
            n_ = co(H('nong')[1 + int(t * 12) % 8], zt * 1.1); vat.append((-998, lambda n_=n_, mo=mo: day(P, n_, tx, ty + 6, .5 * mo * (w < .2))))
    # vệt lửa sau tiêu: đầu sáng đúng ở tiêu, đuôi kéo ngược hướng bay
    def duoi(x, y, vx, vy, z, dai=9e9, k=900):
        n = np.hypot(vx, vy)
        if n < 1e-6: return
        a_ = H('vlua')[(1, 2, 3, 4, 5, 6, 8)[int(t * 30) % 7]]; a_ = a_.crop(a_.getbbox()); a_ = co(a_, z); w_ = a_.width
        if dai < 2 * w_: a_ = a_.crop((w_ - max(4, int(dai / 2)), 0, w_, a_.height)); w_ = a_.width
        g = np.degrees(np.arctan2(-vy, vx)); a_ = a_.rotate(g, Image.NEAREST, expand=True); ux, uy = vx / n, vy / n
        vat.append((k - 1, lambda a_=a_, cx=x - ux * (w_ - 14 * z), cy=y - uy * (w_ - 14 * z): giua(P, a_, cx, cy)))
    # phi tiêu: lưng -> tay -> vọt lên trời, lượn vòng trên thành như dệt ảo ảnh -> bổ nhào vào tay -> vung ra sau -> phóng thành sao lửa -> chém đôi thành -> rơi theo cát -> về lưng
    ox, oy = tr_[0], ty - cao * 1.05 - 40; RX, RY = 2 * 105 * zt, 2 * 22 * zt; WV = 2 * np.pi / 1.15; LEN = .45      # lượn chậm, êm
    def troi(t_):      # chỗ tiêu trên trời và góc trên vòng lượn
        p0 = _m.get(('tung', h), (hx, hy - 120)); g0 = np.pi
        if t_ < TUNG + LEN:
            u_ = max(0., (t_ - TUNG) / LEN); u_ = u_ * u_ * (3 - 2 * u_); e = (ox + RX * np.cos(g0), oy + RY * np.sin(g0))
            return p0[0] + (e[0] - p0[0]) * u_ - 40 * np.sin(np.pi * u_), p0[1] + (e[1] - p0[1]) * u_, g0
        g = g0 + WV * (t_ - TUNG - LEN); return ox + RX * np.cos(g), oy + RY * np.sin(g), g
    def bay_troi(t_):      # cả lúc lượn lẫn lúc sà xuống tay
        if t_ < T['f']: return troi(t_)
        e0 = troi(T['f']); u = min(1., (t_ - T['f']) / (TBAT - T['f'])); x1, y1 = tay_tren(); s_ = u * u * (3 - 2 * u)
        return e0[0] + (x1 - e0[0]) * s_ + 30 * np.sin(np.pi * u), e0[1] + (y1 - e0[1]) * s_, e0[2]
    def ve_troi(t_, mo, k, sang=0.):
        x_, y_, g = bay_troi(t_); z_ = .74 + .1 * np.sin(g) if t_ < T['f'] else .74 + .26 * min(1, (t_ - T['f']) / (TBAT - T['f']))
        a_ = co(tieu(t_ * 30, False), z_); a_ = trang(a_, sang) if sang else a_; vat.append((k, lambda a_=a_, x_=x_, y_=y_, mo=mo: giua(P, a_, x_, y_, mo)))
        return x_, y_, g
    def lung():
        a_ = deo(hh); vat.append((hg + (1 if hh == 'north' else -1), lambda: giua(P, a_, hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1])))
    tk = None
    if cur <= 2: lung()
    elif t < TUNG: x_, y_ = tay_tren(); tk = (x_, y_, hg + 2, t * 40, False, 1.); _m[('tung', h)] = (x_, y_)
    elif t < TBAT:      # vọt lên rồi lượn vòng êm trên thành: vệt ảnh mờ của chính chiếc tiêu, lóa nắng dịu khi lượn qua phía trước
        for n, m_ in ((3, .12), (2, .22), (1, .36)):      # vệt sáng: ảnh mờ ánh trắng vàng
            if t - n * .04 >= TUNG: ve_troi(t - n * .04, m_, 890 - n, .55)
        x_, y_, g = ve_troi(t, 1., 900)
        mo = float(np.clip((np.sin(g) - .35) / .5, 0, 1)) if TUNG + LEN <= t < T['f'] else 0.
        if mo > .02: l_ = co(H('loa')[1 + int(t * 9) % 8], .42); vat.append((901, lambda l_=l_, x_=x_, y_=y_, mo=mo: giua(P, l_, x_, y_, mo)))
    elif t < T['g'] + 3 * GIO3[6]: x_, y_ = tay_tren(); tk = (x_, y_, hg + 2, t * 40, True, 1.)
    elif t < TNEM: x_ = hx + 2 * (b[0] - CH[0]) - 24 * (hh != 'south'); y_ = hy + 2 * (b[1] - CH[1]) + 30; tk = (x_, y_, hg - 2, t * 40, True, 1.)
    qa = (BAT3 + .55, 0.); pa = W(qa, 1.0); pb = tr_
    if TNEM <= t < TCAM:
        u = 1 - (1 - (t - TNEM) / QUA3) ** 1.6; x_, y_ = pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u
        tk = (x_, y_, 900, t * 80, True, 1.15); duoi(x_, y_, pb[0] - pa[0], pb[1] - pa[1], .9, np.hypot(x_ - pa[0], y_ - pa[1]) + 30)
        if t - TNEM < .06: RUNG[h] = 3
    elif TCAM <= t < TSUP + .3: tk = (pb[0] + (np.sin((t - TCAM) * 70) * 4 if t - TCAM < .15 else 0), pb[1], 900, 3, True, 1.)
    elif TSUP + .3 <= t < TVE: u = em((t - TSUP - .3) / .3); tk = (pb[0], pb[1] + (ty - 8 - pb[1]) * u, ty + 60, 3, False, 1.)
    elif TVE <= t < T['het']:
        u = (t - TVE) / (T['het'] - TVE); x1, y1 = hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1]; x0, y0 = pb[0], ty - 8
        x_, y_ = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 220 * 4 * u * (1 - u); tk = (x_, y_, 900 if u < .85 else hg + 1, t * 60, False, 1.)
    elif t >= T['het']: lung()
    if tk: a_ = co(tieu(tk[3], tk[4]), tk[5]); vat.append((tk[2], lambda a_=a_, tk=tk: giua(P, a_, tk[0], tk[1])))
    # nhát chém lửa bổ đôi thành
    v = t - TCAM
    if 0 <= v < .55:
        k = int(v / .06); a_ = H('chem5')[1 + min(7, k)]; a_ = co(a_, 1.05 * zt * (.55 + .45 * em(v / .06))); mo = 1 - em((v - .38) / .17)      # bản chem (khung có đốm đen) bỏ
        vat.append((950, lambda a_=a_, mo=mo: giua(P, a_, tr_[0], tr_[1], mo)))
    if 0 <= v < .14: RUNG[h] = 7
    if 0 <= t - TSUP - .1 < .35: RUNG[h] = max(RUNG[h], 4)
    # quái / đối thủ: lóa mắt, giãy, bị hút vào cổng thành (nhỏ dần, mờ dần); thành sụp thì bị nhả văng ra, rơi xuống cát, khuỵu
    gq = (qt[0] - .1, 0.); r_ = DTH[h] / 8.4
    ds = [(None, 3.0, 0., 4.1, .3)] if h == 'dau' else [(l_, d0, l0, d1 * r_, l1) for (l_, d0, l0), (d1, l1) in zip(QUAI3, DOI3)]
    for jq, (loai, d0, l0, d1, l1) in enumerate(ds):
        th = TMO + .45 + .16 * jq; tk0 = th + .2; tk1 = tk0 + .38; tn = TSUP + .2 + .09 * jq; tn1 = tn + .4
        if tk1 <= t < tn: continue      # đang ở trong thành
        s = 1.; mo = 1.; z = 0.; dx = 0; q = (d0, l0); kieu = 'dung'
        if t < th: kieu = 'dung'
        elif t < tk0: kieu = 'giay'; dx = 3 * np.sin(t * 90); q = (d0 + .15 * (t - th) / .2, l0)
        elif t < tk1: u = ((t - tk0) / (tk1 - tk0)) ** 2; q = (d0 + .15 + (gq[0] - d0 - .15) * u, l0 + (gq[1] - l0) * u); z = gz * u; s = 1 - .75 * u; mo = 1 - em((u - .55) / .45); kieu = 'giay'
        elif t < tn1: u = (t - tn) / .4; q = (gq[0] + (d1 - gq[0]) * u, gq[1] + (l1 - gq[1]) * u); z = gz * (1 - u) + 1.1 * np.sin(np.pi * u); s = .3 + .7 * em(u / .4); kieu = 'bay'
        else: q = (d1, l1); kieu = 'nga'
        x, yz, y = W(q, z)
        def ve_q(x, yz, y, s, mo, dx, kieu, lui=0.):
            tt = t - lui
            if h == 'dau':
                if kieu == 'nga': c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((tt - tn1) * 14))])
                elif kieu in ('giay', 'bay'): c, (fx, fy) = nguoi('trung', int(tt * 25) % 2)
                else: c, (fx, fy) = nguoi('dung', 0)
                c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; c = co(c, s)
                vat.append((y, lambda c=c, fx=fx * s, fy=fy * s: dan(P, c, x - 2 * fx + dx, yz - 2 * fy, mo)))
                return
            if kieu == 'nga': c = quai(loai, 5 + min(4, int((tt - tn1) * 14)), True)
            elif kieu in ('giay', 'bay'): c = quai(loai, 2 + int(tt * 12 + jq) % 3, True)
            else: c = quai(loai, int(tt * 5 + jq) % 3)
            lat = (x < tx) if hh == 'east' else jq % 2 == 1
            if kieu == 'dung' and hh == 'east': lat = True
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = co(c, s)
            vat.append((y, lambda c=c: dan(P, c, x - 96 * s + dx, yz - 128 * s, mo)))
        ve_q(x, yz, y, s, mo, dx, kieu)
        if kieu == 'giay' and t >= tk0:      # ảnh tàn lúc bị hút
            for lui, m2 in ((.05, .35), (.1, .18)):
                u = max(0, (t - lui - tk0) / (tk1 - tk0)) ** 2; q2 = (d0 + .15 + (gq[0] - d0 - .15) * u, l0 + (gq[1] - l0) * u); x2, yz2, y2 = W(q2, gz * u)
                ve_q(x2, yz2, y2 - .5, 1 - .75 * u, m2 * (1 - em((u - .55) / .45)), 0, 'giay', lui)
        if th <= t < tk0 + .1 and kieu != 'dung' or (TMO + .1 <= t < th):      # mắt lóa ánh thành vàng
            l_ = co(H('loa')[1 + int(t * 14 + jq * 2) % 8], .16); hd = yz - (150 if h == 'dau' else 92) * s; vat.append((y + 1, lambda l_=l_, x=x, hd=hd: giua(P, l_, x + 6, hd, .9 * mo)))
        if t >= tn1 - .05:      # rơi xuống: bụi cát, cát cháy phủ chân
            v = t - tn1 + .05; r = t - TVE - .2; c2 = H('sup2')[min(8, 6 + int(v / .07))]; c2 = co(c2, .22 if h != 'dau' else .34); c2 = _tan(c2, em(r / .5)) if r > 0 else c2
            vat.append((y + 3, lambda c2=c2, x=x, y=y: day(P, c2, x, y + 8)))
            if v < .36: ab = co(hu('bui', 'luot_con')[min(8, int(v * 24))], .35); ab = _tan(ab, em((v - .16) / .2)); vat.append((y + 4, lambda ab=ab, x=x, y=y: day(P, ab, x, y + 4)))
    vat.append((hg + (300 if zq > .1 else 0), lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 4. Kính Nắng =====
# đoạn: a vung tay ra sau; b vút tiêu lên cao trước mặt; c đứng tấn giơ tay; d gồng giữ (cát bay lên thành kính, cột nắng giáng); e quét tay sang một bên (lướt theo); f quét về; g chạy tới; h bật đá; i đáp quỳ; j đứng dậy
SEG4 = 'abcdefghij'
TOT4 = [.24, .22, .3, .5, .55, .55, .28, .3, .32, .36]
DAI4 = {'east': [8, 5, 8, 8, 8, 8, 8, 8, 8, 8], 'south': [8, 5, 8, 8, 7, 6, 8, 8, 8, 8], 'north': [8, 6, 8, 8, 8, 8, 8, 8, 8, 8]}
DL4 = {'east': 4.8, 'south': 4.4, 'north': 4.4, 'dau': 3.2}      # m: kính ở trên chỗ này
ZK = 6.3      # m: độ cao tấm kính
ZKH = {'east': .72, 'south': .64, 'north': .64, 'dau': .62}      # cỡ kính
QUAI5 = [(1, 3.5, -.9), (0, 4.4, .7), (2, 5.2, -.35), (0, 5.9, 1.05), (1, 6.2, -1.25)]
VT4 = [(0, 0., 0.), ('c', 0., 0.), ('d', .1, .1), ('e', .35, 1.3), ('f', .75, -1.15), ('g', .75, -1.15), ('h', 3.4, -.25), ('i', 4.2, 0.), ('j', 4.5, .1)]      # chỗ cô ở đầu mỗi đoạn (tới, ngang)


def nhip4(h):
    g = [.06]
    for d, n in zip(SEG4, DAI4[h]): g += [TOT4[SEG4.index(d)] / n] * n
    return g + [.4]


def moc4():
    T = {}; s = .06
    for d, x in zip(SEG4, TOT4): T[d] = s; s += x
    T['het'] = s; return T


def kinh_nang(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = kh(hh, t); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'kinh_nang'); kd, kl = GIAN[h]
    W = lambda q, z=0.: cho(h, X, Y, q[0] * kd, q[1] * kl, z); T = moc4(); DL = DL4[h]; dau = h == 'dau'
    TNEM = T['b'] + .1; TDEN = TNEM + .32; TKINH = TDEN + .08; TCOT = TKINH + .42; TTAT = T['g'] + .08; TDA = T['h'] + 5 * TOT4[7] / 8; TVE = T['j']
    # chỗ cô: lướt theo tay quét, rồi chạy tới bật đá dưới kính
    def ngoi(t_):
        pts = [(T[k] if k else 0., d, l) for k, d, l in VT4] + [(T['het'], 4.5, .1)]
        if dau: pts = [(a, d * .62, l * .8) for a, d, l in pts]
        for (t0, d0, l0), (t1, d1, l1) in zip(pts, pts[1:]):
            if t_ < t1: u = max(0., (t_ - t0) / (t1 - t0)); u = u * u * (3 - 2 * u); return d0 + (d1 - d0) * u, l0 + (l1 - l0) * u
        return pts[-1][1], pts[-1][2]
    q = ngoi(t); zq = 0.
    if T['h'] <= t < T['i'] + .12: v = (t - T['h']) / (T['i'] + .12 - T['h']); zq = (ZK - 2.6) * np.sin(np.pi * v) ** .8      # bật cao, chân đá chạm kính
    hx, hy, hg = W(q, zq); a = f[cur]; b = a.getbbox() or (88, 100, 89, 131)
    def tay_tren(): return hx + 2 * ((b[0] + b[2]) / 2 - CH[0]) * .3 + 2 * (np.argmax(np.array(a)[b[1], :, 3] > 0) - CH[0]) * .7, hy + 2 * (b[1] - CH[1]) + 6
    # ảnh tàn lúc lướt và chạy
    if T['e'] <= t < T['i']:
        for lui, mo in ((.04, .3), (.08, .15)):
            q2 = ngoi(t - lui); k2 = kh(hh, t - lui); x2, y2, g2 = W(q2, zq); vat.append((g2 - .5, lambda a2=f[k2], x2=x2, y2=y2, mo=mo: day(P, a2, x2, y2, mo, (CH[0], 0, CH[0], CH[1]))))
    # tấm kính: cát bay lên tỏa vòng -> nung thành kính -> lấp lánh -> nứt khi bị đá -> mảnh bay
    kx, ky, kg = W((DL, 0.), ZK); zk = ZKH[h]
    v = t - TDEN
    if 0 <= v < TKINH + .5 - TDEN:      # dòng cát từ đất bay lên
        c = H('cat_bay')[1 + int(t * 14) % 8]; hc = (kg - ky) / 2 + 30; c = co(c, zk * .9, hc / c.height); mo = em(v / .15) * (1 - em((t - TKINH - .3) / .2))
        vat.append((kg - 2, lambda c=c, mo=mo: day(P, c, kx, kg + 4, mo)))
    if t >= TKINH and t < TDA + .6:
        w = t - TKINH
        if t >= TDA: c = H('kvo')[min(4, 1 + int((t - TDA) / .05))]; c = _tan(c, em((t - TDA - .15) / .3))
        elif w < .42: c = H('tao')[1 + min(7, int(w / .052))]
        else: c = H('ksong')[1 + int(t * 12) % 8]
        if t < TDA and 0 <= t - TCOT < .06: c = trang(c, .6)
        c = co(c, zk); vat.append((800, lambda c=c: giua(P, c, kx, ky + (24 * zk if t < TKINH + .42 else 0))))
    # cột nắng: từ tâm kính giáng xuống chỗ B, B đi theo tay cô
    def diem(t_):
        e0, e1, f1 = (DL - 1.7, -1.35), (DL + .5, 1.45), (DL + 1.6, -1.55)
        if dau: e0, e1, f1 = (DL - .9, .9), (DL + .2, -1.4), (DL + .4, 1.4)
        if t_ < T['e']: return e0
        if t_ < T['f']: u = (t_ - T['e']) / TOT4[4]; u = u * u * (3 - 2 * u); return e0[0] + (e1[0] - e0[0]) * u, e0[1] + (e1[1] - e0[1]) * u + (.3 * np.sin(np.pi * u) if not dau else 0)
        u = min(1., (t_ - T['f']) / TOT4[5]); u = u * u * (3 - 2 * u); return e1[0] + (f1[0] - e1[0]) * u, e1[1] + (f1[1] - e1[1]) * u
    bat = TCOT <= t < TTAT + .15
    if bat:
        bq = diem(t); bx, _, by = W(bq); mo = em((t - TCOT) / .05) * (1 - em((t - TTAT) / .15))
        c = H('cot')[1 + int(t * 16) % 8]; c = c.crop(c.getbbox()); L_ = np.hypot(bx - kx, by - ky); c = co(c, .55 + .25 * (t - TCOT < .1), L_ / 2 / c.height)
        c = c.rotate(np.degrees(np.arctan2(bx - kx, by - ky)), Image.NEAREST, expand=True); vat.append((by + 40, lambda c=c, mo=mo: giua(P, c, (kx + bx) / 2, (ky + by) / 2, mo)))
        m_ = co(H('cham')[1 + int(t * 14) % 8], .62); vat.append((by + 41, lambda m_=m_, mo=mo: day(P, m_, bx, by + 10, mo)))
        if t - TCOT < .1: RUNG[h] = 4
    # rãnh cát chảy thành thủy tinh vàng dọc đường cột nắng
    Ra = H('p_ranh_2_0') if False else None
    ra = _m.get('ranh_anh')
    if ra is None: ra = Image.open('gen_ai/ket_qua/hoa/kinh_nang/p_ranh_2_0.png').convert('RGBA'); ra = ra.crop(ra.getbbox()); _m['ranh_anh'] = ra
    n = 40; t0_, t1_ = T['e'] - .15, TTAT
    for i in range(n):
        ti = t0_ + (t1_ - t0_) * i / n; v = t - ti
        if v < 0 or ti < TCOT: continue
        mo = 1 - em((t - TVE - .1) / .35)
        if mo <= 0: continue
        x, _, y = W(diem(ti)); x2, _, y2 = W(diem(ti + (t1_ - t0_) / n)); d_ = np.hypot(x2 - x, y2 - y) / 2
        if d_ < .5: continue
        w_ = int(np.ceil(d_)) + 3; s_ = (i * 23) % (ra.width - w_ - 2); L = ra.crop((s_, 4, s_ + w_, ra.height - 4)).resize((w_, 12), Image.NEAREST)
        L = L.rotate(-np.degrees(np.arctan2(y2 - y, x2 - x)), resample=Image.NEAREST, expand=True); L = _tan(L, em((v - .5) / 1.2) * .5)
        vat.append((min(y, y2) - 40, lambda L=L, x=(x + x2) / 2, y=(y + y2) / 2, mo=mo: giua(P, L, x, y, mo)))
    # phi tiêu: lưng -> tay sau -> vút lên tâm kính, xoay lửa ở đó -> bị đá văng -> rơi về lưng lúc cô đứng dậy
    def lung():
        a_ = deo(hh); vat.append((hg + (1 if hh == 'north' else -1), lambda: giua(P, a_, hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1])))
    tk = None
    if cur <= 2 or t >= T['het'] - .02: lung()
    elif t < TNEM: x_ = hx + 2 * (b[0] - CH[0]) - 24 * (hh != 'south'); y_ = hy + 2 * (b[1] - CH[1]) + 30; tk = (x_, y_, hg - 2, t * 40, False, 1.)
    elif t < TDEN:
        u = (t - TNEM) / (TDEN - TNEM); p0 = _m.get(('tha', h), tay_tren()); u2 = 1 - (1 - u) ** 2
        if u < .1: _m[('tha', h)] = p0 = tay_tren()
        x_, y_ = p0[0] + (kx - p0[0]) * u2, p0[1] + (ky - p0[1]) * u2 - 40 * np.sin(np.pi * u); tk = (x_, y_, 900, t * 60, True, 1.)
        for n_, m_ in ((2, .15), (1, .3)):
            u3 = max(0, u - .12 * n_); u3 = 1 - (1 - u3) ** 2; vat.append((899, lambda a_=trang(tieu(t * 60, False), .5), x_=p0[0] + (kx - p0[0]) * u3, y_=p0[1] + (ky - p0[1]) * u3 - 40 * np.sin(np.pi * max(0, u - .12 * n_)), m_=m_: giua(P, a_, x_, y_, m_)))
    elif t < TDA: tk = (kx, ky, 801, t * (90 if t > TCOT else 50), t > TKINH, 1.)      # xoay ở tâm kính, cháy khi kính đã thành
    else:
        u = min(1., (t - TDA) / (T['het'] - .02 - TDA)); x1, y1 = hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1]
        x_, y_ = kx + (x1 - kx) * u, ky + (y1 - ky) * u - 260 * 4 * u * (1 - u); tk = (x_, y_, 900 if u < .9 else hg + 1, t * 50, False, 1.)
    if tk: a_ = co(tieu(tk[3], tk[4]), tk[5]); vat.append((tk[2], lambda a_=a_, tk=tk: giua(P, a_, tk[0], tk[1])))
    if 0 <= t - TDA < .1: RUNG[h] = 6
    if 0 <= t - TDA < .25: ab = co(hu('bat', 'tu_phuong')[min(8, 1 + int((t - TDA) * 30))], .6); vat.append((902, lambda ab=ab: giua(P, ab, kx, ky)))
    # mảnh kính nắng: bung ra rồi rơi, mỗi con quái một mảnh, thêm vài mảnh rơi lạc
    ds = [(None, 2.9, 0.)] if dau else QUAI5
    MANH = [(j, ds[j][1], ds[j][2]) for j in range(len(ds))] + ([] if dau else [(-1, DL - 2.2, .4), (-1, DL + 2.0, .3), (-1, DL - .5, -1.9), (-1, DL + .7, 1.9)])
    ROI = {}
    for i, (jq, dm, lm) in enumerate(MANH):
        t0 = TDA + .06 + .035 * i; t1 = t0 + .36; ROI[jq] = t1
        if t < t0 or t > t1 + .32: continue
        mx, my, mg = W((dm, lm))
        if t < t1:
            u = (t - t0) / (t1 - t0); gx = kx + (mx - kx) * u; gy = ky + (mg - ky) * u * u - 60 * np.sin(np.pi * u) * (1 - u)
            m_ = Image.open(f'gen_ai/ket_qua/hoa/kinh_nang/p_manh_{1 + i % 2}_0.png').convert('RGBA') if ('manh', i % 2) not in _m else _m[('manh', i % 2)]; _m[('manh', i % 2)] = m_
            g_ = np.degrees(np.arctan2(mx - kx, (mg - ky) * 2 * u + 1e-3)); m2 = m_.rotate(g_, Image.NEAREST, expand=True); vat.append((mg + 30, lambda m2=m2, gx=gx, gy=gy: giua(P, co(m2, .6), gx, gy)))
        else:
            v = t - t1; c = H('cham')[1 + min(7, int(v * 26))]; c = c.crop((0, int(c.height * .45), c.width, c.height)); c = co(c, .42);      # cắt khúc cột nắng sẵn trong hình
            c = _tan(c, em((v - .12) / .2)); vat.append((mg + 2, lambda c=c, mx=mx, mg=mg: day(P, c, mx, mg + 6)))
    # quái / đối thủ: bị cột nắng liếm qua thì nhảy dựng, bỏng trắng, đứng run bốc khói; mảnh kính rơi trúng thì khuỵu
    def lan_nang(qq):      # các giờ cột nắng đi qua sát qq
        r = []; trc = False
        for ti in np.arange(TCOT, TTAT, .01):
            dd = np.hypot(diem(ti)[0] - qq[0], diem(ti)[1] - qq[1]) < (.85 if dau else .7)
            if dd and not trc: r.append(ti)
            trc = dd
        return r
    for jq, (loai, d0, l0) in enumerate(ds):
        if dau:      # đối thủ chạy ngang tìm đường né, cột nắng đuổi theo
            l_ = l0 + (1.0 * np.sin(np.pi * em((t - TCOT) / (T['f'] - TCOT))) if t < T['f'] else 0) - (1.2 * np.sin(np.pi * em((t - T['f']) / TOT4[5])) if T['f'] <= t < T['g'] else 0)
            qq = (d0, l_)
        else: qq = (d0, l0)
        _m.setdefault(('nang', h, jq), lan_nang(qq) if not dau else [x for x in np.arange(TCOT, TTAT, .01) if np.hypot(diem(x)[0] - d0, diem(x)[1] - (l0 + (1.0 * np.sin(np.pi * em((x - TCOT) / (T['f'] - TCOT))) if x < T['f'] else 0) - (1.2 * np.sin(np.pi * em((x - T['f']) / TOT4[5])) if T['f'] <= x < T['g'] else 0))) < .85][:1])
        rn = [x for x in _m[('nang', h, jq)] if x <= t]; x, _, y = W(qq); dx = 0; nh = 0; tr = ROI.get(jq, 99)
        if dau:
            if t >= tr: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - tr) * 14))])
            elif rn and t - rn[-1] < .35: c, (fx, fy) = nguoi('trung', int(t * 25) % 2); nh = 26 * abs(np.sin((t - rn[-1]) * 18)) * (t - rn[-1] < .3)
            elif TCOT <= t < T['g']: c, (fx, fy) = nguoi('chay', int(t * 12))
            else: c, (fx, fy) = nguoi('dung', 0)
            c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; c = trang(c, .5) if rn and 0 <= t - rn[-1] < .08 else c
            vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy, nh=nh: dan(P, c, x - 2 * fx, y - 2 * fy - nh)))
        else:
            lat = x > hx + 4 if hh == 'east' else jq % 2 == 0
            if t >= tr: c = quai(loai, 5 + min(4, int((t - tr) * 14)), True)
            elif rn:
                v = t - rn[-1]; c = quai(loai, 2 + int(t * 12 + jq) % 3, True)
                if v < .32: nh = 30 * abs(np.sin(v * 19.6))      # nhảy dựng vì bỏng
                else: dx = 2 * (int(t * 30) % 2) - 1
            else: c = quai(loai, int(t * 6 + jq) % 3)
            c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = trang(c, .6) if rn and 0 <= t - rn[-1] < .07 else c
            vat.append((y, lambda c=c, x=x, y=y, dx=dx, nh=nh: dan(P, c, x - 96 + dx, y - 128 - nh)))
            if rn and t < tr:      # bốc khói
                k_ = int((t - rn[0]) * 12) % 8; s_ = co(hu('bui', 'luot_con')[k_], .22); vat.append((y + 1, lambda s_=s_, x=x, y=y: day(P, s_, x + 8, y - 70, .5)))
    vat.append((hg + (300 if zq > .1 else 0), lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 4 (mới). Kim Tiêu Vũ =====
# user chọn 22/12 (thay Kính Nắng), sửa lần 2: "mượt hơn, thiếu động tác, múa quanh nhảy múa giữa bầy quái". Cầm tiêu múa như múa dao, không ném, không nảy; len lỏi qua 5 con, mỗi con một nhát
# và một kiểu phản ứng: lướt tới (a), xoay chuyền tiêu qua đầu sượt con 1 (b), cắt ngược con 2 (c), bật nhảy xoay qua bầy (h), đáp quét gối con 3 (i), đứng lên xoay cắt con 4 (j),
# nhát dài con 5 (k) -> mọi vệt vàng đọng lại bừng sáng cùng lúc, cả năm con khuỵu; giơ tiêu khoe (f); về thủ (g). Đấu 1 người: cả năm nhát vào một người.
SEG4K = 'abchijkfg'
TOT4K = [.36, .42, .26, .36, .34, .38, .34, .34, .36]
DAI4K = {'east': [12] * 9, 'south': [12] * 9, 'north': [12] * 9}      # số khung mỗi đoạn sau khi bỏ khung hỏng (chieu_tieu_nu.py BO['kn4_kim_tieu'])
GIU4K = {'k': .36, 'f': .3}      # giữ khung cuối đoạn: bừng sáng, khoe tiêu
TAY4K = {'east': (2, -14), 'south': (3, -14), 'north': (2, -14)}      # khung tiêu ở trong tay (từ, tới tính từ cuối)
SUA4K = {'east': {4, 5, 42}, 'south': {}, 'north': {}}      # khung dò nhầm tay -> nội suy
# đường múa (tới, ngang) m ở cuối mỗi đoạn; nhảy cao ở đoạn h
VT4K = [('0', 0., 0.), ('a1', 1.55, .05), ('b1', 2.2, .1), ('c1', 2.35, .2), ('h1', 3.35, -.15), ('i1', 3.45, -.25), ('j1', 3.95, .2), ('k1', 4.35, 0.), ('het', 4.35, 0.)]
ZN4K = .95      # m: nhảy cao
# năm con: (loại, tới, ngang, giờ trúng (đoạn, lệch), vệt, lệch vệt (x, y), cỡ, xoay, lật, ép dọc)
QK4 = [(1, 2.35, -.85, ('b', .26), 'cung2', (-6, -6), .4, 20, False, 1.),
       (0, 2.95, .85, ('c', .1), 'cung', (-14, -4), .42, -10, True, .9),
       (2, 3.95, -.85, ('i', .2), 'cung', (-4, 24), .46, 0, False, .5),
       (1, 4.45, .8, ('j', .28), 'cung2', (8, -4), .4, -15, True, 1.),
       (0, 5.25, -.2, ('k', .2), 'dai', (-50, 0), .56, -8, False, 1.)]
GIAN4K = {'east': (1.45, 2.6), 'dau': (.8, 0.), 'south': (1.55, 2.1), 'north': (1.55, 2.1)}


def nhip4k(h):
    g = [.06]
    for d, n in zip(SEG4K, DAI4K[h]): g += [TOT4K[SEG4K.index(d)] / n] * n; g[-1] += GIU4K.get(d, 0)
    return g + [.4]


def moc4k():
    T = {}; s = .06
    for d, x in zip(SEG4K, TOT4K): T[d] = s; s += x + GIU4K.get(d, 0); T[d + '1'] = s - GIU4K.get(d, 0)
    T['het'] = s; return T


def tay4k(hh):      # bàn tay cầm tiêu ở mỗi khung (điểm ảnh khung, so với chân); khung dò hỏng thì nội suy hai bên
    if ('tay4k', hh) in _m: return _m[('tay4k', hh)]
    import json; L = json.load(open(f'{GN}kn4_kim_tieu/tay_do.json'))[hh]; L = [None if i in SUA4K[hh] else p for i, p in enumerate(L)]
    ok = [i for i, p in enumerate(L) if p]; X = np.interp(range(len(L)), ok, [L[i][0] for i in ok]); Y = np.interp(range(len(L)), ok, [L[i][1] for i in ok])
    _m[('tay4k', hh)] = list(zip(X, Y)); return _m[('tay4k', hh)]


def vet4k(ten, t, t0, du, ky):      # một nhát: vệt quét ra theo khung động (khung sáng ky), rồi đọng lại mờ vàng
    F_ = hu(ten, 'kim_tieu'); v = t - t0
    if v < 0: return None
    if v < du: return F_[ky[min(len(ky) - 1, int(v / du * len(ky)))]], 1.
    return kh6_vang(F_[ky[-1]], .35, (255, 196, 92)), .42


KY4K = {'cung': [0, 1, 2, 3, 4], 'cung2': [0, 2, 4, 6, 7], 'dai': [0, 1, 2]}


def kim_tieu(P, h, X, Y, t):
    hh = 'east' if h == 'dau' else h; f, gg, s0 = B[hh]; cur = kh(hh, t); RUNG[h] = 0; vat = []; dau = h == 'dau'; T = moc4k(); kd, kl = GIAN4K[h]
    W = lambda q, z=0.: cho(h, X, Y, q[0] * kd, q[1] * kl, z)
    if ('duong4k', h) not in _m:      # đường múa mềm liền một hơi qua mọi điểm
        tg = [0.] + [T[k] for k, _, _ in VT4K[1:]]; _m[('duong4k', h)] = (PchipInterpolator(tg, [d for _, d, _ in VT4K]), PchipInterpolator(tg, [l for _, _, l in VT4K]))
    def ngoi(t_): D, L_ = _m[('duong4k', h)]; t_ = min(max(t_, 0), T['het']); return float(D(t_)) * (.55 if dau else 1.), float(L_(t_))
    def cao(t_): u = (t_ - T['h'] - .06) / (TOT4K[3] - .02); return ZN4K * np.sin(np.pi * u) ** .9 if 0 < u < 1 else 0.
    q = ngoi(t); zq = cao(t); hx, hy, hg = W(q, zq); a = f[cur]; b = a.getbbox() or (80, 70, 96, 131)
    TH = [T[s] + dl for *_, (s, dl), _v, _o, _z, _g, _l, _e in QK4]; TF = T['k1'] + .06
    # ảnh tàn: lướt, nhảy, xoay
    if T['a'] + .08 <= t < T['b'] + .1 or T['h'] <= t < T['k1']:
        for lu, mo in ((.035, .3), (.07, .15)):
            k2 = kh(hh, t - lu); x2, y2, g2 = W(ngoi(t - lu), cao(t - lu)); vat.append((g2 - .5, lambda a2=f[k2], x2=x2, y2=y2, mo=mo: day(P, a2, x2, y2, mo, (CH[0], 0, CH[0], CH[1]))))
    # vòng vệt lúc xoay chuyền tiêu qua đầu: bám theo người, quét xong thì tan luôn
    v = t - T['b'] - .06
    if 0 <= v < .5:
        c = hu('tron', 'kim_tieu')[min(2, int(v / .26 * 3))]; c = _tan(c, em((v - .24) / .2)); c = co(c, .66, .52); vat.append((hg + 3, lambda c=c: giua(P, c, hx, hy - 84)))
    # năm con quái (đấu 1 người: một người nhận cả năm nhát)
    ds = [(1, 3.4, 0.) + tuple(QK4[0][3:])] if dau else QK4
    for j, (loai, d0, l0, _s, ten, (ox, oy), z, g_, lat_v, ep) in enumerate(QK4):
        th = TH[j]; jq = 0 if dau else j; dq, lq = ds[jq][1], ds[jq][2]
        lui = sum(.1 * em((t - x) / .1) for x in TH) if dau else .18 * em((t - th) / .1)
        ex, _, eg = W((dq + lui * (1 if dq > 0 else -1), lq)); ey = eg - 64
        # vệt của nhát này: quét ra, đọng lại mờ, bừng sáng cùng lúc ở TF rồi tan
        r = vet4k(ten, t, th - .06, .16, KY4K[ten])
        if r is not None:
            c, mo = r
            if t >= TF: w = t - TF; c = trang(hu(ten, 'kim_tieu')[KY4K[ten][-1]], .7 * (1 - em(w / .2))); mo = 1.; c = _tan(c, em((w - .12) / .42))
            if t < TF + .55:
                c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat_v else c; zz = z * (1.06 if 0 <= t - TF < .1 else 1.); c = co(c, zz, zz * ep); c = c.rotate(g_, Image.NEAREST, expand=True) if g_ else c
                vat.append((eg + 50, lambda c=c, x=ex + ox, y=ey + oy, mo=mo: giua(P, c, x, y, mo)))
        if 0 <= t - th < .2: c = co(hu('chop', 'kim_tieu')[min(4, int((t - th) / .04))], .36); vat.append((eg + 60, lambda c=c, x=ex + ox * .3, y=ey + oy * .5: giua(P, c, x, y)))
        if dau and j > 0: continue
        # phản ứng: mỗi con một kiểu (gồng run / bị đẩy loạng choạng / bị quét chân nảy lên / choáng / khựng), rồi khuỵu rạp cùng lúc khi vệt bừng sáng
        dx = 0; nh = 0; hit = [x for x in (TH if dau else [th]) if x <= t]
        if dau:
            if t >= TF: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int((t - TF) * 14))])
            elif hit and t - hit[-1] < .3: c, (fx, fy) = nguoi('trung', int(t * 25) % 2)
            else: c, (fx, fy) = nguoi('dung', 0)
            c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx; c = trang(c, .6) if any(0 <= t - x < .06 for x in TH + [TF]) else c
            vat.append((eg, lambda c=c, fx=fx, fy=fy, ex=ex, eg=eg: dan(P, c, ex - 2 * fx, eg - 2 * fy))); continue
        if t >= TF: c = quai(loai, 5 + min(4, int((t - TF - .02 * j) * 16)) if t - TF >= .02 * j else 4, True)
        elif hit:
            v = t - th
            if j == 0: c = quai(loai, int(t * 22) % 2, True); dx = 2 * (int(t * 40) % 2) - 1
            elif j == 1: c = quai(loai, 2 + int(t * 12) % 3, True); dx = 8 * np.sin(v * 40) * (v < .25)
            elif j == 2: c = quai(loai, 3, True); nh = 26 * abs(np.sin(v * 12)) * (v < .26)
            elif j == 3: c = quai(loai, 2 + int(t * 14) % 3, True)
            else: c = quai(loai, int(t * 22) % 2, True)
        else: c = quai(loai, int(t * 6 + j) % 3)
        lat = ex > hx + 4 if hh == 'east' else (ex > hx)
        c = c.transpose(Image.FLIP_LEFT_RIGHT) if lat else c; c = trang(c, .62) if 0 <= t - th < .06 or 0 <= t - TF < .06 else c
        vat.append((eg, lambda c=c, dx=dx, nh=nh, ex=ex, eg=eg: dan(P, c, ex - 96 + dx, eg - 128 - nh)))
    for x in TH + [TF]:
        if 0 <= t - x < .06: RUNG[h] = max(RUNG[h], 6 if x == TF else 3)
    # phi tiêu gốc: lưng -> rút ra (a) -> trong tay suốt bài múa -> cất về lưng (g)
    tay = tay4k(hh); r0, r1 = TAY4K[hh]; r1 = len(f) + r1; lx, ly = hx + 2 * LUNG[hh][0], hy + 2 * LUNG[hh][1]
    def tay_xy(k): p = tay[min(k, len(tay) - 1)]; return hx + 2 * p[0], hy + 2 * p[1]
    if cur < 1 or cur > r1 + 6: tk = (lx, ly, hg + (1 if hh == 'north' else -1))
    elif cur < r0: u = (t - ts(hh, 1)) / max(1e-3, ts(hh, r0) - ts(hh, 1)); p1 = tay_xy(r0); tk = (lx + (p1[0] - lx) * u, ly + (p1[1] - ly) * u - 30 * np.sin(np.pi * u), hg + 2)
    elif cur <= r1: p1 = tay_xy(cur); tk = (p1[0], p1[1], hg + 2)
    else: u = min(1., (t - ts(hh, r1)) / max(1e-3, ts(hh, r1 + 6) - ts(hh, r1))); p1 = tay_xy(r1); tk = (p1[0] + (lx - p1[0]) * u, p1[1] + (ly - p1[1]) * u - 30 * np.sin(np.pi * u), hg + 2)
    quay = 60 if T['a'] <= t < T['k1'] + .1 else 18
    vat.append((tk[2], lambda a_=tieu(t * quay, False), tk=tk: giua(P, a_, tk[0], tk[1])))
    if T['a'] + .06 <= t < T['b'] + .04:      # vòng sáng quanh tiêu xoay tít trên đầu ngón tay
        v_ = hu('vong', 'kim_tieu')[(0, 1, 2, 3, 8)[int(t * 30) % 5]]; vat.append((tk[2] + .5, lambda v_=co(v_, .42), tk=tk: giua(P, v_, tk[0], tk[1], .6)))
    vat.append((hg + (200 if zq > .2 else 0), lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 5. Vạn Thiên Kiếp Hỏa =====
# cô quỳ giữa vòng vây chạm tay xuống cát (a5): tường bão cát lửa dựng lên quanh cả bầy; bật dậy vung tay (c5), ném tiêu (b2): tiêu bay vòng trong cắt qua từng con;
# thần sư mặt trời xé tường bão lao ra, cô (c2, d2) và thần sư chạy trọn một vòng; cô bật về giữa bắt tiêu (e2), đáp khoanh tay (f5); thần sư nhảy về sau lưng cô chồm lên gầm,
# tường bão khép vào bầy: quái lún nửa người trong cát; bão rã thành hạt, thần sư tan thành tàn lửa; cô về thủ (g5).
RQ5 = {'east': 2.5, 'south': 2.5, 'north': 2.5, 'dau': 2.2}      # m: vòng quái, đường tiêu bay
RL5 = {'east': 3.5, 'south': 3.5, 'north': 3.5, 'dau': 3.2}     # m: đường cô chạy
RW5 = {'east': 4.5, 'south': 4.5, 'north': 4.5, 'dau': 4.1}      # m: tường bão
G05 = 200.     # độ: chỗ bắt đầu chạy vòng (sau lưng bên trái), chạy ngược kim đồng hồ trọn 360
GQ5 = [0, 55, 125, 250, 305]      # độ: chỗ năm con quái trên vòng
LQ5 = [1, 0, 2, 1, 0]
TLAP5 = 1.45; ZB5 = .8; ZT5 = .9      # giây chạy một vòng; m bật cao; m tiêu bay cao
NB5 = 18      # số khúc tường bão
ZS5 = .36; ZG5 = .38      # cỡ thần sư lúc chạy / lúc chồm gầm


def kh5_nap():
    if 'k5' in _m: return _m['k5']
    S = {}
    for d in 'acfg':
        for hh in HUONG: S[(d + '5', hh)] = doc(f'{GN}kn5_kiep_hoa/sach/{d}/{hh}/*.png')
    for d in ['b', 'c', 'd', 'e', 'the']:
        for hh in HUONG: S[(d + '2' if d != 'the' else 'the', hh)] = doc(f'{GN}kn2_tu_phuong/sach/{d}/{hh}/*.png')
    L = []; t = 0.
    def them(k, dur, kieu='lan'):
        nonlocal t; L.append((t, t + dur, k, kieu)); t += dur
    them('a5', .28); them('a5', .58, 'giu'); them('c5', .24); them('b2', .19); them('c2', .19); them('d2', TLAP5, 'vong'); them('e2', .22); them('f5', .28)
    them('f5', .72, 'giu'); them('g5', .32); them('the', .35, 'giu')
    M = {k: L[i][0] for i, k in enumerate(['a', 'giu', 'c5', 'b2', 'c2', 'lap', 'e2', 'f5', 'giu2', 'g5', 'the'])}; M['het'] = t
    M['tha'] = M['b2'] + .19 * 3 / 6; M['toi'] = M['tha'] + .2; M['bat'] = M['e2'] + .22 * 6 / 8; M['lap1'] = M['e2']
    M['bung'] = M['b2'] - .05; M['gam'] = M['lap1'] + .45; M['khep0'] = M['gam'] + .22; M['khep1'] = M['khep0'] + .38; M['rua'] = M['khep1'] + .05
    _m['k5'] = (S, L, M); return _m['k5']


def kh5_mem(a, l=.24, r=.24, tp=.12, bt=.0):      # mép khúc bão rã dần thành hạt thay cho mép cắt thẳng (chỉ xóa điểm ảnh theo nhiễu)
    A = np.array(a); h_, w_ = A.shape[:2]; x = (np.arange(w_) + .5) / w_; y = (np.arange(h_) + .5) / h_
    rx = np.minimum(np.clip(x / l, 0, 1), np.clip((1 - x) / r, 0, 1)); ry = np.clip(y / tp, 0, 1) if tp else np.ones(h_)
    if bt: ry = np.minimum(ry, np.clip((1 - y) / bt, 0, 1))
    n = np.repeat(np.repeat(_nh, 2, 0), 2, 1)[:h_, :w_]; A[..., 3][n > np.minimum(rx[None, :], ry[:, None]) ** .8] = 0; return Image.fromarray(A)


def kh5_bao(j, k, lat, truoc):      # khúc tường bão: sau lưng cao nguyên khúc, phía trước chỉ phần chân bão thấp
    key = ('k5b', j, k, lat, truoc)
    if key not in _m:
        a = hu('bao' if j else 'bao3', 'kiep_hoa')[1 + k]
        if lat: a = a.transpose(Image.FLIP_LEFT_RIGHT)
        if truoc: a = a.crop((0, int(a.height * .64), a.width, a.height)); a = kh5_mem(a, tp=.5)
        else: a = kh5_mem(a)
        _m[key] = a
    return _m[key]


def kh5_tren(h): return {'east': (0., -1.), 'dau': (0., -1.), 'south': (-1., 0.), 'north': (1., 0.)}[h]      # (tới, ngang) hướng lên phía trên màn hình


def kiep_hoa(P, h, X, Y, t):
    S, L, M = kh5_nap(); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'kiep_hoa'); TP_ = lambda n: hu(n, 'tu_phuong')
    RQ, RL, RW = RQ5[h], RL5[h], RW5[h]; hb = 'east' if h == 'dau' else h
    W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z)
    pt = lambda g, r: (r * np.cos(np.radians(g)), r * np.sin(np.radians(g)))
    eu = lambda u: u * u * (3 - 2 * u)
    _, _, YG0 = W((0., 0.))

    def g_co(t):      # góc cô trên vòng lúc chạy
        u = min(1, max(0, (t - M['lap']) / TLAP5)); return G05 + 360 * (u * .8 + eu(u) * .2)

    def vi_tri(t):      # (chỗ, cao, mục dòng thời gian, hướng đi hoặc None)
        for e in L:
            if e[0] - 1e-9 <= t < e[1]: break
        t0, t1, k, kieu = e; v = (t - t0) / (t1 - t0)
        if k == 'c2': p = pt(G05, RL); u = eu(v); return (p[0] * u, p[1] * u), 0., e, p
        if k == 'd2': g = g_co(t); return pt(g, RL), 0., e, (-np.sin(np.radians(g)), np.cos(np.radians(g)))
        if k == 'e2': p = pt(G05, RL); return (p[0] * (1 - .65 * v), p[1] * (1 - .65 * v)), ZB5 * np.sin(np.pi * .5 * v), e, (-p[0], -p[1])
        if k == 'f5' and kieu == 'lan':
            p = pt(G05, RL); w = min(1, v / .375); return (p[0] * .35 * (1 - w), p[1] * .35 * (1 - w)), ZB5 * np.cos(np.pi * .5 * w), e, (-p[0], -p[1]) if w < 1 else None
        return (0., 0.), 0., e, None

    def khung_co(t):
        q, z, e, dq = vi_tri(t); t0, t1, k, kieu = e
        if dq is not None: hh, lat = tp_huong(h, *dq)
        else: hh, lat = hb, False
        if k in ('c2', 'e2', 'f5') and dq is not None: hh, lat = tp_huong(h, *dq)
        fr = S[(k, hh)]
        if kieu == 'giu': i = len(fr) - 1
        elif kieu == 'vong': i = int((t - t0) / .042) % len(fr)
        else: i = min(len(fr) - 1, int((t - t0) / (t1 - t0) * len(fr)))
        a = fr[i].transpose(Image.FLIP_LEFT_RIGHT) if lat else fr[i]
        return a, q, z, k, i, hh, lat

    a, q, z, k, i, hh, lat = khung_co(t); hx, hy, hg = W(q, z)
    b = a.getbbox() or (88, 100, 89, 131)
    def tay_tren(): return hx + 2 * ((b[0] + b[2]) / 2 - CH[0]) * .3 + 2 * (np.argmax(np.array(a)[b[1], :, 3] > 0) - CH[0]) * .7, hy + 2 * (b[1] - CH[1]) + 6
    # ảnh tàn lúc chạy, lúc bật
    if k in ('c2', 'd2', 'e2'):
        for lui, mo in ((.035, .34), (.07, .18), (.105, .08)):
            if t - lui < M['c2']: continue
            a2, q2, z2, k2, i2, h2, l2 = khung_co(t - lui); x2, y2, g2 = W(q2, z2)
            vat.append((g2 - .5, lambda a2=a2, x2=x2, y2=y2, mo=mo: day(P, a2, x2, y2, mo, (CH[0], 0, CH[0], CH[1]))))
    # bụi chân
    for tb_ in list(np.arange(M['c2'], M['e2'], .1)) + [M['f5'] + .1]:
        v = t - tb_
        if 0 <= v < .36: qb = vi_tri(tb_)[0]; bx, _, by = W(qb); ab = co(hu('bui', 'luot_con')[min(8, int(v * 24))], .3); ab = _tan(ab, em((v - .16) / .2)); vat.append((by + 1, lambda ab=ab, bx=bx, by=by: day(P, ab, bx, by)))
    # ---- tường bão cát lửa ----
    khep = eu(min(1, max(0, (t - M['khep0']) / (M['khep1'] - M['khep0']))))
    Rb = RW + (RQ - .3 - RW) * khep
    if t >= .3:
        for j in range(NB5):
            g = j * 360 / NB5 + 8 + 7 * t; p = pt(g, Rb); x, _, y = W(p)
            fr_ = (y - YG0) / (RW * SA)      # -1 sau lưng, +1 sát máy quay
            u = eu(min(1, max(0, (t - .3 - .22 * (1 - fr_) / 2) / .32)))
            if u <= 0: continue
            truoc = fr_ > .25; mo = .62 if truoc else 1.
            ab = kh5_bao(j % 2, (int(t / .075) + j * 3) % 8, j % 3 == 1, truoc)
            zc = .33 * (.75 + .25 * Rb / RW); ab = co(ab, zc, zc * u)
            v = t - M['rua']
            if v > 0: ab = _tan(ab, em(v / .5)); mo *= 1 - em((v - .3) / .3)
            if v > .6: continue
            vat.append((y + 2 * (j % 2) - (40 if fr_ < 0 else 0), lambda ab=ab, x=x, y=y, mo=mo, tr_=truoc: day(P, ab, x, y + (16 if tr_ else 6), mo)))
    # ---- thần sư mặt trời ----
    def su_tu(t):      # (chỗ, cao, kiểu, góc đi) hoặc None
        if t < M['bung']: return None
        gl = lambda t: g_co(t) + 28; rl = RL + .3
        pb_ = pt(G05 + 40, RW - .2); pa_ = pt(gl(M['lap']), rl)
        if t < M['lap']:
            v = (t - M['bung']) / (M['lap'] - M['bung']); w = eu(v); return (pb_[0] + (pa_[0] - pb_[0]) * w, pb_[1] + (pa_[1] - pb_[1]) * w), .9 * np.sin(np.pi * v), 'nhay', (pa_[0] - pb_[0], pa_[1] - pb_[1])
        if t < M['lap1'] + .12:
            g = gl(min(t, M['lap1'])) + max(0, t - M['lap1']) * 250; return pt(g, rl), 0., 'chay', (-np.sin(np.radians(g)), np.cos(np.radians(g)))
        g1 = gl(M['lap1']) + .12 * 250; p1 = pt(g1, rl); tr = kh5_tren(h); p2 = (tr[0] * 1.05, tr[1] * 1.05)
        if t < M['gam']:
            v = (t - M['lap1'] - .12) / (M['gam'] - M['lap1'] - .12); w = eu(v); return (p1[0] + (p2[0] - p1[0]) * w, p1[1] + (p2[1] - p1[1]) * w), 1.0 * np.sin(np.pi * v), 'nhay', (p2[0] - p1[0], p2[1] - p1[1])
        return p2, 0., 'gam', None

    def anh_su_tu(t, s):
        p, zz, kieu, dq = s
        if kieu == 'gam':
            v = t - M['gam']; fr = H('gam'); a_ = fr[min(8, 1 + int(v / .07))]
            tl = 'tan' if v > .56 + .3 else None
            if tl: w = v - .86; a_ = H('tan')[min(3, 1 + int(w / .06))]; a_ = _tan(a_, em((w - .12) / .4))
            lx = W(p)[0] > hx      # quay mặt về phía cô
            a_ = co(a_, ZG5); return (a_.transpose(Image.FLIP_LEFT_RIGHT) if lx else a_), 0
        x0, y0 = W(p)[0], W(p)[2]; x1, y1 = W((p[0] + dq[0] * .01, p[1] + dq[1] * .01))[0], W((p[0] + dq[0] * .01, p[1] + dq[1] * .01))[2]
        vx, vy = x1 - x0, y1 - y0
        if abs(vx) >= abs(vy) * .7: a_ = H('ngang')[1 + int(t / .055) % 8]; a_ = a_.transpose(Image.FLIP_LEFT_RIGHT) if vx < 0 else a_
        else: a_ = H('truoc' if vy > 0 else 'sau')[1 + int(t / .055) % 8]
        if kieu == 'nhay' and t < M['lap']: a_ = trang(a_, max(0, .5 - (t - M['bung']) * 3.5))
        return co(a_, ZS5), 0
    s5 = su_tu(t)
    if s5:
        al, _ = anh_su_tu(t, s5); sx, sy, sg = W(s5[0], s5[1])
        if s5[2] == 'gam': v = t - M['gam']; RUNG[h] = 6 * (0 <= v < .35); mo_ = 1.
        else: mo_ = 1.
        vat.append((sg, lambda al=al, sx=sx, sy=sy, mo_=mo_: day(P, al, sx, sy, mo_)))
        if s5[2] != 'gam':
            for lui, mo in ((.04, .3), (.08, .14)):
                s2 = su_tu(t - lui)
                if s2 and s2[2] != 'gam': a2, _ = anh_su_tu(t - lui, s2); x2, y2, g2 = W(s2[0], s2[1]); vat.append((g2 - .5, lambda a2=a2, x2=x2, y2=y2, mo=mo: day(P, a2, x2, y2, mo)))
    # chỗ thần sư xé bão
    v = t - M['bung']
    # bụi chân thần sư
    for tb_ in np.arange(M['lap'], M['lap1'] + .12, .09):
        v = t - tb_
        if 0 <= v < .36: qb = su_tu(tb_)[0]; bx, _, by = W(qb); ab = co(hu('bui', 'luot_con')[min(8, int(v * 24))], .34); ab = _tan(ab, em((v - .16) / .2)); vat.append((by + 1, lambda ab=ab, bx=bx, by=by: day(P, ab, bx, by)))
    # ---- phi tiêu ----
    TV1 = M['bat'] - .12; GS1 = G05 + 360 - 15      # tiêu bay vòng tới lúc này, ở góc này

    def g_tieu(t): u = (t - M['toi']) / (TV1 - M['toi']); return GS1 * u
    def p_tieu(t): g = g_tieu(t); x_, y_, gy = W(pt(g, RQ), ZT5); return x_, y_, gy
    tk = None
    if t < M['c5'] + .24 * 3 / 8: x_, y_ = hx + 2 * LUNG[hh][0] * (-1 if lat else 1), hy + 2 * LUNG[hh][1]; vat.append((hg + (1 if hh == 'north' else -1), lambda a_=(deo(hh).transpose(Image.FLIP_LEFT_RIGHT) if lat else deo(hh)), x_=x_, y_=y_: giua(P, a_, x_, y_)))
    elif t < M['tha']: x_ = hx + 2 * (b[0] - CH[0] if not lat else b[2] - CH[0]) + (-24 if not lat else 24) * (hh != 'south'); y_ = hy + 2 * (b[1] - CH[1]) + 30; tk = (x_, y_, hg - 2, t * 40)
    elif t < M['toi']:
        u = 1 - (1 - (t - M['tha']) / (M['toi'] - M['tha'])) ** 2; pa = W((.5 * np.cos(0), 0.), 1.1); pb = W(pt(0, RQ), ZT5)
        tk = (pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u, pb[2] + 30, t * 60)
    elif t < M['bat']:
        x_, y_, gy = p_tieu(min(t, TV1))
        if t > TV1: w_ = eu((t - TV1) / .12); tx_, ty_ = tay_tren(); x_, y_ = x_ + (tx_ - x_) * w_, y_ + (ty_ - y_) * w_
        tk = (x_, y_, gy + 30, t * 60)
    elif t < M['f5'] + .28 * 4 / 8: x_, y_ = tay_tren(); tk = (x_, y_, hg + 2, t * 40)
    else: x_, y_ = hx + 2 * LUNG[hh][0] * (-1 if lat else 1), hy + 2 * LUNG[hh][1]; vat.append((hg + (1 if hh == 'north' else -1), lambda a_=(deo(hh).transpose(Image.FLIP_LEFT_RIGHT) if lat else deo(hh)), x_=x_, y_=y_: giua(P, a_, x_, y_)))
    if tk: a_ = tieu(tk[3], True); vat.append((tk[2], lambda a_=a_, tk=tk: giua(P, a_, tk[0], tk[1])))
    v = t - M['bat']
    if 0 <= v < .3: x_, y_ = tay_tren(); ab = co(TP_('bat')[min(8, 1 + int(v * 30))], .32); vat.append((hg + 3, lambda ab=ab, x_=x_, y_=y_: giua(P, ab, x_, y_)))
    # ---- quái / đối thủ: tiêu cắt qua thì choáng, bị đẩy vào trong; bão khép thì lún nửa người trong cát ----
    ds = [(None, 0)] if h == 'dau' else list(zip(LQ5, GQ5))
    for jq, (loai, ge) in enumerate(ds):
        r = [M['toi']] if ge == 0 else []
        r += [M['toi'] + (ge + 360 * n_) / GS1 * (TV1 - M['toi']) for n_ in range(2) if 0 < ge + 360 * n_ <= GS1]
        r = [x for x in r if x <= t]; n = len(r)
        day_ = min(.55, .3 * n) if n else 0; dx = 0
        if n: day_ = .3 * (n - 1) + .3 * eu(min(1, (t - r[-1]) / .15)); day_ = min(.55, day_)
        qq = pt(ge, RQ - day_); x, _, y = W(qq)
        lun = em((t - M['khep1'] + .08) / .3)      # lún vào cát
        c_trang = 0
        lat_q = x > hx
        if n:
            v = t - r[-1]; dx = 5 * np.sin(v * 80) * (v < .25)
            if v < .24: ab = co(TP_('bat')[min(8, 1 + int(v * 34))], .34); vat.append((y + 2, lambda ab=ab, x=x, y=y: giua(P, ab, x, y - 50)))
            if v < .06: c_trang = .7
        if h == 'dau':
            if lun > 0: c, (fx, fy) = nguoi('trung', int(t * 14) % 2)
            elif n and t - r[-1] < .4: c, (fx, fy) = nguoi('trung', int(t * 25) % 2)
            else: c, (fx, fy) = nguoi('dung', 0)
            lat_q = not lat_q
        else:
            if lun > 0: c = quai(loai, 5 + min(4, int((t - M['khep1']) * 10)), True)
            elif n and t - r[-1] < .45: c = quai(loai, 2 + int(t * 9 + jq) % 3, True)
            elif t > .35: c = quai(loai, int(t * 14 + jq) % 3); lat_q = lat_q if int(t * 3 + jq) % 2 else not lat_q      # hoảng, ngó quanh tường bão
            else: c = quai(loai, int(t * 6 + jq) % 3)
            fx, fy = 48, 64
        if lat_q: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        if c_trang: c = trang(c, c_trang)
        s_ = int(lun * .38 * (fy - (c.getbbox() or (0, 0, 0, 0))[1]))
        c = c.crop((0, 0, c.width, max(1, fy - s_)))
        vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy, dx=dx, s_=s_: dan(P, c, x - 2 * fx + dx, y - 2 * fy + 2 * s_)))
        if lun > 0:      # gò cát quanh chỗ lún
            zg = .2 + .04 * (h == 'dau'); ab = co(Image.open('gen_ai/ket_qua/hoa/ao_anh/p_dong_cat_pad.png').convert('RGBA'), zg, zg * .42 * (.3 + .7 * lun)); vat.append((y + 1, lambda ab=ab, x=x, y=y, lun=lun: day(P, ab, x, y + 7, min(1, lun * 2))))
    vat.append((hg + (300 if z > .15 else 0), lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


# ===== 5 (mới). Nhật Thực (chiêu buff) =====
# cô ngửa mặt lên trời (a, b): mặt trời giữa trưa hiện trên cao, mặt trăng trôi vào che (vao); trời tối dần, bóng nhật thực phủ một vùng tròn quanh cô.
# Lúc che kín: chớp sáng ở vành, vành nhật hoa vàng bọc người cô; trong vùng, bóng thật của từng kẻ đứng dậy sau lưng họ (đen, viền vàng); ai ngoài vùng không có bóng.
# Cô bật mắt vung tay (c), ném một tiêu (kn2 b) vào bóng gần nhất: khựng lại một nhịp, mọi bóng trong vùng chớp vàng, rồi cùng bị một nhát cắt nhật hoa (cat), vỡ thành mảnh đen viền vàng (manh);
# người thật trúng theo bóng (chớp trắng, choáng, khuỵu); kẻ ngoài vùng không hề hấn gì. Tiêu bay về, cô về thủ (d); nhật thực và vành sáng vẫn còn (buff đang chạy).
RZ6 = {'east': 3.5, 'south': 3.3, 'north': 3.3, 'dau': 3.3}      # m: bán kính vùng bóng nhật thực
QUAI6 = [(1, 2.0, .9, 1), (0, 2.9, -.9, 1), (2, -2.1, .8, 1), (0, -2.8, -1.0, 1), (2, 5.0, .3, 0), (1, -5.0, -.2, 0)]
QUAI6D = [(1, 1.1, 2.1, 1), (0, -1.0, 2.7, 1), (2, 1.0, -2.2, 1), (0, -1.2, -2.8, 1), (2, .3, 5.0, 0), (1, -.2, -5.0, 0)]      # xuống/lên: giãn theo bề ngang màn      # (loại, tới, ngang, trong vùng)
NT6 = {'east': (0, 168), 'south': (0, 168), 'north': (0, 168), 'dau': (0, 168)}      # chỗ nhật thực trên màn (lệch ngang so với cô, y tuyệt đối)
ZNT6 = .62      # cỡ nhật thực
DEN6 = (10, 8, 22)


def kh6_nap():
    if 'k6' in _m: return _m['k6']
    S = {}
    for d in 'abcd':
        for hh in HUONG: S[(d + '6', hh)] = doc(f'{GN}kn6_nhat_thuc/sach/{d}/{hh}/*.png')
    for hh in HUONG: S[('b2', hh)] = doc(f'{GN}kn2_tu_phuong/sach/b/{hh}/*.png'); S[('the', hh)] = doc(f'{GN}kn2_tu_phuong/sach/the/{hh}/*.png')
    L = []; t = 0.
    def them(k, dur, kieu='lan'):
        nonlocal t; L.append((t, t + dur, k, kieu)); t += dur
    them('a6', .3); them('b6', .7, 'lan'); them('b6', .5, 'giu'); them('c6', .26); them('b2', .2); them('b2', .52, 'giu'); them('d6', .34); them('the', .7, 'giu')
    M = {}; i = 0
    for k in ['a', 'b', 'giu_b', 'c', 'nem', 'giu_nem', 'd', 'the']: M[k] = L[i][0]; i += 1
    M['het'] = t
    M['troi'] = .08; M['vao0'] = .36; M['vao1'] = 1.02; M['kin'] = 1.02; M['bong0'] = 1.12; M['tha'] = M['nem'] + .2 * 3 / 6; M['trung'] = M['tha'] + .2
    M['khung'] = M['trung'] + .14; M['ve'] = M['khung'] + .1; M['lung'] = M['d'] + .34 * 3 / 8
    _m['k6'] = (S, L, M); return _m['k6']


def kh6_dia():      # đĩa mặt trăng đen: lấy đúng phần đen trong ảnh nhật thực gốc (các khung động bị máy tách nền làm thủng mất phần đen)
    if 'dia6' not in _m:
        a = np.array(Image.open('gen_ai/ket_qua/hoa/nhat_thuc/p_nhat_thuc_0.png').convert('RGBA')); m = (a[..., 3] > 200) & (a[..., :3].max(-1) < 46)
        yy, xx = np.nonzero(m); cy, cx = np.median(yy), np.median(xx); r = np.sqrt(m.sum() / np.pi)
        Y_, X_ = np.mgrid[:a.shape[0], :a.shape[1]]; keep = ((Y_ - cy) ** 2 + (X_ - cx) ** 2) <= (r + 1.5) ** 2
        b = a.copy(); b[~keep, 3] = 0; b[keep, :3] = (4, 3, 8); b[keep, 3] = 255; _m['dia6'] = Image.fromarray(b)
    return _m['dia6']


def kh6_vang(a, k=.95, mau=(255, 206, 96), mo=1.):      # nhuộm về một màu (viền vàng, bóng đen), chỉ đổi màu và độ mờ
    b = np.array(a).astype(float); b[..., :3] += (np.array(mau) - b[..., :3]) * k; b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def kh6_toi(P, h, X, Y, toi_, vung_, rz):      # ánh sáng: cả sân tối đi (toi_), trong vùng bóng nhật thực tối hơn nữa (vung_), mép vùng mềm
    if toi_ <= 0 and vung_ <= 0: return
    Hh, Ww = P.height, P.width; yy, xx = np.mgrid[:Hh, :Ww].astype(float)
    hx, hy = HG['east' if h == 'dau' else h]; rx, ry = (rz * NG, rz * SA) if hx else (rz * NG, rz * SA)
    d = np.sqrt(((xx - X) / rx) ** 2 + ((yy - Y) / ry) ** 2); m = np.clip((1.12 - d) / .3, 0, 1)
    m = np.maximum(m, np.clip((Y - 40 - yy) / 160, 0, 1) * np.clip((1.6 - np.abs(xx - X) / rx) / .6, 0, 1) * .55)      # cột tối mờ thẳng lên trời trên vùng
    al = 1 - (1 - toi_) * (1 - vung_ * m)
    A = np.zeros((Hh, Ww, 4), np.uint8); A[..., 0], A[..., 1], A[..., 2] = DEN6; A[..., 3] = (al * 255).astype(np.uint8)
    P.alpha_composite(Image.fromarray(A))


def nhat_thuc(P, h, X, Y, t):
    S, L, M = kh6_nap(); RUNG[h] = 0; vat = []; H = lambda n: hu(n, 'nhat_thuc'); TP_ = lambda n: hu(n, 'tu_phuong')
    hb = 'east' if h == 'dau' else h; rz = RZ6[h]; W = lambda q, z=0.: cho(h, X, Y, q[0], q[1], z)
    eu = lambda u: u * u * (3 - 2 * u); cl = lambda u: min(1., max(0., u))
    # ---- khung người cô ----
    for e in L:
        if e[0] - 1e-9 <= t < e[1]: break
    t0, t1, k, kieu = e; fr = S[(k, hb)]
    i = len(fr) - 1 if kieu == 'giu' else min(len(fr) - 1, int((t - t0) / (t1 - t0) * len(fr)))
    a = fr[i]; hx, hy, hg = W((0., 0.)); b = a.getbbox() or (88, 100, 89, 131)
    # ---- trời tối, vùng bóng ----
    u_vao = cl((t - M['vao0']) / (M['vao1'] - M['vao0']))
    toi_ = .5 * eu(u_vao); vung_ = .62 * eu(cl((t - M['vao0'] - .25) / (M['vao1'] - M['vao0'] - .1)))
    kh6_toi(P, h, X, Y, toi_, vung_, rz)
    # ---- mặt trời, nhật thực ----
    ex, ey = X + NT6[h][0], NT6[h][1]
    if t >= M['troi']:
        if t < M['vao0']: a_ = Image.open('gen_ai/ket_qua/hoa/nhat_thuc/p_mat_troi_2_0.png').convert('RGBA'); mo = eu(cl((t - M['troi']) / .2)); a_ = co(a_, ZNT6 * (.7 + .3 * mo))
        elif t < M['vao1']: kv = [1, 2, 4, 5, 6, 7, 8][min(6, int(u_vao * 7))]; a_ = co(H('vao')[kv], ZNT6); mo = 1.
        else: kv = 9; zz = ZNT6 * (1 + .06 * em((t - M['khung']) / .05) * (1 - em((t - M['khung'] - .1) / .25))); a_ = co(H('song')[1 + int((t - M['vao1']) / .08) % 8], zz); mo = 1.
        if t >= M['vao0'] and kv >= 6: dz = co(kh6_dia(), a_.width / 256); vat.append((-1000, lambda dz=dz: giua(P, dz, ex, ey)))
        vat.append((-999, lambda a_=a_, mo=mo: giua(P, a_, ex, ey, mo)))
    v = t - M['kin']      # chớp sáng ở vành lúc che kín
    if 0 <= v < .32:
        ab = co(hu('loa', 'ao_anh')[min(8, 1 + int(v * 26))], 1.1); vat.append((-998, lambda ab=ab: giua(P, ab, ex + 2 * 33 * ZNT6, ey - 2 * 30 * ZNT6)))
        RUNG[h] = 4 * (v < .15)
    # ---- vành nhật hoa quanh cô ----
    vh = cl((t - M['kin']) / .18)
    if vh > 0:
        g = kh6_vang(a, .97, (255, 214, 110), vh * (.62 + .22 * np.sin(t * 23))); z_ = 1.1 + .03 * np.sin(t * 17); g = co(g, z_)
        vat.append((hg - .4, lambda g=g, z_=z_: day(P, g, hx, hy + 3, 1, (int(CH[0] * z_), 0, int(CH[0] * z_), int(CH[1] * z_)))))
    # ---- phi tiêu ----
    Q6 = QUAI6 if h == 'east' else QUAI6D; q0 = Q6[0] if h != 'dau' else (None, 2.2, 0., 1)
    tq = W((q0[1], q0[2]), 1.35)
    def lung():
        lx = LUNG[hb][0]; vat.append((hg + (1 if hb == 'north' else -1), lambda: giua(P, deo(hb), hx + 2 * lx, hy + 2 * LUNG[hb][1])))
    if t < M['c'] + .26 * 3 / 8 or t >= M['lung']: lung()
    elif t < M['tha']: x_ = hx + 2 * (b[0] - CH[0]) + (-24) * (hb != 'south'); y_ = hy + 2 * (b[1] - CH[1]) + 30; vat.append((hg - 2, lambda x_=x_, y_=y_: giua(P, tieu(t * 40, True), x_, y_)))
    elif t < M['trung']:
        u = eu(cl((t - M['tha']) / (M['trung'] - M['tha']))); pa = (hx + 30 * (hb == 'east'), hy - 70); x_, y_ = pa[0] + (tq[0] - pa[0]) * u, pa[1] + (tq[1] - pa[1]) * u
        for n_ in (3, 2, 1):
            u2 = eu(cl((t - .025 * n_ - M['tha']) / (M['trung'] - M['tha']))); x2, y2 = pa[0] + (tq[0] - pa[0]) * u2, pa[1] + (tq[1] - pa[1]) * u2
            a2 = kh6_vang(tieu(t * 60 - n_ * 3, True), .6, (255, 220, 130), .42 - .12 * n_); vat.append((tq[2] + 29, lambda a2=a2, x2=x2, y2=y2: giua(P, a2, x2, y2)))
        vat.append((tq[2] + 30, lambda x_=x_, y_=y_: giua(P, tieu(t * 60, True), x_, y_)))
    elif t < M['khung']: vat.append((tq[2] + 30, lambda: giua(P, tieu(M['trung'] * 60, True), tq[0], tq[1])))      # khựng lại: tiêu đứng sững trong bóng
    else:
        u = eu(cl((t - M['khung']) / (M['lung'] - M['khung']))); x_ = tq[0] + (hx + 2 * LUNG[hb][0] - tq[0]) * u; y_ = tq[1] + (hy + 2 * LUNG[hb][1] - tq[1]) * u - 90 * np.sin(np.pi * u)
        vat.append((hg + 300 * (u < .9), lambda x_=x_, y_=y_: giua(P, tieu(t * 50, True), x_, y_)))
    # ---- quái / đối thủ, bóng thật ----
    ds = [(None, 2.2, 0., 1)] if h == 'dau' else Q6
    for jq, (loai, dd, ll, trong) in enumerate(ds):
        x, _, y = W((dd, ll)); lat_q = x > hx; dx = 0; r_ = np.hypot(dd, ll)
        ub = eu(cl((t - M['bong0'] - .07 * jq) / .32)) if trong else 0      # bóng đứng dậy
        vt = t - M['khung']      # nhát cắt cả vùng
        if h == 'dau':
            if trong and vt >= 0: c, (fx, fy) = nguoi('nga', NGA_K[min(len(NGA_K) - 1, int(vt * 14))]) if vt > .3 else nguoi('trung', int(t * 25) % 2); lat_q = True
            elif ub > 0: c, (fx, fy) = nguoi('trung', int(t * 18) % 2)
            else: c, (fx, fy) = nguoi('dung', 0)
            lat_q = not (x > hx) if not (trong and vt >= 0) else False
            goc_bong = nguoi('dung', 0)
        else:
            if trong and vt >= 0: c = quai(loai, 2 + int(t * 12) % 3, True) if vt < .32 else quai(loai, 5 + min(4, int((vt - .32) * 12)), True)
            elif ub > 0: c = quai(loai, int(t * 16 + jq) % 2, True); dx = 2 * (int(t * 40 + jq) % 2) - 1      # khựng, run vì thấy bóng mình
            else: c = quai(loai, int(t * 6 + jq) % 3)
            fx, fy = 48, 64; goc_bong = (quai(loai, 0), (48, 64))
        if lat_q: c = c.transpose(Image.FLIP_LEFT_RIGHT); fx = c.width - fx
        if trong and 0 <= vt < .07: c = trang(c, .85)
        vat.append((y, lambda c=c, x=x, y=y, fx=fx, fy=fy, dx=dx: dan(P, c, x - 2 * fx + dx, y - 2 * fy)))
        # bóng thật: hình gốc nhuộm đen, viền vàng, cao gấp rưỡi, đứng dậy từ dưới đất sau lưng
        if ub > 0:
            vb = t - M['khung']; mo_b = 1. if vb < .1 else 1 - em((vb - .1) / .3)
            bx, by = x - (10 if x < hx else -10) * (h != 'dau'), y - 12
            if mo_b > 0:
                gb, (gfx, gfy) = goc_bong; gb = gb.transpose(Image.FLIP_LEFT_RIGHT) if (x > hx) else gb
                zb = 1.4; den = kh6_vang(gb, 1., (6, 3, 12), .96); vien = kh6_vang(gb, 1., (255, 205, 96), .9 + .1 * np.sin(t * 30))
                kv_ = 1.08; mv = (255, 246, 200) if 0 <= vb < .16 else (255, 205, 96)      # khựng: viền mọi bóng bùng sáng cùng lúc, thân vẫn đen
                vien = kh6_vang(gb, 1., mv, 1.)
                hh_ = max(1, int(gb.height * zb * ub)); den = den.resize((int(gb.width * zb), hh_), Image.NEAREST); vien = vien.resize((int(gb.width * zb * kv_), int(hh_ * (kv_ - .03)) + 1), Image.NEAREST)
                if vb > .1: den = _tan(den, em((vb - .1) / .3)); vien = _tan(vien, em((vb - .05) / .3))
                fyb = gfy * zb * ub
                vat.append((y - 3, lambda vien=vien, den=den, bx=bx, by=by, fyb=fyb, gfx=gfx, zb=zb, mo_b=mo_b, kv_=kv_: (dan(P, vien, bx - 2 * gfx * zb * kv_, by - 2 * fyb * (kv_ - .03) + 2, mo_b), dan(P, den, bx - 2 * gfx * zb, by - 2 * fyb, mo_b))))
            if 0 <= vb < .16: al = co(hu('loa', 'ao_anh')[min(8, 1 + int(vb * 50))], .45); vat.append((y + 4, lambda al=al, bx=bx, by=by: giua(P, al, bx, by - 70)))      # chớp loé giữa bóng
            if .1 <= vb < .5:      # một nhát cắt nhật hoa chém ngang mọi bóng cùng lúc
                ab = co(H('cat')[min(4, 1 + int((vb - .1) * 16))], .42); ab = _tan(ab, em((vb - .26) / .22)) if vb > .26 else ab; ab = ab if x > hx else ab.transpose(Image.FLIP_LEFT_RIGHT); vat.append((y + 5, lambda ab=ab, bx=bx, by=by: giua(P, ab, bx, by - 66)))
            if 0 <= vb < .1: RUNG[h] = 0
            elif .1 <= vb < .3: RUNG[h] = 8
    vat.append((hg, lambda: day(P, a, hx, hy, 1, (CH[0], 0, CH[0], CH[1]))))
    for _, v_ in sorted(vat, key=lambda z: z[0]): v_()


CHIEU = {'5': ('kn6_nhat_thuc', 'Nhật Thực', nhat_thuc), '5x': ('kn5_kiep_hoa', 'Vạn Thiên Kiếp Hỏa (bỏ)', kiep_hoa), '4': ('kn4_kim_tieu', 'Kim Tiêu Vũ', kim_tieu), '4x': ('kn4_kinh_nang', 'Kính Nắng (bỏ)', kinh_nang), '3': ('kn3_ao_anh', 'Ảo Ảnh Hoàng Sa', ao_anh), '1': ('kn1_luu_ly', 'Lưu Ly Vũ', luu_ly), '2': ('kn2_tu_phuong', 'Tứ Phương Tiếp Tiêu', tu_phuong), '2x': ('kn2_luot_con', 'Lướt Cồn (bỏ)', luot_con)}
KH = {'5': ([('east', 640, 320, 470, 'ngang'), ('south', 600, 300, 470, 'xuống'), ('north', 600, 300, 470, 'lên'), ('dau', 560, 250, 470, 'đấu 1 người')], 580),
      '5x': ([('east', 680, 340, 330, 'ngang'), ('south', 680, 340, 330, 'xuống'), ('north', 680, 340, 330, 'lên'), ('dau', 620, 310, 330, 'đấu 1 người')], 520),
      '1': ([('east', 790, 90, 390, 'ngang'), ('south', 460, 230, 170, 'xuống'), ('north', 460, 230, 710, 'lên'), ('dau', 600, 90, 390, 'đấu 1 người')], 800),
      '2x': ([('east', 820, 150, 430, 'ngang'), ('south', 580, 270, 330, 'xuống'), ('north', 580, 310, 730, 'lên'), ('dau', 700, 150, 430, 'đấu 1 người')], 800),
      '4': ([('east', 720, 70, 330, 'ngang'), ('south', 440, 220, 130, 'xuống'), ('north', 440, 220, 480, 'lên'), ('dau', 520, 110, 330, 'đấu 1 người')], 540),
      '4x': ([('east', 640, 80, 660, 'ngang'), ('south', 600, 300, 330, 'xuống'), ('north', 600, 300, 700, 'lên'), ('dau', 560, 80, 660, 'đấu 1 người')], 740),
      '3': ([('east', 860, 70, 600, 'ngang'), ('south', 640, 320, 150, 'xuống'), ('north', 640, 320, 720, 'lên'), ('dau', 720, 70, 600, 'đấu 1 người')], 770),
      '2': ([('east', 700, 130, 360, 'ngang'), ('south', 620, 310, 190, 'xuống'), ('north', 620, 310, 570, 'lên'), ('dau', 560, 130, 360, 'đấu 1 người')], 660)}


def nhip(h, so):
    if so == '1':      # a, b, c, d múa liền một hơi; giậm; giữ khoanh tay; về thủ
        return [.06] + [.034] * 8 + [.038] * 9 + [.036] * 8 + [.04] * 10 + [.04] * 4 + [.055] * 8 + [.055] * 5 + [.3]
    if so == '3': return nhip3(h)
    if so == '4': return nhip4k(h)
    if so == '4x': return nhip4(h)
    if so == '2x':      # rút đặt tiêu; bật lên; lướt; lộn hai vòng; giữ quỳ; đứng dậy
        return [.05] + [.035] * 8 + [.04] * 8 + [.034] * 29 + [.036] * 8 + [.04] * 8 + [.07] * 4 + [.05] * 8 + [.3]


def nap(so):
    if so == '2': B['_'] = 1; return int((tp_nap()[2] + .35) / DT)
    if so == '5x': B['_'] = 1; return int((kh5_nap()[2]['het'] + .05) / DT)
    if so == '5': B['_'] = 1; return int((kh6_nap()[2]['het'] + .05) / DT)
    don = CHIEU[so][0]; B.clear()
    for h in HUONG:
        f = doc(f'{GN}{don}/lan30/{h}/*.png'); g = nhip(h, so); assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    return int((max(sum(b[1]) for b in B.values()) + .1) / DT)


def khung(a):
    so, k = a; _, ten, ve = CHIEU[so]; O, cao = KH[so]
    if not B: nap(so)
    W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
    for h, rg, X, Y, chu in O:
        P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0)
        if r: P = Image.fromarray(np.array(P)[np.clip(np.arange(cao) - round(r * .6 * (-1) ** (k // 3)), 0, cao - 1)][:, np.clip(np.arange(rg) - round(r * (-1) ** (k // 2)), 0, rg - 1)])
        W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (phi tiêu nữ), {chu}', font=F, fill='white'); ox += rg
    return W.convert('RGB')


def khung_q(a): return khung(a).quantize(230, dither=0)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    so = sys.argv[1]; n = nap(so); I = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(n); print(n, n * DT)
    with ProcessPoolExecutor(6) as ex: A = list(ex.map(khung if len(sys.argv) > 3 else khung_q, [(so, min(k, n - 1)) for k in I], chunksize=2 if len(sys.argv) > 3 else 4))
    if len(sys.argv) > 3:
        r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(A): V.paste(a.resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[4])
    else: t = f'gen_ai/tong_hop/tieu_nu_chieu{so}'; A[0].save(t + '.gif', save_all=True, append_images=A[1:], duration=20, loop=0); cham(t + '.gif', t + '_cham.gif')
