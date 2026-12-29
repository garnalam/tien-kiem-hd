"""Phác động chiêu 3 rìu nữ lần 6 (23/12), rút từ chiêu rìu game khác: A Cự Phủ, B Kéo Rìu Phá Trận, C Xử Trảm. python tools/phac_riu_nu_c4.py [khung,.. ảnh soi]
   Hình: gen_ai/ket_qua/tho/rnu4; người: gen_ai/don_moi/tho_riu_nu/kn3/{d_cu,d_keo,d_xu,d_chuong}"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
from PIL import ImageOps
import phac_riu_nu_c3 as p3
from phac_riu_nu_c3 import *
from phac_riu_nu_c3 import _bong, _nhuom
R = 'gen_ai/ket_qua/tho/rnu4/'; Y = p3.Y; HET4 = 3.1; VANG, DO = (255, 236, 170), (255, 70, 60)


def ng(P, ten, k, x, sang=0, mau=VANG):
    c, _ = khung_nguoi(N + ten + '/', k); gx, gy = (88, 160) if c.width < 230 else (104, 208)
    giua(P, _bong(c, .28), x + 2 * (c.width / 2 - gx), Y + 4); dan(P, _nhuom(c, mau, sang) if sang > .02 else c, x - 2 * gx, Y - 2 * gy)
def liem(P, w, x, y, rong, cao, g=0, mau=None, dai=.34):      # nhát chém hình lưỡi liềm: bung nhanh, mảnh dần rồi tan; x, y = giữa
    if not 0 <= w < dai: return
    a = ImageOps.mirror(anh(R + 'nhat1_0.png')); a = a.crop(a.getbbox()); a = _nhuom(a, mau, .5) if mau else a; m = em(w / .06); a = a.resize((max(4, int(rong * (.5 + .5 * m) * (1 - .45 * em(w / dai)))), max(4, int(cao * (.55 + .45 * m)))))
    giua(P, a.rotate(g, expand=True), x, y, 1 - em((w - .1) / (dai - .1)))
def lon(P, ten, x, y, g, z, mo=1, sang=0, mau=VANG, tam=(108, 212)):      # rìu khổng lồ quay quanh chỗ tay nắm
    a = anh(R + ten); a = _nhuom(a, mau, sang) if sang > .02 else a; lop(P, xoay(a, g, tam), x, y, z, mo)


def A(P, t):      # CỰ PHỦ: mỗi nhát trúng, rìu lớn thêm một cỡ; nhát ba rìu to bằng nửa màn hình
    h1, lon1, h2, h3, h4 = .4, .56, 1.08, 1.62, 2.34; X = np.interp(t, [0, h1 - .04, h1, h2 - .05, h2, h3 - .05, h3, h4 - .06, h4], [180, 180, 208, 208, 226, 232, 248, 252, 256])
    toi(P, em((t - lon1) / .12) * (1 - em((t - 2.8) / .25))); x = np.interp(t, [0, .3, h1, h1 + .1, h2, h2 + .1, h3, h3 + .15, h4, h4 + .5], [570, 348, 334, 358, 388, 396, 412, 454, 456, 550])
    dich(P, *(('chay', int(t * 26)) if t < h1 - .12 else ('j1', 1) if t < h1 else ('trung2', rn.TRUNG[min(7, int((t - h1) / .05))]) if t < h2 else ('trung2', 2) if t < h2 + .3 else ('trung2', 4) if t < h3 else ('trung2', 2) if t < h4 else ('nga2', 5) if t < h4 + .14 else ('nga2', 6) if t < h4 + .4 else ('nga2', 7) if t < h4 + .48 else ('nga2', 9)), x, bay=np.interp(t, [h4, h4 + .2, h4 + .4], [0, 90, 0]), trang=.7 if any(0 <= t - v < .06 for v in (h1, h2, h3, h4)) else 0)
    if t < lon1: ng(P, 'd_chuong/east_1', chon([(0, 0), (.1, 1), (.2, 3), (h1 - .02, 6)], t), X, .95 * em((t - lon1 + .1) / .1))
    else:
        k = chon([(0, 0), (.68, 2), (.76, 4), (.9, 6), (h2 - .05, 7), (h2, 13), (1.24, 17), (1.3, 18), (1.36, 19), (1.42, 20), (1.48, 21), (h3 - .06, 22), (h3, 24), (1.84, 25), (1.9, 26), (1.98, 27), (2.08, 28), (h4 - .06, 30), (h4, 32), (h4 + .4, 33), (h4 + .5, 34), (h4 + .56, 35)], t)
        to = em((t - 1.92) / .14) * (1 - em((t - h4 - .34) / .16))
        if to > .02:      # cỡ ba
            g_ = np.interp(t, [1.9, 2.2, h4 - .05, h4], [50, 62, 62, -76]); pass
        ng(P, 'd_cu/east_1', k, X, .95 * (1 - em((t - lon1) / .16)))
        if to > .02: lon(P, 'riu_cu.png', X + 4, Y - 62, g_, 1 + (.3 if t < h4 - .05 else .5) * to, to, .9 * (1 - em((t - 1.92) / .2)) + .5 * nhip((h4,), t), tam=(100, 160))
    liem(P, t - h1, X + 70, Y - 100, 60, 90, -8); liem(P, t - h2, X + 130, Y - 130, 105, 170, -6); liem(P, t - h3, X + 120, Y - 66, 62, 210, -88); liem(P, t - h4, X + 190, Y - 150, 170, 262, -14, dai=.42)
    [tia(P, t, v, x - 20, Y - 70, i > 0) for i, v in enumerate((h1, h2, h3))]; tia(P, t, h4, x - 10, Y - 80, 1); tia(P, t, h4 + .06, x + 40, Y - 120, 1)


def B_(P, t):      # KÉO RÌU PHÁ TRẬN: chạy kéo lê rìu tóe lửa, càng chạy càng cháy, xé ngược từ đất lên
    bat, va, xe = .22, 1.02, 1.3; X = np.interp(t, [0, bat, .55, .85, va, va + .05, xe, xe + .06], [110, 114, 165, 240, 292, 296, 312, 326]); luc = em((t - bat) / .8) * (t < xe + .02)
    toi(P, em((t - .4) / .4) * (1 - em((t - 2.5) / .3)))
    if t > bat + .05 and t < xe + .6:      # rãnh lửa trên đất dài theo chỗ rìu lê qua
        x0, x1 = 10, min(X - 62, 270); mo = 1 - em((t - xe) / .55); v = anh(R + 'vet1_0.png').crop((0, 0, 96, 96)).rotate(45, expand=True); v = v.crop(v.getbbox()); v = v.resize((max(4, int((x1 - x0) / 2)), 7)); dan(P, v, x0, Y - 2, mo)
    x = np.interp(t, [0, .8, va, va + .12, xe, xe + .5, xe + .8], [560, 420, 382, 408, 420, 500, 520])
    dich(P, *(('chay', int(t * 22)) if t < va - .2 else ('j1', 4) if t < va - .04 else ('trung2', 2) if t < xe else ('nga2', 4) if t < xe + .16 else ('nga2', 5) if t < xe + .42 else ('nga2', 6) if t < xe + .66 else ('nga2', 7) if t < xe + .74 else ('nga2', 9)), x, bay=np.interp(t, [xe, xe + .12, xe + .34, xe + .5, xe + .68], [0, 120, 205, 150, 0]), trang=.7 if 0 <= t - va < .06 or 0 <= t - xe < .07 else 0)
    if luc > .05:
        s = anh(R + 'toe3_0.png').crop((0, 14, 84, 96)); q = np.array(s); q[..., 3] = (q[..., 3] * np.clip((84 - np.arange(84)) / 22, 0, 1)).astype('uint8'); s = Image.fromarray(q); s = s.resize((int(s.width * (.35 + .95 * luc)), int(s.height * (.25 + .5 * luc)))); s = s if int(t / .045) % 2 else ImageOps.flip(s); dan(P, s, X - 58 - 2 * s.width, Y + 2 - 2 * s.height * (.86 if int(t / .045) % 2 else .8), .95)
    k = chon([(0, 0), (.06, 1), (.14, 2), (bat, 4)], t) if t < bat + .04 else 4 + int((t - bat) / (.05 - .015 * luc)) % 21 if t < va else 28 if t < xe - .05 else 29 if t < xe else 33 if t < xe + .7 else 38 if t < xe + .78 else 39
    ng(P, 'd_keo/east_' + ('2' if xe <= t < xe + .7 else '1'), k, X, .22 * luc, (255, 170, 80))
    w = t - xe; liem(P, w, X + 90 + 90 * em(w / .5), Y - 150 - 40 * em(w / .5), 150, 262, 6, dai=.56)
    tia(P, t, va, x - 24, Y - 70); tia(P, t, xe, x - 6, Y - 90, 1); tia(P, t, xe + .08, x, Y - 200, 1)


def C(P, t):      # XỬ TRẢM: ba nhát ghim ba vết thương cháy đỏ; bóng rìu đao phủ hiện sau lưng; một nhát ngang, ba vết nổ cùng lúc
    D_ = (.34, .66, 1.); chem, no = 1.92, 2.1; X = np.interp(t, [0, .3, .34, .62, .66, .96, 1., chem - .05, chem], [176, 176, 198, 198, 216, 216, 232, 226, 262]); x = np.interp(t, [0, .28, .34, .66, 1., 1.1, no, no + .5], [550, 332, 338, 352, 368, 382, 382, 490])
    tt = em((t - 1.1) / .3) * (1 - em((t - 2.6) / .3)); toi(P, em((t - .34) / .2) * (1 - em((t - 2.7) / .3))); P.alpha_composite(Image.new('RGBA', P.size, (70, 0, 10, int(90 * tt)))) if tt > .02 else 0
    ma = em((t - 1.16) / .3) * (1 - em((t - no - .12) / .25))
    if ma > .02: lon(P, 'ham2_0.png', X - 4, Y - 74, np.interp(t, [1.16, 1.7, chem - .06, chem], [30, 52, 52, -82]), 1.5, .9 * ma, .75 * (1 - em((t - 1.2) / .3)) + .6 * nhip((chem,), t), DO, (68, 146))
    dich(P, *(('chay', int(t * 26)) if t < .28 else ('trung2', rn.TRUNG[min(5, int((t - D_[max(0, sum(t >= v for v in D_) - 1)]) / .05))] if t >= D_[0] else 0) if t < 1.2 else ('nga2', 3) if t < no else ('nga2', 5) if t < no + .16 else ('nga2', 6) if t < no + .4 else ('nga2', 7) if t < no + .48 else ('nga2', 9)), x, bay=np.interp(t, [no, no + .2, no + .4], [0, 60, 0]), trang=.8 if any(0 <= t - v < .05 for v in (*D_, no)) else 0)
    k = chon([(0, 1), (.12, 2), (.2, 3), (D_[0], 6), (.5, 7), (D_[1] - .04, 10), (D_[1], 11), (.86, 14), (D_[2] - .02, 16), (D_[2], 17), (1.14, 18), (1.22, 19), (1.3, 20), (1.42, 21), (1.6, 23), (1.76, 27), (chem - .02, 30), (chem + .75, 34), (chem + .83, 38), (chem + .9, 39)], t); ng(P, 'd_xu/east_1', k, X, .1 * tt * (t < chem), DO)
    if D_[0] <= t < no + .05:      # ba vết ghim trên người địch, đập như nhịp tim
        for q, g_, dx, dy in zip(D_, (0, 90, 40), (4, -8, 2), (-72, -58, -84)):
            if t >= q: v = anh(R + 'vet1_0.png'); v = v.crop(v.getbbox()).rotate(g_, expand=True); lop(P, v, x + dx, Y + dy, .62 + .5 * np.exp(-(t - q) / .06) + .1 * max(0, np.sin((t - 1.1) * 16)) * (t > 1.1), .95)
    liem(P, t - D_[0], X + 74, Y - 98, 60, 92, -8, (255, 60, 40)); liem(P, t - D_[1], X + 66, Y - 70, 44, 100, 200, (255, 60, 40)); liem(P, t - D_[2], X + 78, Y - 66, 40, 110, -88, (255, 60, 40)); liem(P, t - chem, X + 110, Y - 84, 90, 290, -90, (255, 40, 40), .5)
    [tia(P, t, q, x - 14, Y - 72) for q in D_]; tia(P, t, no, x, Y - 72, 1); tia(P, t, no + .05, x - 26, Y - 104, 1); tia(P, t, no + .1, x + 26, Y - 50, 1); RUNG[0] = max(RUNG[0], 12 * np.exp(-(t - chem) / .06) if t >= chem else 0)


p3.CHU[:] = [(A, 'A. Cự Phủ', 'Cứ chém trúng là rìu lớn thêm một cỡ.', 'Nhát cuối rìu to bằng nửa màn hình.'), (B_, 'B. Kéo Rìu Phá Trận', 'Chạy kéo lê rìu tóe lửa, càng chạy càng cháy,', 'xé ngược từ đất lên, hất tung địch.'), (C, 'C. Xử Trảm', 'Ba nhát ghim ba vết thương cháy đỏ.', 'Bóng rìu đao phủ hiện ra, một nhát kết liễu.')]
def khung_c4(k): return p3.khung_c3(k)
def khung_q4(k): return p3.khung_c3(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET4 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(8) as ex: L = list(ex.map(khung_c4 if soi else khung_q4, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac2{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
