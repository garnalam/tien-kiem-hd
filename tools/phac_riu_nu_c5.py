"""Phác động chiêu 3 rìu nữ lần 7 (23/12), mỗi ý một LUẬT LẠ như rìu nam: A Trảm Bóng, B Tơ Mệnh, C Cán Cân. python tools/phac_riu_nu_c5.py [khung,.. ảnh soi]
   Hình: gen_ai/ket_qua/tho/rnu5; người: gen_ai/don_moi/tho_riu_nu/kn3/{d_xu,d_luc}"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
import phac_riu_nu_c4 as p4
from phac_riu_nu_c4 import *
from phac_riu_nu_c3 import _bong, _nhuom, _dau, _khung_dt
from gif_chieu_dao_nam import quai
R5 = 'gen_ai/ket_qua/tho/rnu5/'; Y = p4.Y; HET5 = 3.3; DOTO = (255, 60, 60)
XU = [(0, 1), (.08, 3), (.2, 6)]      # nhát bổ


def hinh_dt(k, h):      # người địch: ảnh + chân, đọc đúng như dich()
    return _khung_dt(k, h, 'west') if k in ('chay', 'j1') else _dau(k, h, 'west')
def con(P, loai, x, y, t, pu=None, trang=0, bay=0, do=0):      # quái: pu = dáng trúng đòn
    a = quai(loai, int(t * 8 + loai) % 4 if pu is None else pu, pu is not None)
    giua(P, _bong(a, .25), x, y + 3); a = _nhuom(a, (255, 250, 235), trang) if trang else _nhuom(a, DOTO, do) if do > .02 else a; dan(P, a, x - 96, y - 130 - bay)
def den(a, z, mo): q = np.array(a.resize((max(1, int(a.width * z)), max(1, int(a.height * z))), 0)); q[..., :3] = (38, 10, 14); q[..., 3] = (q[..., 3] > 90) * int(255 * mo); return Image.fromarray(q)
def anh_xu(k): return khung_nguoi(N + 'd_xu/east_1/', k)[0]


_m = {}
def man():      # khung sơn son + mặt lụa sáng đèn (từ hai ảnh màn)
    if not _m:
        k = anh(R5 + 'man2_0.png'); l = Image.new('RGBA', k.size); b = (24, 26, 296, 172); v = Image.new('RGBA', (180, 112), (232, 194, 142, 255)); c = anh(R5 + 'man3_0.png').crop((68, 38, 248, 150)); v.alpha_composite(c); l.paste(v.resize((b[2] - b[0], b[3] - b[1]), 0), b[:2]); _m['lua'] = l; _m['khung'] = k; _m['b'] = b
    return _m


def A(P, t):      # TRẢM BÓNG: màn rối bóng buông xuống; rìu thật chưa tới người, nhưng bóng rìu chém trúng bóng địch thì người đau thật
    D_ = (.86, 1.2, 1.56); mo_, chot = .3, 2.3; m = man(); X0, Y0 = 0, Y - 446; b = m['b']; X = np.interp(t, [0, .8, D_[0], D_[1], D_[2], 2.2, chot], [96, 96, 108, 116, 124, 118, 150])
    toi(P, em((t - mo_) / .2) * (1 - em((t - 2.95) / .25))); hien = em((t - mo_) / .22) * (1 - em((t - chot - .5) / .25)); n = sum(t >= v for v in D_); s = nhip(D_, t)
    k = chon([(0, 38), (.24, 1), (.4, 2), (.7, 3), (D_[0], 6), (1.06, 7), (D_[1] - .04, 10), (D_[1], 11), (1.42, 14), (D_[2] - .03, 16), (D_[2], 17), (1.74, 18), (1.82, 20), (1.92, 22), (2.04, 25), (2.14, 27), (chot - .02, 30), (chot + .6, 34), (chot + .7, 38), (chot + .78, 39)], t)
    xd = np.interp(t, [0, .5, chot, chot + .4], [590, 420, 432, 460]); hit = t - (D_[n - 1] if n else 9); nga = t - chot
    e = ('chay', int(t * 26)) if t < .5 else ('trung2', rn.TRUNG[min(6, int(hit / .05))]) if n and hit < .3 else ('trung2', 5) if t < chot else ('nga2', 5) if nga < .16 else ('nga2', 6) if nga < .4 else ('nga2', 7) if nga < .48 else ('nga2', 9)
    pu = None if not n else (2 + int(hit / .06) % 3 if hit < .3 else 1) if nga < 0 else min(9, 4 + int(nga / .08))
    CON = [(0, 512, 4), (2, 580, 14)]
    if hien > .02:
        L = m['lua'].copy(); W = Image.new('RGBA', L.size)
        ph = np.interp(t, [.6, 1.6, 1.8, 2.15, chot], [1.5, 1.6, 1.6, 1.95, 2.]); mo = em((t - mo_ - .16) / .2) * .9; ds = 168      # bóng: chân đứng ở mép dưới màn
        z = ph; c = den(anh_xu(k), z, mo); 
        def dat(c, x, y):
            q = Image.new('RGBA', L.size); q.paste(c, (int(x), int(y))); W.alpha_composite(q)
        ax = np.interp(t, [0, D_[0], D_[2], 2.15, chot], [66, 76, 88, 84, 92]); dat(c, ax - 104 * z, ds - 208 * z)
        zq = 1.5
        try: a_, cx, cy = hinh_dt(*e)
        except Exception: a_ = None
        if a_ is not None: q = den(a_, zq, mo); dat(q, 196 + (xd - 400) / 5 - cx * zq, ds - cy * zq)
        for lo, x, _y in CON: q = den(quai(lo, int(t * 8 + lo) % 4 if pu is None else pu, pu is not None), zq, mo); dat(q, 196 + (x - 400) / 2.3 - 48 * zq, ds - 65 * zq)
        q = np.array(W); al = np.array(L)[..., 3]; q[..., 3] = np.minimum(q[..., 3], al); L.alpha_composite(Image.fromarray(q)); L.alpha_composite(m['khung'])
        L = L.crop((0, 0, 320, max(20, int(200 * em((t - mo_) / .22))))); f = em(nga / .35) if nga >= .1 else 0
        if nga < .1: dan(P, L, X0, Y0, hien)
        else:      # màn bị xẻ ngang, nửa trên trượt đi
            CX = 172; T, D = L.crop((CX, 0, 320, 112)), L.copy(); D.paste((0, 0, 0, 0), (CX, 0, 320, 112)); dan(P, D, X0, Y0, hien); T_ = Image.new('RGBA', (200, 164)); T_.paste(T, (26, 26)); dan(P, T_.rotate(-9 * f), X0 + 2 * CX - 52 + 34 * f, Y0 - 52 - 22 * f, hien)
        for v, g_, cy in zip(D_, (62, -20, 84), (216, 220, 236)): liem(P, t - v, X0 + 400, Y0 + cy, 100, 250, (-10, 20, -84)[D_.index(v)], (255, 90, 60))
        if 0 <= nga < .42: r = anh(R5 + 'rach2_0.png'); r = r.crop(r.getbbox()).rotate(90, expand=True); r = r.resize((int(166 * em(nga / .06)) + 4, max(3, int(60 * (1 - .8 * em(nga / .4)))))); giua(P, r, 486, Y0 + 226, 1 - em((nga - .2) / .22))
    dich(P, *e, xd + 4 * s * (-1) ** n, bay=np.interp(nga, [0, .2, .4], [0, 60, 0]), trang=.75 if n and hit < .06 or 0 <= nga < .07 else 0)
    for lo, x, y in CON: con(P, lo, x + (30 * em(nga / .3) if nga > 0 else 0), Y + y, t, pu, .75 if n and hit < .06 or 0 <= nga < .07 else 0)
    ng(P, 'd_xu/east_1', k, X)
    for v in D_: tia(P, t, v, xd - 6, Y - 66); tia(P, t, v + .02, 500, Y - 40); tia(P, t, v + .04, 566, Y - 30)
    tia(P, t, chot, xd, Y - 76, 1); tia(P, t, chot + .04, 505, Y - 46, 1); tia(P, t, chot + .08, 570, Y - 36, 1)


def day(P, p, q, t, sang=0, mo=1, chung=0):      # sợi tơ đỏ căng từ p tới q; chung = độ võng
    a = anh(R5 + 'chi2_0.png'); a = a.crop(a.getbbox()); n = max(2, int(np.hypot(q[0] - p[0], q[1] - p[1]) / 26)); prev = p
    for i in range(1, n + 1):
        u = i / n; c = (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u + chung * 4 * u * (1 - u)); l = np.hypot(c[0] - prev[0], c[1] - prev[1]); w = a.crop(((i * 13) % 150, 0, (i * 13) % 150 + max(2, int(l / 2) + 2), a.height)); w = w.resize((w.width, 4), 0); w = _nhuom(w, (255, 236, 170), sang) if sang > .02 else w
        giua(P, w.rotate(-np.degrees(np.arctan2(c[1] - prev[1], c[0] - prev[0])), expand=True), (c[0] + prev[0]) / 2, (c[1] + prev[1]) / 2, mo); prev = c


def B_(P, t):      # TƠ MỆNH: tơ đỏ buộc cả bầy vào một nút; đánh một người, tất cả cùng đau; chém nút thì tất cả cùng gục
    no_, D_, chot = .36, (.36, .96, 1.24, 1.52), 2.32; toi(P, em((t - no_) / .15) * (1 - em((t - 2.95) / .25))); n = sum(t >= v for v in D_); hit = t - (D_[n - 1] if n else 9); nga = t - chot; s = nhip(D_, t)
    X = np.interp(t, [0, .3, no_, .9, .96, 1.24, 1.52, 2.25, chot], [110, 118, 136, 136, 146, 154, 164, 160, 186]); xd = np.interp(t, [0, .3, no_, 1.52, chot, chot + .4], [470, 278, 284, 302, 306, 360])
    chay = np.interp(t, [.66, .92, .96, 1.02], [0, 46, 46, 0]) if t < 1.02 else 0      # con cóc định chạy, bị tơ giật lại
    CON = [(1, 392, 6), (0, 470, -6), (2, 548 + chay, 10)]; NUT = (430, 226 - 4 * np.sin(t * 5)); noi = [em((t - no_ - .06 - i * .07) / .1) for i in range(4)]; het = 1 - em((nga - .05) / .4)
    Z = [(xd + 4, Y - 62), (392, Y - 40), (470, Y - 52), (548 + chay, Y - 26)]
    if t > no_ and het > .02:
        z = .86 * em((t - no_ - .12) / .16) * (1 + .1 * s + .03 * np.sin(t * 12) * (t > 1.7)); sang = .55 * s + .6 * em((t - 1.75) / .5) * (nga < 0) * (.6 + .4 * np.sin(t * 40)) + (.95 * np.exp(-max(0, nga) / .1) if nga >= 0 else 0)
        if z > .05:
            a = anh(R5 + 'ket3_0.png'); a = _nhuom(a, (255, 240, 180), min(.95, max(0, sang))) if sang > .02 else a
            if nga < .04: lop(P, a, *NUT, z)
            else:      # nút đứt đôi theo đường chéo, rơi ra hai bên
                q = np.array(a); yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = (xx - 112) * .8 + (yy - 92) > 0
                for ben in (0, 1): w = q.copy(); w[..., 3] = np.where(d == bool(ben), w[..., 3], 0); u = em(nga / .5); lop(P, Image.fromarray(w).rotate((14, -14)[ben] * u), NUT[0] + (-40, 44)[ben] * u, NUT[1] + (-14, 60)[ben] * u, z, het)
        for i, p in enumerate(Z):
            if noi[i] > .02 and nga < .1: q = (NUT[0], NUT[1] + 40); day(P, p, (p[0] + (q[0] - p[0]) * noi[i], p[1] + (q[1] - p[1]) * noi[i]), t, min(.9, .7 * s + .3 * (t > 1.8)), 1 if nga < 0 else 1 - nga / .1, 18 * (1 - em((t - 1.7) / .3)) if t > .9 else 0)
    e = ('chay', int(t * 26)) if t < .3 else ('trung2', rn.TRUNG[min(6, int(hit / .05))]) if n and hit < .26 else ('trung2', 5 if t > 1.7 or n < 2 else 3) if nga < 0 else ('nga2', 5) if nga < .16 else ('nga2', 6) if nga < .4 else ('nga2', 7) if nga < .48 else ('nga2', 9)
    tr = .75 if n and hit < .06 or 0 <= nga < .08 else 0; pu = None if n < 2 else (2 + int(hit / .06) % 3 if hit < .22 else 1) if nga < 0 else min(9, 4 + int(nga / .08))
    for i in (1, 0, 2): lo, x, y = CON[i]; con(P, lo, x + 5 * s * (-1) ** n * (n > 1), Y + y, t, pu, tr if n > 1 or noi[i + 1] > .5 else 0, 40 * np.sin(np.pi * np.clip(nga / .35, 0, 1)), .25 * noi[i + 1] * (nga < 0))
    dich(P, *e, xd, bay=np.interp(nga, [0, .2, .4], [0, 60, 0]), trang=tr)
    if t > no_ + .1 and nga < .05:
        for i, p in enumerate(Z):
            if noi[i] > .5: a = anh(R5 + 'nut2_0.png'); a = _nhuom(a, (255, 240, 190), .7 * s) if s > .03 else a; lop(P, a, *p, .22 + .2 * s)
    k = chon([(0, 1), (.2, 3), (no_, 6), (.6, 7), (.92, 10), (D_[1], 11), (1.12, 14), (D_[2], 17), (1.36, 18), (D_[3] - .04, 3), (D_[3], 6), (1.74, 7), (1.8, 20), (1.92, 22), (2.06, 25), (2.18, 27), (chot - .02, 30), (chot + .6, 34), (chot + .7, 38), (chot + .78, 39)], t); ng(P, 'd_xu/east_1', k, X)
    for v, g_ in zip(D_, (-8, 200, -88, -8)): liem(P, t - v, X + 76, Y - (96, 70, 66, 96)[D_.index(v)], 58, 96, g_)
    liem(P, nga, NUT[0], NUT[1] + 40, 170, 330, 32, dai=.5)
    tia(P, t, D_[0], xd - 18, Y - 70)
    for v in D_[1:]: [tia(P, t, v + .012 * i, *p) for i, p in enumerate(Z)]
    tia(P, t, chot, *NUT, 1); [tia(P, t, chot + .05 + .02 * i, *p, 1) for i, p in enumerate(Z)]


def C(P, t):      # CÁN CÂN: chịu bao nhiêu, trả bấy nhiêu. Mỗi đòn đỡ được hóa thành cục lửa đè đĩa cân bên cô; một nhát rìu hất hết sang đĩa bên địch
    hien, D_, chot = .22, (.56, .9, 1.24), 2.04; toi(P, em((t - hien) / .15) * (1 - em((t - 2.95) / .25))); n = sum(t >= v for v in D_); s = nhip(D_, t); hit = t - (D_[n - 1] if n else 9); nga = t - chot - .1
    X = np.interp(t, [0, .56, .6, .9, .94, 1.24, 1.28, 1.7, chot - .05, chot, 2.9], [226, 226, 218, 218, 210, 210, 200, 196, 196, 244, 244]); xd = np.interp(t, [0, .4, 1.24, 1.5, chot + .1, chot + .5], [570, 402, 388, 410, 452, 540])
    mo = em((t - hien) / .2) * (1 - em((t - 2.8) / .3)); w = t - chot
    g = 7.5 * sum(em((t - v - .14) / .12) for v in D_) * (w < 0)      # góc đòn cân, dương = trái chìm
    g = 22.5 - 53 * em((w + .02) / .11) + 7 * np.exp(-max(0, w - .1) / .12) * np.sin(max(0, w - .1) * 34) if w > -.02 else g
    cx, cy, z = 320, 96, .92; r_ = 118 * 2 * z
    def dia(ben):      # đầu đòn cân bên trái (-1) hay phải (1)
        a = np.radians(g); return cx + ben * r_ * np.cos(a), cy - ben * r_ * np.sin(-a) * -1 if False else cy + (-ben) * r_ * np.sin(a)
    def ve_dia(ben):
        x, y = dia(ben); a = anh(R5 + 'dia2_0.png'); a = a.crop(a.getbbox()); a = a.resize((int(a.width * z), int(a.height * z * .92))); a = _nhuom(a, (255, 240, 190), .8 * np.exp(-max(0, w - .1) / .1)) if ben > 0 and w > .08 else a; dan(P, a, x - a.width, y - 4, mo); return x, y + 2 * a.height - 42
    if mo > .02:
        a = anh(R5 + 'tru1_0.png'); a = a.crop(a.getbbox()); h = (Y - cy) / 2 / a.height; a = a.resize((int(a.width * .9), int(a.height * h))); a = a.crop((0, 0, a.width, max(4, int(a.height * 1)))); dan(P, a, cx - a.width, cy, mo)
        a = anh(R5 + 'don2_0.png').crop((0, 0, 256, 52)); lop(P, xoay(a, g, (128, 32)), cx, cy, z, mo)
        xl, yl = ve_dia(-1)
        if w < .1: xr, yr = ve_dia(1)
        bk = [.0, .5, .72, .94][n] if w < 0 else 0
        for i, v in enumerate(D_):      # đòn chịu bay lên đĩa trái
            u = (t - v) / .16
            if 0 <= u < 1: lop(P, anh(R5 + 'can2_0.png'), X + 40 + (xl - X - 40) * u, Y - 90 + (yl - Y + 90) * u - 50 * np.sin(np.pi * u), .42)
        if n and t > D_[0] + .14 and w < -.02: q = n if hit > .14 else n - 1; b = (.0, .5, .74, 1.)[q] * (1 + .12 * np.sin(t * 22)); lop(P, anh(R5 + 'can2_0.png'), xl, yl - 40 * b - 6, b) if b else None
    k = chon([(0, 0), (.1, 7)], t) if t < .3 else 0
    e = ('chay', int(t * 26)) if t < .4 else ('j1', (3, 4, 9, 10)[min(3, int(((t - .4) % .34) / .08))] if t < 1.26 else 10) if t < 1.32 else ('trung2', 9) if t < chot + .1 else ('nga2', 5) if nga < .16 else ('nga2', 6) if nga < .4 else ('nga2', 7) if nga < .48 else ('nga2', 9)
    dich(P, *e, xd, bay=np.interp(nga, [0, .2, .4], [0, 70, 0]), trang=.8 if 0 <= nga < .08 else 0)
    if t < 1.46: ng(P, 'd_luc/east_1', 7 + int(t / .07) % 12 if t > .3 else chon([(0, 0), (.12, 2), (.2, 3)], t), X, .5 * s, DOTO)
    else: ng(P, 'd_xu/east_1', chon([(0, 20), (1.56, 21), (1.66, 23), (1.78, 25), (1.9, 27), (chot - .05, 30), (chot + .6, 34), (chot + .7, 38), (chot + .78, 39)], t), X)
    if mo > .02 and w >= .1: xr, yr = ve_dia(1)
    if mo > .02 and -.02 <= w < .5:
        u = em((w + .02) / .11); xl, yl = dia(-1); xr, yr = dia(1); hh = 250; x_, y_ = xl + (xr - xl) * u, yl + hh + (yr - yl) * u - 120 * np.sin(np.pi * u) - 40; b = 1.05 + 1.1 * em((w - .09) / .06); lop(P, _nhuom(anh(R5 + 'can2_0.png'), (255, 245, 200), .5 * em((w - .08) / .05)), x_, y_, b, 1 - em((w - .14) / .3))
    liem(P, w, X + 150, Y - 136, 100, 220, 14, dai=.44)
    [tia(P, t, v, X + 84, Y - 84) for v in D_]; tia(P, t, chot + .1, xd - 6, Y - 60, 1); tia(P, t, chot + .15, xd + 50, Y - 96, 1); tia(P, t, chot + .2, xd - 50, Y - 40, 1); RUNG[0] = max(RUNG[0], 16 * np.exp(-(w - .1) / .1) if w > .1 else 0)


p3.CHU[:] = [(A, 'A. Trảm Bóng', 'Màn rối bóng buông xuống sau lưng địch.', 'Chém trúng BÓNG thì người đau thật.'), (B_, 'B. Tơ Mệnh', 'Tơ đỏ buộc cả bầy: đánh một, tất cả cùng đau.', 'Chém đứt nút thì tất cả cùng gục.'), (C, 'C. Cán Cân', 'Mỗi đòn chịu được hóa thành lửa đè đĩa cân.', 'Một nhát rìu hất hết sang bên địch.')]
def khung_c5(k): return p3.khung_c3(k)
def khung_q5(k): return p3.khung_c3(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET5 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(6) as ex: L = list(ex.map(khung_c5 if soi else khung_q5, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac3{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
