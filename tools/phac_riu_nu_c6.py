"""Phác động chiêu 3 rìu nữ lần 8 (24/12): A Đốn Quế Cung Trăng, B Chữ Rìu, C Bích Họa. python tools/phac_riu_nu_c6.py [khung,.. ảnh soi]
   Hình: gen_ai/ket_qua/tho/rnu6 (gen.py), rnu5; người: gen_ai/don_moi/tho_riu_nu/kn3/d_xu; chữ: phông STXinwei có sẵn trong máy, phủ ảnh sơn son dát vàng"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
from PIL import ImageFont, ImageFilter
import phac_riu_nu_c5 as p5
from phac_riu_nu_c5 import *
from phac_riu_nu_c3 import _bong, _nhuom, _dau, _khung_dt
R6 = 'gen_ai/ket_qua/tho/rnu6/'; Y = p5.Y; HET6 = 3.3; _k = {}


def dich_anh(t, D_, chot, dung=None):      # (kiểu, khung) của đối thủ theo các mốc trúng đòn
    n = sum(t >= v for v in D_); w = t - (D_[n - 1] if n else 9); g = t - chot
    return ('nga2', 5) if 0 <= g < .16 else ('nga2', 6) if .16 <= g < .4 else ('nga2', 7) if .4 <= g < .48 else ('nga2', 9) if g >= .48 else ('trung2', rn.TRUNG[min(6, int(w / .05))]) if n and w < .3 else ('trung2', 5)
def vo_manh(ten, a, n, hat=3):      # chia ảnh thành n mảnh nhọn, trả [(mảnh, tâm x, tâm y)]
    if ten not in _k:
        r = np.random.default_rng(hat); W, H = a.size; s = r.uniform([0, 0], [W, H], (n, 2)); yy, xx = np.mgrid[0:H, 0:W]; L = np.argmin([(xx - x) ** 2 + (yy - y) ** 2 for x, y in s], 0); A_ = np.array(a); O = []
        for i, (x, y) in enumerate(s):
            q = A_.copy(); q[..., 3] = np.where(L == i, q[..., 3], 0); im = Image.fromarray(q); b = im.getbbox()
            if b: O.append((im.crop(b), (b[0] + b[2]) / 2, (b[1] + b[3]) / 2))
        _k[ten] = O
    return _k[ten]
def hoa(P, ten, x, y, z, g, mo): a = anh(R6 + ten); a = a if abs(z - 1) < .02 else co(a, z); giua(P, a.rotate(g, expand=True) if g else a, x, y, mo) if mo > .02 else 0


CAT = 196      # chỗ rìu ăn vào thân cây (theo ảnh cây 240x264)
def A(P, t):      # ĐỐN QUẾ CUNG TRĂNG: trăng lên, cây quế vàng mọc trước trăng; mỗi nhát chặt cây sáng thêm và hoa bay như dao; đốn đổ cây xuống đầu địch
    D_ = (.7, 1.08, 1.46); chot = 2.14; do_ = chot + .4; mo_ = .1; toi(P, em((t - .05) / .25) * (1 - em((t - 3.) / .25))); n = sum(t >= v for v in D_); s = nhip((*D_, chot), t); w = t - chot; z = .86; X = np.interp(t, [0, .5, .7, 2.05, chot], [120, 178, 190, 186, 204])
    het = 1 - em((t - 2.95) / .25); mo = em((t - mo_) / .3) * het; mt = co(anh(R6 + 'trang2_0.png'), .94); giua(P, _nhuom(mt, (255, 250, 225), .1 * n + .15 * s) if n else mt, 330, 244 + 90 * (1 - em((t - mo_) / .5)), mo * .96)
    a = anh(R6 + 'que2_0.png'); bx, by = 330, Y + 6; a = _nhuom(a, (255, 236, 160), min(.8, .05 * n + .26 * s + .2 * em((t - 1.8) / .3) * (w < 0) * (.5 + .5 * np.sin(t * 50)))) if n else a; ra = em((t - .22) / .3)
    def cay(im, g=0, xoay_=None, m=1.):      # im 240x264, chân cây (120, 262)
        q = Image.new('RGBA', (720, 720)); q.paste(im, (360 - 120, 360 - 262), im)
        if g: q = q.rotate(g, center=(360 + xoay_[0] - 120, 360 + xoay_[1] - 262))
        k = z * (.55 + .45 * ra); q = q.resize((int(720 * k), int(720 * k)), 0); dan(P, q, bx - q.width, by - q.height, m)
    v = np.array(a); tren, goc = v.copy(), v.copy(); tren[CAT:, :, 3] = 0; goc[:CAT, :, 3] = 0
    if ra > .02 and w < 0: cay(a, 1.6 * s * (-1) ** n * (n > 0), (120, 262), min(1, ra * 1.5) * het)
    if w >= 0: cay(Image.fromarray(goc), m=het)
    CON = [(0, 480, 4), (2, 572, 14), (1, 540, -16)]; xd = np.interp(t, [0, .5, .7, do_, do_ + .4], [580, 424, 430, 446, 476]); hit = t - (D_[n - 1] if n else 9); g_ = t - do_
    e = ('chay', int(t * 26)) if t < .5 else dich_anh(t, [v_ + .1 for v_ in D_], do_); tr = .7 if n and .1 <= hit < .16 or 0 <= g_ < .08 else 0; pu = None if not n else (2 + int(hit / .06) % 3 if hit < .34 else 1) if g_ < 0 else min(9, 4 + int(g_ / .08))
    for lo, x, y in sorted(CON, key=lambda c: c[2]): con(P, lo, x, Y + y, t, pu, tr)
    dich(P, *e, xd, trang=tr)
    ng(P, 'd_xu/east_1', chon([(0, 38), (.4, 20), (.52, 22), (D_[0] - .03, 16), (D_[0], 17), (.84, 18), (.92, 22), (D_[1] - .03, 16), (D_[1], 17), (1.22, 18), (1.3, 22), (D_[2] - .03, 16), (D_[2], 17), (1.62, 19), (1.72, 22), (1.88, 25), (2.02, 27), (chot - .02, 30), (chot + .6, 34), (chot + .72, 38), (chot + .8, 39)], t), X)
    vx = bx - 6; vy = by - (262 - CAT) * 2 * z
    if n and t < chot + .5:      # vết rìu cháy sáng trên thân cây, mỗi nhát sâu thêm
        r = anh(R5 + 'rach2_0.png'); r = r.crop(r.getbbox()).rotate(90, expand=True); r = r.resize((int(18 + 15 * n + 24 * (w >= 0)), int(8 + 4 * n))); giua(P, _nhuom(r, (255, 214, 90), .4), vx, vy, 1 - em((w - .1) / .3))
    if w >= 0:      # thân trên đổ xuống bên phải, nhanh dần, nện xuống rồi nổ thành hoa
        u = min(1, w / .4); im = Image.fromarray(tren); im = _nhuom(im, (255, 240, 170), .75 * np.exp(-max(0, g_) / .1)) if g_ >= 0 else im; m = (1 - em((g_ - .08) / .3)) * het if g_ > 0 else 1
        if m > .02: cay(im, -84 * u ** 2.2 + (5 * np.exp(-g_ / .08) * np.sin(g_ * 40) if g_ > 0 else 0), (128, CAT), m)
        if g_ > 0:
            u = em(g_ / .7); [hoa(P, ('canh3_0.png', 'canh1_0.png', 'canh2_0.png')[i % 3], 330 + 42 * i + (i - 3) * 26 * u, Y - 60 - (60 + 34 * (i * 5 % 4)) * u, .7 + .5 * u, 40 * i + 70 * u, (1 - em((g_ - .35) / .45))) for i in range(7)]
    for i, v_ in enumerate(D_):      # hoa quế bay như lưỡi dao tới địch
        q = (t - v_) / .5
        if 0 < q < 1: [hoa(P, ('canh1_0.png', 'canh2_0.png')[j % 2], 330 + 40 * j + (190 + 30 * j) * em(q), 220 + 40 * j + (170 - 20 * j) * q, .75 + .1 * i, -34 + 20 * j, min(1, 4 * q) * (1 - em((q - .7) / .3))) for j in range(2 + (i > 0))]
        tia(P, t, v_, vx - 10, vy); tia(P, t, v_ + .12, xd - 8, Y - 70); tia(P, t, v_ + .16, 540, Y - 40)
    liem(P, w, X + 150, Y - 78, 56, 190, -86, dai=.26); tia(P, t, chot, vx, vy, 1); tia(P, t, do_, 450, Y - 44, 1); tia(P, t, do_ + .04, 560, Y - 40, 1); RUNG[0] = max(RUNG[0], 18 * np.exp(-g_ / .14) if g_ >= 0 else 0)


def chu(c, co_, anh_, mau, sang):      # một chữ: phông có sẵn làm khuôn, phủ ảnh sơn son dát vàng, viền sáng
    if (c, co_) not in _k:
        f = ImageFont.truetype('C:/Windows/Fonts/STXINWEI.TTF', co_); m = Image.new('L', (co_ + 24, co_ + 24)); ImageDraw.Draw(m).text((12 + co_ / 2, 12 + co_ / 2), c, font=f, fill=255, anchor='mm'); m = m.point(lambda v: 255 if v > 110 else 0); r1 = m.filter(ImageFilter.MaxFilter(3)); r2 = m.filter(ImageFilter.MaxFilter(7))
        t = anh(R6 + anh_).resize(m.size, 0); q = np.array(t).astype(float); q[..., :3] = np.clip(q[..., :3] * 1.45 + 18, 0, 255); t = Image.fromarray(q.astype('uint8')); o = Image.new('RGBA', m.size); o.paste((70, 8, 12, 255), (0, 0), r2); o.paste((255, 222, 120, 255), (0, 0), r1); o.paste(_nhuom(t, mau, .3), (0, 0), m); _k[(c, co_)] = o
    o = _k[(c, co_)]; return _nhuom(o, (255, 250, 220), sang) if sang > .02 else o
def B_(P, t):      # CHỮ RÌU: mỗi nhát viết một chữ khổng lồ, chữ nào thành sự thật chữ ấy: ĐỊNH đứng sững, TRỌNG nặng ngàn cân, PHÁ vỡ tan
    D_ = (.5, 1.16); chot = 2.14; X = np.interp(t, [0, .46, .5, 1.1, 1.16, 2.06, chot], [120, 120, 142, 142, 160, 156, 190]); toi(P, em((t - .4) / .15) * (1 - em((t - 2.95) / .25))); w1, w2, w3 = t - D_[0], t - D_[1], t - chot; xc, yc = 424, 206
    def hien(c, w, tan, co_=150, anh_='chat3_0.png', mau=(255, 190, 70), y=yc, z=1.):
        if not 0 <= w < tan + .25: return
        o = chu(c, co_, anh_, mau, .95 * np.exp(-w / .07) + .8 * np.exp(-((w - .16) / .05) ** 2)); q = np.array(o); yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; q[..., 3] = np.where((xx + yy) / (2 * q.shape[0]) < em(w / .13) * 1.05, q[..., 3], 0); lop(P, Image.fromarray(q), xc, y, z * (1 + .22 * np.exp(-max(0, w - .1) / .05) * (w > .1)), 1 - em((w - tan) / .25))
    dinh = .18; hien('定', w1, .56)
    ep = em((w2 - .16) / .12); hien('重', w2, .84, 158, 'chat1_0.png', (255, 214, 120), yc - 26 + 74 * ep, 1.)
    if 0 <= w3 < .7:
        if w3 < .16: hien('破', w3, .5, 220, 'chat3_0.png', (255, 80, 50), 226)
        else:      # chữ PHÁ vỡ thành mảnh vàng bay
            u = w3 - .16; o = chu('破', 220, 'chat3_0.png', (255, 80, 50), .7 * np.exp(-u / .08))
            for im, x, y in vo_manh('pha', chu('破', 220, 'chat3_0.png', (255, 80, 50), 0), 34): dx, dy = x - 122, y - 122; k = em(u / .45); giua(P, _nhuom(im, (255, 240, 190), .8 * np.exp(-u / .1)).rotate((x * 7 % 160 - 80) * k, expand=True), xc + 2 * dx * (1 + 1.1 * k), 226 + 2 * dy * (1 + .9 * k) + 130 * u * u, 1 - em((u - .2) / .32))
    dung = D_[0] + dinh; td = min(t, dung) if t < D_[1] + .16 else t; g_ = w3 - .14; CON = [(0, 508, 0), (2, 574, 14), (1, 456, 18)]; xd = np.interp(td, [0, dung, chot + .14, chot + .6], [600, 398, 398, 500]); vang = .5 * (w1 > dinh) * (w2 < .16) + .35 * np.exp(-((w2 - .2) / .08) ** 2)
    e = ('chay', int(td * 26)) if t < D_[1] + .16 else ('trung2', (2, 5, 7, 9)[min(3, int((w2 - .16) / .07))]) if g_ < 0 else dich_anh(t, (), chot + .14)
    pu = None if w2 < .16 else min(7, 4 + int((w2 - .16) / .07)) if g_ < 0 else min(9, 6 + int(g_ / .08)); bay = 50 * np.sin(np.pi * np.clip(g_ / .36, 0, 1)); tr = .8 if 0 <= g_ < .08 else 0
    for lo, x, y in sorted(CON, key=lambda c: c[2]): a = quai(lo, int(td * 8 + lo) % 4 if pu is None else pu, pu is not None); xx = x + 90 * (1 - em(td / dung)) + (x - 430) * .5 * em(g_ / .4) * (g_ > 0); giua(P, _bong(a, .25), xx, Y + y + 3); dan(P, _nhuom(a, (255, 250, 235) if tr else (255, 206, 90), max(tr, vang)) if max(tr, vang) > .02 else a, xx - 96, Y + y - 130 - bay)
    a, q = _khung_dt(*e, 'west') if e[0] == 'chay' else _dau(*e, 'west'); giua(P, _bong(a, .24), xd, Y + 5); dan(P, _nhuom(a, (255, 250, 235) if tr else (255, 206, 90), max(tr, vang)) if max(tr, vang) > .02 else a, xd - 2 * q[0], Y - bay - 2 * q[1])
    ng(P, 'd_xu/east_1', chon([(0, 38), (.2, 1), (.34, 3), (D_[0], 6), (.72, 7), (.8, 20), (.9, 22), (D_[1] - .04, 16), (D_[1], 17), (1.36, 18), (1.5, 21), (1.66, 23), (1.86, 25), (2.0, 27), (chot - .02, 30), (chot + .6, 34), (chot + .72, 38), (chot + .8, 39)], t), X)
    liem(P, w1, X + 100, Y - 120, 80, 180, -10); liem(P, w2, X + 120, Y - 90, 70, 200, -86); liem(P, w3, X + 170, Y - 130, 120, 300, -24, dai=.36)
    tia(P, t, D_[0] + .16, xc, yc, 1); tia(P, t, D_[1] + .24, xc, Y - 20, 1); tia(P, t, chot + .14, xc, 226, 1); tia(P, t, chot + .18, 500, Y - 50, 1); tia(P, t, chot + .2, 400, Y - 60, 1)


DAI = np.array([(26, 34, 66), (40, 92, 104), (74, 142, 116), (206, 150, 78), (246, 226, 178)], float)
def ve_tranh(a, m):      # người bị vẽ vào tranh: màu khoáng của bích họa + nét viền vàng
    q = np.array(a).astype(float); l = q[..., :3].mean(-1) / 255; i = np.clip(l * 1.5 * 4, 0, 3.99).astype(int); q[..., :3] = q[..., :3] * (1 - .68 * m) + DAI[i] * .68 * m; al = Image.fromarray((q[..., 3] > 90).astype('uint8') * 255); v = np.array(al.filter(ImageFilter.MaxFilter(3))) > 0; r = v & (q[..., 3] <= 90)
    q[r] = (250, 206, 96, 255 * m); return Image.fromarray(q.clip(0, 255).astype('uint8'))
def C(P, t):      # BÍCH HỌA: một nhát rìu xuống đất, cả trận đấu hóa thành tranh tường hang đá; ai trong tranh thì đứng sững, chỉ mình cô đi lại được; chém vỡ cả bức tranh
    cam, D_, chot = .46, (.98, 1.34, 1.68), 2.36; X = np.interp(t, [0, .4, cam, .8, .98, 1.22, 1.34, 1.56, 1.68, 1.95, 2.28, chot], [120, 120, 140, 160, 250, 270, 350, 370, 300, 240, 236, 262]); n = sum(t >= v for v in D_); s = nhip(D_, t); g_ = t - chot - .06; NEN = 'nen'
    if NEN not in _k: _k[NEN] = anh(R6 + 'nen1_0.png').resize((336, 319), 0).crop((0, 0, 336, 316))
    M = _k[NEN]; ox, oy = -16, -16; r = 430 * em((t - cam) / .42) ** 1.3 if t > cam else 0
    toi(P, em((t - .3) / .2) * (1 - em((t - 3.) / .25)))
    if r > 2 and g_ < 0:
        q = np.array(M); yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.hypot(xx - (X + 90 - ox) / 2, (yy - (Y - oy) / 2) * 1.1) + 5 * np.sin(np.arctan2(yy - 240, xx - 110) * 9); q[..., 3] = np.where(d < r, 255, 0); v = (d > r - 7) & (d < r); q[v, :3] = (255, 226, 120); im = Image.fromarray(q); dan(P, _nhuom(im, (255, 246, 210), .12 * em((t - 2.0) / .3)) if t > 2. else im, ox, oy)
    VET = [(392, 402), (470, 430), (566, 440)]
    if n and g_ < 0:      # vết nứt dát vàng lan từ chỗ rìu chém, chưa vỡ
        for i, v_ in enumerate(D_[:n]): a = anh(R6 + 'nut2_0.png'); k = .26 + .26 * em((t - v_) / .16) + (.95 if i == 1 else .1) * em((t - 1.95) / .4); a = a.rotate(50 * i); lop(P, _nhuom(a, (255, 246, 200), .5 * np.exp(-(t - v_) / .1)), VET[i][0], VET[i][1] - 50 - 60 * i % 90, k, .95)
    td = min(t, .62); tranh = em((t - .56) / .14) * (g_ < 0); CON = [(0, 486, 2), (2, 570, 14)]; xd = np.interp(t, [0, .62, chot, chot + .5], [560, 396, 396, 450]); tr = .75 * any(0 <= t - v_ < .05 for v_ in D_) if g_ < 0 else .8 * (g_ < .08); bay = 56 * np.sin(np.pi * np.clip(g_ / .38, 0, 1))
    def dat(a, x, y):
        a = ve_tranh(a, tranh) if tranh > .05 else a; a = _nhuom(a, (255, 244, 206), tr) if tr else a; dan(P, a, x, y)
    pu = None if g_ < 0 else min(9, 4 + int(g_ / .08))
    for lo, x, y in CON: a = quai(lo, int(td * 8 + lo) % 4 if pu is None else pu, pu is not None); giua(P, _bong(a, .25), x, Y + y + 3); dat(a, x - 96 + 3 * s * (-1) ** n, Y + y - 130 - bay * .6)
    e = ('chay', int(td * 26)) if td < .5 or g_ < 0 and t < .62 else ('j1', 3) if g_ < 0 else dich_anh(t, (), chot + .06); a, q = _khung_dt(*e, 'west') if e[0] in ('chay', 'j1') else _dau(*e, 'west'); giua(P, _bong(a, .24), xd, Y + 5); dat(a, xd - 2 * q[0] + 3 * s * (-1) ** n, Y - bay - 2 * q[1])
    k = chon([(0, 38), (.16, 1), (.3, 3), (cam, 6), (.74, 7), (D_[0] - .04, 10), (D_[0], 11), (1.12, 14), (1.24, 16), (D_[1], 17), (1.48, 18), (1.58, 3), (D_[2], 6), (1.84, 20), (1.98, 22), (2.12, 25), (2.24, 27), (chot - .02, 30), (chot + .5, 34), (chot + .6, 38), (chot + .68, 39)], t); ng(P, 'd_xu/east_1', k, X)
    if g_ >= 0:      # cả bức tranh vỡ, mảnh tranh rơi, để lộ trận đấu thật
        for im, x, y in vo_manh('tranh', M, 54, 5): dx, dy = x - 210, y - 200; k_ = em(g_ / .6); mo = 1 - em((g_ - .1) / .42); giua(P, _nhuom(im, (255, 240, 190), .7 * np.exp(-g_ / .07)).rotate((x * 11 % 120 - 60) * k_, expand=True), ox + 2 * x + 1.5 * dx * k_, oy + 2 * y + 1. * dy * k_ + 420 * g_ * g_, mo) if mo > .02 else 0
        u = em(g_ / .7); [hoa(P, 'manh1_0.png', 330 + 110 * i + 30 * u * i, 300 + 40 * i * i + 90 * u, .9, 30 * i + 40 * u, .85 * (1 - em((g_ - .2) / .4))) for i in (0, 2)]
    liem(P, t - cam, X + 90, Y - 110, 70, 150, -10); liem(P, t - D_[0], X + 80, Y - 70, 50, 120, 200); liem(P, t - D_[1], X + 90, Y - 70, 56, 170, -88); liem(P, t - D_[2], X + 90, Y - 100, 70, 150, -10); liem(P, t - chot, X + 150, Y - 110, 110, 300, -80, dai=.34)
    tia(P, t, cam, X + 90, Y - 10, 1); [tia(P, t, v_, VET[i][0], VET[i][1] - 6) for i, v_ in enumerate(D_)]; tia(P, t, chot + .02, 400, Y - 70, 1); tia(P, t, chot + .07, 500, Y - 60, 1)


p3.CHU[:] = [(A, 'A. Đốn Quế Cung Trăng', 'Mỗi nhát chặt, cây sáng thêm, hoa bay như dao.', 'Nhát cuối đốn cả cây đổ xuống đầu địch.'), (B_, 'B. Chữ Rìu', 'Rìu viết chữ, chữ thành sự thật: ĐỊNH đứng sững,', 'TRỌNG nặng ngàn cân, PHÁ vỡ tan.'), (C, 'C. Bích Họa', 'Cả trận hóa thành tranh tường, địch đứng sững', 'trong tranh. Nhát cuối chém vỡ bức tranh.')]
def khung_c6(k): return p3.khung_c3(k)
def khung_q6(k): return p3.khung_c3(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET6 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(5 if soi else 9) as ex: L = list(ex.map(khung_c6 if soi else khung_q6, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac4{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
