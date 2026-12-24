"""Ảnh động 5 chiêu Kim giáo nữ, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_giao_nu.py 1 [khung soi] [so]
Thêm 'so' ở cuối: ghép dưới giáo nam -> gen_ai/tong_hop/giao_nam_nu_chieu<n>.gif"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
KQ = 'gen_ai/ket_qua/kim/'
# chiêu 1: khung rời đất, khung dang cánh, khung chạm đất, quãng lướt (m), gốc cánh lúc dang / lúc quỳ, mũi giáo lúc quỳ (điểm ảnh từ chân)
XV = {'east': (8, 12, 13, 5.0, (-9, -47), (-9, -34), (44, 6)), 'south': (8, 14, 15, 5.0, (0, -62), (0, -46), (3, 30)), 'north': (7, 11, 13, 5.0, (0, -56), (0, -42), (0, -60))}
CAO = 34      # nhấc thêm lúc lượn (điểm ảnh)
_xv = {}


def xuyen_van(P, h, X, Y, t):
    if not _xv:
        K = KQ + 'canh_hac/'; nho = lambda a: a.resize((round(a.width * .8), round(a.height * .8)), 0)
        for n, tan, ks in (('truoc', 'truoc_tan2', range(3, 15)), ('ben', 'ben_tan', range(5, 11))):
            m = doc(K + n + '_mo/*.png'); d = doc(K + n + '_dap/*.png'); s = doc(K + tan + '/*.png'); _xv[n] = ([nho(x) for x in m[:8][::-1]], [nho(x) for x in (d[1:4] if n == 'truoc' else d[1:3])], [nho(s[i]) for i in ks])
        _xv['v'] = (doc(K + 'vong_mo/*.png')[4:8][::-1], doc(K + 'vong_tan/*.png')[:11])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; k0, kc, kd, xa, r1, r2, (mx, my) = XV[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    t0, tc, td = s0[k0], s0[kc], s0[kd]; lao = .10      # lao: giây bổ xuống cuối cùng
    if t < t0: d = z = 0
    elif t < td - lao: k = (t - t0) / (td - lao - t0); d = xa * .62 * (1 - (1 - k) ** 1.6); z = CAO * np.sin(min(1, k * 1.5) * np.pi / 2)
    elif t < td: k = (t - td + lao) / lao; d = xa * (.62 + .38 * k); z = CAO * (1 - k * k)
    else: d, z = xa, 0
    x, y = X + hx * d * G_, Y + hy * d * G_; u = t - td; mo, dap, tan = _xv['ben' if hx else 'truoc']
    def canh():      # đôi cánh: bung ra lúc lượn, đập xuống khi chạm đất, rồi rã thành lông vũ
        v = t - tc; n = int(v * 46)
        if v < 0: return
        if u < 0: im, (rx, ry) = mo[min(7, n)], r1
        else:
            k = int(u * 26); j = int((u - len(dap) / 26 - .10) * 15); rx, ry = r2; ry += 0 if j < 0 or not hx else 14; im = dap[k] if k < len(dap) else dap[-1] if j < 0 else tan[j] if j < len(tan) else None
        if im is None: return
        gx, gy = (184 * .8, 150 * .8) if hx else (128 * .8, 130 * .8); dan(P, im, x + (rx - gx) * 2, y + (ry - gy - z) * 2)
    def vong():      # vòng lông vũ dạt ra trên đất
        if u < 0: return
        k = int(u * 40); j = int((u - .13) * 18); im = _xv['v'][0][k] if k < 4 else _xv['v'][1][max(0, j)] if j < 11 else None
        if im: dan(P, im, x + (mx * .5 - 120) * 2, y + (my * .4 - 72) * 2)
    vong()
    if h != 'north' or u >= 0: canh()      # nhìn từ sau lưng: cánh đè lên lưng lúc lượn, lúc quỳ thì ở sau để thấy người và giáo
    dan(P, f[cur], x - c[0] * 2, y - c[1] * 2 - z * 2)
    if h == 'north' and u < 0: canh()


# chiêu 2: khung bắt đầu xòe quạt, khung vung giáo (lông công bắn ra), gốc quạt (điểm ảnh từ chân)
LC = {'east': (9, 21, (-10, -26)), 'south': (11, 23, (0, -34)), 'north': (7, 19, (0, -36))}
# mỗi lông: hướng trên quạt (độ, 0 = dựng đứng, dương = phải), góc lệch khi tới đất (độ), trễ (giây), bay xa (m)
TIA = {'east': [(-78, 20, 0, 5.4), (-64, -14, .03, 6.2), (-50, 8, .06, 7.0), (-36, -26, .10, 5.6), (-22, 26, .13, 6.2), (-8, -4, .16, 7.2), (6, 14, .20, 6.6), (-30, 2, .24, 5.0)],
       'south': [(-84, -27, 0, 5.2), (84, 27, .03, 5.2), (-68, -18, .07, 6.4), (68, 18, .10, 6.4), (-52, -9, .15, 5.4), (52, 9, .18, 5.4), (-40, -3, .23, 7.0), (40, 6, .26, 6.8)],
       'north': [(-70, -27, 0, 5.2), (70, 27, .03, 5.2), (-50, -17, .07, 6.4), (50, 17, .10, 6.4), (-32, -9, .14, 5.4), (32, 9, .17, 5.4), (-14, -3, .21, 7.0), (14, 4, .24, 6.6)]}
_lc = {}


def long_cong(P, h, X, Y, t):
    if not _lc:
        K = KQ + 'long_cong/'; nho = lambda a, k=.8: a.resize((round(a.width * k), round(a.height * k)), 0)
        for n, i0, i1 in (('quat', 6, 9), ('ben', 7, 10)): _lc[n] = ([nho(x) for x in doc(K + n + '_khep/*.png')[:8][::-1]], [nho(x) for x in doc(K + n + '_rung/*.png')[:8]], [nho(x) for x in doc(K + n + '_ban/*.png')[i0:i1]])
        _lc['t'] = doc(K + 'mui3_bay/*.png')[:8]; a = doc(K + 'cham2_tan/*.png')[:10]; _lc['n'] = [a, [x.transpose(0) for x in a]]
    f, c, g, s0 = B[h]; hx, hy = HG[h]; kx, kb, (rx, ry) = LC[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); v = t - s0[kx]; u = t - s0[kb]
    mo, rung, ban = _lc['ben' if hx else 'quat']; gx, gy = (183 * .8, 183 * .8) if hx else (128 * .8, 176 * .8)
    def quat():
        if v < 0: return
        k = int(v * 22); j = int(u * 26); im = mo[k] if k < 8 else rung[int((v - 8 / 22) * 12) % 8] if u < 0 else ban[j] if j < len(ban) else None
        if im: dan(P, im, X + (rx - gx) * 2, Y + (ry - gy) * 2)
    def tia(truoc):      # lông công rời quạt, lượn cong vòng qua hai bên người rồi cắm xuống trước mặt, chạm đất lóe kim sáng
        R = (112 if hx else 100) * 1.6; ox, oy = X + rx * 2, Y + ry * 2
        for i, (gq, goc, tre, xa) in enumerate(TIA[h]):
            w = u - tre; bay = .34; a = np.radians(gq); b = np.radians(goc)
            if w < 0: continue
            x0, y0 = ox + np.sin(a) * R, oy - np.cos(a) * R; ex, ey = (np.cos(b), np.sin(b)) if hx else (np.sin(b), hy * np.cos(b)); x2, y2 = X + xa * ex * NG, Y + xa * ey * SA - 8
            x1, y1 = (x0 * .4 + x2 * .6, min(y0, oy - R * .75) - 10) if hx else (x0 + np.sign(gq) * 46, y0 * .55 + y2 * .45) if hy > 0 else (x0 * .5 + x2 * .5 + np.sign(gq) * 26, y0 * .6 + y2 * .4)
            if (w >= bay * .6) != truoc: continue      # mới rời quạt thì còn ở sau lưng: cuống lông không vắt qua mặt
            if w < bay:
                k = (w / bay) ** 1.5; x, y = [(1 - k) ** 2 * p + 2 * k * (1 - k) * q + k * k * r_ for p, q, r_ in ((x0, x1, x2), (y0, y1, y2))]
                tx, ty = [2 * (1 - k) * (q - p) + 2 * k * (r_ - q) for p, q, r_ in ((x0, x1, x2), (y0, y1, y2))]; g_ = np.arctan2(ty, tx)
                if k < .12: g0 = np.arctan2(-np.cos(a), np.sin(a)); z = k / .12; g_ = g0 + ((g_ - g0 + np.pi) % (2 * np.pi) - np.pi) * z      # lúc mới rời quạt còn chĩa theo nan quạt, rồi xoay theo đường bay
                im = _lc['t'][int(w * 30 + i * 3) % 8].rotate(-np.degrees(g_), expand=True, resample=0); dan(P, im, x - np.cos(g_) * 76 - im.width, y - np.sin(g_) * 76 - im.height)
            elif int((w - bay) * 20) < 10: im = _lc['n'][i % 2][int((w - bay) * 20)]; dan(P, im, x2 - im.width, y2 - im.height)
    quat()
    tia(False)
    if hy < 0: tia(True)
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if hy >= 0: tia(True)


# chiêu 3: khung đâm, khung đưa tay đón ưng, khung hạ tay, mũi giáo, chỗ ưng đậu trên tay (điểm ảnh từ chân)
HT = {'east': (7, 17, 26, (62, -32), (33, -42)), 'south': (6, 13, 24, (4, 26), (34, -37)), 'north': (5, 15, 25, (-2, -70), (33, -45))}
_ht = {}


def hoi_thuong(P, h, X, Y, t):
    if not _ht:
        K = KQ + 'ung_bac/'; nho = lambda a, k: a.resize((round(a.width * k), round(a.height * k)), 0)
        for n, e in (('ngang', 'east'), ('xuong', 'south'), ('len', 'north')): _ht[e] = (doc(K + n + '_bay/*.png')[:6], doc(K + n + '_tan/*.png')[:7 if e == 'south' else 9])
        a = doc(K + 'cao_tan/*.png'); _ht['c'] = [a[i] for i in (0, 4, 5, 6, 7, 8)]; b = doc(K + 'dau_cat2/*.png'); _ht['b'] = [nho(x, .8) for x in b[10:13]]; _ht['d'] = [nho(x, .8) for x in b[:10][::-1]]; _ht['r'] = [nho(x, .8) for x in doc(K + 'dau_tan/*.png')[2:9]]
    f, c, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kb, kd, kh, (mx, my), (ax, ay) = HT[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); u = t - s0[kb]
    lui = -.9 * min(1, max(0, (t - s0[1]) / (s0[kb - 1] - s0[1]))) if u < 0 else -.9 + 1.7 * min(1, u / .07); x, y = X + hx * lui * G_, Y + hy * lui * G_      # lui 0,9 m rồi lướt tới 1,7 m lúc đâm
    xe, ye = X + hx * .8 * G_, Y + hy * .8 * G_; tx, ty = xe + mx * 2, ye + my * 2
    bay, tan = _ht[h]; DI = .50; TR = .17; DX, DY = X + hx * 7 * G_, Y + hy * 7.4 * G_ - (20 if hy > 0 else 70)      # chỗ ưng lớn tan
    def lon():      # ưng lớn tụ từ lông vũ ở mũi giáo, lao đi, cào hai lượt, vút lên rồi rã lông
        if u < .02: return
        w = u - .02; q = min(1, w / DI); k = 1 - (1 - q) ** 1.5; x0, y0 = tx + hx * 30, ty + hy * 24; px, py = x0 + (DX - x0) * k, y0 + (DY - y0) * k - (30 * np.sin(q * np.pi) if hx else 0)
        j = int((w - DI) * 22); im = tan[4 - int(w * 50)] if w < .06 else bay[int(w * 26) % 6] if j < 0 else tan[j + 1] if j + 1 < len(tan) else None
        if im: dan(P, im, px - im.width, py - im.height)
    def cao():
        for i, (d, tr) in enumerate(((4.2, .20), (6.2, .34)) if hx else ((5.2, .22), (7.0, .36))):
            k = int((u - tr) * 20)
            if u >= tr and k < 6: im = _ht['c'][k]; im = im.transpose(0) if i else im; dan(P, im, X + hx * d * G_ - im.width, Y + hy * d * G_ - 34 - im.height)
    def nho_():      # ưng nhỏ hiện từ đám lông, lượn cong về đậu tay, rồi tan thành vài lông vũ
        w = u - DI - TR; td = s0[kh] - s0[kb]; ve = td - .30 - (DI + TR)      # ve: giây bay về tới tay
        if w < 0: return
        px, py = xe + ax * 2, ye + ay * 2; q = min(1, w / ve); k = q * q * (3 - 2 * q) * .5 + q * .5
        if q < 1:
            x1, y1 = (px + DX) / 2 + (0 if hx else 190), min(py, DY) - 70 if hx else (py + DY) / 2; bx, by = [(1 - k) ** 2 * a + 2 * k * (1 - k) * b + k * k * e for a, b, e in ((DX, x1, px), (DY, y1, py))]
            con = (ve - w) * 26; im = _ht['d'][9 - int(con)] if con < 10 else _ht['b'][2 - int(w * 18) % 3]; phai = not hx and w < ve * .38
        else: bx, by = px, py; j = int((u - td) * 16) + 1; im = _ht['d'][-1] if u < td else _ht['r'][j] if j < 7 else None; phai = False
        if im: im = im.transpose(0) if phai else im; dan(P, im, bx - im.width, by - round(84 * .8) * 2)
    if hy < 0: cao(); lon()
    dan(P, f[cur], x - c[0] * 2, y - c[1] * 2)
    if hy >= 0: cao(); lon()
    nho_()


# chiêu 4: khung chỉ trời, khung chém xuống, độ cao đàn nhạn (điểm ảnh); chữ V: (tới trước m, lệch bên m), con đầu đàn trước
TT = {'east': (6, 16, 320), 'south': (6, 13, 420), 'north': (7, 18, 330)}
VV = {'east': [(7.4, 0), (5.4, -1.6), (5.4, 1.6), (3.4, -3.2), (3.4, 3.2)], 'south': [(7.0, 0), (5.2, -1.7), (5.2, 1.7), (3.4, -3.4), (3.4, 3.4)]}; VV['north'] = VV['south']
_tt = {}


def thien_truy(P, h, X, Y, t):
    if not _tt:
        K = KQ + 'lac_nhan/'; nho = lambda a, k=.7: a.resize((round(a.width * k), round(a.height * k)), 0); cat = lambda a, y: Image.composite(a, Image.new('RGBA', a.size), Image.fromarray(np.where(np.arange(a.height)[:, None] < y, 255, 0).astype('uint8').repeat(a.width, 1)))
        r = doc(K + 'canh_rung/*.png')[:8]; _tt['g'] = r[0]; _tt['cam'] = [cat(a, 128) for a in r]; _tt['tan'] = [cat(a, 128) if i < 2 else a for i, a in enumerate(doc(K + 'canh_tan/*.png')[1:13])]; _tt['vong'] = [nho(a, .85) for a in doc(K + 'vong_tan/*.png')[:9]]; _tt['no'] = doc(K + 'no_tan3/*.png')
        for e, n, k in (('east', 'ngang', 7), ('south', 'truoc', 8), ('north', 'sau', 6)): _tt[e] = ([nho(a, .75) for a in doc(K + n + '_bay/*.png')[:6]], [nho(a, .8) for a in doc(K + n + '_bien/*.png')[1:k]])
    f, c, g, s0 = B[h]; hx, hy = HG[h]; kg, kb, H = TT[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); u = t - s0[kb]; v = t - s0[kg]; bay, bien = _tt[h]
    tong = s0[kb] - s0[kg]; truoc = []; sau = []
    for i, (xa, ben) in enumerate(VV[h]):
        gx, gy = (X + xa * NG, Y + ben * SA) if hx else (X + ben * NG, Y + xa * hy * SA)      # chỗ cắm trên đất
        tb = -.10 + i * .085; w = u - tb; roi = len(bien) / 30; cham = roi + .12; vo = .95 - tb + i * .03      # tb: lúc bắt đầu khép cánh
        if w >= cham:
            j = int((w - cham) * 20)
            if j < 9: im = _tt['vong'][j]; dan(P, im, gx - im.width, gy - im.height)
            k = int((w - vo) * 18); j = int((w - cham) * 24); lop = sau if hy < 0 else truoc
            if k < 0: im = _tt['cam'][int((w - cham) * 14) % 8]; r = 2 * (1 if int(w * 40) % 2 else -1) if w - cham < .12 else 0; lop.append((gy, im, gx - im.width + r, gy - 127 * 2, 1))
            elif k < 12: im = _tt['tan'][k]; lop.append((gy, im, gx - im.width, gy - 127 * 2, 1))
            if j < 13: im = _tt['no'][j]; lop.append((gy + 1, im, gx - 110 * 2, gy - 128 * 2, 1))
            continue
        if w >= roi:
            q = (w - roi) / .12; z = H * (1 - q * q); im = _tt['g']
            for dz, al in ((90, .25), (45, .5), (0, 1)):
                if z + dz <= H: (sau if hy < 0 or gy - z - dz - 254 < Y - 60 else truoc).append((gy, im, gx - im.width, gy - z - dz - 127 * 2, al))
            continue
        if v < 0: continue
        if w >= 0: im = bien[int(w * 30)]; lui = 0
        else: q = min(1, v / (tong - .10)); lui = (1 - q) ** 1.5 * 10.5; im = bay[int(v * 15 + i * 2) % 6]      # bay từ sau lưng tới, chậm dần trên đầu địch
        y = gy - H - round(60 * .7) * 2 + 5 * np.sin(t * 9 + i * 1.7); px, py = (gx - lui * NG, y) if hx else (gx, y - lui * hy * SA * 1.4)
        sau.append((gy - 1000, im, px - im.width, py - im.height + 42, 1))
    for _, im, x, y, al in sorted(sau, key=lambda z: z[0]): dan(P, im, x, y, al)
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    for _, im, x, y, al in sorted(truoc, key=lambda z: z[0]): dan(P, im, x, y, al)


# chiêu 5: khung giơ tay gọi phượng, khung phóng giáo, lòng bàn tay (điểm ảnh từ chân), chỗ phượng vỗ cánh trên đầu (điểm ảnh màn hình từ chân), xa (m)
KP = {'east': (3, 11, (20, -66), (-30, -330), 7.0), 'south': (3, 15, (30, -62), (0, -330), 8.6), 'north': (3, 15, (24, -50), (0, -340), 7.6)}
_kp = {}


def kim_phuong(P, h, X, Y, t):
    if not _kp:
        K = KQ + 'kim_phuong/'; nho = lambda a, k=.8: a.resize((round(a.width * k), round(a.height * k)), 0); d = lambda n, I=None: [nho(a) for a in (lambda F: F if I is None else [F[i] for i in I])(doc(K + n + '/*.png'))]
        _kp['east'] = (d('ngang_tu', [13, 12, 11, 10, 9, 5, 4, 3, 2, 1]), d('ngang_bay')[:16], d('ngang_luot')[1:])
        _kp['south'] = (d('truoc_tu', [15, 14, 13, 12, 11, 6, 5, 4, 3, 2, 1]), d('truoc_bay')[:16], d('truoc_lao', [2, 4, 5, 6, 7]) + [a.transpose(0) for a in d('ngang_luot', [2, 3, 4, 5, 6, 7, 8, 9, 10, 11])])
        _kp['north'] = (d('sau_tu', [13, 12, 11, 10, 9, 6, 5, 4, 3, 2, 1]), d('sau_bay')[:16], d('sau_luot')[2:])
        _kp['no'] = d('no_tan', [2, 3, 4, 5]) + d('no_vo0', [1, 2, 2]) + d('no_tan', [7]) + d('no_vo0')[4:14]; L = KQ + 'lac_nhan/'; _kp['tia'] = [nho(a, 1.2) for a in doc(L + 'no_tan3/*.png')]; _kp['vong'] = [nho(a, 1.5) for a in doc(L + 'vong_tan/*.png')[:10]]
    f, c, g, s0 = B[h]; hx, hy = HG[h]; kg, kb, (ax, ay), (cx, cy), xa = KP[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); v = t - s0[kg] - .04; u = t - s0[kb]; tu, bay, lao = _kp[h]
    GX, GY = X + hx * xa * NG, Y + hy * xa * SA; LAO = .42 if h != 'south' else .46; cao_ = lambda im, x, y: dan(P, im, x - im.width, y - im.height)
    def phuong():      # phượng tụ từ lông vũ bay lên khỏi lòng bàn tay, vỗ cánh trên đầu, rồi lao theo mũi giáo
        if v < 0 or u >= LAO: return
        hx0, hy0 = X + ax * 2, Y + ay * 2; px, py = X + cx, Y + cy
        if u < 0:
            q = min(1, v / .42); k = 1 - (1 - q) ** 2; j = int(v * 20); im = tu[j] if j < len(tu) else bay[int((v - len(tu) / 20) * 25) % 16]; cao_(im, hx0 + (px - hx0) * k, hy0 + (py - hy0) * k + 6 * np.sin(v * 5) * q); return
        for tre, al in ((.07, .22), (.035, .45), (0, 1)):
            w = u - tre
            if w < 0: continue
            q = (w / LAO) ** 1.35
            if hx: p0, p1, p2 = (px, py), (X + 190, Y - 420), (GX - 110, GY - 120); im = lao[min(len(lao) - 1, int(w * 34))]
            elif hy > 0: p0, p1, p2 = (px, py), (X + 440, Y - 300), (GX + 100, GY - 130); j = int(w * 28); im = lao[min(j, 14)]
            else: p0, p1, p2 = (px, py), (X, Y - 620), (GX, GY - 120); im = lao[min(len(lao) - 1, int(w * 30))]
            x, y = [(1 - q) ** 2 * a + 2 * q * (1 - q) * b + q * q * e for a, b, e in zip(p0, p1, p2)]
            if hx: tx, ty = [2 * (1 - q) * (b - a) + 2 * q * (e - b) for a, b, e in zip(p0, p1, p2)]; im = im.rotate(-np.degrees(np.arctan2(ty, tx)) * min(1, w / .12) * .85, expand=True, resample=0)
            elif hy > 0 and j >= 5: tx, ty = [2 * (1 - q) * (b - a) + 2 * q * (e - b) for a, b, e in zip(p0, p1, p2)]; im = im.rotate(180 - np.degrees(np.arctan2(ty, tx)), expand=True, resample=0)
            dan(P, im, x - im.width, y - im.height, al)
    def no():      # chạm đất: vòng sáng, tia lông, đôi cánh ánh sáng bung lên rồi rã thành mưa lông vũ
        w = u - LAO
        if w < 0: return
        j = int(w * 20); k = int(w * 24); n = int(w * 17)
        if j < 10: cao_(_kp['vong'][j], GX, GY)
        if n < len(_kp['no']): im = _kp['no'][n]; dan(P, im, GX - im.width, GY - round(218 * .8) * 2)
        if k < len(_kp['tia']): dan(P, _kp['tia'][k], GX - 110 * 2.4, GY - 128 * 2.4)
    if 0 <= v < .45: im = _kp['vong'][int(v * 22)]; cao_(im, X - (40 if hx else 0), Y)
    truoc = hy > 0 and u > LAO * .45
    if not truoc: phuong()
    if hy < 0: no()
    dan(P, f[cur], X - c[0] * 2, Y - c[1] * 2)
    if truoc: phuong()
    if hy >= 0: no()


CHIEU = {'5': ('kn5_kim_phuong', 'Kim Phượng Phá Thiên', kim_phuong), '4': ('kn4_thien_truy', 'Thiên Thương Trụy', thien_truy), '3': ('kn3_hoi_thuong', 'Phi Long Hồi Thương', hoi_thuong), '2': ('kn2_thuong_lam', 'Bách Điểm Thương Ảnh', long_cong), '1': ('kn1_xuyen_van', 'Long Thương Xuyên Vân', xuyen_van)}
NHIP1 = {'east': [.1, .05, .06, .09, .05, .05, .05, .10, .05, .05, .05, .06, .30] + [.06, .06] + [.10] * 5 + [.07, .07, .08, .08, .1],
         'south': [.1, .05, .06, .09, .04, .05, .05, .10, .045, .045, .045, .045, .045, .05, .28, .05, .05, .07] + [.11] * 4 + [.07, .07, .08, .08, .1],
         'north': [.1, .06, .07, .05, .05, .05, .10, .05, .05, .05, .06, .24, .05, .05, .06, .07] + [.10] * 4 + [.07, .07, .08, .08, .1]}
NHIP2 = {'east': [.1] + [.055] * 8 + [.07] * 10 + [.07, .05, .05, .06] + [.15] * 3 + [.08, .08, .1],
         'south': [.1] + [.055] * 9 + [.06] + [.065] * 10 + [.07, .06, .045, .05] + [.09] * 4 + [.08, .08, .1],
         'north': [.1] + [.065] * 7 + [.08] * 7 + [.06, .05, .05, .05, .05, .05] + [.16] * 2 + [.09, .08, .1]}
NHIP3 = {'east': [.08] + [.06] * 5 + [.06, .04, .05, .06] + [.07] * 7 + [.06] + [.10] * 8 + [.08, .1],
         'south': [.08] + [.06] * 4 + [.06] + [.05, .06] + [.10] * 5 + [.07] + [.085] * 10 + [.07, .1],
         'north': [.08] + [.07] * 3 + [.06] + [.05, .06] + [.085] * 7 + [.06] + [.06] + [.09] * 9 + [.06, .07, .1]}
NHIP4 = {'east': [.08] + [.05] * 5 + [.10] * 8 + [.05, .05, .05, .06] + [.12] * 7 + [.12, .08, .08, .1],
         'south': [.08] + [.06] * 5 + [.12] * 7 + [.05, .05, .06] + [.115] * 9 + [.08, .1],
         'north': [.08] + [.05] * 6 + [.09] * 9 + [.05, .05, .05, .06] + [.12] * 6 + [.12, .08, .1]}
NHIP5 = {'east': [.08, .06, .06] + [.13] * 7 + [.08, .05] + [.11] * 14 + [.08, .1],
         'south': [.08, .06, .06] + [.10] * 11 + [.06, .05] + [.14] * 11 + [.07, .1],
         'north': [.08, .06, .07] + [.10] * 10 + [.05, .05, .05] + [.14] * 11 + [.07, .1]}
KH = {'5': ([('east', 880, 250, 640, 'ngang'), ('south', 800, 340, 515, 'xuống'), ('north', 560, 280, 790, 'lên')], 860), '4': ([('east', 800, 200, 520, 'ngang'), ('south', 620, 310, 380, 'xuống'), ('north', 620, 310, 620, 'lên')], 700), '3': ([('east', 800, 210, 420, 'ngang'), ('south', 560, 220, 250, 'xuống'), ('north', 560, 220, 540, 'lên')], 620), '2': ([('east', 800, 350, 420, 'ngang'), ('south', 520, 260, 330, 'xuống'), ('north', 520, 260, 520, 'lên')], 620), '1': ([('east', 860, 200, 420, 'ngang'), ('south', 460, 230, 330, 'xuống'), ('north', 460, 230, 540, 'lên')], 620)}
B = {}
CHO = lambda f: (120 + (f.width - 240) // 2, 176 + (f.height - 240) // 2)


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/kim_giao_nu/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, CHO(f[0]), g, [sum(g[:i]) for i in range(len(g))])
    O, CH = KH[so]; A = []
    for k in range(int((max(sum(b[2]) for b in B.values()) + (.5 if so == '2' else .3)) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), CH), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, CH)); ve(P, h, X, Y, k * DT); W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/giao_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
    for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
    V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(len(A))
    if 'so' in sys.argv:      # cạnh giáo nam
        N = Image.open(f'gen_ai/tong_hop/giao_nam_chieu{so}.gif'); Q = []; M = []
        for k in range(N.n_frames): N.seek(k); n = N.convert('RGB'); M += [n] * max(1, round(N.info['duration'] / 30))
        for k in range(max(len(M), len(A))):
            n = M[min(k, len(M) - 1)]; a = A[min(k, len(A) - 1)]; W = Image.new('RGB', (max(n.width, a.width), n.height + a.height + 6), (30, 36, 28)); W.paste(n, (0, 0)); W.paste(a, (0, n.height + 6)); Q.append(W.quantize(220, dither=0))
        Q[0].save(f'gen_ai/tong_hop/giao_nam_nu_chieu{so}.gif', save_all=True, append_images=Q[1:], duration=30, loop=0)
