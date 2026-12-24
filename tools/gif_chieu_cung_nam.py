"""Ảnh động 5 chiêu Mộc cung nam, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_cung_nam.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]"""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
KQ = 'gen_ai/ket_qua/moc/'; CH = (88, 144)      # chân trong khung 176


def nho(a, k): return a.resize((round(a.width * k), round(a.height * k)), 0)


def dep(a, kx, ky): return a.resize((round(a.width * kx), round(a.height * ky)), 0)


# chiêu 1: khung nhún nhảy / chạm đất / buông tên, đầu mũi tên lúc tấn (điểm ảnh từ chân), (chỗ tâm sói hiện ra m, cao), chỗ đáp cuối (m), kẻ địch dọc đường (m)
TH = {'east': (2, 6, 14, (40, -44), (2.9, -50), 9.6, (4.0, 6.2)), 'south': (1, 6, 14, (2, -30), (4.8, -32), 10.2, (6.0, 8.2)), 'north': (2, 8, 14, (0, -88), (4.4, -56), 10.4, (5.2, 7.6))}
LUI = 1.4; V_SOI = 12.; CS = .9      # m lùi lại; m/giây sói chạy; cỡ sói
NHAY = {'east': [2, 4, 5, 6, 7, 9, 10, 11], 'south': [1, 2, 4, 6, 8, 9, 10, 11], 'north': [1, 3, 5, 6, 7, 9, 10, 11]}      # nhún, bay bổng, 2 khung cuối: đáp nhẹ
TAN = {'east': ('ngang_tan3', (6, 7, 8, 9, 10, 11, 12, 13)), 'south': ('xuong_tan2', (5, 7, 8, 9, 10, 11, 12, 13)), 'north': ('len_tan3', (3, 4, 5, 6, 7, 8, 9, 10))}
_th = {}; RUNG = {}


def truy_hon(P, h, X, Y, t):
    if not _th:
        K = KQ + 'soi_nha/'
        for e, n in (('east', 'ngang'), ('south', 'xuong'), ('north', 'len')):
            T = doc(K + TAN[e][0] + '/*.png'); ta = TAN[e][1]; V = doc(K + n + '_nhay/*.png')
            _th[e] = [[nho(x, CS) for x in z] for z in ([T[i] for i in (ta[3], ta[2], ta[1], ta[0])], doc(K + n + '_chay/*.png')[:12], [V[i] for i in NHAY[e]], [T[i] for i in ta])]
        _th['v'] = [nho(x, .5) for x in doc(KQ + 'soi_gio/vong_tu/*.png')[:12]]; _th['t'] = Image.open('chien_dau/ten_bay.png').convert('RGBA'); _th['n'] = [nho(x, .7) for x in doc(K + 'net_go/*.png')[:6]]
        g = doc(K + 'vong_go/*.png'); _th['o'] = [g[i] for i in (11, 10, 9, 8, 7, 6, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]; _th['on'] = [g[i] for i in (4, 5, 6, 7, 8, 9, 10, 11)]
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; k0, k1, kb, (mx, my), (d0, cao), dm, dich = TH[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    q = min(1, max(0, (t - s0[k0]) / (s0[k1] - s0[k0]))); truot = min(1, max(0, (t - s0[k1]) / .16)); u = t - s0[kb] + 1e-6
    lui = LUI * (.8 * q + .14 * (1 - (1 - truot) ** 2)) + .18 * (1 - (1 - min(1, max(0, u) / .16)) ** 2)      # bật lùi, chạm đất trượt thêm, buông tên thì lùi nhẹ
    x, y = X - hx * lui * G_, Y - hy * lui * G_; tx, ty = x + mx * 2, y + my * 2
    hien, chay, nhay, tan = _th[h]; CT = .05; TV = .40; DV = 2.4; T1 = (dm - DV - d0) / V_SOI; TC = T1 + TV; DUNG = .20      # TV: giây bay bổng; DUNG: đứng yên sau khi đáp
    RUNG[h] = 4 * (1 - (u - CT - TC) / .15) if 0 <= u - CT - TC < .15 else 0
    def tu():      # gió lá xoáy tụ vào mũi tên lúc nín thở
        v = t - s0[k1] - .06; k = int(v / max(.01, s0[kb] - s0[k1] - .06) * 12)
        if 0 <= v and k < 12 and u < 0: im = _th['v'][k]; dan(P, im, tx - im.width, ty - im.height)
    def vong_ten():      # vòng bút lông mở ra quanh đường tên
        k = int(u * 24)
        if 0 <= u and k < 8: z = .45 + .05 * k; im = dep(_th['on'][k], z * (.42 if hx else 1), z * (1 if hx else .62)); dan(P, im, tx + hx * 44 - im.width, ty + (84 if hy > 0 else -40 if hy < 0 else 0) - im.height)
    def soi():
        if u < 0: return
        if u < CT: im = _th['t'] if hx else _th['t'].rotate(90 if hy < 0 else -90, expand=True); d = u * 30 * G_ + (44 if hy > 0 else 0); dan(P, im, tx + hx * d - im.width, ty + hy * d - im.height); return
        w = u - CT; k = int(w * 34); z = 0
        if w < T1: d = d0 + V_SOI * w; im = hien[k] if k < 4 else chay[int((w - 4 / 34) * 24) % 12]
        elif w < TC: p = (w - T1) / TV; d = dm - DV + DV * p; z = 44 * np.sin(p * np.pi); im = nhay[min(5, int(p * 6))]
        elif w < TC + DUNG: d = dm; im = nhay[6 if w < TC + .08 else 7]
        else: d = dm; j = int((w - TC - DUNG) * 15); im = tan[j] if j < len(tan) else None
        if im: dan(P, im, X + hx * d * G_ - im.width, Y + hy * d * G_ + cao * 2 - z - im.height)
    def net():      # sói lướt qua từng kẻ địch: một nét bút gió vắt ngang, rụng vài lá trúc
        for i, m in enumerate(dich):
            w = u - CT - (m - d0) / V_SOI; k = int(w * 18)
            if w >= 0 and k < 6: im = _th['n'][k]; im = im.transpose(1) if i else im; dan(P, im, X + hx * m * G_ - im.width, Y + hy * m * G_ - 64 - im.height)
    def vong():      # vòng trăng bút lông tự vẽ ra sau lưng sói lúc bay bổng, khép kín đúng lúc đáp, rồi gỡ dần
        w = u - CT - T1 - TV * .35; k = int(w / (TV * .65) * 6) if w < TV * .65 else 6 + int((w - TV * .65) * 20)
        if w >= 0 and k < 18: im = nho(_th['o'][k], 1.25); dan(P, im, X + hx * (dm + .2) * G_ - im.width, Y + hy * dm * G_ + cao * 2 - 16 - im.height)
    if hy < 0: vong(); tu(); net(); soi(); vong_ten()
    if hy > 0: vong_ten()
    dan(P, f[cur], x - CH[0] * 2, y - CH[1] * 2)
    if hy >= 0: tu(); hx and vong_ten(); vong(); net(); soi()


# chiêu 2: khung buông mũi cuối, đầu mũi tên (điểm ảnh từ chân), độ cao chuỗi ngọc, [(chỗ ngọc m, lệch ngang px)]; viên cuối nở hoa lớn
LC = {'east': (41, (45, -44), -88, [(3.4, -14), (4.9, 14), (6.4, -14), (7.9, 14), (9.9, 0)]), 'south': (38, (2, -30), -60, [(4.2, -58), (5.8, 58), (7.5, -58), (9.1, 58), (11.4, 0)]),
      'north': (40, (0, -90), -90, [(4.4, -58), (6., 58), (7.7, -58), (9.3, 58), (11.6, 0)])}
V_TEN = 32.; V_CUOI = 19.      # m/giây: mũi bắn nhanh, mũi cuối xâu chuỗi
_lc = {}


def lien_chau(P, h, X, Y, t):
    if not _lc:
        K = KQ + 'lien_chau/'
        for k, d in (('ten', 'tnho_bay'), ('cuoi', 'ten_bay'), ('chau', 'chau_xoay1'), ('nu', 'hnho1_khep'), ('roi', 'hnho1_tan'), ('NU', 'hoa_khep2'), ('ROI', 'hoa_tan2'), ('lua', 'lua_go')): _lc[k] = doc(K + d + '/*.png')
        _lc['o'] = [doc(KQ + 'soi_nha/vong_go/*.png')[i] for i in (4, 5, 6, 7, 8, 9, 10, 11)]
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kb, (mx, my), cao, ngoc = LC[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    tx, ty = X + mx * 2, Y + my * 2; xoay = lambda im: im if hx else im.rotate(90 if hy < 0 else -90, expand=True); u = t - s0[kb] + 1e-6; d0 = (tx - X) * hx / G_ if hx else (ty - Y - cao) * hy / G_; NHO = (50 if hy <= 0 else 110) / G_; toi = lambda m: max(.01, m - d0 - NHO) / V_CUOI      # NHO: mũi tên cuối hiện ra ngay trước cung
    cho = lambda m, l: (X + hx * m * G_ + (0 if hx else l), Y + hy * m * G_ + cao + (l if hx else 0))      # chỗ viên ngọc trên ảnh
    def giua(im, x, y): dan(P, im, x - im.width, y - im.height)
    def ten_nhanh():
        for i, (m, l) in enumerate(ngoc):
            w = t - s0[1 + 6 * i]; T = (m - d0) / V_TEN
            if 0 <= w < T: p = w / T; x1, y1 = cho(m, l); im = xoay(_lc['ten'][int(t * 30) % 8]); giua(im, tx + (x1 - tx) * p, ty + (y1 - ty) * p)
    def lua():      # sợi lụa mảnh trải theo mũi cuối, xâu qua chuỗi ngọc rồi nhạt dần
        if u < 0: return
        dai = ngoc[-1][0] - d0; v = (u - toi(ngoc[-1][0]) - .12) * 20; k = 0 if v < 0 else int(v)
        if k > 11: return
        im = _lc['lua'][k]; n = min(im.width, round(dai * G_ / 2)); lo = min(n, round((u * V_CUOI + NHO) * G_ / 2)); im = im.crop((0, 0, max(1, lo), im.height)); im = xoay(im)
        if hx: dan(P, im, tx, Y + cao - im.height)
        else: dan(P, im, X - im.width, ty if hy > 0 else ty - im.height * 2)
    def chuoi():
        for i, (m, l) in sorted(enumerate(ngoc), key=lambda a: cho(*a[1])[1]):
            den = s0[1 + 6 * i] + (m - d0) / V_TEN; w = t - den; b = u - toi(m); x, y = cho(m, l); lon = i == 4
            if w < 0: continue
            if b < 0: im = _lc['chau'][int((t + i * .11) * 20) % 12]; z = (.5, .75, 1)[min(2, int(w * 30))]; giua(nho(im, z) if z < 1 else im, x, y + 4 * np.sin(t * 5 + i)); continue
            nu, roi = (_lc['NU'], _lc['ROI']) if lon else (_lc['nu'], _lc['roi']); n = 12 if lon else 8; tn = n / (34 if lon else 40); giu = .28 if lon else .10; a = 6 if lon else 5
            if b < tn: im = nu[n - int(b / tn * n)]
            elif b < tn + giu: im = nu[0]
            else: j = a + int((b - tn - giu) * 20); im = roi[j] if j < (14 if lon else 10) else None
            if im: giua(im, x, y)
    def ten_cuoi():
        d = u * V_CUOI + NHO
        if 0 <= u and d < ngoc[-1][0] - d0: im = xoay(_lc['cuoi'][int(t * 30) % 8]); giua(im, tx + hx * d * G_, ty + hy * d * G_)
    def vong_ten():
        k = int(u * 24)
        if 0 <= u and k < 8: z = .4 + .04 * k; im = dep(_lc['o'][k], z * (.42 if hx else 1), z * (1 if hx else .62)); giua(im, tx + hx * 40, ty + (70 if hy > 0 else -36 if hy < 0 else 0))
    b = u - toi(ngoc[-1][0]); RUNG[h] = 3 * (1 - b / .15) if 0 <= b < .15 else 0
    if hy < 0: lua(); chuoi(); ten_nhanh(); ten_cuoi(); vong_ten()
    if hy > 0: vong_ten(); ten_nhanh(); lua(); chuoi(); ten_cuoi()
    dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    if hx: ten_nhanh(); vong_ten(); lua(); chuoi(); ten_cuoi()


# chiêu 3: khung buông tên, điểm tên rời cung (điểm ảnh từ chân), tâm trận trúc (m), [góc các khóm trên vòng: 3 khóm đầu là chỗ 3 mũi tên cắm]
TL = {'east': (11, (45, -40), 7.0, [240, 0, 120, 180, 300, 60]), 'south': (9, (0, -20), 8.6, [170, 90, 10, 218, 322, 130]), 'north': (11, (0, -88), 8.0, [190, 270, 350, 142, 38, 230])}
VX, VY, TIEN = 150, 74, .5      # bán kính vòng trúc trên ảnh; m bước tới lúc quét chân
_tl = {}


def truc_lam(P, h, X, Y, t):
    if not _tl:
        K = KQ + 'truc_lam/'; g = doc(KQ + 'soi_nha/vong_go/*.png')
        for k, n, a in (('A', 'nho1', 3), ('B', 'nho5', 2)): d = doc(f'{K}{n}_thu/*.png')[:12]; _tl[k] = (d[::-1], doc(f'{K}{n}_dua/*.png')[:12], doc(f'{K}{n}_roi1/*.png')[a:11])
        _tl['ten'] = doc(KQ + 'lien_chau/tnho_bay/*.png')[:8]; _tl['gio'] = [dep(x, .95, .55) for x in doc(K + 'gio_xoay/*.png')[1:16]]; _tl['o'] = [dep(g[i], .42, .2) for i in (4, 5, 6, 7, 8, 9, 10, 11)]
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kb, (mx, my), tam, goc = TL[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    q = min(1, max(0, (t - s0[1]) / (s0[6] - s0[1]))); q = q * q * (3 - 2 * q); x, y = X + hx * TIEN * G_ * q, Y + hy * TIEN * G_ * q; u = t - s0[kb] + 1e-6
    cx, cy = X + hx * tam * G_, Y + hy * tam * G_; tx, ty = x + mx * 2, y + my * 2; BAY = .20; XOAY = .62; NO = 1.32
    cho = lambda i: (cx + VX * np.cos(np.radians(goc[i])), cy + VY * np.sin(np.radians(goc[i])))
    def ten():
        for i in range(3):
            x1, y1 = cho(i); p = u / BAY
            if 0 <= p < 1: a = np.degrees(np.arctan2(-(y1 - ty), x1 - tx)); im = _tl['ten'][int(t * 30) % 8].rotate(a, expand=True); dan(P, im, tx + (x1 - tx) * p - im.width, ty + (y1 - ty) * p - im.height)
    def khom(i):      # một khóm trúc: vòng mực loang, mọc lên, nghiêng theo gió, vỡ thành lá
        x1, y1 = cho(i); w = u - BAY - (0 if i < 3 else .10 + .05 * (i - 3)); moc, dua, roi = _tl['A' if i % 2 == 0 else 'B']; lat = np.cos(np.radians(goc[i])) < -.1
        if w < 0: return
        k = int(w * 22)
        if k < 8: im = _tl['o'][k]; dan(P, im, x1 - im.width, y1 - im.height)
        if u >= NO: j = int((u - NO) * 20); im = roi[j] if j < len(roi) else None
        elif w < .30: im = moc[int(w / .30 * 12)]
        else: im = dua[int(max(0, u - XOAY + .05 * (i % 3)) * 17) % 12]
        if im: im = im.transpose(0) if lat else im; dan(P, im, x1 - im.width, y1 - 336)
    def gio():
        k = int((u - XOAY) * 20)
        if 0 <= u - XOAY and k < 15: im = _tl['gio'][k]; dan(P, im, cx - im.width, cy - 46 - im.height)
    RUNG[h] = 3 * (1 - (u - NO) / .15) if 0 <= u - NO < .15 else 0
    thu = sorted(range(len(goc)), key=lambda i: cho(i)[1]); sau = [i for i in thu if cho(i)[1] < cy]; truoc = [i for i in thu if cho(i)[1] >= cy]
    if hx: dan(P, f[cur], x - CH[0] * 2, y - CH[1] * 2)
    [khom(i) for i in sau]; gio(); [khom(i) for i in truoc]; ten()
    if hy: dan(P, f[cur], x - CH[0] * 2, y - CH[1] * 2)      # người luôn nổi trên trúc và lá


# chiêu 4: khung bật nhảy / buông tên / chạm đất, đầu mũi tên lúc ở trên không (điểm ảnh từ chân), chỗ hươu hiện ra (m, cao điểm ảnh), chỗ tên cắm và hươu đáp (m), ảnh hươu
LL = {'east': (3, 11, 13, (46, -28), (3.2, 170), 8.2, 'ngang'), 'south': (3, 9, 12, (4, -16), (10.6, 36), 12.4, 'xuong'), 'north': (3, 9, 12, (0, -90), (7.5, 90), 12., 'len')}
CAO = {'east': 150, 'south': 150, 'north': 100}      # nhảy cao (điểm ảnh trên ảnh)
VONG_CO = [(0, 118, 46, 7), (1, 212, 88, 12)]      # (0: lúc đáp, 1: lúc gõ móng; bán kính ngang, dọc, số khóm hoa)
_ll = {}


def linh_loc(P, h, X, Y, t):
    if not _ll:
        K = KQ + 'linh_loc/'; g = doc(KQ + 'soi_nha/vong_go/*.png')
        for e, n in (('east', 'ngang'), ('south', 'xuong'), ('north', 'len')): v = doc(f'{K}{n}_roi1/*.png'); _ll[e] = ([v[i] for i in (7, 6, 5, 4)], doc(f'{K}{n}_bay/*.png')[:12], doc(f'{K}{n}_dap/*.png'), v[4:11])
        _ll['co'] = [(doc(f'{K}hoa{i}_thu/*.png')[11::-1], doc(f'{K}hoa{i}_roi/*.png')[4:11]) for i in (0, 3)]
        _ll['ten'] = doc(KQ + 'lien_chau/tnho_bay/*.png')[:8]; _ll['o'] = [[dep(g[i], z, z * .42) for i in (4, 5, 6, 7, 8, 9, 10, 11)] for z in (.5, 1.5, 2.1)]
    f, g, s0 = B[h]; hx, hy = HG[h]; G_ = NG if hx else SA; kn, kb, kd, (mx, my), (d0, z0), dm, _ = LL[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0)
    u = t - s0[kb] + 1e-6; a = min(1, max(0, (t - s0[kn]) / .34)); b = min(1, max(0, (u - .12) / (s0[kd] - s0[kb] - .12))); z = CAO[h] * (1 - (1 - a) ** 2) * (1 - b ** 2)
    tx, ty = X + mx * 2, Y - z + my * 2; hien, bay, dap, roi = _ll[h]; BAY = .13; LUON = .46; DAP = BAY + .05 + LUON;      # tên bay xuống cắm đất, rồi hươu từ trên cao lướt xuống đúng chỗ đó
    GO = DAP + .62; TAN = GO + .42
    cho = lambda p: (X + hx * (d0 + (dm - d0) * p) * G_, Y + hy * (d0 + (dm - d0) * p) * G_, z0 * (1 - p * p))
    RUNG[h] = max([k * (1 - (u - m) / .15) for m, k in ((DAP, 4), (GO, 3)) if 0 <= u - m < .15], default=0)
    cx, cy, _ = cho(1)
    def ten():
        p = u / BAY
        if 0 <= p < 1: gx, gy = cx - tx, cy - ty; im = _ll['ten'][int(t * 30) % 8].rotate(np.degrees(np.arctan2(-gy, gx)), expand=True); dan(P, im, tx + gx * p - im.width, ty + gy * p - im.height)
    def huou():
        w = u - BAY - .05
        if w < 0: return
        x, y, zz = cho(min(1, w / LUON))
        if w < .11: im = hien[min(3, int(w / .11 * 4))]
        elif w < LUON: im = bay[int((w - .11) * 24) % 12]
        elif u < GO: v = u - DAP; im = dap[min(5, int(v * 22)) if v < .36 else (13, 14, 15)[min(2, int((v - .36) / .087))]]      # đáp nhẹ, đứng yên, nhấc một móng
        elif u < TAN: im = dap[16 if u < GO + .12 else 10]
        else: k = int((u - TAN) * 16); im = roi[k] if k < len(roi) else None
        if im: dan(P, im, x - im.width, y - zz - 2 * im.height + 16)
    def dat():
        for i, m in enumerate((BAY, DAP, GO)):
            k = int((u - m) * (18 if i else 26))
            if 0 <= u - m and k < 8: im = _ll['o'][i][k]; dan(P, im, cx - im.width, cy - im.height)
    L = []
    for j, (tr, rx, ry, n) in enumerate(VONG_CO):
        for i in range(n):
            g0 = 360 / n * (i + .5 * (j % 2)); x, y = cx + rx * np.cos(np.radians(g0)), cy + ry * np.sin(np.radians(g0)); w = u - (GO if tr else DAP) - rx / 1100 - .012 * (i * 7 % 5)
            if w < 0: continue
            moc, tan = _ll['co'][(i + j) % 2]; v = u - TAN - .10 - rx / 1500
            im = moc[min(len(moc) - 1, int(w * 40))] if v < 0 else tan[int(v * 14)] if int(v * 14) < len(tan) else None
            if im: L.append((y, im.transpose(0) if i % 2 else im, x))
    L.sort(key=lambda a: a[0]); co = lambda q: [dan(P, im, x - im.width, y - 2 * im.height + 16) for y, im, x in L if q(y)]
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - z - CH[1] * 2)
    if hx: nguoi()
    dat(); co(lambda y: y < cy); huou(); co(lambda y: y >= cy); ten()
    if hy: nguoi()      # người luôn nổi trên hươu


# chiêu 5: khung nâng cung qua đầu / bắt đầu giương / buông tên, lòng cung thần cách chân (điểm ảnh, dọc hướng bắn), tâm cung cao (điểm ảnh, chỉ góc ngang), chỗ rơi (m), bán kính vùng rơi
VT = {'east': (6, 9, 23, 104, 206, 9.4, (190, 78)), 'south': (4, 9, 21, 74, 0, 14.6, (200, 84)), 'north': (6, 10, 23, 236, 0, 14.6, (200, 84))}
SO_TEN = 110; XA = 1.05; BAY5 = .34      # số tên, thời gian tuôn, thời gian một mũi bay tới nơi
MAY = {'east': [(3.7, 210, 'may3'), (5.6, 96, 'may4'), (6.4, 250, 'mayb')], 'south': [(5.4, 0, 'mayb'), (7.9, -70, 'may4'), (9.0, 80, 'may3')], 'north': [(8.6, 70, 'mayb'), (10.6, -80, 'may3'), (11.6, 90, 'may4')]}      # (cách chân m, cao hoặc lệch ngang, loại mây)
_vt = {}


def van_tien(P, h, X, Y, t):
    hx, hy = HG[h]; K = KQ + 'van_tien/'
    if not _vt:
        g = lambda n: doc(f'{K}{n}/*.png')
        _vt.update(keo=g('cung_keo1'), tho=g('cung_tho')[:12], tan=g('cung_tan1'), tN=g('tienN_bay')[5:13], tL=g('tienL_bay')[:8], no=g('no_khep')[10::-1], xoay=[g('no_xoay')[i] for i in (0, 1, 2, 3, 4, 7, 8, 9, 10, 11)], hoa=[doc(f'{KQ}linh_loc/hoa{i}_roi/*.png')[5:12] for i in (0, 3)], cam=doc(K + 'tienN_bay/*.png')[0])
        for m in ('may3', 'may4', 'mayb'): _vt[m] = (g(m + '_tu')[9::-1], g(m + ('_re' if m == 'mayb' else '_re3')))
        R = np.random.default_rng(5); q = R.random((SO_TEN, 5)); q[:26, 1] = (R.permutation(26) + .5) / 26; _vt['so'] = q; _vt['xt'] = {}
    if h not in _vt: _vt[h] = {n: [a.transpose(Image.ROTATE_270 if hy > 0 else Image.ROTATE_90) if hy else a for a in _vt[n]] for n in ('keo', 'tho', 'tan')}
    f, g_, s0 = B[h]; kg, kk, kb, dl, cao, dm, (rx, ry) = VT[h]; cur = max([i for i in range(len(g_)) if s0[i] <= t + 1e-6], default=0); C = _vt[h]; S = _vt['so']
    u = t - s0[kb] + 1e-6; G_ = NG if hx else SA; cx, cy = X + hx * dm * G_, Y + hy * dm * G_; TL = XA + .10; NO = TL + .20
    RUNG[h] = max([k * (1 - (u - m) / d) for m, k, d in ((0, 5, .16), (NO, 8, .24)) if 0 <= u - m < d], default=2 if .3 < u < XA + BAY5 else 0)
    # điểm trên cung thần: dọc hướng bắn a (0 = lòng cung, âm = lùi về dây), ngang b
    def diem(a, b): return (X + dl + a, Y - cao - 22 + b) if hx else (X + b, Y + hy * (dl + a))
    def quay(im, dx, dy):
        k = round(np.degrees(np.arctan2(-dy, dx)) / 5) * 5; key = (id(im), k)
        if key not in _vt['xt']: _vt['xt'][key] = im.rotate(k, expand=True)
        return _vt['xt'][key]
    def cung():
        T0 = s0[kg] + .05; T1 = s0[kk]; T2 = s0[kb]
        if t < T0: return
        if t < T0 + .33: im, w = C['tan'][10 - min(5, int((t - T0) / .055))], 1
        elif t < T1: im, w = C['tho'][int(t * 12) % 12], 1
        elif u < 0: im, w = C['keo'][4 + min(12, int((t - T1) / (T2 - T1 - .12) * 12))], 0
        elif u < .09: im, w = C['keo'][(12, 8, 6)[int(u / .03)]], 0
        elif u < TL: im, w = C['tho'][int(t * 24) % 12], 1
        else:
            k = int((u - TL) * 18) + 5
            if k > 11: return
            im, w = C['tan'][k], 1
        a0 = 136 if w else 216; W, H = (176 if w else 232), 256      # mép phải của lòng cung trong khung gốc
        px, py = diem(0, 0)
        if hx: dan(P, im, px - a0 * 2, py - H)
        elif hy > 0: dan(P, im, px - H, py - a0 * 2)
        else: dan(P, im, px - H, py - (W - a0) * 2)
    def may(sau):
        for d, o, n in MAY[h]:
            x, y = (X + d * NG, Y - o) if hx else (X + o, Y + hy * d * SA); tu, re = _vt[n]; v = u - .02 - d * .018; k = int((t - s0[kk] - .25 - d * .03) * 14)
            if v < 0 and k >= 0: im = tu[min(len(tu) - 1, k)]
            elif v >= 0 and v * 15 < len(re): im = re[int(v * 15)]
            else: continue
            dan(P, im, x - im.width + (0 if v >= 0 else 3 * np.sin(t * 3 + d)), y - im.height)
    def duong(i):
        a, b, c, d, e = S[i]; w = (b - .5) * 400; p0 = np.array(diem(-34 - 60 * (1 - (2 * b - 1) ** 2) * c, w)); gx = np.array([1., 0.]) if hx else np.array([0., float(hy)])
        v = (w / 200 * .8 + (d - .5) * .5) * (1 if hx else 1); n = np.array([0., 1.]) if hx else np.array([1., 0.]); L = (2 * e - 1) * max(.2, 1 - v * v) ** .5; p3 = np.array([cx + rx * L, cy + ry * v]) if hx else np.array([cx + rx * v, cy + ry * L]); L = np.linalg.norm(p3 - p0)      # mũi ở đâu trên cung thì rơi ở bên đó: dòng tên không chéo nhau
       
        return p0, p0 + gx * L * .38 + n * w * -.12, p0 * .34 + p3 * .66 + (np.array([0, -70 * (c + .3)]) if hx else n * w * -.18), p3
    def ten():
        for i in range(SO_TEN):
            t0 = 0 if i < 26 else XA * (i - 26) / (SO_TEN - 26); v = u - t0 - .03 * S[i][2]; p0, p1, p2, p3 = duong(i); gx = p1 - p0
            if i < 26 and v < 0:      # tên hiện dần dọc cung, lùi theo dây
                hien = t - s0[kk] - .18 - .62 * S[i][0]
                if hien < 0: continue
                im = quay(_vt['tN'][int(t * 12 + i) % 8], *(((1, 0) if hx else (0, hy)))); x, y = p0 - (np.array([1, 0]) if hx else np.array([0, hy])) * 26 * min(1, hien / .5); dan(P, im, x - im.width, y - im.height); continue
            k = v / (BAY5 + .05 * S[i][3])
            if 0 <= k < 1:
                q = 1 - k; x, y = q ** 3 * p0 + 3 * q * q * k * p1 + 3 * q * k * k * p2 + k ** 3 * p3; dx, dy = 3 * q * q * (p1 - p0) + 6 * q * k * (p2 - p1) + 3 * k * k * (p3 - p2); im = quay(_vt['tN'][int(t * 24 + i) % 8], dx, dy); dan(P, im, x - im.width, y - im.height)
    def hoa():      # tên cắm kín đất, mũi cuối nổ thì lan từ giữa ra, tan thành cánh hoa
        for i in sorted(range(SO_TEN), key=lambda i: duong(i)[3][1]):
            t0 = 0 if i < 26 else XA * (i - 26) / (SO_TEN - 26); v = u - t0 - .03 * S[i][2] - BAY5 - .05 * S[i][3]; _, _, p2, p3 = duong(i); x, y = p3; w = u - NO - .03 - np.hypot(x - cx, (y - cy) * 2) / 1300
            if v < 0: continue
            if w < 0: im = quay(_vt['cam'], *(p3 - p2)); lac = 2 * np.sin(v * 70) * max(0, 1 - v / .2); dan(P, im, x - im.width + lac, y - im.height)
            elif w * 14 < 7: im = _vt['hoa'][i % 2][int(w * 14)]; dan(P, im, x - im.width, y - 2 * im.height + 16)
    def cuoi():
        v = u - TL; p0 = np.array(diem(-20, 0)); p3 = np.array([cx, cy - 20])
        if 0 <= v < NO - TL: k = v / (NO - TL); d = p3 - p0; x, y = p0 + d * k; im = quay(_vt['tL'][int(t * 24) % 8], *d); dan(P, im, x - im.width, y - im.height)
        v = u - NO
        if v >= 0:
            k = int(v * 30); im = _vt['no'][k] if k < 11 else None
            if k >= 11: k = int((v - 11 / 30) * 12); im = _vt['xoay'][k] if k < 10 else None
            if im: dan(P, im, cx - im.width, cy - im.height - 30)
    nguoi = lambda: dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2)
    cung(); hoa(); may(0); ten(); cuoi(); nguoi()      # người luôn nổi trên hết


CHIEU = {'1': ('kn1_truy_hon', 'Truy Hồn Tiễn', truy_hon), '2': ('kn2_lien_chau', 'Liên Châu Tiễn', lien_chau), '3': ('kn3_truc_lam', 'Trúc Lâm Tiễn', truc_lam), '4': ('kn4_linh_loc', 'Linh Lộc Tiễn', linh_loc), '5': ('kn5_van_tien', 'Vạn Tiễn Xuyên Vân', van_tien)}
NHIP1 = {'east': [.07, .05, .05, .05, .05, .05, .05, .05, .06, .06, .07, .08, .09, .10] + [.05, .06, .07, .08, .09, .10, .10, .10, .08, .07, .06, .06, .06, .08],
         'south': [.07, .05, .05, .05, .06, .05, .05, .06, .06, .06, .07, .08, .09, .10] + [.06, .07, .08, .09, .10, .11, .11, .10, .08, .06, .06, .10],
         'north': [.07, .05, .05, .04, .04, .04, .04, .05, .05, .06, .07, .08, .09, .12] + [.06, .08, .10, .16, .18, .16, .10, .06, .06, .06, .06, .06, .06, .06, .08]}
BAN = [.10] + [x for d in (.25, .21, .18, .16, .16) for x in [d / 6] * 6]      # 5 phát, nhanh dần
NHIP2 = {'east': BAN + [.05, .05, .05, .05, .05, .06, .06, .06, .07, .16] + [.07, .08, .08, .09, .09, .09, .09, .08, .08, .08, .07, .07, .07, .08],
         'south': BAN + [.07, .07, .07, .07, .07, .08, .17] + [.07, .08, .09, .09, .09, .10, .10, .09, .09, .08, .08, .08, .08],
         'north': BAN + [.05, .05, .05, .05, .05, .06, .07, .08, .16] + [.07, .08, .09, .09, .09, .10, .10, .09, .09, .08, .08, .08, .08]}
_H = [.06, .05, .05, .05, .06, .06, .06, .06, .06, .08, .14]
NHIP3 = {'east': _H + [.07, .09, .12, .13, .13, .13, .13, .13, .13, .12, .10, .07, .07, .10], 'south': [.07, .06, .06, .06, .06, .06, .07, .09, .16] + [.07, .09, .12, .13, .13, .13, .13, .13, .13, .13, .09, .07, .10],
         'north': _H + [.07, .08, .10, .11, .12, .12, .12, .12, .12, .11, .10, .10, .08, .10]}
NHIP4 = {'east': [.07, .07, .10, .05, .05, .05, .06, .06, .07, .08, .16] + [.14, .14, .07, .10, .12, .10, .09, .08, .10, .12], 'south': [.07, .08, .11, .06, .06, .07, .07, .08, .18] + [.12, .10, .08, .08, .12, .14, .11, .09, .10, .12],
         'north': [.07, .08, .11, .06, .06, .07, .07, .08, .18] + [.10, .10, .08, .08, .10, .12, .12, .10, .08, .08, .08, .12]}
_A = [.07, .07, .07, .07, .07, .07, .09, .12, .16]; _C = [.10] * 12
NHIP5 = {'east': _A + [.08, .07, .07, .07, .07, .07, .07, .07, .07, .08, .08, .08, .08, .14] + _C + [.08, .12], 'south': _A + [.08, .08, .09, .08, .08, .08, .08, .08, .08, .08, .08, .14] + _C + [.10, .08, .12], 'north': [.06] + _A + [.08] * 12 + [.14] + _C + [.08, .12]}
KH = {'5': ([('east', 1110, 320, 610, 'ngang'), ('south', 600, 300, 360, 'xuống'), ('north', 600, 300, 800, 'lên')], 1010), '4': ([('east', 900, 130, 640, 'ngang'), ('south', 560, 280, 330, 'xuống'), ('north', 560, 280, 820, 'lên')], 860), '3': ([('east', 880, 140, 520, 'ngang'), ('south', 560, 280, 200, 'xuống'), ('north', 560, 280, 780, 'lên')], 840), '2': ([('east', 1000, 170, 440, 'ngang'), ('south', 440, 220, 220, 'xuống'), ('north', 440, 220, 800, 'lên')], 860), '1': ([('east', 1000, 190, 440, 'ngang'), ('south', 440, 220, 270, 'xuống'), ('north', 440, 220, 770, 'lên')], 840)}
B = {}; DUOI = {'4': 1.35, '5': 1.15}      # giây còn lại sau khi người xong động tác, cho hiệu ứng tan hết


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/moc_cung/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI.get(so, .6)) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (cung nam), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/cung_nam_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    print(len(A), {h: round(sum(B[h][1]), 2) for h in B})
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1000 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2000, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1000, hh)), (j % 2 * 1000, j // 2 * hh))
        V.save(sys.argv[3])
