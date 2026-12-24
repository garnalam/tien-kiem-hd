"""Ảnh động 5 chiêu Mộc côn nữ, 3 hướng, số đo theo máy quay thật. python tools/gif_chieu_con_nu.py 1 [khung soi, cách nhau dấu phẩy] [ảnh soi]
Côn nữ = võ cận chiến nhanh, nhào lộn, đu côn; không gọi con vật (côn nam = gỗ già, mực, Hầu Vương). Hiệu ứng chỉ là ảnh tàn của cô, tia va chạm, bụi đất."""
import sys; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from gif_chieu_kiem_nam import doc, dan, F, DT, NG, SA, HU, HG
from gif_chieu_cung_nu import giua
from gif_chieu_con_nam import thu
KQ = 'gen_ai/ket_qua/moc/'; CH = (88, 144); C = 45.7      # chân trong khung 176; điểm ảnh GIF mỗi mét chiều cao
B = {}; RUNG = {}; NEN = [None]      # NEN: chỗ chân chạm đất (y) khi cô đang bay, cho tools/ghep_con_nu.py
CHEO1 = [2.6 / 6]; NGHIENG4 = [0.]      # ghep_con_nu.py: trong game quái đứng đúng đường nhắm -> lốc chiêu 1 đi thẳng, chiêu 4 cô đứng lệch trái thay vì địch lệch phải
em = lambda p: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, p)))


# chiêu 1 Toàn Phong Bổng (bản rắn ngọc bị bỏ 18/12: côn nữ là võ cận chiến, không gọi con vật)
# khung: 0-9 lướt tới cắm côn (cắm ở 9), 10-16 đu lên, 17-32 bay một vòng quanh côn đá, 33-39 rút côn lộn tới, 40 bổ chạm đất, 43-50 về thủ
CAM, VONG0, VONG1, LON, BO1 = 9, 17, 33, 33, 40; LUOT, VUOT = 2.2, 2.0      # m lướt tới, m lộn tới
_tp = {}


def ngoc(a, k=1.):      # ảnh tàn: đúng hình cô, sắc ngọc trắng, trong dần
    x = np.array(a).astype(float); l = np.clip(x[..., :3] @ [.3, .59, .11] / 165, 0, 1)[..., None] ** .8; x[..., :3] = np.array([62, 128, 112]) * (1 - l) + np.array([236, 255, 244]) * l; x[..., 3] *= k; return Image.fromarray(x.astype(np.uint8))


def toan_phong(P, h, X, Y, t):
    if not _tp:
        K = KQ + 'toan_phong/'; _tp.update(tia=[thu(x, .8) for x in [doc(K + 'tia_no/*.png')[i] for i in (0, 1, 2, 7, 8)]], no=doc(K + 'dat_no/*.png'), vong=doc(K + 'dat_vong/*.png'))
        for e in HU: _tp[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def di(t):      # (m tới trước, m cao) của chân cô theo thời gian
        a = LUOT * em((t - s0[0]) / (s0[CAM] - s0[0])); q = (t - s0[LON]) / (s0[BO1] - s0[LON])
        return a + VUOT * em(q), (1.3 * np.sin(np.pi * q) if 0 < q < 1 else 0)
    def cho(d, c=0., l=0.):
        return (X + hx * d * NG + l * NG * (hx == 0), Y + hy * d * SA + l * SA * (hx != 0) - c * C)
    sau, tr = [], []; d, c = di(t); x0, y0 = cho(d, c)
    RUNG[h] = 8 * (1 - (t - s0[BO1]) / .25) if 0 <= t - s0[BO1] < .25 else 2 if s0[VONG0] <= t < s0[VONG1] and int(t * 40) % 3 == 0 else 0
    # ảnh tàn: lúc lướt, lúc bay vòng, lúc lộn tới
    if s0[1] <= t < s0[CAM] + .1 or s0[VONG0] <= t < s0[BO1] + .05:
        vong = s0[VONG0] <= t < s0[VONG1]
        for k, mo in (((2, .3), (4, .16)) if vong else ((2, .5), (4, .32), (6, .16))):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); dk, ck = di(tk); xk, yk = cho(dk, ck); im = _tp[h][ik]
            (sau if hy >= 0 else tr).append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    # bụi: bước lướt đầu tiên, chỗ cắm côn
    for t0, z, l in ((s0[1], .45, 0), (s0[CAM], .8, 0)):
        k = int((t - t0) * 22)
        if 0 <= k < len(_tp['vong']): a = _tp['vong'][k]; a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST); p = cho(LUOT if t0 > s0[1] else 0, 0); sau.append(lambda a=a, p=p: dan(P, a, p[0] - a.width, p[1] - a.height * 1.2))
    # bay vòng quanh côn: mỗi phần tư vòng chân cô đá trúng một phía, tóe tia sáng
    T = s0[VONG1] - s0[VONG0]
    for k in range(4):
        w = t - (s0[VONG0] + T * (k + .6) / 4); n = int(w * 28)
        if 0 <= n < len(_tp['tia']):
            goc = np.pi / 2 * k + (0 if hx else np.pi / 2); lx, ly = 1.25 * np.cos(goc), 1.25 * np.sin(goc); px = x0 + (lx * NG if hx else lx * NG); py = y0 + ly * SA - .55 * C; a = _tp['tia'][n]
            (tr if ly >= 0 else sau).append(lambda a=a, px=px, py=py: giua(P, a, px, py))
    # bổ côn chạm đất: đất nổ, tia sáng lớn ở mũi côn
    w = t - s0[BO1]
    if w >= 0:
        n = int(w * 18); p = cho(LUOT + VUOT + (1.3 if hx else .9))
        if n < len(_tp['no']): a = _tp['no'][n]; z = 1.15 if n else .8; a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST); mo = min(1, (len(_tp['no']) - w * 18) / 3); sau.append(lambda a=a, mo=mo: dan(P, a, p[0] - a.width, p[1] - a.height * 1.25, mo))
        n = int(w * 26)
        if n < 3: a = _tp['tia'][n]; (tr if hx else sau).append(lambda a=a: giua(P, a, p[0], p[1] - 10))
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 2 Phá Vân Liên Côn: 0-7 vào bước hất côn (trúng ở 3, cột bụi bốc lên), 8-15 bật nhảy theo, 16-22 chém chéo lần 1 (17), 23-33 thêm hai chém (28, 32), 34-41 đáp đất (chạm ở 36), 42-49 về thủ
HAT, NHAY, DAP = 3, 9, 36; TRUNG = (17, 28, 32); BUOC, TROI, CAO = 1.3, .9, 1.7      # m bước tới, m trôi tới trên không, m cao nhất
_pv = {}


def pha_van(P, h, X, Y, t):
    if not _pv:
        K = KQ + 'pha_van/'; _pv.update(cheo=[thu(x, .75) for x in [doc(K + 'cheo_no/*.png')[i] for i in (0, 1, 2, 7, 8)]], cot=[x.crop((0, 0, x.width, x.height - 9)) for x in doc(K + 'cot_bui/*.png')],
                                       vong=doc(KQ + 'toan_phong/dat_vong/*.png'))
        for e in HU: _pv[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def di(t):      # (m tới, m cao) của chân cô
        a = BUOC * em((t - s0[0]) / (s0[HAT] - s0[0])); q = (t - s0[NHAY]) / (s0[DAP] - s0[NHAY])
        c = CAO * (1 - (2 * q - 1) ** 4) if 0 < q < 1 else 0
        return a + TROI * em(q), c
    def cho(d, c=0.):
        return X + hx * d * NG, Y + hy * d * SA - c * C
    sau, tr = [], []; d, c = di(t); x0, y0 = cho(d, c)
    w = [t - s0[i] for i in TRUNG]
    RUNG[h] = max([4 * (1 - x / .12) for x in w if 0 <= x < .12] + [6 * (1 - (t - s0[DAP]) / .2) if 0 <= t - s0[DAP] < .2 else 0])
    # ảnh tàn khi bay lên và lúc chém trên không
    if s0[NHAY] <= t < s0[DAP]:
        for k, mo in ((2, .42), (4, .24)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); dk, ck = di(tk); xk, yk = cho(dk, ck); im = _pv[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))      # luôn sau lưng cô, không che người
    # côn hất trúng: cột bụi bắn thẳng lên ở chỗ đứng của địch, tia sáng ở mũi côn
    w0 = t - s0[HAT]; xa = 1.1 if hx else 2.3; p = cho(BUOC + xa)
    if w0 >= 0:
        n = int(w0 * 20)
        if n < len(_pv['cot']): a = _pv['cot'][n]; z = ((.45, .75, 1)[n] if n < 3 else 1) * (1 if hx else .62); a = a.resize((round(a.width * (1 if hx else .62)), max(1, round(a.height * z))), Image.NEAREST); (sau if hy < 0 else tr).append(lambda a=a: dan(P, a, p[0] - a.width, p[1] - a.height * 2 + 6, .95))
        n = int(w0 * 26)
        if n < len(_pv['cheo']): a = _pv['cheo'][n]; (tr if hy >= 0 else sau).append(lambda a=a: giua(P, a, p[0], p[1] - (1.2 if hx else .6) * C))
    # mỗi nhát chém trên không: tia chéo ở chỗ côn chạm, trước mặt cô
    for k, wk in enumerate(w):
        n = int(wk * 26)
        if 0 <= n < len(_pv['cheo']):
            dk, ck = di(s0[TRUNG[k]]); px, py = cho(dk + (.95 if hx else 1.9), ck + .55); a = _pv['cheo'][n]
            (tr if hy >= 0 else sau).append(lambda a=a, px=px, py=py: giua(P, a, px, py))
    # đáp đất: vòng bụi mỏng
    n = int((t - s0[DAP]) * 22)
    if 0 <= n < len(_pv['vong']): a = _pv['vong'][n]; a = a.resize((round(a.width * .7), round(a.height * .7)), Image.NEAREST); q = cho(di(s0[DAP])[0]); sau.append(lambda a=a, q=q: dan(P, a, q[0] - a.width, q[1] - a.height * 1.2))
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 3 Phong Xa Côn: 0-6 đưa côn ra trước, 7-22 côn quay như bánh xe gió, cô lướt tới (đánh liên tiếp, chặn đạn), 23-29 đẩy ngang côn (trúng ở 26) hất văng, 30-37 về thủ
XOAY0, XOAY1, DAY = 7, 23, 26; LUOT3, DAY3 = 2.4, .5
_px = {}


def phong_xa(P, h, X, Y, t):
    if not _px:
        K = KQ + 'phong_xa/'; _px.update(tia=[thu(x, .8) for x in [doc(K + 'tia_no/*.png')[i] for i in (0, 1, 2, 3, 7)]], gio=doc(K + 'gio_no/*.png')[:8], vong=doc(KQ + 'toan_phong/dat_vong/*.png'))
        for e in HU: _px[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    di = lambda t: LUOT3 * ((t - s0[XOAY0]) / (s0[XOAY1] - s0[XOAY0]) if s0[XOAY0] < t < s0[XOAY1] else t >= s0[XOAY1]) + DAY3 * em((t - s0[XOAY1]) / (s0[DAY] - s0[XOAY1]))
    cho = lambda d, c=0., l=0.: (X + hx * d * NG + l * NG * (hx == 0), Y + hy * d * SA - c * C + l * SA * (hx != 0))
    sau, tr = [], []; x0, y0 = cho(di(t))
    RUNG[h] = 1.5 if s0[XOAY0] <= t < s0[XOAY1] and int(t * 50) % 4 == 0 else 7 * (1 - (t - s0[DAY]) / .22) if 0 <= t - s0[DAY] < .22 else 0
    # lúc xoay: hai ảnh tàn mờ (côn quay nhòe), bụi nhỏ dưới chân mỗi bước lướt
    if s0[XOAY0] <= t < s0[XOAY1] + .1:
        for k, mo in ((1, .3), (2, .15)):
            tk = t - k * .035; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); xk, yk = cho(di(tk)); im = _px[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    for i0 in range(XOAY0, XOAY1 + 1, 4):
        n = int((t - s0[i0]) * 26)
        if 0 <= n < len(_px['vong']): a = _px['vong'][n]; a = a.resize((round(a.width * .32), round(a.height * .32)), Image.NEAREST); q = cho(di(s0[i0])); sau.append(lambda a=a, q=q: dan(P, a, q[0] - a.width, q[1] - a.height * 1.2, .8))
    # côn quay trúng: tia lửa ở hai đầu côn trước mặt, so le trái phải
    for j, i0 in enumerate(range(XOAY0 + 2, XOAY1, 3)):
        n = int((t - s0[i0]) * 30)
        if 0 <= n < len(_px['tia']):
            l = 0 if hx else (.75 if j % 2 else -.75); px, py = cho(di(s0[i0]) + (1.25 if hx else .5), ((2.1, 1.2, 1.8, 1.4) if hx else (1.9, 1.5, 1.7, 1.4))[j % 4], l); a = _px['tia'][n]
            (tr if hy >= 0 else sau).append(lambda a=a, px=px, py=py: giua(P, a, px, py))
    # đẩy ngang: luồng gió bụi phụt tới trước, tia lớn ở côn
    w = t - s0[DAY]
    if w >= 0:
        n = int(w * 20)
        if n < len(_px['gio']):
            a = _px['gio'][n]; d0 = di(s0[DAY]); mo = min(1, (len(_px['gio']) - w * 20) / 3)
            if hx: a = a.transpose(Image.FLIP_LEFT_RIGHT) if hx < 0 else a; q = cho(d0 + .5, .55); sau.append(lambda a=a, q=q: dan(P, a, q[0] - (0 if hx > 0 else a.width * 2), q[1] - a.height, mo))
            else: a = a.rotate(-90 if hy > 0 else 90, expand=True); a = a.resize((round(a.width * .8), round(a.height * .55)), Image.NEAREST); q = cho(d0 + .6, .3); (tr if hy > 0 else sau).append(lambda a=a, q=q: dan(P, a, q[0] - a.width, q[1] - (0 if hy > 0 else a.height * 2), mo))
        n = int(w * 24)
        if n < len(_px['tia']): a = _px['tia'][n]; a = a.resize((a.width * 3 // 2, a.height * 3 // 2), Image.NEAREST); p = cho(di(s0[DAY]) + (1.4 if hx else 1.0), 1.55 if hx else .9); (tr if hy >= 0 else sau).append(lambda a=a, p=p: giua(P, a, p[0], p[1]))
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 4 Hồi Phong Thoái: 0-9 ngồi rồi bật ngửa ra sau (rời đất ở 5, chân và côn hất trúng địch ở 6), 10-15 rơi xuống đáp trượt (chạm ở 12), 16-24 đứng dậy về thủ
ROI, HAT4, DAP4 = 5, 6, 12; LUI, TRUOT, CAO4 = 3.4, .7, 1.3      # m lùi khi bay, m trượt thêm, m cao nhất
_hp = {}


def hoi_phong(P, h, X, Y, t):
    if not _hp:
        K = KQ + 'hoi_phong/'; _hp.update(hat=[thu(x, .9) for x in doc(K + 'hat_no/*.png')[:3]], tung=[thu(x, .6) for x in doc(K + 'tung_no/*.png')[:7]], vong=doc(KQ + 'toan_phong/dat_vong/*.png'))
        for e in HU: _hp[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def di(t):      # (m tới trước, âm là lùi; m cao)
        q = (t - s0[ROI]) / (s0[DAP4] - s0[ROI]); r = (t - s0[DAP4]) / (s0[DAP4 + 3] - s0[DAP4])
        return -LUI * min(1, max(0, q)) ** .8 - TRUOT * em(r), (CAO4 * np.sin(np.pi * q) if 0 < q < 1 else 0)
    cho = lambda d, c=0.: (X + hx * d * NG, Y + hy * d * SA - c * C)
    sau, tr = [], []; d, c = di(t); x0, y0 = cho(d, c)
    RUNG[h] = 6 * (1 - (t - s0[HAT4]) / .18) if 0 <= t - s0[HAT4] < .18 else 3 if 0 <= t - s0[DAP4] < .1 else 0
    # ảnh tàn khi bay ngửa ra sau
    if s0[ROI] <= t < s0[DAP4] + .15:
        for k, mo in ((2, .45), (4, .28), (6, .14)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); dk, ck = di(tk); xk, yk = cho(dk, ck); im = _hp[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo * (.6 if hy < 0 else 1)))
    # bật chân: sỏi đất tung lên ở chỗ rời đất
    n = int((t - s0[ROI - 1]) * 20)
    if 0 <= n < len(_hp['tung']): a = _hp['tung'][n]; q = cho(0); mo = min(1, (len(_hp['tung']) - n) / 2.5); sau.append(lambda a=a, q=q, mo=mo: dan(P, a, q[0] - a.width, q[1] - a.height * 2 + 10, mo))
    # đá hất trúng: tia sáng bắn ngược lên ở chỗ địch đứng trước mặt
    w = (t - s0[HAT4]) * 16; n = int(w)
    if 0 <= n < 4: a = _hp['hat'][min(n, 2)]; p = cho(1.0 if hx else 2.1, .5); mo = 1 if n < 3 else 1 - (w - 3); (tr if hy >= 0 else sau).append(lambda a=a, p=p, mo=mo: dan(P, a, p[0] - a.width, p[1] - a.height * 2, mo))
    # đáp trượt: bụi phụt ở chỗ chạm và lấm tấm dọc đường trượt
    for k in range(3):
        n = int((t - s0[DAP4] - k * .06) * 22)
        if 0 <= n < len(_hp['vong']):
            a = _hp['vong'][n]; z = (.6, .42, .32)[k]; a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST); q = cho(di(s0[DAP4] + k * .06)[0]); sau.append(lambda a=a, q=q: dan(P, a, q[0] - a.width, q[1] - a.height * 1.2, .85))
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 4 bản 2 Xà Hình (18/12; bản bật lùi Hồi Phong Thoái bị chê nhạt): khung đặt ở BO_4X trong chieu_con_nu.py
# MOC4 = các khung mổ trúng (chân, bụng, cổ), KEO4 = khung giật móc kéo; XA0..XA1 = đoạn lướt uốn lượn chữ S
XA0, XA1 = 7, 16; MOC4 = (18, 27, 33); KEO4 = 35; LUOT4 = 2.0; LAC = .35      # m lướt tới, m lắc ngang
_xh = {}


def xa_hinh(P, h, X, Y, t):
    if not _xh:
        K = KQ + 'xa_hinh/'; T = KQ + 'thanh_xa/'
        _xh.update(nanh=[thu(x, .8) for x in doc(K + 'nanh_no/*.png')[:6]], vong=doc(KQ + 'toan_phong/dat_vong/*.png'),
                   ngang=[ngoc(thu(x, .62)) for x in doc(K + 'can_ngang8/*.png')], doc=[ngoc(thu(x, .85)) for x in doc(K + 'can_truoc9/*.png')[1:]])      # rắn hổ mang nhìn thẳng, thấy cả thân
        for e in HU: _xh[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def di(t):      # (m tới, m lệch ngang): lướt tới uốn lượn chữ S
        q = min(1, max(0, (t - s0[XA0]) / (s0[XA1] - s0[XA0])))
        return LUOT4 * q, LAC * np.sin(2 * np.pi * q) * (1 - q * .3)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + (l * NG if hx == 0 else 0), Y + hy * d * SA + (l * SA if hx else 0) - c * C
    sau, tr = [], []; d, l = di(t); x0, y0 = cho(d, l)
    RUNG[h] = max([4 * (1 - (t - s0[i]) / .1) for i in MOC4 if 0 <= t - s0[i] < .1] + [7 * (1 - (t - s0[KEO4]) / .2) if 0 <= t - s0[KEO4] < .2 else 0])
    # lướt uốn lượn: ảnh tàn nối đuôi theo đường chữ S như thân rắn
    if s0[XA0] <= t < s0[XA1] + .2:
        for k in range(1, 7):
            tk = t - k * .04
            if tk < s0[XA0]: break
            ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); dk, lk = di(tk); xk, yk = cho(dk, lk); im = _xh[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=.42 - k * .055: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    # mỗi cú mổ: bóng rắn ngọc mờ (to) lao dần ra từ mũi côn, há hàm rồi đớp đúng lúc trúng; răng nanh lóe khi hàm khép
    R, CC = {1: (2.6, (1.1, 1.2, 1.45)), 0: (4.9, (2.4, 2.4, 2.4)) if hy > 0 else (5.0, (2.4, 2.4, 2.4))}[abs(hx)]
    for j, i0 in enumerate(MOC4):
        w = t - s0[i0] + .22; dd, ll = di(s0[i0])
        if 0 <= w < .4:
            n = min(8, int(w * 30)); mo = .75 * min(1, w / .06) * min(1, (.4 - w) / .1); vt = em(min(1, w / .27))
            px, py = cho(dd + R - .8 * (1 - vt), ll, CC[j]); z = .7 + .3 * vt
            if hx:
                a = _xh['ngang'][n]; a = a if hx > 0 else a.transpose(Image.FLIP_LEFT_RIGHT); a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST)
                ox = a.width * 1.7 if hx > 0 else a.width * .3
                sau.append(lambda a=a, x=px - ox, y=py - a.height * .7, mo=mo: dan(P, a, x, y, mo))
            else:
                a = _xh['doc'][min(n, 7)]; a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST); gx, gy = cho(dd + R - .8 * (1 - vt), ll)
                (tr if hy > 0 else sau).append(lambda a=a, x=gx - a.width, y=gy - a.height * 2 + 6, mo=mo * (1 if hy > 0 else .85): dan(P, a, x, y, mo))
        n = int((t - s0[i0] - .04) * 30)
        if 0 <= n < len(_xh['nanh']):
            px, py = cho(dd + R + (.25 if hx else 0), ll, CC[j]); a = _xh['nanh'][n]      # hướng dọc: CC = miệng rắn (cao ~2,2 m)
            (tr if hy >= 0 else sau).append(lambda a=a, px=px, py=py: giua(P, a, px, py))
    # móc kéo: địch bị lôi về, bụi kéo lê ở chỗ địch
    w = t - s0[KEO4]
    if w >= 0:
        dd, ll = di(s0[KEO4])
        for k in range(3):
            n = int((w - k * .05) * 22)
            if 0 <= n < len(_xh['vong']): a = _xh['vong'][n]; z = (.55, .42, .32)[k]; a = a.resize((round(a.width * z), round(a.height * z)), Image.NEAREST); q = cho(dd + R * .85 - k * .35, ll); sau.append(lambda a=a, q=q: dan(P, a, q[0] - a.width, q[1] - a.height * 1.2, .85))
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 4 Cuồng Côn (18/12, chủ đề điểm huyệt): lao vào điểm huyệt, lướt quanh địch điểm thêm 6 cú từ 6 phía (ảnh tàn ngọc nối các cú),
# lướt ra thu côn sau lưng giơ hai ngón tay; đồ hình kinh mạch của địch sáng dần theo từng cú, đập ba nhịp thở rồi vỡ.
D4, BK4 = 3.0, 1.15      # m tới chỗ địch, m tầm côn khi điểm
PHIA4 = [(1, 0), (0, 1), (-.7, -.7), (.7, -.7), (0, -1), (1, 0)]      # phía cô đứng quanh địch ở 6 cú sau (theo trục tới, trục ngang)
CAO4 = [1.45, 1.1, .75, 1.6, .95, 1.3, 1.75]      # độ cao huyệt bị điểm ở 7 cú
_cc = {}


def sang(a, k=1.):      # ảnh hiệu ứng nền đen: phần tối thành trong (chỉ làm mờ, không vẽ thêm)
    x = np.array(a.convert('RGBA')).astype(float); l = x[..., :3] @ [.3, .59, .11]; x[..., 3] *= np.clip((l - 25) / 90, .25, 1) * k; return Image.fromarray(x.astype(np.uint8))


def cuong_con(P, h, X, Y, t):
    K = KQ + 'cuong_con/'
    if not _cc:
        _cc.update(kinh=sang(Image.open(K + 'kinh0.png').convert('RGBA')), kinh_sang=sang(doc(K + 'vo4/*.png')[1]),
                   vo=[sang(x) for x in doc(K + 'vo12/*.png')[2:6]], huyet=[sang(x) for x in doc(K + 'huyet_no/*.png')[1:5]])
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    def hinh(ff, fl, i):      # khung cô nhìn theo hướng (ff, fl) trong thế giới
        vx, vy = ff * hx + fl * lx, ff * hy + fl * ly
        e, lat = ('east', vx < 0) if abs(vx) >= abs(vy) else (('south' if vy > 0 else 'north'), False)
        k = (e, i, lat)
        if k not in _cc:
            a = B[e][0][i]; a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a; _cc[k] = (a, ngoc(a))
        return _cc[k]
    TS, TB = s0[6], s0[7]; T1 = s0[4]; CU = [T1] + [TS + .05 + j * .14 for j in range(6)]
    cho_dung = [(D4 - BK4, 0.)] + [(D4 + BK4 * p[0], BK4 * p[1]) for p in PHIA4]; huong = [(1, 0)] + [(-p[0], -p[1]) for p in PHIA4]
    KET = (D4 - 1.8, 0.) if hx else (D4 - .2, -1.9); bong = []      # dọc: đứng thủ bên cạnh địch để đồ hình không che mặt
    if t < TS:      # lao vào cú đầu
        q = em(min(1, t / T1)); p = (cho_dung[0][0] * q, 0.); im = f[cur]; ng = None
        if 0 < q < 1: bong = [((cho_dung[0][0] * em(max(0, (t - k * .04) / T1)), 0.), ngoc(im), .3 - k * .1) for k in range(1, 3)]
    elif t < TB:      # lướt quanh địch
        j = min(5, int((t - TS) / .14)); w = t - TS - j * .14; a0, a1 = cho_dung[j], cho_dung[j + 1]; q = em(min(1, w / .05))
        p = (a0[0] + (a1[0] - a0[0]) * q, a0[1] + (a1[1] - a0[1]) * q); im, ng = hinh(*huong[j + 1], 6 if w >= .05 else 4)
        if w < .09: bong = [((a0[0] + (a1[0] - a0[0]) * r, a0[1] + (a1[1] - a0[1]) * r), ng, .32 * (1 - w / .09) * (.4 + .6 * r)) for r in (.35, .7)]
    else:      # lướt ra, thu côn
        w = t - TB; q = em(min(1, w / .08)); a0 = cho_dung[-1]; p = (a0[0] + (KET[0] - a0[0]) * q, a0[1] + (KET[1] - a0[1]) * q); im = f[cur]
        if w < .12: bong = [((a0[0] + (KET[0] - a0[0]) * r, a0[1] + (KET[1] - a0[1]) * r), ngoc(f[7]), .32 * (1 - w / .12) * (.4 + .6 * r)) for r in (.35, .7)]
    # đồ hình kinh mạch ở chỗ địch
    ve = []; ex, ey = cho(D4); n_cu = sum(1 for c in CU if t >= c); TV = s0[16] + .78
    if n_cu:
        if t < s0[16]: a, mo = _cc['kinh'], .5 + .07 * n_cu
        elif t < TV: nh = (t - s0[16]) % .26; a, mo = (_cc['kinh_sang'] if nh < .13 else _cc['kinh']), 1.
        else:
            n = int((t - TV) * 20); a = _cc['vo'][min(n, 3)]; mo = 1 if n < 4 else max(0, 1 - (t - TV - .2) / .25)
        if mo > 0: ve.append((-1e9, lambda a=a, mo=mo: dan(P, a, ex - a.width, ey - a.height * 2 + 8, mo)))
    RUNG[h] = max([3 * (1 - (t - c) / .06) for c in CU if 0 <= t - c < .06] + [8 * (1 - (t - TV) / .25) if 0 <= t - TV < .25 else 0])
    x0, y0 = cho(*p)
    for (bp, bi, bm) in bong:
        bx, by = cho(*bp); ve.append((by - .5, lambda bi=bi, bx=bx, by=by, bm=bm: dan(P, bi, bx - CH[0] * 2, by - CH[1] * 2, max(0, bm))))
    ve.append((y0 + (.1 if t < TS or t >= TB else 0), lambda: dan(P, im, x0 - CH[0] * 2, y0 - CH[1] * 2)))
    for k, c in enumerate(CU):      # huyệt lóe ở chỗ bị điểm, luôn vẽ trên cùng
        w = t - c
        if 0 <= w < .22:
            vx, vy = huong[k][0] * hx + huong[k][1] * lx, huong[k][0] * hy + huong[k][1] * ly; lech = (.5 if k % 2 else -.5) if abs(vy) > abs(vx) else 0      # cô đứng thẳng trục nhìn: huyệt lệch sang bên, không đè mặt cô
            hxp, hyp = cho(D4 + huong[k][0] * -.18, huong[k][1] * -.18 + (lech if hx == 0 else 0), CAO4[k]); hxp += lech * NG if hx else 0; a = _cc['huyet'][min(3, int(w * 25))]
            ve.append((1e9, lambda a=a, hxp=hxp, hyp=hyp, mo=min(1, (.22 - w) / .08): dan(P, a, hxp - a.width, hyp - a.height, mo)))
    for _, q in sorted(ve, key=lambda v: v[0]): q()


# chiêu 1 bản 2 Bàn Căn Tảo Địa "Đốn" (18/12, theo cảnh Linh Chi hạ lệnh đốn Thụ Ốc): quay côn lấy đà, cây cổ thụ thủy mặc hiện dần;
# quét ngang chém vào gốc, cây đổ rạp (ngang: đổ tới trước; dọc: đổ ngang qua đường trước mặt), chạm đất rung mạnh, sóng bụi mực, rồi cây tan.
_dc = {}


def don_cay(P, h, X, Y, t):
    K = KQ + 'don_cay/'
    if not _dc:
        _dc.update(cay=[Image.open(K + 'cay0.png').convert('RGBA')] + doc(K + 'tan/*.png')[1:4], bui=doc(K + 'bui_no/*.png')[:5])
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    def cay(n, th):      # cây khung n, nghiêng th độ (đổ sang phải màn hình), gốc ở giữa ảnh vuông
        k = (n, round(th))
        if k not in _dc:
            a = _dc['cay'][n]; V = Image.new('RGBA', (384, 384)); V.paste(a, (192 - 64, 192 - 186), a); V = V.rotate(-th, resample=Image.NEAREST, center=(192, 192))
            z = 1 - .455 * np.sin(np.radians(th)); _dc[k] = (V.resize((384, round(384 * z)), Image.NEAREST), z)
        return _dc[k]
    HIEN0, HIEN1, CHEM = s0[7], s0[23], s0[33]; DO = .42; CHAM = CHEM + DO
    bx, by = cho(2.1, -.3) if hx else (cho(2.5, -2.6) if hy > 0 else cho(4.3, -2.6))
    sau, tr = [], []
    if t >= HIEN0:
        if t < CHEM: th, mo, n, dy = 0, min(.95, (t - HIEN0) / (HIEN1 - HIEN0) * .95), 0, 16 * (1 - min(1, (t - HIEN0) / (HIEN1 - HIEN0)))
        else:
            u = min(1, (t - CHEM) / DO); th = 90 * u ** 2.2 + (3 * np.sin((t - CHAM) * 40) * max(0, 1 - (t - CHAM) / .2) if t > CHAM else 0); mo, dy = .95, 0
            w = t - CHAM - .45; n = 0; mo = .95 if w < .25 else max(0, .95 - (w - .25) / .3)
        if mo > 0:
            a, z = cay(n, th)
            sau.append(lambda a=a, z=z, mo=mo, dy=dy:      # cây luôn vẽ sau lưng cô, không đè mặt
                dan(P, a, bx - 384, by - 384 * z + dy, mo))
    if 0 <= t - CHEM < .08:      # côn chém vào gốc
        RUNG[h] = 3
    w = t - CHAM
    RUNG[h] = 10 * (1 - w / .35) if 0 <= w < .35 else (3 if 0 <= t - CHEM < .08 else 0)
    if w >= 0:
        for k, o in enumerate((.3, .62, .9)):
            n = int((w - k * .06) * 13)
            if 0 <= n < 5:
                a = _dc['bui'][n]; a = a.resize((round(a.width * .6), round(a.height * .6)), Image.NEAREST); px = bx + 384 * o
                (sau if hy < 0 else tr).append(lambda a=a, px=px: dan(P, a, px - a.width, by - a.height * 2 + 14, .9))
    x0, y0 = cho(0)
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# bản 3 (18/12, bản 2 bị chê "không có 1 tí lực nào"): côn quét → nhát chém sóng sáng bay theo mặt đất → chém ngang thân cây (khựng lại)
# → nửa trên đổ sập rất nhanh → chạm đất nổ mực lá + rung mạnh. Cây sáng (cay_sang), luôn ngay hướng cô đánh tới.
_d3 = {}


def don3(P, h, X, Y, t):
    K = KQ + 'don_cay/'; CAT = 165      # dòng cắt thân trong ảnh cây 128x192 (gốc ở 186)
    if not _d3:
        c = Image.open(K + 'cay_sang.png').convert('RGBA'); w = np.array(c)
        tren = w.copy(); tren[CAT:] = 0; goc = w.copy(); goc[:CAT] = 0
        _d3.update(tren=Image.fromarray(tren), goc=Image.fromarray(goc), cay=c, no=doc(K + 'no_bung/*.png'), chem=[doc(K + 'chem_bay/*.png')[i] for i in (0, 1, 2, 3, 8)], xoay={})
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]; lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    # cây: ngang = thẳng trước mặt; xuống = trước mặt lệch phải; lên = sau lưng màn hình lệch trái. Đổ ra xa cô.
    bx, by = cho(4.0) if hx else (cho(3.2, 2.6) if hy > 0 else cho(4.6, -2.6)); chieu = -1 if hy < 0 else 1
    ax, ay = cho(.9, 0, .9); cx, cy = bx, by - (186 - CAT) * 2      # đầu côn lúc quét; điểm cắt trên thân
    MOC, CHEM = s0[7], s0[33]; BAY = np.hypot(cx - ax, cy - ay) / 1100; CAT_T = CHEM + BAY; KHUNG = .07; DO = .26; CHAM = CAT_T + KHUNG + DO
    sau, tr = [], []
    # cây mọc lên trong lúc cô quay côn
    if t >= MOC:
        u = min(1, (t - MOC) / .45); z = .7 + .3 * (1 - (1 - u) ** 3); mo = min(1, u * 1.6)
        w = t - CHAM - .75; mo *= 1 if w < 0 else max(0, 1 - w / .35)
        def cay(im, goc_xoay=0., z=z, mo=mo):
            k = (id(im), round(goc_xoay), round(z * 20))
            if k not in _d3['xoay']:
                V = Image.new('RGBA', (512, 512)); a = im.resize((round(128 * z), round(192 * z)), Image.NEAREST); V.paste(a, (256 - round(64 * z), 256 - round(CAT * z)), a)
                _d3['xoay'][k] = V.rotate(-goc_xoay * chieu, resample=Image.NEAREST, center=(256, 256))
            return _d3['xoay'][k]
        px, py = bx, by - (186 - CAT) * 2 * z
        if t < CAT_T + KHUNG: L = [(cay(_d3['tren']), 0)]
        else: v = min(1, (t - CAT_T - KHUNG) / DO); L = [(cay(_d3['tren'], 92 * v ** 2.4 + (4 * np.sin((t - CHAM) * 50) * max(0, 1 - (t - CHAM) / .18) if t > CHAM else 0)), 0)]
        L.append((cay(_d3['goc']), 0))
        nang = 0 if t < CAT_T + KHUNG else 100 * np.sin(np.radians(92 * min(1, (t - CAT_T - KHUNG) / DO) ** 2.4))      # tán đỡ thân khi nằm xuống
        for n, (im, _) in enumerate(L): sau.append(lambda im=im, px=px, py=py - (nang if n == 0 else 0), mo=mo: dan(P, im, px - 512, py - 512, mo))
    # nhát chém sóng bay từ đầu côn tới thân cây, chạm thì vỡ
    v = t - CHEM
    if 0 <= v < BAY + .05:
        p = min(1, v / BAY); goc = np.degrees(np.arctan2(cy - ay, cx - ax)); im = _d3['chem'][int(v * 30) % 4]
        k = ('c', round(goc)); 
        if k not in _d3['xoay']: _d3['xoay'][k] = thu(im, .6).rotate(-goc, resample=Image.NEAREST, expand=True)
        im = _d3['xoay'][k]; x, y = ax + (cx - ax) * p, ay + (cy - ay) * p
        (sau if hy < 0 else tr).append(lambda im=im, x=x, y=y: dan(P, im, x - im.width, y - im.height, min(1, (BAY + .05 - v) / .06)))
    def no(t0, x, y, z, nhanh=24.):
        n = int((t - t0) * nhanh)
        if 0 <= n < len(_d3['no']):
            im = _d3['no'][n]; zz = z * (.55 + .45 * min(1, (t - t0) / .08)); im = im.resize((round(im.width * zz), round(im.height * zz)), Image.NEAREST)
            (sau if hy < 0 else tr).append(lambda im=im: dan(P, im, x - im.width, y - im.height * 2 + 10))
    no(CAT_T, cx, cy + 40, .55, 30)      # chém trúng thân
    lx2 = bx + chieu * 250; no(CHAM, lx2, by + 6, 1.35); no(CHAM + .06, lx2 + chieu * 150, by + 10, .9)      # ngọn cây đập xuống đất
    u = t - CHAM; RUNG[h] = 13 * (1 - u / .45) if 0 <= u < .45 else (6 if 0 <= t - CAT_T < KHUNG + .04 else 0)
    tien = .5 * em(min(1, max(0, (t - s0[30]) / (s0[34] - s0[30]))))      # cô trượt tới theo cú quét
    x0, y0 = cho(tien)
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]


# chiêu 1 bản 4 Phong Diệp Tảo (18/12, user chọn từ bản phác): quay côn → lốc lá ngọc tụ quanh người (vẽ sau lưng cô) → quét côn
# đẩy lốc lao ra trước, to dần → lốc xoáy dữ tại chỗ (cuốn địch) → lốc vỡ, vòng gió + lá bung ra, rung mạnh.
_pd = {}


def phong_diep(P, h, X, Y, t):
    K = KQ + 'phong_diep/'
    if not _pd:
        _pd.update(xoay=doc(K + 'xoay/*.png')[1:], tan=doc(K + 'no/*.png')[1:12], bung=doc(K + 'bung_no/*.png')[:9], co={})
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def cho(d, c=0.):      # hướng xuống: lốc đi chéo sang phải để không đứng trùm lên người cô
        return X + hx * d * NG + (CHEO1[0] * NG * d if hy > 0 else 0), Y + hy * d * SA - c * C
    def to(im, z):
        k = (id(im), round(z * 40))
        if k not in _pd['co']: _pd['co'][k] = im.resize((round(im.width * z), round(im.height * z)), Image.NEAREST)
        return _pd['co'][k]
    TU, KEO, BAN = s0[7], s0[23], s0[32]; BAY = .42; DEN = BAN + BAY; XOAY = .5; VO = DEN + XOAY; XA = 4.2 if hx else 6.0
    sau, tr = [], []
    if t >= TU:
        n = int(t * 22) % len(_pd['xoay']); im = _pd['xoay'][n]
        if t < BAN:      # tụ quanh người: lớn dần, mờ sang rõ, quay nhanh dần lúc kéo côn
            u = min(1, (t - TU) / (KEO - TU)); z = .35 + .55 * (1 - (1 - u) ** 2) + (.06 * min(1, (t - KEO) / .2) if t > KEO else 0); mo = .25 + .6 * u; d = 0
            if t > KEO: im = _pd['xoay'][int(t * 34) % len(_pd['xoay'])]
        elif t < DEN:      # lao ra trước
            u = (t - BAN) / BAY; e = 1 - (1 - u) ** 2.2; d = XA * e; z = .96 + .22 * e; mo = .9
        elif t < VO:      # xoáy dữ tại chỗ
            u = (t - DEN) / XOAY; im = _pd['xoay'][int(t * 40) % len(_pd['xoay'])]; d = XA; z = 1.18 + .04 * np.sin(u * 30); mo = 1
        else:
            k = int((t - VO) * 22); im = _pd['tan'][k] if k < len(_pd['tan']) else None; d = XA; z = 1.2 + .1 * min(1, (t - VO) / .4); mo = 1 if k < 7 else max(0, 1 - (k - 7) / 4)
        if im is not None:
            a = to(im, z); x, y = cho(d); y += 10      # chân lốc chạm đất
            lop = sau      # lốc luôn sau lưng cô: hướng xuống lốc cao hơn khoảng cách nên vẽ trước sẽ che mặt
            lop.append(lambda a=a, x=x, y=y, mo=mo: dan(P, a, x - a.width, y - a.height * 2 + 16 * z, mo))
    k = int((t - VO) * 20)      # vòng gió bung ra khi lốc vỡ
    if t >= VO and k < len(_pd['bung']):
        z = .85 + 1.1 * (t - VO); a = to(_pd['bung'][k], z); x, y = cho(XA); mo = .85 if k < 5 else max(0, .85 - (k - 5) / 4)
        sau.append(lambda a=a, x=x, y=y, mo=mo: dan(P, a, x - a.width, y - a.height, mo))
    u = t - VO; RUNG[h] = 12 * (1 - u / .45) if 0 <= u < .45 else (3 if DEN <= t < VO else (2 if BAN <= t < BAN + .12 else 0))
    [q() for q in sau]; dan(P, f[cur], X - CH[0] * 2, Y - CH[1] * 2); [q() for q in tr]


# chiêu 2 bản mới Mẫu Đơn Khai (18/12, user chọn từ bản phác): dáng = kn2_pha_van bỏ 2 chém trên không (kn2_mau_don/lan30, 39 khung):
# 0-7 hất côn lấy đà, 8-15 bật nhảy, 16-22 bổ chéo trên không, 23-30 đáp đất bổ côn (chạm 25), 31-38 về thủ.
# Côn chạm đất → nụ mẫu đơn ngọc trồi lên ở đầu côn, nở bung khổng lồ → cánh hoa nổ tỏa, rung mạnh.
_md = {}


def mau_don(P, h, X, Y, t):
    K = KQ + 'mau_don/'
    if not _md:
        _md.update(no=doc(K + 'no3/*.png'), hoa=Image.open(K + 'hoa.png').convert('RGBA'), canh=[x.crop((44, 24, 116, 98)) for x in doc(K + 'canh2_no/*.png')[:9]], co={})
        for e in HU: _md[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def to(im, z):
        k = (id(im), round(z * 40))
        if k not in _md['co']: _md['co'][k] = im.resize((round(im.width * z), round(im.height * z)), Image.NEAREST)
        return _md['co'][k]
    HAT, NHAY, DAP = 3, 9, 25; BUOC, TROI, CAO = .8, (3.0 if hx else 2.6), 2.0      # bước lấy đà, lao tới trên không, cao nhất (m)
    def di(t):
        a = BUOC * em((t - s0[0]) / (s0[HAT] - s0[0])); q = (t - s0[NHAY]) / (s0[DAP] - s0[NHAY])
        return a + TROI * em(q), (CAO * (1 - (2 * q - 1) ** 2) if 0 < q < 1 else 0)
    def cho(d, c=0.):
        return X + hx * d * NG, Y + hy * d * SA - c * C
    DD = BUOC + TROI; gx, gy = cho(DD + .5)      # hoa nở ngay chỗ côn chạm đất, quanh chỗ cô đáp
    CHAM = s0[DAP]; NO = CHAM + .55; GIU = .28; VO = NO + GIU; sau = []
    if s0[NHAY] <= t < s0[DAP]:      # ảnh tàn khi lao tới, luôn sau lưng cô
        for k, mo in ((2, .42), (4, .24)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); xk, yk = cho(*di(tk)); im = _md[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    v = t - CHAM
    if 0 <= v:
        k = int(v * 30)
        if t < VO + .22:
            im = _md['no'][min(k, len(_md['no']) - 1)]; z = .55 + .65 * (1 - (1 - min(1, v / .55)) ** 2) + (.03 * np.sin((t - NO) * 28) if NO <= t < VO else 0)
            mo = 1; 
            if t >= VO: u = (t - VO) / .22; z += .25 * u; mo = 1 - u
            a = to(im, z); c = min(1, max(0, (t - NO + .06) / .12))      # nụ nở xong thì chuyển dần sang bông mẫu đơn đầy cánh
            if c < 1: sau.append(lambda a=a, mo=mo * (1 - c): dan(P, a, gx - a.width, gy - a.height - 26 * z, mo))
            if c > 0: b = to(_md['hoa'], z); sau.append(lambda b=b, mo=mo * c: dan(P, b, gx - b.width, gy - b.height - 26 * z, mo))
    w = t - VO; k = int(w * 18)
    if 0 <= w and k < len(_md['canh']):
        z = 1.4 + 1.6 * w; a = to(_md['canh'][k], z); mo = 1 if k < 6 else max(0, 1 - (k - 5) / 4)
        sau.append(lambda a=a, mo=mo: dan(P, a, gx - a.width, gy - a.height - 30, mo))
    RUNG[h] = 11 * (1 - w / .45) if 0 <= w < .45 else (5 * (1 - v / .15) if 0 <= v < .15 else 0)
    x0, y0 = cho(*di(t)); [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2)


# chiêu 2 bản A "Mẫu Đơn Khai – hoa đỡ cô bay lên" (18/12, user chọn từ phác con_nu_chieu2_phac_hoa.png): kn2_dap_hoa/lan30 (46 khung)
# 0-7 hất côn (nụ trồi lên ở 3) · 8-10 nhảy lên nụ · 11-13 ngồi trên nụ (nụ rung, sáng) · 14-22 hoa nở bung tung cô lên cao, cánh hoa xoáy quanh
# · 23-29 bổ xuống, cánh hoa bám theo thành vệt · 30-45 chạm đất ở 32 (khựng lại), cánh nổ tỏa, về thủ.
_dh = {}


def dap_hoa(P, h, X, Y, t):
    K = KQ + 'mau_don/'
    if not _dh:
        _dh.update(no=doc(K + 'no3/*.png'), hoa=Image.open(K + 'hoa.png').convert('RGBA'), canh=[x.crop((44, 24, 116, 98)) for x in doc(K + 'canh2_no/*.png')[:9]],
                   le=doc(K + 'canh_le/*.png'), so=np.random.default_rng(7).random((22, 5)), co={})
        for e in HU: _dh[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    def to(im, z, r=0):
        k = (id(im), round(z * 40), round(r / 15) * 15)
        if k not in _dh['co']:
            a = im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.NEAREST); _dh['co'][k] = a.rotate(k[2], Image.NEAREST, expand=True) if k[2] else a
        return _dh['co'][k]
    def cho(d, c=0.):
        return X + hx * d * NG, Y + hy * d * SA - c * C
    F = 2.3 if hx else 1.8; LEN, DAP = (F + 1.0, 4.2), (F + 3.2, 0) if hx else (F + 2.6, 0); NU_C = .9      # nụ, đỉnh bay, chỗ bổ xuống; cô đứng trên nụ cao .9 m
    T_NU, T_NHAY, T_NGOI, T_BAT, T_BO, T_CHAM = s0[3], s0[8], s0[11], s0[14], s0[23], s0[32]
    def di(t):      # (m tới, m cao) của chân cô
        if t < T_NHAY: return .4 * em((t - s0[0]) / (T_NU - s0[0])), 0
        if t < T_NGOI: u = (t - T_NHAY) / (T_NGOI - T_NHAY); return .4 + (F - .4) * em(u), NU_C * u + .8 * np.sin(np.pi * u)
        if t < T_BAT: return F, NU_C - .12 * np.sin(np.pi * min(1, (t - T_NGOI) / (T_BAT - T_NGOI)))
        if t < T_BO: u = (t - T_BAT) / (T_BO - T_BAT); e = 1 - (1 - u) ** 2.6; return F + (LEN[0] - F) * e, NU_C + (LEN[1] - NU_C) * e
        if t < T_CHAM: u = ((t - T_BO) / (T_CHAM - T_BO)) ** 1.7; return LEN[0] + (DAP[0] - LEN[0]) * u, LEN[1] * (1 - u)
        return DAP
    sau, tr = [], []; d, c = di(t); x0, y0 = cho(d, c); nx, ny = cho(F)
    # nụ: trồi lên khi côn hất, lấp lánh chờ; cô đáp lên thì nụ lún, rung; bật thì nở bung, chuyển sang bông đầy cánh; cô bổ xuống thì hoa tàn theo
    if t >= T_NU:
        v = t - T_NU
        if t < T_BAT:
            z = .62 * min(1.08, v / .12) if v < .16 else .62 + (.03 * np.sin((t - T_NGOI) * 60) if t >= T_NGOI else 0); im = _dh['no'][int(t * 12) % 3]; mo = 1; rx = 3 * np.sin(t * 90) if t >= T_NGOI else 0
        else:
            w = t - T_BAT; k = 3 + int(w * 40); z = .64 + .5 * min(1, w / .35); rx = 0
            im = _dh['no'][min(k, len(_dh['no']) - 1)]; mo = 1 if t < T_BO else max(0, 1 - (t - T_BO) / (T_CHAM - T_BO + .15))
        c2 = 0 if t < T_BAT + .3 else min(1, (t - T_BAT - .3) / .12)
        if c2 < 1: a = to(im, z); sau.append(lambda a=a, mo=mo * (1 - c2), rx=rx: dan(P, a, nx - a.width + rx, ny - a.height - 26 * z, mo))
        if c2 > 0: b = to(_dh['hoa'], z); sau.append(lambda b=b, mo=mo * c2: dan(P, b, nx - b.width, ny - b.height - 26 * z, mo))
    # ảnh tàn khi nhảy, bật lên và bổ xuống
    if T_BO <= t < T_CHAM:      # chỉ lúc bổ xuống
        for k, mo in ((2, .3), (4, .15)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); xk, yk = cho(*di(tk)); im = _dh[h][ik]
            sau.append(lambda im=im, xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    # cánh hoa: xoáy quanh cô khi bay lên, kéo thành vệt khi bổ xuống, nổ tỏa khi chạm đất
    for i, (r1, r2, r3, r4, r5) in enumerate(_dh['so']):
        if t < T_BAT + .05 * r1: continue
        le = _dh['le'][i % len(_dh['le'])]; z = .9 + .4 * r2
        if t < T_CHAM:
            tre = .03 + .14 * r3 if t >= T_BO else 0; cx, cy = cho(*di(t - tre)); goc = 2 * np.pi * (i / 22 + .05 * r4) + t * (5 + 2 * r5); R = (80 + 70 * r1) * (min(1, (t - T_BAT) / .3) if t < T_BO else .55)
            x, y = cx + R * np.cos(goc), cy - 80 + R * .4 * np.sin(goc) - 40 * (r2 - .5); rot = np.degrees(goc) * 1.5; mo = min(1, (t - T_BAT) / .15)
        else:
            w = t - T_CHAM; goc = 2 * np.pi * (i / 22 + .1 * r4); sp = 260 + 240 * r1; x = x0 + np.cos(goc) * sp * w; y = y0 - 60 + np.sin(goc) * sp * .5 * w - (180 + 160 * r2) * w + 380 * w * w
            rot = (r5 * 360 + w * 900); mo = max(0, 1 - w / (.7 + .4 * r3))
            if mo <= 0: continue
        a = to(le, z, rot); sau.append(lambda a=a, x=x, y=y, mo=mo: dan(P, a, x - a.width, y - a.height, mo))
    # chạm đất: cánh hoa nổ tung quanh chỗ côn đập, khựng lại, rung mạnh
    w = t - T_CHAM; k = int(w * 18)
    if 0 <= w and k < len(_dh['canh']):
        z = 1.6 + 1.6 * w; a = to(_dh['canh'][k], z); mo = 1 if k < 6 else max(0, 1 - (k - 5) / 4); px, py = cho(DAP[0] + .6)
        sau.append(lambda a=a, mo=mo: dan(P, a, px - a.width, py - a.height - 30, mo))
    RUNG[h] = 13 * (1 - w / .5) if 0 <= w < .5 else (4 if T_BAT <= t < T_BAT + .1 else 0); NEN[0] = cho(d)[1]
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]

# chiêu 3 Thiên Châm Đột (18/12, user chọn): lao lên một chút, đâm côn liên hoàn vào địch; mỗi cú đâm phóng kim châm ngọc cắm vào người địch;
# cú đâm cuối khựng lại, cô rút về thu côn sau lưng giơ hai ngón: cả chùm kim sáng rực rồi vỡ tan (khóa huyệt).
_tc = {}


def dan1(W, im, x, y, mo=1.):      # như dan nhưng không nhân đôi
    im = im.copy()
    if mo < 1: im.putalpha(im.split()[3].point(lambda v: int(v * mo)))
    t = Image.new('RGBA', W.size); t.paste(im, (round(x), round(y))); W.alpha_composite(t)


def thien_cham(P, h, X, Y, t):
    K = KQ + 'thien_cham/'
    if not _tc:
        _tc.update(kim=doc(K + 'kim_vo/*.png'), huyet=[sang(x) for x in doc(KQ + 'cuong_con/huyet_no/*.png')[1:5]], co={},
                   so=np.random.default_rng(5).random((14, 5)))
        for e in HU: _tc[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    LAO = 1.4 if hx else 1.0; ED = LAO + (2.4 if hx else 4.6)      # địch đứng cách chỗ cô dừng
    DAM = [s0[k] for k in (3, 5, 7, 9, 11, 13)]; T_CUOI, T_RUT, T_AN = s0[15], s0[16], s0[20]; T_VO = s0[24] + .3
    def di(t):
        if t < s0[1]: return 0.
        if t < s0[3]: return LAO * em((t - s0[1]) / (s0[3] - s0[1]))
        d = LAO + .04 * sum(1 for c in DAM if t >= c)
        if t < T_CUOI: return d + max([.13 * (1 - (t - c) / .09) for c in DAM if 0 <= t - c < .09] + [0])
        if t < T_RUT: return d + .35 * em((t - T_CUOI) / .05)
        return d + .35 - .55 * em((t - T_RUT) / .16)
    def kim(i, z, goc, dai):      # kim: ảnh gốc mũi chĩa xuống; dai = co theo chiều dài (nhìn dọc thì kim chĩa vào/ra màn hình nên ngắn lại)
        k = (i, round(z * 40), round(dai * 20), round(goc / 5) * 5)
        if k not in _tc['co']:
            a = _tc['kim'][i]; a = a.resize((max(1, round(a.width * z)), max(1, round(a.height * z * dai))), Image.NEAREST); _tc['co'][k] = (a.rotate(k[3], Image.NEAREST, expand=True), a.height / 2 - 4 * z * dai)
        return _tc['co'][k]
    def dat_kim(ve, i, z, goc, dai, x, y, mo, sau):      # đặt sao cho mũi kim ở (x, y)
        a, L = kim(i, z, goc, dai); r = np.radians(goc); vx, vy = L * np.sin(r), L * np.cos(r)
        ve.append((sau, lambda a=a, x=x - vx - a.width / 2, y=y - vy - a.height / 2, mo=mo: dan1(P, a, x, y, mo)))
    ve = []; d = di(t); x0, y0 = cho(d); sau_kim = -1 if hy < 0 else 1      # hướng lên: địch ở sau lưng cô
    # ảnh tàn: lúc lao tới, và bóng côn ngọc vươn ra trước mỗi cú đâm (thấy như đâm nhiều mũi một lúc)
    if s0[1] <= t < s0[3]:
        for k, mo in ((2, .32), (4, .16)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); xk, yk = cho(di(tk)); ve.append((-2, lambda im=_tc[h][ik], xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo)))
    for c in DAM + [T_CUOI]:
        w = t - c
        if 0 <= w < .08:
            for k, (dd, mo) in enumerate(((.28, .4), (.5, .2))):
                xk, yk = cho(d + dd * (1 - w / .08 * .5)); ve.append((-2 if hy >= 0 else 2, lambda im=_tc[h][cur], xk=xk, yk=yk, mo=mo * (1 - w / .08): dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo)))
    # kim châm: mỗi cú đâm, 2 cây kim ngọc khổng lồ từ trên cao cắm phập xuống quanh địch (như bản phác C); cú cuối một cây lớn giữa người địch
    bay = .08
    for i, (r1, r2, r3, r4, r5) in enumerate(_tc['so'][:13]):
        c0 = (DAM + [T_CUOI])[i // 2] + .035 * (i % 2); w = t - c0
        if w < 0: continue
        if i == 12: tr_, ben, goc, z = 0, 0, 0, 1.15
        else: tr_, ben, goc, z = (r1 - .5) * 1.3, (r2 - .5) * 2.0, (r3 - .5) * 44, .72 + .2 * r4
        xe, ye = cho(ED + tr_, ben); ye += 6 * z; sau = ye - y0      # mũi cắm sâu vào đất một chút; vẽ theo chiều sâu
        r = np.radians(goc); dx, dy = np.sin(r), np.cos(r)
        if w < bay:
            u = (w / bay) ** 1.6
            for k, mo in ((0, 1), (1, .45), (2, .2)):
                uk = max(0, u - k * .18); dat_kim(ve, 0, z, goc, 1, xe - dx * 360 * (1 - uk), ye - dy * 360 * (1 - uk), mo, sau)
            continue
        v = w - bay
        if t < T_AN: i_k = 0 if v < .05 else 1 if v < .1 else 2; mo = 1      # vừa cắm: mũi lóe
        elif t < T_VO: i_k = int((t - T_AN) * 12 + i) % 2; mo = 1      # cô giơ hai ngón: kim nhấp nháy sáng
        else:
            q = t - T_VO - .025 * r5; i_k = 6 + min(2, int(max(0, q) * 20)); mo = 1 if q < .15 else max(0, 1 - (q - .15) / .18)
        if mo > 0: dat_kim(ve, i_k, z, goc, 1, xe, ye + (2 * np.sin(v * 80) * max(0, 1 - v / .2) if t < T_AN else 0), mo, sau)
    RUNG[h] = max([3 * (1 - (t - c) / .05) for c in DAM if 0 <= t - c < .05] + [7 * (1 - (t - T_CUOI) / .12) if 0 <= t - T_CUOI < .12 else 0, 12 * (1 - (t - T_VO) / .4) if 0 <= t - T_VO < .4 else 0])
    ve.append((0, lambda: dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2)))
    for _, q in sorted(ve, key=lambda v: v[0]): q()

# chiêu 4 Phong Ba Loạn Côn (18/12, combo 3 đòn user duyệt): lao tới quất chéo, lá trúc bắn ra như phi tiêu -> bước tới quét ngang chân,
# dây leo trồi lên trói chân địch -> giơ côn bổ xuống, rễ cây nổ tung dưới chân địch. Mỗi đòn trúng khựng lại và rung.
_lc = {}


def loan_con(P, h, X, Y, t):
    K = KQ + 'loan_con/'
    if not _lc:
        _lc.update(day=[x.crop((0, 0, 128, 100)) for x in doc(K + 'day/*.png')], la=doc(K + 'la_bay/*.png'), re=doc(K + 're_bung/*.png'), le=doc(K + 'la_le/*.png'),
                   so=np.random.default_rng(3).random((14, 5)), co={})
        for e in HU: _lc[e] = [ngoc(x) for x in B[e][0]]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, c=0., l=0.):
        l -= 0 if hx else NGHIENG4[0] * d
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    def to(im, zx, zy=None, r=0):
        zy = zx if zy is None else zy; k = (id(im), round(zx * 40), round(zy * 40), r)
        if k not in _lc['co']:
            a = im.resize((max(1, round(im.width * zx)), max(1, round(im.height * zy))), Image.NEAREST); a = a.transpose(Image.FLIP_LEFT_RIGHT) if r == 'lat' else a.rotate(r, Image.NEAREST, expand=True) if r else a; _lc['co'][k] = a
        return _lc['co'][k]
    T1, T2, T3 = s0[3], s0[9], s0[18]; ED, EL = (4.0, 0) if hx else (3.6, 1.5); dz = 1 if hx else .8      # cô áp sát: côn chạm tận người địch; nhìn dọc địch lệch sang bên để không che cô
    def di(t):
        if t < T1: return 1.9 * em((t - s0[0]) / (T1 - s0[0])), 0
        if t < s0[7]: return 1.9, 0
        if t < T2: return 1.9 + .35 * em((t - s0[7]) / (T2 - s0[7])), 0
        if t < s0[13]: return 2.25, 0
        if t < T3: u = (t - s0[13]) / (T3 - s0[13]); return 2.25 + .2 * em(u), .3 * np.sin(np.pi * u)
        if t < s0[26]: return 2.45, 0
        return 2.45 - .5 * em((t - s0[26]) / .3), 0
    d, c = di(t); x0, y0 = cho(d, c); sau, tr = [], []; ex, ey = cho(ED, 0, EL); hieu = sau if hy <= 0 else tr      # ngang/lên: hiệu ứng sau cô; xuống: địch ở trước
    # ảnh tàn ngọc lúc lao tới và lúc vung mỗi đòn
    if any(a <= t < b for a, b in ((s0[0] + .03, T1 + .05), (s0[7], T2 + .05), (s0[15], T3 + .05))):
        for k, mo in ((2, .32), (4, .16)):
            tk = t - k * .03; ik = max([i for i in range(len(g)) if s0[i] <= tk + 1e-6], default=0); xk, yk = cho(*di(tk)); sau.append(lambda im=_lc[h][ik], xk=xk, yk=yk, mo=mo: dan(P, im, xk - CH[0] * 2, yk - CH[1] * 2, mo))
    # đòn 1 quất chéo: côn chém trúng người địch, lá ngọc bung ra từ chỗ trúng
    w = t - T1; k = int(w * 30)
    if 0 <= w and k < 12:
        r = 0 if hx > 0 else 'lat' if hx < 0 else -90 if hy > 0 else 90; a = to(_lc['la'][k], .8 * dz, .8 * dz, r); mo = 1 if k < 8 else 1 - (k - 7) / 5
        px, py = cho(ED - .4 + 1.0 * min(1, w / .35), 1.0, EL); hieu.append(lambda a=a, px=px, py=py, mo=mo: dan(P, a, px - a.width, py - a.height, mo))
    # lá rời: văng khỏi chỗ trúng, rơi xuống quanh chân địch, nằm sáng chờ; đòn 2 quét qua thì lá xoáy vào thành dây leo
    for i, (r1, r2, r3, r4, r5) in enumerate(_lc['so']):
        w = t - T1 - .02 * r5
        if w < 0 or t >= T2 + .2: continue
        tf, tl = (ED - .5 + 1.0 * r1), (r2 - .5) * 1.6      # chỗ lá rơi xuống (m tới, m ngang)
        if w < .4:
            u = w / .4; m = ED - .3 + (tf - ED + .3) * u; l = EL + tl * u; cao = 1.0 + (1.2 + .8 * r3) * u - (2.2 + .8 * r3) * u * u; rot = int(r4 * 360 + w * 900)
        else:
            m, l, cao, rot = tf, EL + tl, .05 + .04 * np.sin((t + r4) * 9), int(r4 * 360)
        mo = 1
        if t >= T2:
            u = min(1, (t - T2) / .14); m, l, cao = m + (ED - m) * u, l + (EL - l) * u, cao + .6 * u; rot += int(u * 400); mo = 1 - u
        px, py = cho(m, cao, l); a = to(_lc['le'][i % len(_lc['le'])], 1.0, 1.0, (rot // 15) * 15)
        (sau if (hy < 0 or (hx and l < EL)) else tr).append(lambda a=a, px=px, py=py, mo=mo: dan(P, a, px - a.width, py - a.height, mo))
    # đòn 2 quét chân: từ chỗ lá rơi, dây leo trồi lên trói chân địch, quằn quại siết tới khi đòn 3 đập xuống
    w = t - T2
    if 0 <= w < T3 - T2 + .12:
        k = int(w * 20) % 32; k = k if k < 17 else 32 - k; mo = 1 if t < T3 else 1 - (t - T3) / .12
        zy = min(1, w / .16) * dz * .9; a = to(_lc['day'][k], .9 * dz, max(.05, zy)); hieu.append(lambda a=a, mo=mo: dan(P, a, ex - a.width, ey - a.height * 2 + 6, mo))
    # đòn 3 bổ xuống: côn đập trúng nút dây leo, dây hóa rễ cây nổ tung
    w = t - T3; k = int(w * 17)
    if 0 <= w and k < 17 + 5:
        z = 1.1 * dz * min(1, .3 + w / .08); a = to(_lc['re'][min(k, 16)], z); mo = 1 if k < 17 else 1 - (k - 16) / 5
        hieu.append(lambda a=a, mo=mo: dan(P, a, ex - a.width, ey - a.height * 2 + 10, mo))
    RUNG[h] = max([5 * (1 - (t - T1) / .1) if 0 <= t - T1 < .1 else 0, 7 * (1 - (t - T2) / .12) if 0 <= t - T2 < .12 else 0, 13 * (1 - (t - T3) / .45) if 0 <= t - T3 < .45 else 0]); NEN[0] = cho(d)[1]
    [q() for q in sau]; dan(P, f[cur], x0 - CH[0] * 2, y0 - CH[1] * 2); [q() for q in tr]
# chiêu 5 Cuồng Côn, kiểu Huyệt Khai Hoa (18/12, user chọn): lao vào điểm cú đầu, rồi lướt chớp nhoáng qua lại quanh địch theo hình sao,
# mỗi nhát lóe một huyệt và huyệt cứ sáng lại trên người địch; đủ 8 huyệt, cô lướt ra thu côn giơ hai ngón: 8 huyệt cùng nổ thành một đóa sáng.
_hh = {}
D5, BK5 = 3.0, 1.15
GOC5 = [180 + 135 * k for k in range(1, 8)]      # 7 chỗ đứng sau cú đầu: nhảy chéo qua người địch như vẽ ngôi sao
CAO5 = [1.75, 1.45, 1.2, .95, .7, .45, 1.3, .85]      # độ cao 8 huyệt
LECH5 = [0, -.32, .3, -.22, .28, -.3, .34, .02]      # lệch ngang trên thân địch


def huyet_hoa(P, h, X, Y, t):
    K = KQ + 'huyet_hoa/'
    if not _hh:
        no = doc(K + 'no/*.png'); _hh.update(no=[no[i] for i in (0, 1, 2, 2, 1, 2, 8, 9, 12, 13, 14, 15, 16)], lo=[no[i] for i in (9, 10, 11)],
                                              co={}); _hh['sp'] = no[9]
    f, g, s0 = B[h]; cur = max([i for i in range(len(g)) if s0[i] <= t + 1e-6], default=0); hx, hy = HG[h]
    lx, ly = (0, 1) if hx else (1, 0)
    def cho(d, l=0., c=0.):
        return X + hx * d * NG + lx * l * NG, Y + hy * d * SA + ly * l * SA - c * C
    def to(im, z):
        k = (id(im), round(z * 40))
        if k not in _hh['co']: _hh['co'][k] = im.resize((max(1, round(im.width * z)), max(1, round(im.height * z))), Image.NEAREST)
        return _hh['co'][k]
    def hinh(ff, fl, i):
        vx, vy = ff * hx + fl * lx, ff * hy + fl * ly
        e, lat = ('east', vx < 0) if abs(vx) >= abs(vy) else (('south' if vy > 0 else 'north'), False)
        k = (e, i, lat)
        if k not in _hh:
            a = B[e][0][i]; a = a.transpose(Image.FLIP_LEFT_RIGHT) if lat else a; _hh[k] = (a, ngoc(a))
        return _hh[k]
    PH = [(np.cos(np.radians(a)), np.sin(np.radians(a))) for a in GOC5]
    TS, TB = s0[6], s0[7]; T1 = s0[4]; BUOC = (TB - TS - .06) / 7; CU = [T1] + [TS + .05 + j * BUOC for j in range(7)]
    cho_dung = [(D5 - BK5, 0.)] + [(D5 + BK5 * p[0], BK5 * p[1]) for p in PH]; huong = [(1, 0)] + [(-p[0], -p[1]) for p in PH]
    KET = (D5 - 2.7, 0.) if hx else (D5 - .3, -2.8); bong = []      # dọc: đứng thủ lệch bên cạnh địch để đóa sáng không che mặt
    if t < TS:
        q = em(min(1, t / T1)); p = (cho_dung[0][0] * q, 0.); im = f[cur]
        if 0 < q < 1: bong = [((cho_dung[0][0] * em(max(0, (t - k * .04) / T1)), 0.), ngoc(im), .3 - k * .1) for k in range(1, 3)]
    elif t < TB:
        j = min(6, int((t - TS) / BUOC)); w = t - TS - j * BUOC; a0, a1 = cho_dung[j], cho_dung[j + 1]; q = em(min(1, w / .04))
        p = (a0[0] + (a1[0] - a0[0]) * q, a0[1] + (a1[1] - a0[1]) * q); im, ng = hinh(*huong[j + 1], 6 if w >= .04 else 4)
        if w < .08: bong = [((a0[0] + (a1[0] - a0[0]) * r, a0[1] + (a1[1] - a0[1]) * r), ng, .38 * (1 - w / .08) * (.4 + .6 * r)) for r in (.25, .5, .75)]
    else:
        w = t - TB; q = em(min(1, w / .08)); a0 = cho_dung[-1]; p = (a0[0] + (KET[0] - a0[0]) * q, a0[1] + (KET[1] - a0[1]) * q); im = f[cur]
        if w < .12: bong = [((a0[0] + (KET[0] - a0[0]) * r, a0[1] + (KET[1] - a0[1]) * r), ngoc(f[7]), .32 * (1 - w / .12) * (.4 + .6 * r)) for r in (.35, .7)]
    ve = []; TV = s0[16] + .12
    x0, y0 = cho(*p)
    for (bp, bi, bm) in bong:
        bx, by = cho(*bp); ve.append((by - .5, lambda bi=bi, bx=bx, by=by, bm=bm: dan(P, bi, bx - CH[0] * 2, by - CH[1] * 2, max(0, bm))))
    ve.append((y0, lambda: dan(P, im, x0 - CH[0] * 2, y0 - CH[1] * 2)))
    for k, c in enumerate(CU):      # huyệt: lóe khi trúng, rồi cứ sáng nhấp nháy trên người địch tới lúc nổ
        w = t - c
        if w < 0 or t >= TV + .05: continue
        hp = cho(D5, LECH5[k] * (1 if hx else 1.8), CAO5[k]) if hx else (lambda q: (q[0] + LECH5[k] * NG, q[1]))(cho(D5, 0, CAO5[k]))
        if w < .15: a = to(_hh['lo'][min(2, int(w * 20))], .4); ve.append((1e9, lambda a=a, hp=hp: dan(P, a, hp[0] - a.width, hp[1] - a.height)))
        z = .2 + .04 * np.sin((t - c) * 30 + k) + (min(1, (t - s0[14]) / .3) * .12 if t >= s0[14] else 0)      # cô giơ hai ngón: huyệt phồng sáng lên
        a = to(_hh['sp'], z); ve.append((1e9 + 1, lambda a=a, hp=hp: dan(P, a, hp[0] - a.width, hp[1] - a.height)))
    w = t - TV; k = int(w * 18)      # đóa sáng nổ từ giữa người địch
    if 0 <= w and k < len(_hh['no']) + 4:
        a = to(_hh['no'][min(k, len(_hh['no']) - 1)], (.85 if hx else .7) * min(1, .35 + w / .1)); mo = 1 if k < len(_hh['no']) else 1 - (k - len(_hh['no']) + 1) / 5
        cx, cy = cho(D5, 0, 1.1); ve.append((1e9 + 2, lambda a=a, cx=cx, cy=cy, mo=mo: dan(P, a, cx - a.width, cy - a.height, mo)))
    RUNG[h] = max([3 * (1 - (t - c) / .05) for c in CU if 0 <= t - c < .05] + [12 * (1 - (t - TV) / .45) if 0 <= t - TV < .45 else 0])
    for _, q in sorted(ve, key=lambda v: v[0]): q()


CHIEU = {'1': ('kn1_don', 'Phong Diệp Tảo', phong_diep), '2': ('kn2_dap_hoa', 'Mẫu Đơn Khai', dap_hoa), '3': ('kn3_phong_xa', 'Phong Xa Côn', phong_xa), '4': ('kn4_cuong_con', 'Cuồng Côn', cuong_con)}      # chiêu 4 bản 3; Hồi Phong Thoái (nhạt) và Xà Hình Côn (vụn vặt) bị bỏ 18/12
NHIP1 = {h: [.05] * 10 + [.045] * 7 + [.035] * 16 + [.05] * 7 + [.14, .09, .09] + [.08] * 8 for h in HU}
NHIP1 = {h: [.045] * 7 + [.035] * 16 + [.05] * 6 + [.12] + [.035, .035, .03, .03, .05, .07, .08, .1] + [.07] * 7 + [1.1] for h in HU}      # bản Đốn
KH = {'1': ([('east', 900, 170, 330, 'ngang'), ('south', 560, 280, 230, 'xuống'), ('north', 560, 280, 470, 'lên')], 560)}
KH['1'] = ([('east', 820, 200, 600, 'ngang'), ('south', 760, 380, 340, 'xuống'), ('north', 760, 380, 700, 'lên')], 740)      # bản Đốn
NHIP2 = {h: [.05, .045, .04, .1] + [.05] * 4 + [.045] * 8 + [.04, .1] + [.05] * 5 + [.045] * 5 + [.1] + [.045] * 3 + [.1, .05] + [.04, .04, .12] + [.05] * 5 + [.07] * 8 for h in HU}
NHIP2 = {h: (lambda g: g[:23] + g[34:])(NHIP2[h])[:-1] + [1.6] for h in HU}      # Mẫu Đơn Khai: bỏ 2 chém trên không, giữ lâu cuối cho hoa nổ
KH['2'] = ([('east', 760, 170, 380, 'ngang'), ('south', 520, 260, 240, 'xuống'), ('north', 520, 260, 470, 'lên')], 560)
KH['2'] = ([('east', 820, 150, 420, 'ngang'), ('south', 620, 310, 190, 'xuống'), ('north', 620, 310, 560, 'lên')], 600)      # Mẫu Đơn Khai: cô lao tới đáp giữa bông hoa
NHIP3 = {h: [.045] * 7 + [.035] * 16 + [.04, .04, .04, .13, .06, .06, .06] + [.07] * 8 for h in HU}
KH['3'] = ([('east', 760, 150, 330, 'ngang'), ('south', 520, 260, 200, 'xuống'), ('north', 520, 260, 470, 'lên')], 560)
NHIP4 = {h: [.05, .05, .05, .08, .04, .04, .1, .05, .05, .05] + [.05, .05, .1, .06, .06, .06] + [.07] * 9 for h in HU}
KH['4'] = ([('east', 760, 560, 330, 'ngang'), ('south', 520, 260, 330, 'xuống'), ('north', 520, 260, 300, 'lên')], 560)
NHIP4X = {h: [.05] * 7 + [.045] * 9 + [.05, .035, .1, .04, .04, .04, .05] + [.04, .04, .035, .035, .1, .05, .04, .04, .035, .035, .12]
             + [.04, .1, .05, .05, .05, .05, .06] + [.07] * 8 for h in HU}
NHIP4 = {h: [.05, .05, .04, .04, .04, .05, .06 + .84] + [.05] * 9 + [1.3] for h in HU}      # chiêu 4 Cuồng Côn (khung cuối giữ qua 3 nhịp thở + vỡ)      # chiêu 4 nay là Xà Hình (bản bật lùi Hồi Phong Thoái giữ lại để tham khảo)
KH['4'] = ([('east', 820, 150, 330, 'ngang'), ('south', 560, 280, 190, 'xuống'), ('north', 560, 280, 480, 'lên')], 560)
# chiêu 2 bản A (đè các dòng trên)
NHIP2 = {h: [.05, .05, .05, .07, .05, .05, .05, .05] + [.06] * 3 + [.08, .1, .14] + [.05, .05, .05, .06, .06, .07, .08, .1, .12] + [.06, .05, .05, .04, .04, .05, .06]
         + [.04, .04, .16] + [.07] * 5 + [.08] * 7 + [1.3] for h in HU}
KH['2'] = ([('east', 900, 140, 560, 'ngang'), ('south', 660, 330, 330, 'xuống'), ('north', 660, 330, 680, 'lên')], 720)
# chiêu 3 Thiên Châm Đột (đè các dòng trên)
CHIEU['3'] = ('kn3_thien_cham', 'Thiên Châm Đột', thien_cham)
NHIP3 = {h: [.07, .06, .08] + [.07, .05, .06, .045, .055, .04, .05, .04, .045, .035, .045, .035] + [.2] + [.07] * 8 + [1.3] for h in HU}
KH['3'] = ([('east', 820, 150, 420, 'ngang'), ('south', 560, 280, 160, 'xuống'), ('north', 560, 280, 520, 'lên')], 580)
# chiêu 4 Phong Ba Loạn Côn (đè các dòng trên)
CHIEU['4'] = ('kn4_loan_con', 'Phong Ba Loạn Côn', loan_con)
NHIP4 = {h: [.06, .05, .07, .12, .05, .05, .06, .06, .04, .12, .05, .05, .06, .06, .06, .07, .06, .05, .18] + [.06] * 7 + [.07] * 9 + [1.0] for h in HU}
KH['4'] = ([('east', 960, 150, 400, 'ngang'), ('south', 600, 300, 150, 'xuống'), ('north', 600, 300, 540, 'lên')], 580)
# chiêu 5 Cuồng Côn kiểu Huyệt Khai Hoa
CHIEU['5'] = ('kn4_cuong_con', 'Cuồng Côn', huyet_hoa)
NHIP5 = {h: [.06, .05, .04, .04, .05, .05, .06 + 7 * .11] + [.05] * 9 + [1.5] for h in HU}
KH['5'] = ([('east', 820, 150, 380, 'ngang'), ('south', 600, 300, 170, 'xuống'), ('north', 600, 300, 470, 'lên')], 540)
DUOI = {'1': .25, '2': .3, '3': .3, '4': .3, '5': .3}


def dung(so):
    don, ten, ve = CHIEU[so]; B.clear(); NH = globals()['NHIP' + so]
    for h in HU: f = doc(f'gen_ai/don_moi/moc_gay/{don}/lan30/{h}/*.png'); g = NH[h]; assert len(g) == len(f), (h, len(g), len(f)); B[h] = (f, g, [sum(g[:i]) for i in range(len(g))])
    O, cao = KH[so]; A = []
    for k in range(int((max(sum(b[1]) for b in B.values()) + DUOI[so]) / DT)):
        W = Image.new('RGBA', (sum(o[1] for o in O), cao), (64, 78, 60, 255)); ox = 0
        for h, rg, X, Y, chu in O:
            P = Image.new('RGBA', (rg, cao)); ve(P, h, X, Y, k * DT); r = RUNG.get(h, 0); P = ImageChops.offset(P, round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2))) if r else P; W.alpha_composite(P, (ox, 0)); ImageDraw.Draw(W).text((ox + 12, 8), f'{ten} (côn nữ), {chu}', font=F, fill='white'); ox += rg
        A.append(W.convert('RGB'))
    return A


if __name__ == '__main__':
    so = sys.argv[1]; A = dung(so); P = [a.quantize(220, dither=0) for a in A]; print(len(A))
    for e, ms in (('', 30), ('_cham', 90)): P[0].save(f'gen_ai/tong_hop/con_nu_chieu{so}{e}.gif', save_all=True, append_images=P[1:], duration=ms, loop=0)
    if sys.argv[-1] == 'so':      # ghép dưới côn nam cùng chiêu để so
        N = Image.open(f'gen_ai/tong_hop/con_nam_chieu{so}.gif'); M = []
        for k in range(N.n_frames): N.seek(k); M.append(N.convert('RGB'))
        n = max(len(M), len(A)); W = max(M[0].width, A[0].width); S = []
        for k in range(n):
            v = Image.new('RGB', (W, M[0].height + A[0].height), (64, 78, 60)); v.paste(M[min(k, len(M) - 1)], (0, 0)); v.paste(A[min(k, len(A) - 1)], (0, M[0].height)); S.append(v.quantize(220, dither=0))
        S[0].save(f'gen_ai/tong_hop/con_nam_nu_chieu{so}.gif', save_all=True, append_images=S[1:], duration=30, loop=0)
    if len(sys.argv) > 3:
        I = [int(x) for x in sys.argv[2].split(',')]; r = 1200 / A[0].width; hh = round(A[0].height * r); V = Image.new('RGB', (2400, (len(I) + 1) // 2 * hh))
        for j, a in enumerate(I): V.paste(A[min(a, len(A) - 1)].resize((1200, hh)), (j % 2 * 1200, j // 2 * hh))
        V.save(sys.argv[3])
