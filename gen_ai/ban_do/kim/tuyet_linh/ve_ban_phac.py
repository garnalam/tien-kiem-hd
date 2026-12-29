"""Bản phác bố cục 3D - Kim 8, Tuyết Lĩnh (ảnh chốt gen_ai/ban_do/kim/y_tuong/tuyet_linh_chot.png). py -X utf8 gen_ai/ban_do/kim/tuyet_linh/ve_ban_phac.py
Ba tầng núi. Mỗi vùng quái một loài, lối đi để trống. Vẽ xong tự soát; số đo, vùng, chỗ quái ghi ra bo_cuc.json để lúc dựng dùng lại."""
from PIL import Image, ImageDraw, ImageFont
import random, math, json
import numpy as np
from scipy import ndimage as nd
R = random.Random(8); G = 'gen_ai/ban_do/kim/tuyet_linh/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -46, -41; RX, RZ = 92, 80; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 190
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4); zz, xx = np.mgrid[0:RZ * 4, 0:RX * 4]; xx = (xx + .5) / 4 + X0; zz = (zz + .5) / 4 + ZN
def mat(ps): i = Image.new('L', (RX * 4, RZ * 4), 0); ImageDraw.Draw(i).polygon([C(*p) for p in ps], fill=255); return np.array(i) > 0
def quanh(ps, r):
    i = Image.new('L', (RX * 4, RZ * 4), 0); q = ImageDraw.Draw(i); q.line([C(*p) for p in ps], fill=255, width=max(1, int(r * 4)), joint='curve')
    for p in ps: X, Y = C(*p); q.ellipse([X - r * 2, Y - r * 2, X + r * 2, Y + r * 2], fill=255)
    return np.array(i) > 0
def muot(ps, n=2):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2), (a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8))]
    return ps
def cong(ps, n=3):
    for _ in range(n): ps = [ps[0]] + [q for a, b in zip(ps, ps[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [ps[-1]]
    return ps
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def hop(x, z, a, b, c, o=None, w=2): dg([(x - a, z - b), (x + a, z - b), (x + a, z + b), (x - a, z + b)], c, o, w)
def chu(x, z, t, s=12, c=(30, 28, 50)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(250, 250, 255), outline=(60, 70, 120))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(30, 90, 190), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
# ======================== ba tầng: chân núi 0, lưng núi 2,4, đỉnh 4,8 ========================
CAO = (0., 2.4, 4.8)
DINH = muot([(-15, -33), (-8, -38), (14, -38), (28, -34), (31, -24), (29, -15), (16, -13), (4, -14), (-8, -16), (-16, -20)])
LUNG = muot([(-43, -32), (-34, -38), (-14, -38), (10, -30), (28, -14), (29, 3), (18, 6), (2, 6), (-10, 5.4), (-24, 7), (-40, 7), (-44, -4), (-44, -20)])
CHAN = muot([(-43, 7), (-20, 4), (8, 4), (28, 4), (33, 9), (45, 10), (52, 10), (52, 22), (46, 30), (38, 33), (26, 35), (8, 36), (-12, 36), (-30, 35), (-41, 30), (-44, 18)])
m2 = mat(DINH); m1 = mat(LUNG) & ~m2; m0 = (mat(CHAN) | quanh([(0, 32), (0, 42)], 8)) & ~m1 & ~m2; tang = np.where(m2, 3, np.where(m1, 2, np.where(m0, 1, 0)))
THANG = [((1, 2.4, 6.6, 8.6), 1, 'bậc đá'), ((-37, 3.6, -31, 10.6), 1, 'dốc tuyết'), ((-13.4, -19.4, -7.8, -12.2), 2, 'bậc đá')]      # x0 z0 x1 z1, lên từ tầng nào
A0 = np.array(pl); V = A0[OY:OY + RZ * S, OX:OX + RX * S]
def to(m, c): V[np.kron(m, np.ones((3, 3), bool))] = c
to(tang == 0, (74, 80, 116)); to((tang == 0) & (np.sin(xx * .7 + 2 * np.sin(zz * .4)) > .8), (62, 68, 102))
VUC = (tang == 0) & (xx > 27) & (zz < 12); to(VUC, (70, 130, 190)); to(VUC & (np.sin(xx * 1.1 + zz * .5) > .55), (130, 200, 236))
for k, c in ((1, (206, 214, 236)), (2, (226, 232, 248)), (3, (248, 250, 255))): to(tang == k, c)
vach = np.zeros_like(m0)
for m in (m2, m1): e = nd.binary_dilation(m, iterations=5) & ~nd.binary_dilation(m, iterations=0) & (tang < (3 if m is m2 else 2)); s = np.roll(m, 7, 0) & ~m; vach |= s & (tang > 0); to((s | (nd.binary_dilation(m, iterations=2) & ~m)), (92, 94, 126))
to((tang > 0) & ~nd.binary_erosion(tang > 0, iterations=2), (92, 94, 126)); pl.paste(Image.fromarray(A0))
# ======================== đường mòn, bậc ========================
DUONG = [[(0, 41), (0, 30), (1, 20), (3.8, 11), (3.8, 1), (-3, -3), (-9, -7), (-10.6, -12), (-10.6, -20), (-6, -24), (3, -25.6), (9, -26)], [(1, 20), (14, 17.6), (28, 17), (40, 16), (50, 16)], [(1, 20), (-14, 14.6), (-26, 13.6), (-34, 12), (-34, 2.4), (-24, 1.4), (-14, -2), (-8, -5)]]
for i, q in enumerate(DUONG): net(cong(q), (196, 178, 176) if i < 2 else (206, 204, 220), 3.2 if i < 2 else 2.2)
chan = np.zeros_like(m0)
def CH(x, z, a, b=None): global chan; b = b or a; chan |= (np.abs(xx - x) < a) & (np.abs(zz - z) < b)
for (a, b, c, e), k, _t in THANG:
    hop((a + c) / 2, (b + e) / 2, (c - a) / 2, (e - b) / 2, (176, 170, 186), (80, 76, 110), 3)
    if 'bậc' in _t: [d.line([P(a, z), P(c, z)], fill=(110, 104, 136), width=2) for z in np.arange(b + .8, e, .8)]
    else: [d.line([P(x, b + .6), P(x, e - .6)], fill=(214, 214, 232), width=2) for x in np.arange(a + 1, c, 1)]
# ======================== đồ ========================
hop(11, -31, 2.7, 2.7, (150, 104, 70), (70, 44, 30), 3); hop(11, -31, 1.8, 1.8, (236, 240, 252), (120, 90, 60), 2); CH(11, -31, 2.7)
net([(12.6, -34), (17.4, -34)], (226, 180, 70), .5); dg([(16.4, -35), (19, -35.8), (19, -32.2), (16.4, -33)], (240, 196, 80), (120, 80, 20)); CH(15, -34, 2, .4)
tron(1, -31, 1.7, (120, 84, 60), (60, 40, 30), 3); tron(1, -31, 1.1, (255, 170, 50), (220, 90, 20)); CH(1, -31, 1.5)
for x, z in ((16.6, -29.4), (18, -30.4)): hop(x, z, .7, .6, (170, 116, 70), (80, 50, 30)); CH(x, z, .7)
CO = [(-4, -35), (24, -31)]; DEN = [(-2.8, 24), (6.6, 14), (-14.6, -9), (5, -22.6), (31, 13.4), (-29.4, 14.6)]
for x, z in CO: hop(x, z, .7, .3, (30, 60, 150), (220, 180, 80)); CH(x, z, .4)
for x, z in DEN: tron(x, z, .55, (255, 214, 100), (110, 70, 30), 2); CH(x, z, .35)
for q in ([(-12, -36), (-14.6, -31), (-15, -24)], [(-5, -17), (6, -15), (17, -14.4), (28, -16), (30, -25), (27, -33)], [(8.6, 4.6), (17, 4.6), (27, 2)], [(-1.4, 4.6), (-10, 4), (-22, 5.4), (-28, 5.8)], [(33, 11.4), (44, 11.2)], [(-7, 34), (-4.6, 35)], [(4.6, 35), (7, 34)]):
    net(cong(q, 2), (128, 84, 52), .32); chan |= quanh(cong(q, 2), .3)
HAC = (-17, 9.6); dg([(HAC[0] + math.cos(k) * 3.4 * R.uniform(.9, 1.1), HAC[1] + math.sin(k) * 1.9 * R.uniform(.9, 1.1)) for k in np.arange(0, 6.2, .7)], (150, 152, 184), (80, 80, 116), 3); tron(HAC[0], HAC[1], .9, (255, 255, 255), (200, 40, 40), 3); chan |= ((xx - HAC[0]) / 3.5) ** 2 + ((zz - HAC[1]) / 2) ** 2 < 1
TO = [(-27, -34.6), (-38, -25)]
for x, z in TO: tron(x, z, 1.5, (150, 116, 76), (80, 54, 30), 3); tron(x, z, .8, (230, 214, 170)); CH(x, z, 1.4)
KHE = [[(7.6, -5.6), (10.6, -3.8), (14.4, -5.6), (18.4, -3.4), (23, -5)], [(14.4, -5.6), (12.6, -8.2)], [(18.4, -3.4), (17, -1)], [(32.6, 25), (35.4, 27), (38.6, 25.2), (42, 26.8)], [(38.6, 25.2), (37.6, 22.6)], [(35.4, 27), (36.4, 29.4)]]      # quỷ nhỏ nằm dưới khe
for q in KHE: net(q, (60, 20, 90), .9); net(q, (190, 100, 250), .35)
DA = [(-39, 22, 1.4), (-10, 31, 1.3), (9, 24, 1.1), (31, 23, 1.2), (-8, 9.4, 1.2), (24, 11, 1.3), (-41, -8, 1.4), (-19, -14, 1.2), (24, -9, 1.3), (-20, -27, 1.4), (-40, -16, 1.2), (12, -18, 1.1)]
for x, z, a in DA: dg([(x + math.cos(k) * a * R.uniform(.85, 1.1), z + math.sin(k) * a * R.uniform(.8, 1.1)) for k in np.arange(0, 6.2, .9)], (140, 142, 172), (76, 78, 110), 3); chan |= np.hypot(xx - x, zz - z) < a
THONG = [(-41, 13), (-42, 27), (-36, 32), (-24, 33), (-16, 32), (11, 33.6), (22, 33.4), (29, 31), (12, 9), (17, 10.6), (-23, 9.6), (-12, 19), (-42, 1), (-42, -28), (-34, -35), (-20, -35), (-17, -8.4), (-24, -18.6), (20, 1.4), (26, -4), (-12, 26), (12, 20.8), (-16, -31), (29, 21)]
for x, z in THONG: tron(x, z, 1.7, (54, 92, 84), (24, 48, 50), 2); tron(x - .3, z - .3, .9, (226, 236, 248)); chan |= np.hypot(xx - x, zz - z) < .6
# ======================== đi được: qua tầng chỉ bằng bậc, dốc ========================
can = np.zeros_like(chan)
for m in (m2, m1): can |= nd.binary_dilation(m, iterations=2) & ~m
for (a, b, c, e), k, _t in THANG: can &= ~((xx > a) & (xx < c) & (zz > b - 1) & (zz < e + 1))
A = (tang > 0) & ~chan & ~can; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; I = lambda x, z: (max(0, min(RZ * 4 - 1, int((z - ZN) * 4))), max(0, min(RX * 4 - 1, int((x - X0) * 4))))
l, _ = nd.label(tu > .45); g = l[I(0, 28)]; duoc = l == g; dien = duoc.sum() / 16
# ======================== vùng quái: mỗi vùng một loài ========================
VUNG = [('Sói Tuyết', -27, 24.4, 11.4, 6.6, 0, 10, 1), ('Sói Tuyết', 16.4, 27.6, 9.6, 5.6, 0, 9, 1), ('Sói Tuyết', -31, -8.4, 9.4, 6, 0, 9, 2), ('Quỷ Nhỏ', 37.6, 26, 6.4, 4.6, 0, 8, 1), ('Quỷ Nhỏ', 15.4, -4.6, 9.4, 5, 0, 9, 2), ('Chim Ưng', -30, -26.6, 9.6, 6, 0, 9, 2), ('Chim Ưng', 21.6, -21.6, 6.6, 4.4, 0, 6, 3)]
LOI = [(cong(DUONG[0], 2), 'cổng nam lên đỉnh'), (cong(DUONG[1], 2), 'sang Hẻm Băng Lăng'), (cong(DUONG[2], 2), 'đường rừng thông phía tây')]
elip = lambda v, p=1.: ((xx - v[1]) / v[3]) ** 2 + ((zz - v[2]) / v[4]) ** 2 < p * p
def rai(m, n, seed):
    ps = np.argwhere(m); r_ = np.random.default_rng(seed); Xx = xx[m]; Z = zz[m]; kc = np.full(len(ps), 99.); q = []
    for _ in range(n): i = (np.minimum(kc, 6) * r_.uniform(.8, 1, len(ps))).argmax(); p = (round(float(Xx[i]), 1), round(float(Z[i]), 1)); q.append(p); kc = np.minimum(kc, np.hypot(Xx - p[0], Z - p[1]))
    return q
MAU = {'Sói Tuyết': (120, 150, 200), 'Quỷ Nhỏ': (170, 90, 230), 'Chim Ưng': (222, 150, 60)}; T = []; QUAI = []
lop = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lop)
for v in VUNG: a, b = P(v[1] - v[3], v[2] - v[4]); c, e = P(v[1] + v[3], v[2] + v[4]); dl.ellipse([a, b, c, e], fill=(235, 70, 60, 70), outline=(220, 40, 40, 255), width=3)
for q, _t in LOI: dl.line([P(*p) for p in q], fill=(60, 210, 110, 150), width=int(2 * S), joint='curve')
a, b = P(-6, -37); c, e = P(19, -25); dl.ellipse([a, b, c, e], outline=(60, 170, 240, 255), width=3)
pl = Image.alpha_composite(pl.convert('RGBA'), lop).convert('RGB'); d = ImageDraw.Draw(pl); loi = 0
for i, v in enumerate(VUNG):
    m = elip(v, .9) & duoc & (tu > .9) & (tang == v[7])
    if v[0] == 'Quỷ Nhỏ': m &= np.logical_or.reduce([quanh(q, .5) for q in KHE])
    ps = rai(m, v[6], i); QUAI.append(ps); T += ps
    kc = min(math.hypot(p[0] - q[0], p[1] - q[1]) for p in ps for l_, _t in LOI for a_, b_ in zip(l_, l_[1:]) for q in np.linspace(a_, b_, 6)); mep = elip(v); lt = min(max(math.hypot((q[0] - v[1]) / v[3], (q[1] - v[2]) / v[4]) - 1, 0) * min(v[3], v[4]) for l_, _t in LOI for a_, b_ in zip(l_, l_[1:]) for q in np.linspace(a_, b_, 6))
    print(f'{v[0]:10} {len(ps)} con | đất trong vùng {int((mep & duoc & (tang == v[7])).sum() / 16)}/{int(math.pi * v[3] * v[4])} | lối cách mép vùng {lt:.1f} | quái cách lối {kc:.1f} | hai con gần nhau nhất {min(math.dist(p, q) for j, p in enumerate(ps) for q in ps[:j]):.1f}')
    for x, z in ps: tron(x, z, .55, MAU[v[0]], (20, 20, 30), 2)
    X, Y = P(v[1], v[2]); s = f'{v[0]}\n{v[6]}'; d.multiline_text((X, Y), s, font=F(16, True), fill='white', stroke_width=3, stroke_fill=(110, 0, 0), anchor='mm', align='center')
chu(12.6, 34.4, 'xuống Đồng Tuyết Trắng'); chu(38, 18.4, 'xuống Hẻm Băng Lăng (khóa)', 11); chu(6.4, -23.4, 'ĐỈNH NÚI, chỗ nghỉ', 12, (20, 80, 150)); chu(-22, -4.6 + 1.2, 'LƯNG NÚI', 12); chu(-20, 16.8, 'CHÂN NÚI', 12); chu(39, -14, 'VỰC BĂNG\n(không xuống được)', 12, (20, 80, 150))
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 39)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – TUYẾT LĨNH (nhìn từ trên, 92 × 80 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Tuyết càng trắng càng cao, có ba tầng.  Xám đậm: vách đá.  Xanh băng: vực.  Dải xanh lá: lối đi, không có quái.  Vòng xanh: chỗ nghỉ.', fill=(200, 200, 210), font=F(14))
n_ = lambda k: sum(v[6] for v in VUNG if v[0] == k)
for i, t in enumerate((f'QUÁI: {len(T)} con, {len(VUNG)} vùng, mỗi vùng một loài. Chim Ưng là loài mạnh nhất, chỉ ở trên cao.', f'Sói Tuyết ({n_("Sói Tuyết")}): đi bầy, đánh gần, ở chân núi và rừng thông.   Quỷ Nhỏ ({n_("Quỷ Nhỏ")}): nhảy lên từ khe nứt tím, ở phía gần hẻm băng.', f'Chim Ưng ({n_("Chim Ưng")}), quái mới: lượn trên cao rồi bổ nhào xuống quắp, ở gần tổ trên vách cao và mỏm đông của đỉnh núi.', 'Hạc trắng đứng trên mỏm đá, hiền, không đánh người.')): d.text((20, H - 108 + i * 23), t, fill=(150, 230, 250), font=F(14))
DS = [(1, 0, 36, 300, 400), (2, 43.6, 14, 572, 322), (3, 3.8, 5.6, 342, 258), (4, -10.6, -15.6, 312, 172), (5, 11, -31, 392, 92), (6, 18.6, -36.4, 408, 14), (7, 1, -31, 338, 88), (8, -17, 9.6, 112, 212), (9, 37, -22, 590, 240), (10, -34, 7, 0, 0), (11, -27, -36, 0, 0), (12, 28, -26.6, 0, 0)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open('gen_ai/ban_do/kim/y_tuong/tuyet_linh_chot.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1110)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o); d3.text((X2, 34), 'ẢNH CHỐT (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for i, t in enumerate(['1   Lối nam xuống Đồng Tuyết Trắng', '2   Đường hẹp sang Hẻm Băng Lăng (khóa)', '3   Bậc đá lên lưng núi', '4   Bậc đá lên đỉnh', '5   Trạm gác bằng gỗ và đá', '6   Tù và đồng lớn', '7   Đống lửa hiệu', '8   Mỏm đá có hạc trắng', '9   Vực băng', '10  THÊM: dốc tuyết qua rừng thông', '11  THÊM: tổ chim ưng', '12  THÊM: mỏm đông của đỉnh núi']): d3.text((X2 + (i // 6) * 480, 740 + (i % 6) * 34), t, fill=(250, 214, 120) if 'THÊM' in t else (225, 225, 235), font=F(18))
for i, t in enumerate(('Số 10, 11, 12 không có trong ảnh: số 10 để có hai đường lên lưng núi, đi vòng được;', 'số 11 và 12 để có chỗ cho chim ưng ở trên cao.')): d3.text((X2, 962 + i * 22), t, fill=(150, 230, 250), font=F(15))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
json.dump(dict(cao=CAO, dinh=DINH, lung=LUNG, chan=CHAN, thang=THANG, duong=DUONG, vung=VUNG, quai=QUAI, da=DA, thong=THONG, den=DEN, co=CO, khe=KHE, to=TO, hac=HAC), open(G + 'bo_cuc.json', 'w', encoding='utf8'), ensure_ascii=False)
for q, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist()), int(tang[I(*p)])) for a, b in zip(q, q[1:]) for p in np.linspace(a, b, 12) if abs(p[0]) < 43 and p[1] < 36]; print('lối', t, '| hẹp nhất', min(v), '| thông suốt', all(duoc[I(p[1][0], p[1][1])] for p in v))
print('đi được', round(float(dien)), 'đv vuông,', round(float(dien) / len(T)), 'đv/con; vùng lạc:', [(round(float((l == i).sum() / 16)), tuple(np.round([xx[l == i].mean(), zz[l == i].mean()]).tolist())) for i in range(1, l.max() + 1) if i != g and (l == i).sum() > 60], '| đứng kẹt:', [q for q in T if not duoc[I(*q)]])
