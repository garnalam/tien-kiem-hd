"""python tools/minh_hoa_lap_vu_khi.py ao [khung,... soi.png]: phối 2 bộ áo với 2 cây rìu -> thay_ao_vu_khi.gif (áo mới từ tools/thay_ao.py)
Minh họa: một phôi tay không (rìu nam, chiêu 1) lắp nhiều cây rìu khác nhau. python tools/minh_hoa_lap_vu_khi.py [khung,khung,... soi.png]
Thân người giữ nguyên từng điểm ảnh; mỗi cây rìu chỉ có một hình, được xoay và đặt vào tay. Hình rìu lấy từ PixelLab có sẵn, ở đây chỉ xoay, đặt chỗ."""
import os, sys, inspect; sys.path.insert(0, 'tools')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import gif_chieu_riu_nam as g
VK = 'gen_ai/trang_bi/lai2/vk/tho_riu_nu'; KX = 4      # hình rìu phóng 4 lần kiểu ô vuông trước khi xoay, để chỉ lấy mẫu một lần, không vỡ nét
O = [('Phôi tay không', None), ('Lắp rìu gốc', ''), ('Lắp rìu vàng', VK + '5_1_0.png'), ('Lắp rìu đen', VK + '7_1_0.png')]
if sys.argv[1:2] == ['ao']: os.environ['AO'] = '1'; sys.argv.pop(1)      # tiến trình con đọc lại qua biến môi trường
AO = 'AO' in os.environ; GIAP = 'gen_ai/trang_bi/thay_ao/son_nhac_7/lan30/*.png'
LOP = 'LOP' in os.environ      # LOP=1 python ... ao: một bộ giáp vẽ một lần, bỏ áo choàng, đổi chất liệu
if AO: O = [('Áo gốc, rìu gốc', '', 0), ('Áo gốc, rìu đen', VK + '7_1_0.png', 0), ('Giáp mới, rìu gốc', '', 1), ('Giáp mới, rìu đen', VK + '7_1_0.png', 1)]
if LOP: O = [('Bộ giáp đã vẽ', '', 1), ('Bỏ áo choàng', VK + '7_1_0.png', 2), ('Thép bạc, choàng xanh', VK + '5_1_0.png', 3), ('Sơn đỏ, bỏ áo choàng', VK + '9_3_0.png', 4)]
F = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 26); X0, Y0, RG, CAO = 0, 92, 610, 380
_v = {}; _b = {}


def riu(p):      # cây rìu nằm ngang, dài bằng rìu gốc
    if p not in _v:
        r = goc_riu(); 
        if p: a = Image.open(p).convert('RGBA'); a = a.crop(a.getbbox()); a = a.resize((a.width * KX, a.height * KX), 0).rotate(-45, Image.NEAREST, expand=True); a = a.crop(a.getbbox()); z = r.width * KX / a.width; a = a.resize((r.width * KX, round(a.height * z)), 0)
        else: a = r.resize((r.width * KX, r.height * KX), 0)
        _v[p] = a
    return _v[p]


goc_riu = g.riu_that; s = inspect.getsource(g.trong_son2)
for a, b in (('R_ = riu_that(); G_ = GR[i];', 'R_ = riu_that(); G_ = GR[i] * KX;'), ('MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1)', 'MT = np.stack([D * ZR * (1 if n > .5 else .5 / n), p * ZR * min(1., w)], -1) / KX')): assert a in s, a; s = s.replace(a, b)
s = s.replace('d[2] * C / NG', 'd[2]')      # nhìn ngang: rìu giữ đúng một cỡ ở mọi góc xoay
g.QUAIS = []; g.DAS = []      # bỏ quái và đá cho dễ nhìn cây rìu
g.KX = KX; exec(s, g.__dict__); day_du = g.trong_son2


def khung(k):
    if not g.B: g.nap('1'); _b[0] = (g.B['east'], g._r2)
    if AO and 1 not in _b: f = g.doc(GIAP); assert len(f) == len(_b[0][0][0]); _b[1] = ((f, *_b[0][0][1:]), {})
    if LOP and 2 not in _b:
        import tach_lop_ao as tl; f = _b[1][0][0]; la = [np.array(x) for x in f]; ra = (lambda x: x) if isinstance(f[0], np.ndarray) else Image.fromarray
        for i, (bo, co_) in {2: (None, False), 3: ('bac', True), 4: ('do', False)}.items(): _b[i] = (([ra(tl.mac(x, bo, co_)) for x in la], *_b[0][0][1:]), {})
    W = Image.new('RGB', (2 * RG + 12, 2 * CAO + 12), (20, 24, 30)); d = ImageDraw.Draw(W)
    for j, (ten, p, *ao) in enumerate(O):
        g.B['east'], g._r2 = _b[ao[0] if ao else 0]
        P = Image.new('RGBA', (760, 660))
        if p is None: phoi(P, k * g.DT)
        else: g.riu_that = lambda: riu(p); day_du(P, 'east', 150, 390, k * g.DT)
        N = Image.new('RGBA', P.size, (64, 78, 60, 255)); N.alpha_composite(P); x, y = j % 2 * (RG + 12), j // 2 * (CAO + 12); W.paste(N.crop((X0, Y0, X0 + RG, Y0 + CAO)).convert('RGB'), (x, y)); d.text((x + 14, y + 8), ten, font=F, fill='white')
    return W


def phoi(P, t):      # chỉ thân người, đúng khung và đúng chỗ như khi có rìu
    from scipy.interpolate import PchipInterpolator
    f = g.B['east'][0]; gg, s0, M = g._gios('east'); S = lambda d, p: M[d][0] + (M[d][1] - M[d][0]) * p; PA = [(S('d', .85), .05), (S('k', .85), .06), (S('i', .75), .15)]; tau, _ = g._warp(t, PA)
    A = [S(d, p) for d, p, _ in g.BUOC1]; di = float(PchipInterpolator(A, [x for _, _, x in g.BUOC1])(min(max(tau, A[0]), A[-1]))); cur = max(i for i in range(len(f)) if s0[i] <= tau + 1e-6); x = 150 + di * g.NG
    g.giua(P, g._bong(f[cur], .26), x, 394); g.dan(P, f[cur], x - g.CH[0] * 2, 390 - g.CH[1] * 2)


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    n = g.nap('1'); print(n, 'khung', g.DT, 'C/NG', g.C / g.NG)
    gg, s0, M = g._gios('east'); I0 = int(M['a'][0] / g.DT) + 1; I1 = int((M['m'][0] + .26) / g.DT); D = g._duong1('east'); az, el = np.radians(D[3]), np.radians(D[4]); L = np.hypot(np.cos(el) * np.cos(az), np.sin(el)); v = (D[0] > M['a'][1]) & (D[0] < M['m'][0]); print('đoạn', I0, I1, 'dài rìu nhỏ nhất/lớn nhất', L[v].min(), L[v].max())
    I = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 2 else range(I0, I1, 1 if LOP else 2)
    with ProcessPoolExecutor(4) as ex: A = list(ex.map(khung, I))
    if len(sys.argv) > 2:
        r = 960 / A[0].width; h = round(A[0].height * r); V = Image.new('RGB', (1920, (len(I) + 1) // 2 * h)); [V.paste(a.resize((960, h)), (j % 2 * 960, j // 2 * h)) for j, a in enumerate(A)]; V.save(sys.argv[2])
    else:
        q = [a.quantize(200, dither=0) for a in A]; f = 'gen_ai/trang_bi/minh_hoa/' + ('mot_lan_ve_bon_bo.gif' if LOP else 'thay_ao_vu_khi.gif' if AO else 'lap_vu_khi.gif'); q[0].save(f, save_all=True, append_images=q[1:], duration=30 if LOP else 60, loop=0); print(f, len(q))
