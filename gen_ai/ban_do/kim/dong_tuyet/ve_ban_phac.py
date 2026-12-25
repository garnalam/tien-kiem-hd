"""Bản phác bố cục 3D - Kim 11, Đồng Tuyết Trắng (anh chọn bản 2, ngã ba giữa đồng). py -X utf8 gen_ai/ban_do/kim/dong_tuyet/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(11)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 10, 20, 74; X0, ZN = -54, -44; RX, RZ = 108, 86; NEN = (26, 24, 34)
W, H = RX * S + 40, RZ * S + 96
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def bau(x, z, a, b, c=None, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=13, c=(30, 28, 50), nen=(248, 248, 255)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    if nen: d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(60, 60, 90))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
TUYET, NGOAI, DUONG, DEN, DA = (226, 228, 244), (196, 200, 226), (178, 174, 200), (52, 50, 70), (112, 112, 134)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐỒNG TUYẾT TRẮNG (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Tuyết sáng: đi được khắp nơi.  Xám: vách đá và tường thành, không qua được.  Xanh lá: lối đi.  Đỏ: vùng sói.  Tím: vùng quỷ nhỏ.', fill=(200, 200, 210), font=F(14))
r(-54, -44, 54, 42, NGOAI); d.polygon([P(*p) for p in ((-54, -30), (54, -30), (54, 24), (49, 33), (30, 37), (6, 39), (6, 42), (-6, 42), (-6, 39), (-28, 37), (-48, 33), (-54, 26))], fill=TUYET)
# gò tuyết thoai thoải
for x, z, a, b in ((-34, -25, 13, 4.4), (33, -24, 14, 4.6), (22, 27, 11, 4), (44, 12, 7, 4), (-12, 9, 6, 2.6)): bau(x, z + .8, a, b, (198, 202, 228)); bau(x, z, a, b, (238, 239, 250))
# vùng quái
bau(-30, 16, 15, 11.5, (244, 214, 216), (214, 60, 50), 3); bau(29, 5, 17, 13, (224, 208, 244), (126, 70, 190), 3)
# đường lát liền một mạch
def duong(ps, w): d.line([P(*p) for p in ps], fill=DUONG, width=int(w * S), joint='curve'); [tron(*p, w * S / 2, DUONG) for p in ps[1:-1]]
NAM = [(0, -36), (.4, -20), (-1, -8), (-1.6, 6), (-1, 22), (0, 42)]; TAY = [(-1, -8), (-14, -7.4), (-28, -10), (-40, -15), (-54, -16)]
duong(NAM, 6.4); duong(TAY, 5.6)
def coc(ps, w):
    for a, b in zip(ps, ps[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, round(L / 7)); ux, uz = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for i in range(n):
            x, z = a[0] + ux * L * (i + .5) / n, a[1] + uz * L * (i + .5) / n
            for s in (-1, 1):
                q = (x - uz * s * w, z + ux * s * w)
                if q[1] > -29 and not (abs(q[0] + 1) < 3.6 and abs(q[1] + 8) < 3.4): tron(*q, 5, (120, 84, 58), DEN, 1)
coc(NAM, 4); coc(TAY, 3.6)
# tường thành, cổng hai tháp
r(-54, -34.6, 54, -30.6, (122, 124, 152), DEN, 3)
for i in range(-26, 27): r(i * 2 + .3, -35.2, i * 2 + 1.3, -34.4, (150, 152, 178))
for x in (-46, -30, -16, 16, 30, 46): r(x - 1.7, -35.4, x + 1.7, -29.6, (140, 142, 168), DEN, 2)
for x in (-38, -23, 23, 38): r(x - .9, -31, x + .9, -29.9, (52, 66, 132), (226, 180, 80), 2)
for s in (-1, 1): r(s * 7.2 - 2.8, -37, s * 7.2 + 2.8, -28.6, (222, 172, 74), DEN, 3); tron(s * 4.1, -29.6, 6, (255, 206, 96), DEN)
r(-4.4, -34.8, 4.4, -30.4, (98, 100, 126), DEN, 2); r(-3, -34.8, 3, -30.4, DUONG)
for x in range(-52, 53, 7): abs(x) > 9 and r(x - 2.6, -43 + (x % 3), x + 2.6, -38 + (x % 3), (150, 138, 158), (110, 100, 124), 2)
# vách đá phủ tuyết: hốc sói mở về phía đường, viền map
def vach(x, z, a, g=0):
    X, Y = P(x, z); w = a * S; h = 15; d.polygon([(X - w, Y + h), (X - w * .9, Y - h), (X + w * .9, Y - h), (X + w, Y + h)], fill=DA, outline=DEN); d.polygon([(X - w * .92, Y - 2), (X - w * .86, Y - h - 4), (X + w * .86, Y - h - 4), (X + w * .92, Y - 2)], fill=(248, 248, 254))
for v in ((-42, 4.6, 5), (-33, 2.6, 4), (-47.6, 12, 3.4), (-48.4, 20, 3.4), (-42, 27.4, 5), (-31, 30.6, 6), (-20, 29.4, 4), (-45, 34, 6), (-20, 37, 8), (14, 37, 7), (28, 35, 8), (42, 32, 7), (50.6, 22, 3.4), (51, 4, 3), (50.6, -10, 3.4), (49, -24, 5), (-49, -25, 5), (-51, 0, 3)): vach(*v)
# khe nứt
def nut(x, z, k, lat=1):
    for p in ([(-4, -1.6), (-1.4, -.4), (1, .5), (4.2, 1.8)], [(-1.4, -.4), (-2, -2.4), (-3, -3.4)], [(1, .5), (.6, 2.6), (-.4, 3.8)], [(2.4, 1), (3.8, -.6), (5, -1)]):
        q = [P(x + a * k * lat, z + b * k) for a, b in p]; d.line(q, fill=(166, 110, 230), width=9, joint='curve'); d.line(q, fill=(44, 26, 74), width=5, joint='curve')
nut(22, 2, 1.05); nut(37, 6.6, .95, -1); nut(27, 13, .85, -1)
# bạch dương, bụi, cỏ
def bach(x, z):
    X, Y = P(x, z)
    for a, b in ((-13, -9), (-5, -16), (9, -14), (14, -3), (-12, 7), (8, 10)): d.line([X, Y, X + a, Y + b], fill=(140, 120, 124), width=3)
    d.ellipse([X - 5, Y - 5, X + 5, Y + 5], fill=(252, 252, 252), outline=DEN, width=2)
for q in ((26, -17), (31, -14.6), (-45, -5), (-37, -3.6), (-24, -1), (47, -3), (12, 21), (43, 20)): bach(*q)
for _ in range(60):
    x, z = R.uniform(-50, 50), R.uniform(-27, 33)
    if abs(x) > 7 and abs(z + 11) > 6: X, Y = P(x, z); [d.line([X, Y, X + a, Y - 7], fill=(196, 152, 84), width=2) for a in (-4, 0, 4)]
G = (40, 176, 84)
for v in ([(0, -34), (.4, -20), (-1, -8), (-1.6, 6), (-1, 22), (0, 41)], [(-1, -8), (-14, -7.4), (-28, -10), (-40, -15), (-53, -16)], [(-1.4, 10), (-18, 14), (-30, 16)], [(-1.4, 4), (13, 5), (17, -3), (28, -5.4), (42, -1), (43.6, 9), (37, 14), (28, 18.6), (18, 15), (13, 5)], [(28, -5.4), (20, -14), (19, -20)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
for x, z in ((-34, 12), (-26, 11), (-37, 19), (-29, 21), (-22, 18)): tron(x, z, 8, (240, 246, 252), (190, 40, 36), 4)
for x, z in ((18, 6), (29, -2.4), (33, 11.6), (22, 12), (41, 11)): tron(x, z, 8, (92, 60, 140), (240, 220, 255), 3)
for x, z in ((13, -21), (-14, 26), (40, -16)): tron(x, z, 6, (255, 255, 255), (120, 120, 150), 2)
tron(6.4, -23, 9, (110, 225, 255), (10, 50, 110), 3); tron(-6.4, 33, 9, (255, 255, 255), (40, 70, 160), 3); tron(6, 33, 9, (255, 255, 255), (40, 70, 160), 3)
chu(14.4, -23.8, 'Người Bẫy Sói'); chu(-14.6, 32.2, 'Hai Lính\nThiên Cương'); chu(-30, 6.4, 'BÃI SÓI: 5 con', 14, (170, 30, 30)); chu(30, -8.4, 'BÃI KHE NỨT: 5 quỷ nhỏ', 14, (90, 40, 150))
chu(0, -42.4, 'Đài Tuyển Người'); chu(-46, -20.4, 'đi Tuyết Lĩnh (khóa)', 12); chu(12.4, 38.6, 'đi Doanh Trại (khóa)', 12)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 42)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 62, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, H - 19), 'Chấm viền đỏ: sói tuyết.  Chấm tím: quỷ nhỏ.  Chấm trắng nhỏ: thỏ tuyết.  Xanh nhạt: người vẽ mới.  Trắng viền xanh: dùng lại hình cũ.', fill=(150, 230, 250), font=F(14))
DS = [(1, -7.2, -33, 200, 34), (2, -26, -33, 70, 42), (3, .4, -15, 214, 92), (4, -20, -8, 95, 121), (5, -3.6, 26, 197, 250), (6, 2.7, 13, 222, 171), (7, -33, 17, 60, 236), (8, -45, 28, 40, 192), (9, 24, 4.4, 318, 176), (10, 33, -17, 337, 100), (11, 36, -25, 372, 66), (12, 28, 33, 372, 262)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/kim/y_tuong/dong_tuyet_trang_chot_moi.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1010)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Cổng thành hai tháp mái vàng, đi qua được', '2  Tường thành, cờ xanh bay, đèn vàng', '3  Đường đá nửa vùi tuyết, rộng 6,4', '4  Đường tây đi Tuyết Lĩnh', '5  Đường nam đi Doanh Trại', '6  Cọc gỗ đội tuyết hai bên đường',
       '7  Bãi sói: hốc tuyết, miệng mở ra đường', '8  Vách đá phủ tuyết', '9  Ba khe nứt sâu, sáng tím, quỷ nhỏ trồi lên', '10 Bạch dương trụi lá', '11 Gò tuyết thoai thoải', '12 Vách đá thấp làm mép map']
for i, t in enumerate(CHU): d3.text((X2 + (i // 6) * 480, 732 + (i % 6) * 32), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 940), 'Đổi so với ảnh chốt: hốc sói rộng thêm và mở miệng ra đường; ba khe nứt giãn xa nhau để có chỗ đánh; cây dời khỏi lối đi.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/kim/dong_tuyet/ban_phac_bo_cuc.png'); print(o.size)
