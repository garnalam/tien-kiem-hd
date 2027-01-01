"""Bản phác bố cục 3D - Mộc 11, Rừng Trúc Xanh (bạn chọn Bản 3: đồi trúc hai tầng). py -X utf8 gen_ai/ban_do/moc/rung_truc_xanh/ve_ban_phac.py
Vẽ xong tự soát các lối đi có thông không, quái có đứng vướng không."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(11)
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
r(-44, -38, 44, 30, CO)
# tầng trên (cao 3 đơn vị) và vách đá
MEP = [(-44, -13), (-32, -11), (-24, -10), (-16, -9.4), (-4, -9), (4, -9), (14, -7.6), (24, -7.4), (30, -9), (31, -16), (37, -16), (38, -11), (44, -11)]
dg([(-44, -38), (44, -38)] + MEP[::-1], CO2)
for a, b in zip(MEP, MEP[1:]):
    if a == (31, -16): continue
    dg([a, b, (b[0], b[1] + 2.4), (a[0], a[1] + 2.4)], DA, DEN, 2, 255)
# đường đá
DUONG = [([(-44, 5), (-30, 6), (-16, 7), (0, 5.4), (16, 6), (30, 4), (44, 3)], 4.6), ([(0, 5), (0, -8)], 5), ([(0, -12), (-1, -20), (-4, -28), (-4, -38)], 4.4), ([(34, 4), (34, -18), (26, -22)], 4), ([(-2, 6), (-6, 13), (-4, 20), (8, 23), (22, 20), (28, 12), (28, 5)], 3)]
for ps, w in DUONG: net(ps, (128, 124, 108), w + .4); 
for ps, w in DUONG: net(ps, LAT, w)
# bãi bia tầng trên
BAI = [(4, -25), (9, -29), (18, -30.6), (26, -28), (29, -22), (27, -14.6), (18, -12), (8, -12.4), (4, -17)]
dg(BAI, DAT, (160, 132, 84), 3)
# bậc đá, lối dốc
r(-3.6, -11, 3.6, -3.6, (204, 200, 184), DEN, 2, 0)
for i in range(8): d.line([P(-3.6, -10.6 + i * .95), P(3.6, -10.6 + i * .95)], fill=(130, 128, 112), width=2)
for x in (-4, 4): net([(x, -11.4), (x, -3.6)], (150, 148, 130), .8, 255)
r(31.6, -17, 36.6, -4, (176, 168, 132), (110, 104, 80), 2, 0)
for i in range(6): d.line([P(32, -15.4 + i * 2), P(34.1, -16.2 + i * 2), P(36.2, -15.4 + i * 2)], fill=(120, 112, 84), width=2)
for x in (31.2, 37): net([(x, -16), (x, -5)], DA, .9, 255)
# thác, hồ, suối
SUOI_T = [(-17, -38), (-14.6, -30), (-16, -22), (-13.6, -15), (-13, -9)]
net(SUOI_T, NUOC, 2.4)
SUOI = [(-14, 2), (-15, 7), (-19, 13), (-16, 19), (-19, 25), (-17, 30)]
net(SUOI, NUOC, 2.8)
HO = [(-20.6, -4.6), (-17, -6.8), (-9.6, -6.6), (-6.4, -4), (-6.6, 0), (-10, 2.8), (-16.6, 3), (-20.4, 0)]
dg(HO, NUOC, (220, 236, 230), 3); dg([(-18, -4.4), (-13, -5.4), (-10.4, -4), (-11.6, -1), (-16, -.6)], SAU, None, 2, 255)
dg([(-14.6, -10), (-11.4, -10), (-10.8, -5.8), (-15.2, -5.8)], (214, 240, 244), (150, 200, 214), 2)
for x, z in ((-8.4, -1.4), (-9.6, .6), (-12, 1.2), (-14.6, 1.4), (-17, 1.2)): tron(x, z, 9, (170, 168, 150), DEN)
for x, z in ((-15.4, 5.6), (-15, 7.4), (-16.2, 9)): tron(x, z, 9, (170, 168, 150), DEN)
net([(-25, -2.6), (-20.6, -1.6)], (128, 176, 78), .9, 255)
# trúc dày quanh mép
def bui(x, z, a, ch=255, c=TRUC2):
    X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=c, outline=DEN, width=2)
    if ch: X, Y = C(x, z); dc_.ellipse([X - a * 4, Y - a * 4, X + a * 4, Y + a * 4], fill=ch)
    X, Y = P(x, z)
    for i in range(7): b = i * .9 + x; d.line([X, Y, X + math.cos(b) * a * S * .8, Y + math.sin(b) * a * S * .8], fill=(110, 170, 72), width=2)
def day(ps, a=2.6, buoc=3.4):
    for p, q in zip(ps, ps[1:]):
        n = max(1, round(math.dist(p, q) / buoc))
        for i in range(n): t = i / n; bui(p[0] + (q[0] - p[0]) * t + R.uniform(-.5, .5), p[1] + (q[1] - p[1]) * t + R.uniform(-.5, .5), a * R.uniform(.85, 1.1))
day([(-43, -36), (-20, -37.4)]); day([(-12, -37), (-9.6, -37)], 2); day([(1.6, -37.4), (44, -36)]); day([(43, -33), (43, -13)]); day([(-43, -33), (-43, -14)])
day([(-43, 11), (-43, 29), (-21.4, 29), (-21.2, 28.8)]); day([(-13, 29), (44, 29)]); day([(43, 26), (43, 9)]); day([(-43, -6.4), (-42.6, -1.2)], 2.2); day([(42.6, -5.4), (42.6, -3.4)], 2)
bui(1.2, -34, 1.8); bui(-9.4, -33.4, 1.8)
# cụm trúc thưa
CUM = [(-36, -30, 2.4), (-29, -33, 2.2), (-24, -28, 1.8), (-35, -18, 2.2), (-22, -19, 1.7), (-9, -26, 1.6), (-8, -15, 1.4), (33, -31, 2.2), (37, -25, 2), (12, -33, 1.8), (22, -33.4, 1.6), (-34, -3, 2), (-27, 1, 1.4), (12, 0, 1.6), (21, -2, 1.8), (8, 10, 1.4), (-36, 14, 2.2), (-29, 19, 2), (-33, 25, 1.8), (-25, 11, 1.6), (-10, 24.4, 1.5), (-11, 16, 1.4), (2, 14, 1.8), (9, 17, 1.5), (16, 14, 1.8), (21, 11, 1.4), (14, 25.6, 1.5), (30, 24, 1.8), (35, 17, 2), (36, 10.4, 1.5), (25, 25.4, 1.4)]
for q in CUM: bui(*q, c=TRUC)
# cổ thụ, đá rêu
def cay(x, z, a, b): tron(x, z, b * S, (62, 108, 56), DEN, 3); tron(x, z, a * S, (120, 84, 54), DEN, 3); X, Y = C(x, z); dc_.ellipse([X - a * 4, Y - a * 4, X + a * 4, Y + a * 4], fill=255)
cay(-29, -23, 2.4, 4.6); cay(29.6, -32, 1.8, 3)
DA_ = [(-24, -5.6, 1.5), (-4.8, 1.4, 1), (17, 1.4, 1.3), (27.6, 0, 1.4), (-22.4, 17, 1.2), (4.6, 19, 1.1), (32, 20.6, 1.3), (-38, 8.6, 1.2)]
for x, z, a in DA_: dg([(x - a, z + a * .5), (x - a * .7, z - a * .6), (x + a * .5, z - a * .7), (x + a, z + a * .1), (x + a * .6, z + a * .7), (x - a * .4, z + a * .8)], DA, DEN, 2, 255)
# bãi bia: bia rơm, giá cung, khăn bịt mắt; giàn phơi thuốc ở lối đông
for x, z in ((10, -28), (15.4, -29.4), (21, -28.8), (26, -25.6)): r(x - .7, z - .4, x + .7, z + .5, GO, DEN, 1, 255); tron(x, z, 11, (232, 200, 130), (150, 104, 54), 3); tron(x, z, 4, (190, 140, 80))
r(23, -17.4, 25.6, -16.4, GO, DEN, 2, 255); tron(27, -17, 7, (214, 170, 100), DEN)
bui(30.6, -24.4, .9, c=TRUC); net([(29.8, -24.4), (31.4, -24.4)], (28, 150, 110), .5)
r(37.6, -1.8, 41, -.9, GO, DEN, 2, 255); tron(37, -.2, 6, (190, 150, 90), DEN)
# quái: R rắn trúc, K khỉ rừng, H hầu yêu
MA = {'R': [(-33, 3), (-22, 9.4), (10, 3.2), (20, 8.4), (24.6, 2), (-31, 13), (-8, 20.6), (12, 20.4)], 'K': [(-23.6, 1.6), (-22, 5), (-4.6, -2.4), (-9.6, 5.6), (18, 17.6), (30, 15.6)], 'H': [(9, -23), (13, -16.6), (17.6, -23), (22.6, -20), (24, -13.8)]}
MAU = {'R': ((90, 220, 90), (20, 80, 30)), 'K': ((226, 160, 80), (110, 60, 20)), 'H': ((232, 80, 70), (110, 20, 24))}
for k, v in MA.items():
    for x, z in v: tron(x, z, 12, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
G = (20, 120, 220)
LOI = [([(43, 3), (30, 4), (16, 6), (0, 5.4), (-15, 7), (-30, 6), (-43, 5)], 'đông sang tây'), ([(0, 5), (0, -12), (-1, -20), (-4, -28), (-4, -37)], 'bậc đá lên cổng bắc'), ([(0, -13), (8, -19), (16, -19), (25, -21.6)], 'vào bãi bia'), ([(34, 4), (34, -17), (25, -21.6)], 'lối dốc phía đông'), ([(-2, 6), (-6, 13), (-4, 20), (8, 23), (22, 20), (28, 12), (28, 5)], 'vòng nam'), ([(-6, 13), (-19, 14), (-27, 15), (-30, 6)], 'vòng tây nam'), ([(-1, -20), (-14, -19), (-26, -15), (-36, -24)], 'lên cổ thụ')]
for ps, _ in LOI: net(ps, G, .25)
chu(35.6, 5.6, 'sang Chợ Thảo Dược', 12); chu(-35.6, 7.4, 'sang Thiên Niên Lâm (chưa mở)', 12); chu(-4, -37.4, 'lên Trúc Hương trấn (chưa mở)', 12); chu(16, -10.6, 'BÃI BIA CỦA LÂM VỌNG (rộng 25 × 18)', 12, (120, 74, 10)); chu(-30, -36, 'TẦNG TRÊN, cao 3', 12, (20, 110, 50)); chu(14, 26.6, 'RỪNG TRÚC THƯA PHÍA NAM (mở thêm)', 12, (20, 110, 50))
for q in ((P(44, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – RỪNG TRÚC XANH (nhìn từ trên, 88 × 68 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Cỏ, đường đá, bãi đất: đi được.  Trúc xanh đậm, vách đá: không qua được.  Xanh nhạt: nước nông, lội được.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
n = {k: len(v) for k, v in MA.items()}
d.text((20, H - 48), f'QUÁI ({sum(n.values())} con):  R xanh lá = rắn trúc ({n["R"]}).  K cam = khỉ rừng ({n["K"]}).  H đỏ = Hầu Yêu, mạnh nhất ({n["H"]}).', fill=(150, 230, 250), font=F(14))
d.text((20, H - 26), 'Quanh ba lối ra không đặt quái.  Bụi trúc: đi vòng qua được, quái bị chắn thì nhảy qua.', fill=(150, 230, 250), font=F(14))
DS = [(1, 0, -6.4, 423, 326), (2, -13, -8, 272, 300), (3, -9, -4.6, 250, 392), (4, -26.4, -3.4, 140, 350), (5, 16, -18, 500, 200), (6, 18.4, -29, 552, 128), (7, 21.6, -16.6, 590, 232), (8, 32.4, -23, 693, 190), (9, -29, -23, 90, 110), (10, 29.6, -32, 632, 60), (11, -4, -31, 392, 104), (12, 39.4, -2.6, 820, 180), (13, -38, -36, 200, 60), (14, 34, -8, 0, 0), (15, -18.4, 11, 0, 0), (16, -8, 27, 0, 0), (17, 7, 5.6, 300, 470)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open('gen_ai/ban_do/moc/rung_truc_xanh/ban_3.png').convert('RGB'); K = 948 / 842; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1080)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 3 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Bậc đá rêu lên tầng trên', '2   Thác nước', '3   Hồ và đá bước qua hồ', '4   Ống trúc dẫn nước', '5   Bãi bia tập bắn, nới rộng', '6   Bốn bia rơm', '7   Giá cung và ống tên', '8   Khăn bịt mắt buộc trên trúc', '9   Cây cổ thụ lớn',
       '10  Gốc cổ thụ phía xa', '11  Đường lên Trúc Hương trấn', '12  Giàn phơi thuốc, giỏ rau', '13  Rừng trúc dày quanh mép', '14  Lối dốc phía đông (thêm)', '15  Suối nông, lội qua được (thêm)', '16  Rừng trúc thưa phía nam (thêm)', '17  Đường đá đông – tây']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 480, 730 + (i % 9) * 30), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 1012), 'Bãi bia có 2 đường lên (bậc đá và lối dốc) nên không bị quái dồn vào góc.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/moc/rung_truc_xanh/ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát lối đi (người rộng 0,9) ========================
A = np.array(chan) > 0; tu = nd.distance_transform_edt(~A) / 4; I = lambda x, z: (int((z - ZN) * 4), int((x - X0) * 4))
for ps, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25)]; print('lối', t, 'hẹp nhất', min(v))
l, _ = nd.label(tu > .45); g = l[I(0, 5)]; TAT = [q for v in MA.values() for q in v]; CONG = [(43, 3), (-43, 5), (-4, -37)]
print('đi được', round(float((l == g).sum()) / 16), 'đơn vị vuông; quái đứng vướng:', [q for q in TAT if l[I(*q)] != g or tu[I(*q)] < .8], '; gần cổng nhất', round(min(math.dist(q, c) for q in TAT for c in CONG), 1))
