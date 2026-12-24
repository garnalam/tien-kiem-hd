"""Phác động chiêu 3 rìu nữ, ba ý cạnh nhau (23/12): A Đấu Lực, B Nghìn Tay, C Kim Chung. python tools/phac_riu_nu_c3.py [khung,.. ảnh soi]
   Hình: gen_ai/ket_qua/tho/rnu3 (gen.py, dong.py); người: gen_ai/don_moi/tho_riu_nu/kn3"""
import os, sys; sys.path.insert(0, 'tools')
from concurrent.futures import ProcessPoolExecutor
from PIL import ImageOps
import phac_riu_nu_c2 as p2
from phac_riu_nu_c2 import *
from phac_riu_nu_c2 import _bong, _nhuom, _khung_dt, _dau
R = 'gen_ai/ket_qua/tho/rnu3/'; N = 'gen_ai/don_moi/tho_riu_nu/kn3/'; W_, H_ = 640, 600; Y = p2.Y = 480; HET3 = 3.3; CAM = 'gen_ai/don_moi/tho_riu_nu/tay/cam_east_192.png'


TOI = [0]
def toi(P, m): TOI[0] = m      # nền tối phủ thẳng lên nền, không rung theo hình
def nguoi(P, ten, k, x, sang=0, mau=(255, 236, 170)):
    c, _ = khung_nguoi(N + ten + '/', k) if ten else (anh(CAM), 0)
    giua(P, _bong(c, .28), x + 2 * (c.width / 2 - 88), Y + 4); dan(P, _nhuom(c, mau, sang) if sang > .02 else c, x - 176, Y - 320)
def lop(P, a, x, y, z=1., mo=1.): giua(P, co(a, z) if abs(z - 1) > .01 else a, x, y, mo) if mo > .02 else 0
def xoay(a, g, tam):      # xoay ảnh quanh tâm của nó, tâm nằm giữa ảnh mới
    w = Image.new('RGBA', (560, 560)); w.paste(a, (280 - tam[0], 280 - tam[1]), a); return w.rotate(g, center=(280, 280))
def nhip(L, t): return max([np.exp(-(t - v) / .06) for v in L if t >= v] or [0])


def A(P, t):      # ĐẤU LỰC: hai lưỡi khóa nhau, bị ép lùi rồi đẩy ngược lại từng bước, phá tung thế đỡ
    kh, lat, pha = .42, .95, 1.98; buoc = (1.08, 1.32, 1.54, 1.72)
    m = np.interp(t, [0, kh, kh + .35, lat, *sum([(b, b + .09) for b in buoc], ()), pha], [260, 260, 228, 222, 222, 250, 252, 282, 284, 318, 320, 356, 360])      # chỗ hai lưỡi chạm nhau
    toi(P, em((t - kh) / .1) * (1 - em((t - 2.7) / .3))); giu = kh <= t < pha
    if t >= kh and t < pha + .5:      # tường lực: nửa vàng của cô, nửa đỏ của địch, ai mạnh thì nửa ấy phình ra
        f = int((t - kh) / .045) % 8; a = anh(f'{R}d_luc/{f:02d}.png').crop((0, 0, 160, 222)); r = np.interp(t, [kh, lat, 1.2, pha], [.7, .62, 1.05, 1.9]); do = np.interp(t, [kh, lat, 1.2, pha], [1.0, 1.35, .95, .35]); cao = np.interp(t, [kh, kh + .1, lat, pha], [.5, .85, .8, 1.12]) + .1 * nhip((kh, *buoc), t)
        w = max(0, t - pha); tan = 1 - em(w / .42); v, d = a.crop((0, 0, 80, 222)), a.crop((80, 0, 160, 222)); h2 = int(222 * cao * (1 + .25 * em(w / .2)))
        if not w:
            v = v.resize((int(80 * r), h2)); d = d.resize((max(4, int(80 * do)), h2)); dan(P, v, m - 2 * v.width, Y + 26 - 2 * h2, .92); dan(P, d, m, Y + 26 - 2 * h2, .92)
        else:      # thế đỡ vỡ: cả nửa vàng lật sang phải, quét qua đối thủ
            c2 = Image.new('RGBA', (160, 222)); c2.paste(v, (0, 0)); c2.paste(ImageOps.mirror(v), (80, 0)); c2 = c2.resize((int(160 * (.62 + .3 * em(w / .12)) * (1 - .6 * em((w - .16) / .3))), int(222 * (.35 + .75 * em(w / .12))))).rotate(-90, expand=True); q = np.array(c2); q[..., 3] = (q[..., 3] * np.clip(np.arange(q.shape[1]) / (q.shape[1] * .42), 0, 1) ** 1.3).astype('uint8'); c2 = Image.fromarray(q); dan(P, c2, m - 40 + 60 * em(w / .4), Y - 84 - c2.height, tan)
    x = m + 96 if giu else np.interp(t, [0, kh, pha, pha + .55], [540, 356, 456, 530])
    e = ('chay', int(t * 26)) if t < kh - .2 else ('j1', 3) if t < kh - .1 else ('j1', 4) if t < kh else ('j1', 9 + int(t * 9) % 3) if t < pha else ('trung2', 2) if t < pha + .3 else ('trung2', 4) if t < pha + .55 else ('nga2', 7) if t < pha + .65 else ('nga2', 9)
    dich(P, *e, x + (2 * np.sin(t * 90) if giu else 0), trang=.75 if 0 <= t - pha < .07 else .25 * nhip(buoc, t) if giu else 0)
    k = chon([(0, 0), (kh - .24, 1), (kh - .17, 2), (kh - .05, 3), (kh, 7)], t) if t < kh + .06 else 7 + int((t - kh) / .07) % 17 if t < pha - .05 else chon([(0, 28), (pha + .12, 29), (pha + .5, 34), (pha + .62, 36), (pha + .7, 37), (pha + .8, 39)], t)
    xg = (m - 112 if t >= kh else 150) + (1.5 * np.sin(t * 80) if giu else 0); xg = 360 - 112 + 46 * em((t - pha + .05) / .08) if t >= pha - .05 else xg; nguoi(P, 'd_luc/east_1', k, xg, .3 * nhip(buoc, t))
    vet(P, t, pha, xg, 'C'); tia(P, t, kh, m, Y - 105, 1); [tia(P, t, b, m, Y - 100) for b in buoc]; tia(P, t, pha, m + 70, Y - 80, 1)


TAM = (124, 170)
def B_(P, t):      # NGHÌN TAY: tách rìu làm đôi, quạt tay vàng xòe sau lưng, chém dồn dập nhanh dần, chốt bằng cả bó tay chập làm một
    mo, D_ = .3, [.72, .9, 1.06, 1.2, 1.32, 1.43, 1.53, 1.62, 1.7, 1.78]; chot = 2.24; X = np.interp(t, [0, .6, .72, 1.78, chot - .04, chot + .03], [236, 236, 242, 268, 268, 292])
    toi(P, em((t - mo) / .12) * (1 - em((t - 2.85) / .25))); n = sum(t >= v for v in D_); s = nhip(D_, t)
    x = np.interp(t, [0, .5, .72, 1.78, chot, chot + .12, chot + .5], [560, 420, 396, 434, 440, 452, 530]) + 3 * s * (-1) ** n
    if mo <= t < chot + .5:
        f = 8 - int((t - mo) / .034) if t < mo + .28 else 0; f = max(0, f); g_ = 0; sang = .9 * (1 - em((t - mo) / .3)); z = .93; bo = 'xoe'
        if n and t < 1.86: g_ = (-13 if n % 2 else 9) * s; sang = .5 * s; z = .93 + .05 * s; f = 0; bo, f = ('quat', 8) if s > .45 and n % 2 else ('xoe', 0)
        if t >= 1.86: f = min(6, 4 + int((t - 1.86) / .07)); sang = em((t - 1.9) / .25) * .55
        if t >= chot - .07: g_ = -84 * em((t - chot + .07) / .07); z = 1.; sang = .8 * np.exp(-max(0, t - chot) / .1)
        a = anh(f'{R}d_{bo}/{f:02d}.png'); a = _nhuom(a, (255, 240, 180), min(.95, sang)) if sang > .02 else a; lop(P, xoay(a, g_, TAM), X - 4, Y - 118, z, 1 - em((t - chot - .15) / .32))
    dich(P, *(('chay', int(t * 26)) if t < .5 else ('j1', 1) if t < D_[0] else ('trung2', 2 + n % 3) if t < chot else ('nga2', 5) if t < chot + .14 else ('nga2', 6) if t < chot + .36 else ('nga2', 7) if t < chot + .44 else ('nga2', 9)), x, bay=np.interp(t, [chot, chot + .16, chot + .36], [0, 56, 0]), trang=.6 if n and s > .6 or 0 <= t - chot < .07 else 0)
    if t < mo - .1: nguoi(P, '', 0, X, em((t - .06) / .14))
    else:
        DANH = (9, 15, 5, 9, 17, 20, 5, 9, 12, 20); k = 0 if t < .62 else 6 if t < D_[0] else (DANH[(n - 1) % 10] if t - D_[n - 1] < .06 or n == 10 else (6, 3)[n % 2]) if t < 1.88 else 27 if t < 1.96 else 29 if t < chot - .03 else 33 if t < chot + .5 else 37 if t < chot + .62 else 38 if t < chot + .7 else 0
        nguoi(P, 'd_tay/east_2', k, X, .9 * (1 - em((t - mo + .1) / .2)))
    for i, v in enumerate(D_):      # mỗi nhát một vệt mảnh, nghiêng khác nhau
        w = t - v
        if -.02 < w < .16: CHON[0] = 'AC'[i % 2]; HH[0] = 'east'; a = vet_riu(4, min(1, (w + .02) / .03), em(w / .15)); lop(P, xoay(a, (0, 28, -24, 12, -10)[i % 5], (a.width // 2, a.height // 2)), X + 2 * (a.width / 2 - 112), Y - 2 * 184 + a.height, .92)
        tia(P, t, v, x - 24 + (i * 37 % 50), Y - 60 - i * 29 % 80)
    vet(P, t, chot, X, 'C'); tia(P, t, chot, x - 10, Y - 70, 1); tia(P, t, chot + .08, x + 26, Y - 110)


def C(P, t):      # KIM CHUNG: ba đường rìu để lại ba mảng đồng, khép thành chuông nhốt địch; một nhịp lặng; nện rìu vào chuông
    X, xc = 175, 420; D_ = (.36, .64, .94); dong, nen, vo = 1.0, 1.72, 2.32; yc = Y - 128; toi(P, em((t - D_[0]) / .15) * (1 - em((t - 3.) / .25)))
    x = np.interp(t, [0, .3], [560, xc]); trong = dong <= t < vo + .06
    if not trong: dich(P, *(('chay', int(t * 26)) if t < .3 else ('trung2', rn.TRUNG[min(6, int((t - D_[sum(t >= v for v in D_) - 1]) / .05))] if t >= D_[0] else 0) if t < dong else ('trung2', 2) if t < vo + .3 else ('trung2', 5) if t < vo + .5 else ('nga2', 7) if t < vo + .6 else ('nga2', 9)), x, trang=.7 if any(0 <= t - v < .05 for v in D_) or vo < t < vo + .16 else 0)
    if t < vo + .5 and t >= D_[0]:
        c = anh(R + 'chuong_rong.png'); s = nhip((*D_, dong), t)
        if t < dong:      # mỗi nhát thêm một mảng (cắt chéo ảnh chuông)
            v = np.array(c); h, w = v.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; u = (yy + .45 * (xx - 124) - 52) / 164; O = [(u < .36), (u >= .7), (u >= .36) & (u < .7)]; m_ = np.zeros((h, w))
            for o, q in zip(O, D_): m_[o] = em((t - q) / .08)
            v[..., 3] = (v[..., 3] * m_).astype('uint8'); c = _nhuom(Image.fromarray(v), (255, 232, 150), .75 * s)
        elif t < nen: c = _nhuom(c, (255, 240, 180), .85 * np.exp(-(t - dong) / .1)); 
        elif t < vo - .12:
            f = (3, 4, 5, 6, 5, 6, 7, 8)[min(7, int((t - nen) / .05))]; c = anh(f'{R}d_rung/{3 if f < 5 else f:02d}.png') if f < 5 else anh(R + 'chuong_rong.png').rotate((3, -3, 2, -2)[f - 5] * np.exp(-(t - nen) / .3), center=(124, 212)); w = t - nen
            for i in range(3):      # tiếng chuông: bóng chuông vàng loang ra
                u = (w - i * .11) / .42
                if 0 < u < 1: lop(P, anh(R + 'd_rung/04.png'), xc, yc - 30 * u, 1 + .7 * u, .55 * (1 - u))
        else: c = anh(f'{R}d_vo/{min(7, (1, 2, 3, 4, 4, 5, 5, 6, 6, 7)[min(9, max(0, int((t - vo + .12) / .045)))]):02d}.png')
        k_ = 1.16 if t >= vo + .015 else 1.; dx = 2 * np.sin(t * 60) if 1.2 < t < 1.5 else 0; lop(P, c, xc + dx, yc + (6 if t < vo else 0), k_ + .05 * s, 1)
        RUNG[0] = max(RUNG[0], 9 * np.exp(-(t - dong) / .07) if t >= dong else 0, 16 * np.exp(-(t - nen) / .16) if t >= nen else 0, 15 * np.exp(-(t - vo - .04) / .1) if t >= vo + .04 else 0)
    k, f = chon([(0, (0, 1)), (.14, (1, 1)), (.22, (3, 1)), (D_[0], (5, 1)), (.45, (6, 1)), (.52, (8, 2)), (.58, (10, 1)), (D_[1], (12, 1)), (.72, (13, 1)), (.8, (16, 1)), (.88, (22, 1)), (D_[2], (24, 1)), (1.12, (25, 1)), (1.24, (16, 2)), (1.34, (17, 2)), (1.44, (18, 2)), (1.54, (19, 2)), (nen - .03, (24, 2)), (nen + .2, (25, 2)), (vo + .3, (36, 2)), (vo + .4, (37, 2)), (vo + .5, (39, 2))], t)
    xg = X + np.interp(t, [.3, .36, D_[1] - .04, D_[1], 1.12, 1.3, nen - .05, nen], [0, 26, 26, 44, 44, 20, 20, 62]); nguoi(P, f'd_chuong/east_{f}', k, xg)
    for q in D_: vet(P, t, q, xg, 'A')
    [tia(P, t, q, xc - 30, Y - 90 - 20 * i) for i, q in enumerate(D_)]; tia(P, t, nen, xg + 112, Y - 74, 1)


CHU = [(A, 'A. Đấu Lực', 'Khóa lưỡi, ghì nhau. Bị ép lùi rồi đẩy ngược', 'lại từng bước, phá tung thế đỡ của địch.'), (B_, 'B. Nghìn Tay', 'Rìu tách đôi, chém mười nhát nhanh dần.', 'Quạt tay vàng chém theo, chốt chập làm một.'), (C, 'C. Kim Chung', 'Ba nhát dựng thành chuông nhốt địch.', 'Lặng một nhịp, nện rìu vào chuông cho vỡ.')]
def khung_c3(k):
    V = Image.new('RGB', (3 * W_, H_ + 100), (18, 18, 24)); d = ImageDraw.Draw(V)
    for j, (f, ten, a, b) in enumerate(CHU):
        RUNG[0] = 0; TOI[0] = 0; B = Image.new('RGBA', (W_, H_), (64, 78, 60, 255)); P = Image.new('RGBA', B.size); f(P, k * DT); r = RUNG[0]; P_ = Image.new('RGBA', P.size); P_.paste(P, (round(r * (-1) ** k), round(r * .6 * (-1) ** (k // 2)))); p2.toi(B, TOI[0]); B.alpha_composite(P_); V.paste(B.convert('RGB').crop((2, 0, W_ - 2, H_)), (j * W_ + 2, 0)); d.text((j * W_ + 14, H_ + 4), ten, font=F1, fill=(255, 214, 110)); d.text((j * W_ + 14, H_ + 38), a, font=F2, fill='white'); d.text((j * W_ + 14, H_ + 64), b, font=F2, fill='white')
    return V
def khung_q(k): return khung_c3(k).quantize(250, dither=0)


if __name__ == '__main__':
    n = int(HET3 / DT); soi = len(sys.argv) > 2; I = [int(x) for x in sys.argv[1].split(',')] if soi else range(n)
    with ProcessPoolExecutor(8) as ex: L = list(ex.map(khung_c3 if soi else khung_q, I))
    if soi:
        w, h = L[0].size; V = Image.new('RGB', (2 * w, -(-len(L) // 2) * (h - 100)))
        for j, a in enumerate(L): V.paste(a.crop((0, 0, w, h - 100)), (j % 2 * w, j // 2 * (h - 100))); ImageDraw.Draw(V).text((j % 2 * w + 8, j // 2 * (h - 100) + 6), str(I[j]), font=F2, fill='yellow')
        V.resize((V.width // 2, V.height // 2)).save(sys.argv[2])
    else:
        with ProcessPoolExecutor(2) as ex: list(ex.map(rn.luu, [(L, f'gen_ai/tong_hop/riu_nu_chieu3_phac{e}.gif', ms) for e, ms in (('', 30), ('_cham', 90))]))
