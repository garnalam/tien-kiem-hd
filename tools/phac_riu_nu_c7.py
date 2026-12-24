"""Phác động chiêu 3 rìu nữ lần 9 (24/12): ba ĐỘNG TÁC + ba NHỊP khác hẳn nhau. A Một Nhát (bước chậm, đúng một nhát), B Viết Đất (kéo rìu viết chữ Sơn, dộng cán đóng ấn), C Treo Trăng (móc, quăng, giật).
   python tools/phac_riu_nu_c7.py [khung,.. ảnh soi]. Người: kn3/{d_buoc,d_mot,d_keo,d_an,d_moc} (rnu4/gen.py); hình: rnu5, rnu6"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
import phac_riu_nu_c6 as p6
from phac_riu_nu_c6 import *
from phac_riu_nu_c3 import _bong, _nhuom, _dau, _khung_dt
from phac_riu_nu_c6 import _k
Y = p6.Y; HET7 = 3.4; DAT = Y + 8


def ng2(P, ten, k, x, y=None, lat=0, sang=0, mau=VANG):
    y = Y if y is None else y; c = khung_nguoi(N + ten + '/', k)[0]; gx = 104
    if lat: c = ImageOps.mirror(c); gx = c.width - gx
    giua(P, _bong(c, .28), x + 2 * (c.width / 2 - gx), y + 4); dan(P, _nhuom(c, mau, sang) if sang > .02 else c, x - 2 * gx, y - 416)
def dt2(P, e, x, y=None, bay=0, trang=0, tranh=0, goc=0, den_=0, bong=1):      # đối thủ nhìn sang trái, đặt chỗ nào cũng được
    y = Y if y is None else y; a, q = _khung_dt(*e, 'west') if e[0] in ('chay', 'j1') else _dau(*e, 'west')
    if bong: giua(P, _bong(a, .24), x, y + 5)
    a = ve_tranh(a, tranh) if tranh > .05 else a; a = _nhuom(a, (255, 246, 222), trang) if trang else a
    if den_ > .02: v = np.array(a).astype(float); v[..., :3] = v[..., :3] * (1 - den_) + np.array((34, 14, 22)) * den_; a = Image.fromarray(v.astype('uint8'))
    if goc: w = Image.new('RGBA', (280, 280)); w.paste(a, (140 - q[0], 140 - q[1] + 26), a); a = w.rotate(goc, center=(140, 140)); q = (140, 166)
    dan(P, a, x - 2 * q[0], y - bay - 2 * q[1])


def A(P, t):      # MỘT NHÁT: mỗi bước chân là bích họa loang thêm một vòng; ngồi thấp, im phăng phắc; một đường rìu; vẫn im; rồi cả bức tranh trượt đôi
    b0, ngoi, cat, no = .16, 1.46, 1.98, 2.42; BC = [.2 + .25 * i for i in range(5)]; X = np.interp(t, [0, b0, ngoi, cat - .02, cat + .05], [84, 92, 196, 200, 262]); g_ = t - no
    if 'nen' not in _k: _k['nen'] = anh(R6 + 'nen1_0.png').resize((336, 319), 0).crop((0, 0, 336, 316))
    M = _k['nen']; ox, oy = -16, -16; r = sum(v * em((t - q - .02) / .17) for q, v in zip(BC, (34, 44, 62, 92, 190))); toi(P, em((t - .1) / .3) * (1 - em((t - 3.1) / .25)))
    if r > 2 and g_ < 0:
        q = np.array(M); yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.hypot(xx - (150 - ox) / 2, (yy - (Y - oy) / 2) * 1.1) + 5 * np.sin(np.arctan2(yy - 240, xx - 80) * 9); q[..., 3] = np.where(d < r, 255, 0); v = (d > r - 6) & (d < r) & (r < 415); q[v, :3] = (255, 226, 120)
        lang = .42 * em((t - ngoi) / .3) * (1 - em((t - cat) / .04)); q[..., :3] = q[..., :3] * (1 - lang); dan(P, Image.fromarray(q), ox, oy)
    cham = np.interp(t, [0, .6, 1.05, 1.22], [0, .6, .84, .87]); CON = [(0, 506, 2), (2, 588, 14)]; xd = np.interp(cham, [0, .87], [560, 424]); tranh = em((t - .95) / .22) * (g_ < 0); pu = None if g_ < 0 else min(9, 4 + int(g_ / .08)); tr = .8 * (0 <= g_ < .08)
    for lo, x, y in CON: a = quai(lo, int(cham * 8 + lo) % 4 if pu is None else pu, pu is not None); giua(P, _bong(a, .25), x, Y + y + 3); a = ve_tranh(a, tranh) if tranh > .05 else a; dan(P, _nhuom(a, (255, 246, 222), tr) if tr else a, x - 96, Y + y - 130)
    dt2(P, ('chay', int(cham * 24)) if g_ < 0 else dich_anh(t, (), no), xd, tranh=tranh, trang=tr)
    k, f = (1, 'd_buoc') if t < b0 else (4 + int((t - b0) / .062) % 33, 'd_buoc') if t < ngoi else (chon([(ngoi, 3), (ngoi + .07, 4), (ngoi + .14, 6), (ngoi + .24, 11), (cat, 17), (cat + .07, 18), (cat + .14, 19), (cat + .22, 20), (cat + .32, 22), (cat + .45, 26), (3.1, 34), (3.18, 35), (3.26, 37)], t), 'd_mot'); ng2(P, f + '/east_1', k, X)
    w = t - cat
    if 0 <= w < .5:      # một đường sáng mảnh vắt ngang cả màn
        a = anh(R5 + 'rach2_0.png'); a = a.crop(a.getbbox()).rotate(90, expand=True); c = np.array(a); c[..., 3] = (c[..., 3] > 120) * 255; a = Image.fromarray(c).resize((int(16 + 330 * em(w / .05)), max(2, int(9 * (1 - em(w / .16)) + 2)))); giua(P, a.rotate(9, expand=True), 336, Y - 116, 1 - em((w - .36) / .14)); RUNG[0] = max(RUNG[0], 6 * np.exp(-w / .03))
    if g_ >= 0:      # tranh trượt đôi theo đúng đường cắt, rồi rã
        if ('hai' not in _k):
            q = np.array(M); yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; tr_ = yy < 190 - (xx - 176) * np.tan(np.radians(9)); _k['hai'] = []
            for c in (tr_, ~tr_): v = q.copy(); v[..., 3] = np.where(c, 255, 0); _k['hai'].append(Image.fromarray(v))
        u = em(g_ / .3); mo = 1 - em((g_ - .2) / .1)
        if g_ < .26: dan(P, _k['hai'][1], ox - 10 * u, oy + 6 * u); dan(P, _k['hai'][0], ox + 60 * u, oy - 26 * u)
        else:
            h = g_ - .26
            for j, (dx0, dy0) in enumerate(((60, -26), (-10, 6))):
                for im, x, y in vo_manh(f'hai{j}', _k['hai'][j], 26, 7 + j): k_ = em(h / .5); m = 1 - em((h - .05) / .4); giua(P, im.rotate((x * 11 % 100 - 50) * k_, expand=True), ox + dx0 + 2 * x + (x - 168) * 1. * k_, oy + dy0 + 2 * y + (y - 190) * .8 * k_ + 500 * h * h, m) if m > .02 else 0
        ng2(P, 'd_mot/east_1', k, X); tia(P, t, no, xd - 6, Y - 70, 1); tia(P, t, no + .04, 520, Y - 50, 1)
        if g_ < .5: dt2(P, dich_anh(t, (), no), xd, trang=tr); [dan(P, quai(lo, pu, True), x - 96, Y + y - 130) for lo, x, y in CON]


NET = [np.array(v, float) for v in ([(.05, .44), (.07, .7), (.12, .9), (.3, .9), (.5, .88), (.7, .87), (.9, .85), (.95, .64), (.96, .42)], [(.96, .42), (.84, .1), (.62, -.04), (.47, .02)], [(.47, .02), (.48, .3), (.48, .6), (.48, .84)])]      # đường chạy trên chữ Sơn: vòng ngoài liền nét, nhấc bút, nét giữa
KHO = (178, 362, 424, 206)      # chữ nằm trên đất: x, y, rộng, cao
def chu_dat():
    if 'dat' not in _k:
        f = ImageFont.truetype('C:/Windows/Fonts/STXINWEI.TTF', 300); m = Image.new('L', (420, 420)); ImageDraw.Draw(m).text((210, 210), '山', font=f, fill=255, anchor='mm'); m = m.crop(m.getbbox()).resize((KHO[2] // 2, KHO[3] // 2)).point(lambda v: 255 if v > 110 else 0); w = Image.new('L', (KHO[2] // 2 + 12, KHO[3] // 2 + 12)); w.paste(m, (6, 6)); r1, r2 = w.filter(ImageFilter.MaxFilter(3)), w.filter(ImageFilter.MaxFilter(7))
        t = anh(R6 + 'chat2_0.png').resize(w.size, 0); l = np.array(t.convert('L')).astype(float) / 255; l = np.clip((l - .08) * 1.5, 0, 1)[..., None]; q = np.where(l < .55, np.array((150, 14, 20)) * (1 - l / .55) + np.array((232, 52, 26)) * l / .55, np.array((232, 52, 26)) * (1 - (l - .55) / .45) + np.array((255, 226, 120)) * (l - .55) / .45); t = Image.fromarray(np.dstack([q, np.full(q.shape[:2], 255)]).astype('uint8'), 'RGBA'); o = Image.new('RGBA', w.size); o.paste((120, 30, 10, 255), (0, 0), r2); o.paste((255, 236, 160, 255), (0, 0), r1); o.paste(t, (0, 0), w); _k['dat'] = o
    return _k['dat']
def B_(P, t):      # VIẾT ĐẤT: lưỡi rìu là ngọn bút, chạy liền một mạch viết chữ SƠN quanh chân địch; nhấc rìu thì chữ bay khỏi đất, dộng cán thì chữ sập xuống nặng như núi
    if 'net' not in _k:
        from scipy.interpolate import splprep, splev
        Q, M_ = [], []
        for a, v in enumerate(NET): tck, _ = splprep(v.T, s=.0004, k=3); q = np.array(splev(np.linspace(0, 1, 400), tck)).T * (KHO[2], KHO[3]) + KHO[:2]; Q.append(q); M_ += [a != 1] * 400
        Q = np.vstack(Q); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; _k['net'] = (Q, d / d[-1], np.array(M_))
    Q, D, MUC = _k['net']; b0, b1, an = .3, 1.72, 2.24; p = np.clip((t - b0) / (b1 - b0), 0, 1); p = p - .05 * np.sin(2 * np.pi * p); toi(P, em((t - b0) / .3) * (1 - em((t - 3.1) / .25))); w = t - an; n_ = len(Q) - 1; i = min(n_, int(np.searchsorted(D, p))); T_ = Q[min(n_, i + 8)] - Q[max(0, i - 8)]; lat = T_[0] < -8 or 400 <= i < 800
    nang = em((t - 1.86) / .26) * (w < 0) if w < 0 else 1 - em((w + .0) / .05); cao = 214 * nang; o = chu_dat(); tan = 1 - em((w - .62) / .3)
    if p > 0:
        if p < 1:      # hiện dần quanh chỗ lưỡi rìu đã lướt qua
            k = 'h%d' % (i // 4)
            if k not in _k:
                m = Image.new('L', o.size); d = ImageDraw.Draw(m)
                for j in range(0, i, 3):
                    if MUC[j]: x, y = (Q[j] - KHO[:2]) / 2 + 6; d.ellipse((x - 25, y - 15, x + 25, y + 15), fill=255)
                q = np.array(o); q[..., 3] = np.minimum(q[..., 3], np.array(m)); _k[k] = Image.fromarray(q)
            dan(P, _k[k], KHO[0] - 12, KHO[1] - 12)
        else:
            sg = .75 * np.exp(-w / .12) if w >= 0 else .5 * np.exp(-((t - b1) / .08) ** 2) + .2 * nang
            if nang > .03: dan(P, _bong(o, .3 * (1 - .4 * nang)), KHO[0] - 12, KHO[1] - 12) if False else None
            if nang < .03: dan(P, _nhuom(o, (255, 248, 210), sg) if sg > .02 else o, KHO[0] - 12, KHO[1] - 12, tan)
    ep = np.clip(w / .06, 0, 9); X, Y_ = Q[i] if p < 1 else Q[-1]; hv = lambda x0, x1, f: x0 + (x1 - x0) * (.5 + .5 * np.sin(t * f)); V = [('dt', hv(262, 292, 7) if .8 < t and w < 0 else 278, 494), (0, 466 + (12 * np.sin(t * 9) if w < 0 else 0), 462), (2, 512, 508)]; tr = .8 * (0 <= w < .07); L = []
    for v, x, y in V:
        if v == 'dt': e = ('chay', int(t * 22)) if t < 1.8 else ('trung2', 5) if w < 0 else ('trung2', (2, 5, 7, 9)[min(3, int(ep))]) if w < .22 else ('nga2', 7) if w < .3 else ('nga2', 9); L.append((y, lambda e=e, x=x, y=y: dt2(P, e, x, y, trang=tr)))
        else:
            def f(v=v, x=x, y=y): a = quai(v, int(t * 8 + v) % 4 if w < 0 else min(9, 4 + int(ep)), w >= 0); giua(P, _bong(a, .25), x, y + 3); dan(P, _nhuom(a, (255, 246, 222), tr) if tr else a, x - 96, y - 130)
            L.append((y, f))
    if t < b0: L.append((Q[0][1], lambda: ng2(P, 'd_keo/east_1', chon([(0, 0), (.1, 1), (.18, 3)], t), Q[0][0], Q[0][1])))
    elif p < 1:
        k = 4 + int((t - b0) / .034) % 21
        def f():
            if MUC[i]: s = anh('gen_ai/ket_qua/tho/rnu4/toe3_0.png').crop((0, 14, 84, 96)); q_ = np.array(s); q_[..., 3] = (q_[..., 3] * np.clip((84 - np.arange(84)) / 26, 0, 1) * np.clip(np.arange(84) / 20, 0, 1)).astype('uint8'); s = Image.fromarray(q_).resize((50, 28)); s = ImageOps.mirror(s) if lat else s; dan(P, s, X - 146 if not lat else X + 46, Y_ - 50, .9)
            ng2(P, 'd_keo/east_1', k, X, Y_, lat)
        L.append((Y_, f))
    else: L.append((Y_ + 1, lambda: ng2(P, 'd_an/east_1', chon([(0, 4), (1.8, 5), (1.9, 6), (2.0, 7), (2.1, 8), (an, 11), (an + .1, 12), (an + .2, 14), (an + .32, 16), (an + .46, 19), (an + .6, 22), (3.1, 37), (3.18, 38), (3.26, 39)], t), X, Y_)))
    if p >= 1 and .03 <= nang < .6: dan(P, _nhuom(o, (255, 248, 210), .3 * nang), KHO[0] - 12, KHO[1] - 12 - cao)
    for _, f in sorted(L, key=lambda v: v[0]): f()
    if p >= 1 and nang >= .6: dan(P, _nhuom(o, (255, 248, 210), .3 * nang) , KHO[0] - 12, KHO[1] - 12 - cao)      # chữ đang ở trên không, phía trước mọi người
    if w >= 0: tia(P, t, an, X + 36, Y_ - 2, 1); tia(P, t, an + .04, 272, 470); tia(P, t, an + .05, 490, 458); RUNG[0] = max(RUNG[0], 22 * np.exp(-w / .13))


def C(P, t):      # TREO TRĂNG: móc rìu ngoắc địch, ngửa người quăng lên treo trên mặt trăng; rồi giật rìu một cái, kéo cả vầng trăng rơi xuống bầy còn lại
    moc_, nem, dinh, giat, roi = .42, 1.0, 1.3, 2.12, 2.34; X = np.interp(t, [0, .3, moc_, .8], [120, 140, 168, 162]); toi(P, em(t / .3) * (1 - em((t - 3.1) / .25))); h = t - dinh; g_ = t - roi; mx, my = 392, 200; my += 130 * (1 - em(t / .5))
    if t > giat: u = np.clip((t - giat) / (roi - giat), 0, 1); mx, my = 392 + 60 * u, 200 + 150 * u ** 2.2
    m = co(anh(R6 + 'trang2_0.png').crop((2, 2, 238, 238)), .82); s = .6 * np.exp(-h / .12) if h >= 0 else 0
    if g_ < .05:
        im = _nhuom(m, (255, 252, 230), s) if s > .02 else m; giua(P, im, mx + (4 * np.exp(-h / .1) * np.sin(h * 60) if h > 0 else 0), my, em(t / .35))
        if h >= 0: a = anh(R6 + 'nut1_0.png'); a = _nhuom(a, (255, 250, 226), .75); lop(P, a.rotate(20), mx, my + 6, (.2 + .3 * em(h / .1)) * 1.1, .85)
    CON = [(0, np.interp(t, [0, .9, 1.4, 2.1], [500, 500, 470, 400]), 2), (2, np.interp(t, [0, .9, 1.4, 2.1], [580, 580, 556, 486]), 14), (1, np.interp(t, [0, 1.2, 2.1], [600, 600, 560]), -12)]; tr = .8 * (0 <= g_ < .08); pu = None if g_ < 0 else min(9, 4 + int(g_ / .07))
    for lo, x, y in sorted(CON, key=lambda v: v[2]): a = quai(lo, int(t * 10 + lo) % 4 if pu is None else pu, pu is not None); giua(P, _bong(a, .25), x, Y + y + 3); dan(P, _nhuom(a, (255, 246, 222), tr) if tr else a, x - 96, Y + y - 130)
    if t < moc_: dt2(P, ('chay', int(t * 24)), np.interp(t, [0, moc_], [460, 322]))
    elif t < nem - .05: q = em((t - moc_ - .1) / .3); dt2(P, ('trung2', 2 + int((t - moc_) / .1) % 3), 322 - 58 * q, trang=.7 * (t - moc_ < .06), bay=6 * q)
    elif t < dinh:      # bay vút lên trăng, người tối dần thành bóng
        u = (t - nem + .05) / (dinh - nem + .05); x = 264 + (mx - 264) * u; y = (Y - 40) + (my + 34 - Y + 40) * (1 - (1 - u) ** 1.8); dt2(P, ('nga2', 5), x, y, goc=-300 * u, den_=u ** 2, bong=0)
    elif g_ < .05: dt2(P, ('trung2', 2), mx + 4, my + 62, goc=28, den_=1, bong=0)
    else: dt2(P, ('nga2', 9), 420, Y + 22, trang=tr)
    if g_ >= .05:      # trăng vỡ như sứ ngà
        h2 = g_ - .05
        for im, x, y in vo_manh('trang', m, 40, 4): k_ = em(h2 / .55); mo = 1 - em((h2 - .16) / .42); giua(P, _nhuom(im, (255, 252, 232), .7 * np.exp(-h2 / .1)).rotate((x * 13 % 160 - 80) * k_, expand=True), mx + 2 * (x - 97) * (1 + .9 * k_), my + 2 * (y - 97) * (1 + .7 * k_) - 50 * k_ + 260 * h2 * h2, mo) if mo > .02 else 0
    ng2(P, 'd_moc/east_1', chon([(0, 0), (.2, 1), (moc_ - .06, 2), (moc_ + .02, 4), (.52, 7), (.58, 9), (.66, 11), (.74, 13), (.8, 15), (.86, 17), (nem - .06, 19), (nem, 20), (nem + .08, 21), (nem + .18, 22), (1.34, 24), (1.52, 26), (1.7, 28), (1.96, 29), (giat - .05, 30), (giat + .02, 32), (giat + .16, 33), (giat + .3, 34), (3.0, 36), (3.1, 37), (3.2, 39)], t), X)
    tia(P, t, moc_, 300, Y - 60); tia(P, t, dinh, mx, my + 6, 1); tia(P, t, roi, mx - 40, Y - 40, 1); tia(P, t, roi + .04, mx + 60, Y - 60, 1); RUNG[0] = max(RUNG[0], 20 * np.exp(-g_ / .13) if g_ >= 0 else 0)


p3.CHU[:] = [(A, 'A. Một Nhát', 'Bước chậm, mỗi bước thế giới hóa thành tranh.', 'Im lặng. Đúng một đường rìu, tranh trượt đôi.'), (B_, 'B. Viết Đất', 'Kéo rìu viết chữ SƠN (núi) quanh chân địch.', 'Nhấc rìu chữ bay lên, dộng cán chữ sập xuống.'), (C, 'C. Treo Trăng', 'Móc rìu ngoắc địch, quăng lên treo trên trăng.', 'Giật rìu, kéo cả vầng trăng rơi xuống.')]
def khung_c7(k): return p3.khung_c3(k)
def khung_q7(k): return p3.khung_c3(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET7 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(5 if soi else 9) as ex: L = list(ex.map(khung_c7 if soi else khung_q7, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac5{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
