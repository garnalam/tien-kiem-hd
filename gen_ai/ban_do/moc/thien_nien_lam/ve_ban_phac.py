"""Bản phác bố cục 3D - Mộc 09, Thiên Niên Lâm (bạn chọn Bản 1: cây ngàn năm ở giữa). py -X utf8 gen_ai/ban_do/moc/thien_nien_lam/ve_ban_phac.py
Vẽ xong tự soát các lối đi có thông không, quái có đứng vướng không, có con nào bị thân cây lớn che không."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(9)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 68; NEN = (26, 24, 34)
W, H = RX * S + 40, RZ * S + 130
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
chan = Image.new('L', (RX * 4, RZ * 4), 0); dc_ = ImageDraw.Draw(chan); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)      # lưới chặn, 4 ô = 1 đơn vị
def dg(ps, c, o=None, w=2, ch=None):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
    if ch is not None: dc_.polygon([C(*p) for p in ps], fill=ch)
def r(x0, z0, x1, z1, c, o=None, w=1, ch=None): dg([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], c, o, w, ch)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def net(ps, c, w, ch=None):
    d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
    if ch is not None: dc_.line([C(*p) for p in ps], fill=ch, width=max(1, round(w * 4)), joint='curve')
def chu(x, z, t, s=13, c=(30, 28, 50), nen=(248, 248, 255)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(60, 60, 90))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CO, CO2, LAT, DEN, DA, NUOC, SAU, GO, VANG, TRUC, TRUC2, DAT = (132, 168, 92), (156, 190, 108), (186, 180, 160), (40, 52, 40), (112, 116, 100), (120, 186, 190), (64, 130, 148), (150, 112, 66), (255, 206, 96), (74, 128, 60), (46, 92, 48), (206, 176, 118)
LA, LA2, REU, THAN, HONG, THAN_CHAY = (62, 108, 56), (40, 80, 44), (112, 140, 70), (120, 84, 54), (226, 92, 60), (62, 52, 50)
def bau(cx, cz, a, b, n=40, lech=0): return [(cx + math.cos(t) * a * (1 + lech * math.sin(3 * t)), cz + math.sin(t) * b * (1 + lech * math.cos(2 * t))) for t in [i * 2 * math.pi / n for i in range(n)]]
r(-44, -38, 44, 30, CO)
# đất cháy phía đông (gần Rừng Tro)
dg([(44, -13), (37, -11), (34, -5), (35, 2), (39, 6), (44, 7)], (120, 108, 96), (96, 84, 76), 2)
# bốn bãi trống
BAI = {'TB': (-27, -23, 11, 9), 'DB': (27, -23, 11, 9), 'TN': (-26, 15, 12, 9), 'DN': (26, 15, 12, 9)}
for v in BAI.values(): dg(bau(*v, lech=.05), CO2, (176, 200, 124), 2)
# đường đất: vòng quanh cây, bốn nhánh ra cổng, lối vào bốn bãi
CX, CZ, VA, VB = 0, -4, 17, 12.6
VONG = bau(CX, CZ, VA, VB); VONG.append(VONG[0])
DUONG = [(VONG, 4.6), ([(9, -14.6), (11, -22), (9.4, -30), (10, -38)], 4.4), ([(17, -4), (28, -3.4), (44, -3)], 4.4), ([(-17, -4), (-29, -3), (-44, -3)], 4.4), ([(0, 8.6), (1, 18), (0, 30)], 4.6)]
NHANH = [([(-12, -13), (-20, -19)], 2.8), ([(13, -12.4), (20, -19)], 2.8), ([(-12, 5), (-19, 11)], 2.8), ([(12, 5), (19, 11)], 2.8)]
for ps, w in DUONG + NHANH: net(ps, (160, 132, 84), w + .4)
for ps, w in DUONG + NHANH: net(ps, DAT, w)
# cây ngàn năm: thân, hốc, rễ như tường thấp
RE = [[(-4, -7), (-9, -9.6), (-12.4, -8.8)], [(-4.4, -5), (-9.6, -4.4), (-13, -1.8)], [(-3.6, -2.4), (-6.4, .6), (-8, 2.2)], [(4, -7), (9, -9.8), (12.2, -8.6)], [(4.4, -5), (9.8, -4.2), (13, -1.6)], [(3.6, -2.4), (6.4, .6), (8, 2.2)], [(-2, -10), (-4, -13)], [(2, -10), (4.6, -12.8)]]
for q in RE: net(q, DEN, 1.7); net(q, REU, 1.3, 255)
tron(0, -6.4, 5 * S, THAN, DEN, 3); tron(0, -6.4, 3.4 * S, (146, 106, 70), (100, 70, 44), 2); X, Y = C(0, -6.4); dc_.ellipse([X - 20, Y - 20, X + 20, Y + 20], fill=255)
dg([(-1.7, -2.4), (-1.2, -4), (1.2, -4), (1.7, -2.4), (0, -1.4)], (24, 20, 26), DEN, 2)
# vách dây leo phía tây
for z0, z1 in ((-20, -6.4), (.6, 13)):
    dg([(-44, z0), (-39.6, z0 + 1), (-39, z1 - 1), (-44, z1)], DA, DEN, 2, 255)
    for i in range(int(z1 - z0) // 2): X, Y = P(-41.4 + (i % 3) * .8, z0 + 1.4 + i * 2); d.line([X, Y, X + 5, Y + 20], fill=(80, 150, 60), width=4)
# hồ hươu, lội được mép
HO = bau(-30, -25.4, 6, 3.8, lech=.06); dg(HO, NUOC, (220, 236, 230), 3); dg(bau(-31, -26, 3, 1.7), SAU, None, 2, 255)
# cổ thụ quanh mép
def cay(x, z, a, b):
    X, Y = P(x, z); d.ellipse([X - b * S, Y - b * S, X + b * S, Y + b * S], fill=LA2, outline=DEN, width=2)
    for i in range(6): t = i * 1.05 + x; net([(x, z), (x + math.cos(t) * b * .86, z + math.sin(t) * b * .86)], (92, 116, 60), .5)
    tron(x, z, a * S, THAN, DEN, 3); X, Y = C(x, z); dc_.ellipse([X - a * 4, Y - a * 4, X + a * 4, Y + a * 4], fill=255)
def bui(x, z, a, ch=255, c=LA2):
    X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=c, outline=DEN, width=2)
    if ch: X, Y = C(x, z); dc_.ellipse([X - a * 4, Y - a * 4, X + a * 4, Y + a * 4], fill=ch)
def day(ps, a=2.4, buoc=3.4):
    for p, q in zip(ps, ps[1:]):
        n = max(1, round(math.dist(p, q) / buoc))
        for i in range(n): t = i / n; bui(p[0] + (q[0] - p[0]) * t + R.uniform(-.5, .5), p[1] + (q[1] - p[1]) * t + R.uniform(-.5, .5), a * R.uniform(.85, 1.1))
day([(-43, -36.4), (4.6, -37)]); day([(16, -37), (43, -36.4)]); day([(-43, -33), (-43, -22)]); day([(43, -33), (43, -15)]); day([(-43, 16), (-43, 29), (-6.4, 29.6)]); day([(6.8, 29.6), (43, 29)]); day([(43, 26), (43, 9.6)])
CAY = [(-38, -31, 2.6, 4.6), (-12, -31, 2.4, 4.4), (38, -30.6, 2.6, 4.6), (22, -34, 1.8, 3.4), (-38, 24, 2.4, 4.4), (37.6, 23.6, 2.6, 4.6), (-12.6, 23.4, 2.2, 4), (13, 23.6, 2.2, 4), (33, -10.6, 1.8, 3.4), (-33.6, 4.4, 1.8, 3.2)]
for q in CAY: cay(*q)
# trúc quanh cổng bắc
for x, z, a in ((5, -33.6, 1.5), (4.4, -29.4, 1.3), (15.4, -33, 1.5), (15.6, -28.6, 1.3), (5.4, -25.6, 1)): bui(x, z, a, c=TRUC)
# gốc cháy phía đông
for x, z in ((38.6, -8), (41.4, -6.6), (38, 1.6), (41.2, 3.4), (36, -.2 + 1.8)): tron(x, z, 10, THAN_CHAY, HONG, 2); X, Y = C(x, z); dc_.ellipse([X - 3, Y - 3, X + 3, Y + 3], fill=255)
# nấm khổng lồ hai bên cổng nam
for x, z, a in ((-4.8, 25.6, 1.4), (-7.4, 27.6, 1), (5.4, 25.4, 1.4), (7.8, 27.4, 1), (-4.6, 22.6, .8), (5.2, 22, .8)): tron(x, z, a * S, HONG, DEN); tron(x - .3, z - .3, 4, (250, 236, 214)); X, Y = C(x, z); dc_.ellipse([X - a * 2, Y - a * 2, X + a * 2, Y + a * 2], fill=255)
# khúc gỗ rỗng, đá rêu
for x, z, g in ((-15.6, 14.6, .5), (34.4, 7.6, -.4), (31, -31.6, .2), (15.6, 16.6, -.6), (-20, -31, .1)):
    a, b = math.cos(g) * 2.2, math.sin(g) * 2.2; net([(x - a, z - b), (x + a, z + b)], DEN, 1.7); net([(x - a, z - b), (x + a, z + b)], GO, 1.3, 255); tron(x + a, z + b, 6, (40, 28, 22))
for x, z, a in ((-36, -17, 1.4), (-17.6, -26.6, 1.1), (17, -25, 1.1), (37, -18, 1.3), (-37, 14, 1.3), (-28, 25, 1.3), (27, 25.4, 1.3), (37.4, 13, 1.2), (22, -7.8, 1), (-23, 2.4, 1)):
    dg([(x - a, z + a * .5), (x - a * .7, z - a * .6), (x + a * .5, z - a * .7), (x + a, z + a * .1), (x + a * .6, z + a * .7), (x - a * .4, z + a * .8)], DA, DEN, 2, 255)
# dấu tích hội săn Truy Phong Trại: cờ, bếp tàn, tên cắm trên khúc gỗ
for x, z in ((20, 21), (33, 20.4)): net([(x, z), (x, z - 2.6)], GO, .3, 255); dg([(x, z - 2.6), (x + 2, z - 2), (x, z - 1.3)], (40, 140, 100), DEN, 1)
tron(27, 20.6, 9, (90, 80, 76), DEN); tron(27, 20.6, 4, (40, 34, 34))
# quái: S sói, H hầu yêu, Y yêu mộc bắn xa; N hươu trắng (hiền)
MA = {'S': [(23, -26), (30, -27), (29, -19), (-31, 12), (-24, 10.6), (-23, 19)], 'H': [(-16, 18.6), (19.4, 15), (25, 10.4), (31.6, 12), (30, 17.6), (20.4, -14.6)], 'Y': [(-24, -8.6), (9.4, 15.6), (35, -23.6), (-33, 20), (22.4, 2.4)]}
N = [(-24.6, -27.4), (-23.4, -23.4), (-27.4, -19.6)]
MAU = {'S': ((190, 194, 206), (60, 62, 80)), 'H': ((226, 160, 80), (110, 60, 20)), 'Y': ((176, 120, 226), (70, 26, 110)), 'N': ((255, 255, 255), (120, 150, 120))}
for x, z in MA['Y']: X, Y = P(x, z); d.ellipse([X - 8 * S, Y - 8 * S, X + 8 * S, Y + 8 * S], outline=(150, 90, 210), width=1)
for k, v in list(MA.items()) + [('N', N)]:
    for x, z in v: tron(x, z, 12, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
Gd = (20, 120, 220); vg = lambda a, b: [(CX + math.cos(t) * VA, CZ + math.sin(t) * VB) for t in np.linspace(math.radians(a), math.radians(b), 14)]
LOI = [(vg(0, 360), 'vòng quanh cây'), ([(9, -14.6), (11, -22), (9.4, -30), (10, -37)], 'cổng bắc'), ([(17, -4), (28, -3.4), (43, -3)], 'cổng đông'), ([(-17, -4), (-29, -3), (-43, -3)], 'cổng tây'), ([(0, 8.6), (1, 18), (0, 29)], 'cổng nam'),
       ([(-12, -13), (-20, -19), (-22, -22)], 'bãi tây bắc'), ([(13, -12.4), (20, -19), (27, -23)], 'bãi đông bắc'), ([(-12, 5), (-19, 11), (-26, 15)], 'bãi tây nam'), ([(12, 5), (19, 11), (26, 15)], 'bãi đông nam'),
       ([(-27, 7), (-27, -2.8)], 'bãi tây nam thông cổng tây'), ([(27, 7), (28, -3.4), (27, -15)], 'bãi phía đông thông nhau'), ([(-27, -15), (-27, -3)], 'bãi tây bắc thông cổng tây')]
for ps, _ in LOI: net(ps, Gd, .25)
chu(24.4, -37.2, 'lên Rừng Trúc Xanh (mở được)', 12); chu(37, -15.6, 'sang Rừng Tro (mở được)', 12); chu(-36.4, -.4, 'sang Vách Dây Leo\n(chưa mở)', 12); chu(-18.6, 28, 'xuống Nấm Lâm (chưa mở)', 12)
chu(-29, -33.6, 'HỒ HƯƠU TRẮNG, chỗ nghỉ', 12, (20, 110, 50)); chu(28, -13.8, 'BÃI SÓI', 12, (120, 74, 10)); chu(-27, 22, 'BÃI CỎ TÂY NAM', 12, (120, 74, 10)); chu(26.6, 22.4, 'TRẠI SĂN CŨ', 12, (120, 74, 10)); chu(0, -23.6, 'khoảng cây che, không đặt quái', 12, (150, 40, 40))
for q in ((P(44, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – THIÊN NIÊN LÂM (nhìn từ trên, 88 × 68 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Cỏ, đường đất: đi được.  Rễ, thân cây, vách, bụi đậm: không qua được.  Xanh nhạt: nước nông.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
n = {k: len(v) for k, v in MA.items()}
d.text((20, H - 48), f'QUÁI ({sum(n.values())} con):  S xám = sói rừng, đánh gần ({n["S"]}).  H cam = Hầu Yêu, đánh gần ({n["H"]}).  Y tím = yêu mộc, đứng yên bắn xa ({n["Y"]}), vòng tím là tầm bắn.', fill=(150, 230, 250), font=F(14))
d.text((20, H - 26), f'N trắng = hươu trắng ({len(N)} con), hiền, không đánh người.  Quanh bốn lối ra không đặt quái.', fill=(150, 230, 250), font=F(14))
DS = [(1, 0, -6.4, 424, 130), (2, 0, -1.2, 420, 302), (3, -8, 2.8, 350, 356), (4, 14.4, 3, 588, 366), (5, -30, -29.6, 215, 160), (6, -41.6, -13, 90, 190), (7, 11.4, -26, 498, 120), (8, 40, -.6 - 4.6, 806, 300), (9, 2.8, 25.6, 350, 498), (10, 24.6, -30.4, 660, 178), (11, 34.6, 10, 700, 440), (12, 29.8, 21.4, 0, 0), (13, -38, 24, 60, 520), (14, -21.6, 14.4, 160, 380)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open('gen_ai/ban_do/moc/thien_nien_lam/ban_1.png').convert('RGB'); K = 948 / 842; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1080)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Cây ngàn năm', '2   Hốc dưới gốc cây', '3   Rễ lớn như tường thấp', '4   Đường đất vòng quanh cây', '5   Hồ nước, hươu trắng', '6   Vách đá phủ dây leo', '7   Đường lên Rừng Trúc Xanh', '8   Đất cháy, gốc cây than', '9   Nấm khổng lồ hai bên đường', '10  Bãi sói (nới rộng)', '11  Khúc gỗ rỗng', '12  Dấu tích trại săn (thêm)', '13  Cổ thụ và bụi rậm quanh mép', '14  Bãi cỏ tây nam (nới rộng)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 480, 730 + (i % 9) * 30), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 1012), 'Mỗi bãi có ít nhất 2 đường ra vào nên người chơi không bị dồn vào góc.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/moc/thien_nien_lam/ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát lối đi (người rộng 0,9) ========================
A = np.array(chan) > 0; tu = nd.distance_transform_edt(~A) / 4; I = lambda x, z: (int((z - ZN) * 4), int((x - X0) * 4))
for ps, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25)]; print('lối', t, 'hẹp nhất', min(v))
l, _ = nd.label(tu > .45); g = l[I(0, 8.6)]; TAT = [q for v in MA.values() for q in v]; CONG = [(10, -37), (43, -3), (-43, -3), (0, 29)]
print('đi được', round(float((l == g).sum()) / 16), 'đơn vị vuông; đứng vướng:', [q for q in TAT + N if l[I(*q)] != g or tu[I(*q)] < .8], '; gần cổng nhất', round(min(math.dist(q, c) for q in TAT for c in CONG), 1))
print('bị cây lớn che:', [q for q in TAT if abs(q[0]) < 9 and -26 < q[1] < -8], '; hươu gần quái nhất', round(min(math.dist(a, b) for a in N for b in TAT), 1))
# mỗi bãi: bịt lần lượt từng lối vào, còn đường khác không
for t, (x, z, a, b) in BAI.items():
    v = [(x + math.cos(k) * (a + 1), z + math.sin(k) * (b + 1)) for k in np.linspace(0, 2 * math.pi, 180, endpoint=False)]; m = [0 <= I(*p)[0] < RZ * 4 and 0 <= I(*p)[1] < RX * 4 and l[I(*p)] == g for p in v]
    print('bãi', t, 'số lối ra vào', sum(m[i] and not m[i - 1] for i in range(180)), 'phần vành đi được', round(sum(m) / 180, 2))
print('yêu mộc gần hồ hươu nhất', round(min(math.dist(a, b) for a in N + [(-30, -25.4)] for b in MA['Y']), 1), '(tầm bắn 8); gần cổng nhất', round(min(math.dist(a, b) for a in CONG for b in MA['Y']), 1))
