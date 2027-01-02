"""Bản phác bố cục 3D - Kim 7, Doanh Trại Thiên Cương Môn (ảnh chốt gen_ai/ban_do/kim/y_tuong/doanh_trai_chot.png). py -X utf8 gen_ai/ban_do/kim/doanh_trai/ve_ban_phac.py
Trại lính, không có quái hoang. Vẽ xong tự soát lối đi; số đo ghi ra bo_cuc.json để lúc dựng dùng lại."""
from PIL import Image, ImageDraw, ImageFont
import math, json, random
import numpy as np
from scipy import ndimage as nd
R = random.Random(7); G = 'gen_ai/ban_do/kim/doanh_trai/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 15, 20, 74; X0, Z0 = -34, -30; RX, RZ = 68, 60; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 180
im = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(im); P = lambda x, z: (OX + (x - X0) * S, OY + (z - Z0) * S)
Q = 4; zz, xx = np.mgrid[0:RZ * Q, 0:RX * Q]; xx = (xx + .5) / Q + X0; zz = (zz + .5) / Q + Z0; chan = np.zeros(xx.shape, bool)
def xoay(x, z, a, b, g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return [(x + u * c - v * s, z + u * s + v * c) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b))]
def hop(x, z, a, b, c, o=None, g=0, w=2, mat=None, cung=True):
    global chan
    ps = xoay(x, z, a, b, g); d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w)
    if mat: d.line([P(*ps[2]), P(*ps[3])], fill=mat, width=4)
    if cung: r = math.radians(g); u = (xx - x) * math.cos(r) + (zz - z) * math.sin(r); v = -(xx - x) * math.sin(r) + (zz - z) * math.cos(r); chan |= (abs(u) < a) & (abs(v) < b)
def tron(x, z, r, c, o=None, w=2, cung=True):
    global chan
    X, Y = P(x, z); d.ellipse([X - r * S, Y - r * S, X + r * S, Y + r * S], fill=c, outline=o, width=w)
    if cung: chan |= np.hypot(xx - x, zz - z) < r
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
def rao(ps):
    global chan
    net(ps, (128, 84, 52), .4)
    for (a, b), (c, e) in zip(ps, ps[1:]):
        for t in np.linspace(0, 1, int(math.dist((a, b), (c, e)) * 6) + 2): chan |= np.hypot(xx - a - (c - a) * t, zz - b - (e - b) * t) < .3
def chu(x, z, t, s=13, c=(30, 28, 50), nen=(250, 250, 255)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); h = len(ls) * (s + 3)
    d.rectangle([X - w / 2 - 5, Y - h / 2 - 2, X + w / 2 + 5, Y + h / 2 + 3], fill=nen, outline=(60, 70, 120))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y - h / 2 + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 14, Y - 14, X + 14, Y + 14], fill=(215, 50, 45), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
# ======================== nền ========================
d.rectangle([*P(X0, Z0), *P(X0 + RX, Z0 + RZ)], fill=(222, 230, 246))
SAN = [(-30, -18), (30, -18), (30, 0), (34, 0), (34, 5), (30, 5), (30, 23), (5, 25), (4, 30), (-4, 30), (-5, 25), (-30, 23)]
d.polygon([P(*p) for p in SAN], fill=(196, 180, 186)); i_ = Image.new('L', (RX * Q, RZ * Q), 0); ImageDraw.Draw(i_).polygon([((x - X0) * Q, (z - Z0) * Q) for x, z in SAN], fill=255); san = np.array(i_) > 0
net([(0, 30), (0, -12)], (172, 156, 166), 7); net([(0, 2.5), (34, 2.5)], (172, 156, 166), 4.4)
d.rectangle([*P(X0, Z0), *P(X0 + RX, -23)], fill=(96, 100, 134))                                        # núi xa sau tường
# ======================== 1 tường thành đen, 2 bậc ========================
hop(0, -20.5, 34, 2.5, (66, 62, 84), (30, 28, 44), w=3); hop(0, -21.4, 34, 1.3, (104, 100, 126), None, cung=False)
for x in (-27, -11, 11, 27): hop(x, -20.4, 1.5, 2.9, (84, 78, 102), (30, 28, 44))
BAC = (-3.6, -20.8, 3.6, -12.4); chan &= ~((abs(xx) < 3.6) & (zz > -21.4) & (zz < -12)); hop(0, -16.6, 3.6, 4.2, (186, 178, 194), (80, 76, 110), cung=False)
for z in np.arange(-20.4, -12.4, .7): d.line([P(-3.6, z), P(3.6, z)], fill=(120, 112, 142), width=2)
for x in (-4.2, 4.2): hop(x, -15.4, .6, 3.4, (140, 132, 156), (60, 56, 80))
CHAU = [(-6.4, -13), (6.4, -13), (-20, -21.4), (-7.4, -21.4), (7.4, -21.4), (20, -21.4)]
# ======================== sân tập ========================
YARD = (9, -14.4, 27, -3); a, b, c, e = YARD; d.rectangle([*P(a, b), *P(c, e)], fill=(184, 170, 178), outline=(255, 255, 255), width=4); d.line([P(22, b), P(22, e)], fill=(255, 255, 255), width=3)
HANG = [(10.8 + i * 2.1, -12.6 + j * 2.6) for j in range(4) for i in range(5)]
for x, z in HANG: tron(x, z, .5, (60, 70, 110), (20, 20, 40)); net([(x + .5, z), (x + 1.6, z)], (120, 60, 50), .15)
# ======================== lều, nhà, chòi ========================
KEM, VIEN, VANG = (232, 214, 184), (120, 86, 56), (250, 200, 80)
LEU = [('Lều đoàn trưởng', -13, -8.6, 4, 3.4, 0), ('Lều kho', -24.4, -12.6, 4.4, 3, 0), ('Lều\nquân y', -26.6, -4, 2.8, 3, -8), ('Lều lính', -14, 18, 4.4, 3.6, 4), ('Lều lính', -25, 15.6, 3.8, 3.2, 8), ('Lều lính', 12, 20.4, 4.4, 3, -4)]
for t, x, z, a, b, g in LEU: hop(x, z, a, b, KEM, VIEN, g, 3, VANG)
NHA = [('Nhà gỗ của lính', 12.4, 10, 5, 3, 0), ('Nhà gỗ của lính', 23.6, 10.8, 5.2, 3, 0)]
for t, x, z, a, b, g in NHA: hop(x, z, a, b, (134, 88, 56), (60, 36, 24), g, 3, VANG)
hop(29.4, -15, 1.9, 1.9, (150, 104, 70), (70, 44, 30), w=3); hop(29.4, -15, 1.2, 1.2, (240, 206, 120), (120, 80, 30), cung=False)
# ======================== bếp chung nồi ========================
NOI = (-17, 3.6); tron(*NOI, 1.9, (70, 62, 74), (30, 26, 36), 3); tron(*NOI, 1.2, (240, 150, 50), cung=False)
BAN = [(-22.6, 2), (-22, 6.8), (-11.8, 1.4), (-12.2, 7)]
for x, z in BAN:
    hop(x, z, 1.7, .7, (164, 112, 70), (80, 50, 30))
    for k in (-1, 1):
        for u in (-.8, .8): tron(x + u, z + 1.25 * k, .42, (60, 70, 110), (20, 20, 40), 1)
# ======================== đồ nhỏ ========================
GIA = [(-7.4, -7.6, 0), (12, -16.6, 0), (22.4, -16.6, 0), (13, -1.2, 0), (9.2, 14.2, 0)]
for x, z, g in GIA: hop(x, z, 1.5, .45, (150, 96, 60), (80, 40, 30)); [tron(x + u, z, .2, (220, 40, 50), cung=False) for u in (-1, -.35, .35, 1)]
BIA = [(24, -1), (27, -1)]; TRONG = (22.6, 18); THUNG = [(-19.6, -8.4), (-29, 1.6), (15.6, 14.7), (17.6, 14.9), (18.6, -1), (-7.8, 21)]
for x, z in BIA: tron(x, z, .9, (236, 206, 140), (110, 70, 40), 3); tron(x, z, .35, (200, 40, 40), cung=False)
tron(*TRONG, 1.6, (200, 130, 60), (100, 50, 30), 3); tron(*TRONG, .9, (250, 220, 160), cung=False)
for x, z in THUNG: hop(x, z, .8, .7, (170, 116, 70), (80, 50, 30))
BU = [(26.4, 19.4), (28, 17), (26.4, 22)]
for x, z in BU: tron(x, z, .55, (222, 190, 100), (110, 80, 30)); net([(x - 1, z), (x + 1, z)], (150, 110, 60), .2)
CO = [(-19, -17), (19, -17), (-7.4, 16)]; DEN = [(-5.4, -4.4), (6, 8.4), (28, -5.6), (-9, 12.4), (-20.4, -17), (30, 5.6)]
for x, z in CHAU: tron(x, z, .9 if z > -20 else .7, (255, 150, 50), (120, 70, 50), 3)
for x, z in CO: hop(x, z, .7, .3, (30, 60, 150), (220, 180, 80))
for x, z in DEN: tron(x, z, .45, (255, 222, 120), (110, 70, 30))
for q in ([(30.4, -12), (30.4, 0)], [(30.4, 5), (30.4, 23)], [(30.4, 23.4), (5, 25.4)], [(-30.4, 23.4), (-5, 25.4)], [(-30.4, -18), (-30.4, 23)]): rao(q)
for x, z in [(-32.4, z) for z in range(-15, 27, 6)] + [(32.6, z) for z in (-14, -8, 10, 16, 22)] + [(x, 27.6) for x in (-27, -20, -13, 10, 17, 24)]: tron(x + R.uniform(-.4, .4), z, 1.5, (54, 92, 84), (24, 48, 50)); tron(x, z - .3, .8, (240, 246, 255), cung=False)
# ======================== người ========================
NGUOI = [('Đội trưởng dạy thương', 24.6, -8.6), ('Lính bếp', -14.4, 4.8), ('Lính trống', 20, 18.6), ('Lính gác bậc', 5.2, -11), ('Lính gác đường nam', -4.6, 23), ('Lính kho', -22, -8), ('Thầy thuốc', -23, -1.2)]
for t, x, z in NGUOI: tron(x, z, .6, (60, 190, 230), (10, 60, 90), 3, cung=False)
# ======================== đi được ========================
chan |= zz < -20.9; san |= (abs(xx) < 3.6) & (zz > -21); A = san & ~chan; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / Q
I = lambda x, z: (max(0, min(RZ * Q - 1, int((z - Z0) * Q))), max(0, min(RX * Q - 1, int((x - X0) * Q)))); l, _ = nd.label(tu > .45); ok = l == l[I(0, 24)]
def toi(x, z): u = np.hypot(xx - x, zz - z) < 1.4; return bool((ok & u).any())
def hep(ps): return round(min(float(tu[I(*p)]) * 2 for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 60) if p[1] < 29 and p[0] < 33), 1)
print('đi được', round(float(ok.sum()) / Q / Q), '/', round(float(san.sum()) / Q / Q), 'đv vuông')
for t, q in (('nam lên bậc', [(0, 29), (0, -20)]), ('sang đông', [(0, 2.5), (33, 2.5)])): print('lối', t, 'hẹp nhất', hep(q), 'thông', all(ok[I(*p)] for a, b in zip(q, q[1:]) for p in np.linspace(a, b, 60) if p[1] < 29 and p[0] < 33 and p[1] > -19.8))
print('không tới được:', [t for t, x, z in NGUOI if not toi(x, z)], [(t, x) for t, x, z, a, b, g in LEU + NHA if not toi(x, z + b + 1.6)], [q for q in BU if not toi(*q)], '| khoảng kín:', [(round(float((l == i).sum() / 16)), tuple(np.round([xx[l == i].mean(), zz[l == i].mean()]).tolist())) for i in range(1, l.max() + 1) if i != l[I(0, 24)] and (l == i).sum() > 32])
# ======================== chữ, số, ảnh chốt ========================
for t, x, z, a, b, g in LEU + NHA: chu(x, z, t, 12)
chu(16.4, -3.6, 'SÂN TẬP: cả hàng đâm cùng một nhịp', 12, (20, 80, 150)); chu(-17, 9.8, 'BẾP: lính ăn chung một nồi', 12, (20, 80, 150)); chu(0, 27.4, 'Đồng Tuyết Trắng ↓', 13); chu(29, 2.5, 'Tháp Thiết Vệ → (khóa)', 12); chu(0, -21.6, '↑ Thành Lũy Hắc Biên (khóa)', 12)
DS = [(1, -15, -20.5, 'Tường thành đen, dài hết mặt bắc', 100, 70), (2, 0, -15, 'Bậc đá rộng lên mặt tường', 318, 80), (3, 29.4, -18, 'Chòi canh', 600, 50), (4, 10, -15.2, 'Sân tập kẻ vạch trên tuyết', 372, 210), (5, -17, 1, 'Nồi lớn, bốn bàn ăn', 124, 236), (6, -16.4, -11.4, 'Lều đoàn trưởng', 186, 122), (7, -28, -15, 'Lều kho, lều quân y', 60, 112), (8, 17.8, 8, 'Hai nhà gỗ có ống khói', 470, 292), (9, -18, 21, 'Lều lính', 160, 345), (10, 22.6, 15.6, 'Trống trận', 516, 356), (11, 25.5, -2.8, 'Bia tập', 548, 214), (12, 22.4, -18.2, 'Giá thương tua đỏ', 504, 104), (13, -7.4, 14.6, 'Cờ xanh thêu vàng', 250, 334), (14, -8.2, -13, 'Chậu lửa lớn hai bên bậc', 256, 92), (15, 28.6, 20, 'THÊM: ba bù nhìn rơm để thử chiêu', 0, 0), (16, 31.6, 1, 'THÊM: lối đông sang Tháp Thiết Vệ', 0, 0)]
for i, x, z, t, a, b in DS: so(d, i, *P(x, z))
for q in ((0, 0, W, OY - 1), (0, P(0, Z0 + RZ)[1] + 1, W, H), (0, 0, OX - 1, H), (P(X0 + RX, 0)[0] + 1, 0, W, H)): d.rectangle(q, fill=NEN)
d.text((20, 12), f'BẢN PHÁC BỐ CỤC 3D – DOANH TRẠI THIÊN CƯƠNG MÔN (nhìn từ trên, {RX} × {RZ} đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Cạnh vàng: mặt trước.  Kem: lều.  Nâu: nhà gỗ, hàng rào.  Chấm xanh đậm: lính.  Chấm xanh sáng: người nói chuyện được.', fill=(200, 200, 210), font=F(14))
for i, t in enumerate(('KHÔNG CÓ QUÁI. Đây là nhà của phái Thương, chỗ để nghỉ, nói chuyện và nhận việc của phái.', f'Trong sân tập có {len(HANG)} lính đứng bốn hàng, cùng đâm một nhịp, có đội trưởng đứng dạy.', 'Bảy người nói chuyện được: ' + ', '.join(t.lower() for t, x, z in NGUOI) + '.')): d.text((20, H - 90 + i * 24), t, fill=(150, 230, 250), font=F(14))
goc = Image.open('gen_ai/ban_do/kim/y_tuong/doanh_trai_chot.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(goc.height * K)), Image.LANCZOS); dc = ImageDraw.Draw(ch)
for i, x, z, t, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 978, H), NEN); o.paste(im, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o); d3.text((X2, 34), 'ẢNH CHỐT (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for i, (n, x, z, t, a, b) in enumerate(DS): d3.text((X2 + (i // 8) * 480, 736 + (i % 8) * 34), f'{n:<3} {t}', fill=(250, 214, 120) if 'THÊM' in t else (225, 225, 235), font=F(18))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
json.dump(dict(co=(RX, RZ), san=SAN, bac=BAC, yard=YARD, hang=HANG, leu=LEU, nha=NHA, noi=NOI, ban=BAN, gia=GIA, bia=BIA, trong=TRONG, thung=THUNG, bu=BU, chau=CHAU, co_=CO, den=DEN, nguoi=NGUOI), open(G + 'bo_cuc.json', 'w', encoding='utf8'), ensure_ascii=False)
