"""Bản phác bố cục 3D - Hắc Vực 01, Cổng Đổ (anh chọn bản 2, hai tầng). py -X utf8 gen_ai/ban_do/hac_vuc/cong_do/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 72
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (26, 24, 34)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(34, 26, 44)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
DAT, NEN_CAO, DUONG, VIEN, GACH, GACHS, DEN, NGOI, GO, XUONG, TIM, DO = (166, 150, 172), (138, 130, 152), (112, 106, 128), (204, 196, 210), (66, 58, 80), (92, 84, 108), (46, 40, 56), (62, 60, 74), (112, 70, 58), (236, 226, 204), (196, 124, 246), (172, 44, 58)

d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHẾ THÀNH: CỔNG ĐỔ (nhìn từ trên, 88 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Tím nhạt: sân đất.  Xám: đá lát.  Tối: tường, đá đen, không qua được.  Đường xanh: lối đi.  Tam giác đỏ: quỷ nhỏ.', fill=(200, 200, 210), font=F(14))
r(-44, -38, 44, 34, DAT)
# ---- sau tường: mái nhà đổ trong sương, chỉ để nhìn
r(-44, -38, 44, -30, (122, 108, 142))
for x, z, a in ((-37, -35, 6), (-27, -34.4, 5), (-15, -35.4, 5.6), (14.6, -35.2, 6), (28, -34.4, 5), (38, -35.4, 5)): dg([(x - a, z + 1.6), (x - a * .7, z - 1.6), (x + a * .5, z - 1.6), (x + a * .8, z + 1.6)], (98, 88, 116), (82, 72, 100), 2)
# ---- tầng trên lát đá
r(-44, -30, 44, -9.6, NEN_CAO)
for j in range(17):
    z = -28.6 + j * 1.18; d.line([P(-44, z), P(44, z)], fill=(124, 116, 138), width=1)
    for i in range(32): x = -44 + i * 2.8 + (j % 2) * 1.4; d.line([P(x, z), P(x, z + 1.18)], fill=(124, 116, 138), width=1)
# tường thành, trụ, hai chỗ vỡ
for a, b in ((-44, -33.6), (-22.4, 22.4), (33.6, 44)):
    r(a, -30, b, -25.6, GACH, DEN, 3); r(a, -30, b, -28.8, GACHS); r(a, -26.8, b, -25.6, GACHS)
    n = int((b - a) / 2.2); [r(a + .4 + i * 2.2, -26.6, a + 1.6 + i * 2.2, -25.8, (126, 118, 142)) for i in range(n)]
for x in (-36, -20, -13, 13, 20, 36): r(x - 1, -30.2, x + 1, -25, GACHS, DEN, 2)
import random; R = random.Random(4)
for c in (-28, 28):
    dg([(c - 5.6, -30), (c + 5.6, -30), (c + 6.4, -23.4), (c + 2, -21), (c - 4, -21.4), (c - 6.6, -24)], (104, 96, 118), None)
    for i in range(46): x, z = c + R.uniform(-5.6, 5.2), R.uniform(-29.6, -21.8); s = R.uniform(.7, 1.6); r(x, z, x + s, z + s * .7, R.choice(((138, 130, 150), (118, 110, 132), (88, 80, 102))), DEN, 1)
# cổng thành: nửa mái còn, nửa mái sập
r(-9.4, -31, 9.4, -24.6, GACHS, DEN, 3)
r(-4.2, -31, 4.2, -9.6, DUONG); r(-4.7, -24.6, -4.2, -9.6, VIEN); r(4.2, -24.6, 4.7, -9.6, VIEN)
dg([(-11, -31.6), (.6, -31.6), (.6, -24), (-11, -24)], NGOI, DEN, 3); [d.line([P(-10.4 + i * 1.1, -31.4), P(-10.4 + i * 1.1, -24.2)], fill=(84, 82, 98), width=2) for i in range(10)]; d.line([P(-11, -27.8), P(.6, -27.8)], fill=(120, 118, 134), width=4)
for a, b, c, e in ((1, -30.6, 10.4, -28.4), (1.4, -27.6, 9.6, -31), (2, -25, 10.6, -26.6), (4, -31.4, 6.6, -24.4), (7.4, -31, 8.6, -24.8), (1.2, -29, 7.8, -25.4)): d.line([P(a, b), P(c, e)], fill=GO, width=6)
dg([(5.6, -24.4), (10.4, -24.8), (11, -21.8), (6.4, -21.4)], (134, 92, 62), DEN, 3); [tron(6.8 + i * 1.1, -23.1 - i * .06, 3, (222, 176, 84), DEN, 1) for i in range(4)]
# ---- tường kè, bậc thang
r(-44, -9.6, 44, -6.6, GACH, DEN, 3); r(-44, -10.2, 44, -9.4, VIEN)
for j in range(3):
    for i in range(40): x = -44 + i * 2.2 + (j % 2) * 1.1; d.line([P(x, -9.2 + j * .85), P(x, -8.4 + j * .85)], fill=GACHS, width=1)
    d.line([P(-44, -8.4 + j * .85), P(44, -8.4 + j * .85)], fill=GACHS, width=1)
r(-7.4, -10.2, 7.4, .2, GACHS, DEN, 3); r(-6.2, -9.8, 6.2, 0, (156, 148, 168)); [d.line([P(-6.2, -9.2 + i * .82), P(6.2, -9.2 + i * .82)], fill=(104, 96, 118), width=2) for i in range(12)]
for x in (-6.8, 6.8): [r(x - .8, z - .8, x + .8, z + .8, VIEN, DEN, 2) for z in (-9.8, 0)]
# ---- tầng dưới: đường nam + đường tây lát liền một mạch
def lat(x0, z0, x1, z1, doc):
    r(x0, z0, x1, z1, DUONG); k = (98, 92, 114)
    if doc:
        for j in range(int((z1 - z0) / 1.2) + 1): z = z0 + j * 1.2; d.line([P(x0, z), P(x1, z)], fill=k, width=1); [d.line([P(x0 + i * 2.1 + (j % 2) * 1.05, z), P(x0 + i * 2.1 + (j % 2) * 1.05, min(z + 1.2, z1))], fill=k, width=1) for i in range(1, 4)]
    else:
        for j in range(int((z1 - z0) / 1.2) + 1): z = z0 + j * 1.2; d.line([P(x0, z), P(x1, z)], fill=k, width=1); [d.line([P(x0 + i * 2.1 + (j % 2) * 1.05, z), P(x0 + i * 2.1 + (j % 2) * 1.05, min(z + 1.2, z1))], fill=k, width=1) for i in range(int((x1 - x0) / 2.1))]
lat(-44, 6, -4.2, 12, False); lat(-4.2, .4, 4.2, 34, True)
r(-44, 5.5, -4.7, 6, VIEN); r(-44, 12, -4.7, 12.5, VIEN); r(-4.7, .4, -4.2, 6, VIEN); r(-4.7, 12, -4.2, 34, VIEN); r(4.2, .4, 4.7, 34, VIEN)
# đá đen bịt mép đông, hai góc nam, mép tây dưới
for ps in ([(44, -6.4), (41.6, -5), (40.4, 0), (41.4, 6), (39.8, 12), (41, 19), (38.6, 26), (31, 29.6), (22, 31), (13, 32.6), (8, 34), (44, 34)], [(-44, 15), (-42, 17), (-41.4, 23), (-38, 27.6), (-29, 30), (-19, 31.4), (-11, 33), (-8, 34), (-44, 34)], [(-44, -6.4), (-42, -5.4), (-41.6, -1), (-42.6, 3), (-44, 3.6)]): dg(ps, DEN, (28, 24, 36), 3)
# xương sườn quỷ nửa chìm
for i in range(5):
    x, z = -34 + i * 3, 20.4 + i * .4; a = 58 - i * 7; X, Y = P(x, z); d.arc([X, Y - a, X + a, Y + a * .7], 170, 290, fill=(120, 104, 112), width=11); d.arc([X, Y - a, X + a, Y + a * .7], 171, 289, fill=XUONG, width=7)
# tháp gác đổ
for i in range(44): x, z = 22 + R.uniform(-7, 7.6), 9.4 + R.uniform(-4.6, 4.6); s = R.uniform(.9, 2.2); r(x, z, x + s, z + s * .7, R.choice(((138, 130, 150), (118, 110, 132), (90, 82, 104))), DEN, 1)
dg([(16.4, 7), (20.4, 1.6), (25.4, 4), (21.6, 9.6)], NGOI, DEN, 3); [d.line([P(16.9 + i * 1.1, 6.3 - i * 1.35), P(22 + i * .9, 8.9 - i * 1.2)], fill=(84, 82, 98), width=2) for i in range(4)]
for a, b, c, e in ((21, 9.6, 29.4, 5), (23.4, 4.4, 28.4, 11.6), (20, 11.6, 27.6, 12.8)): d.line([P(a, b), P(c, e)], fill=GO, width=7)
# trạm gác, giá thương
r(-25.4, -18.4, -17.4, -13.6, NGOI, DEN, 3); d.line([P(-25.4, -16), P(-17.4, -16)], fill=(120, 118, 134), width=3); r(-30.4, -16.6, -27, -15.4, GO, DEN, 2); [d.line([P(-29.8 + i * .9, -17.4), P(-29.8 + i * .9, -14.6)], fill=(226, 228, 238), width=3) for i in range(4)]
# giỏ lửa tím, cờ Ma Cung
for x in (-10.4, 10.4): tron(x, -12.8, 30, (164, 136, 192)); tron(x, -12.8, 15, DEN, GO, 3); tron(x, -12.8, 8, TIM, (240, 210, 255), 2)
for x in (-15.2, 15.2): r(x - .7, -14.4, x + .7, -11.6, (28, 24, 32), DO, 3)
# cây chết, cỏ khô, cọc mốc đá
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-17, -9), (-9, -19), (6, -20), (17, -11), (-15, 8), (15, 9), (2, 18)): d.line([X, Y, X + a, Y + b], fill=(54, 40, 46), width=4)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(54, 40, 46))
for x, z in ((-38, -3), (37.4, -2.6), (35.4, 22.6), (-15.4, 26.6)): cay(x, z)
for x, z in ((-41, -20), (-37.6, -12), (41, -20.6), (36.4, -12), (-31, -4.6), (-14, -4.8), (13, -4.6), (30, -4.4), (-22, 17), (-37, 16), (-10.6, 21), (12, 26.6), (18, 17.6), (36, 14), (27, 26.4), (-26, 27.2), (9, 5.4)): X, Y = P(x, z); [d.line([X + k * 4, Y + 5, X + k * 6, Y - 9 - (k % 2) * 3], fill=(222, 212, 206), width=2) for k in range(-2, 3)]
for x in (-6.4, 6.4): [r(x - .6, z - .6, x + .6, z + .6, (226, 220, 226), DEN, 2) for z in (19, 25, 31)]
for x in (-40, -32): r(x - .5, 13.4, x + .5, 14.4, (226, 220, 226), DEN, 2)
tron(-41.4, 4.2, 8, (255, 214, 140), GO, 3)
# quạ
for x, z in ((-34.6, -27.8), (-32.6, -26.6), (22.6, 6.6), (25, 8), (20, 4.4)): X, Y = P(x, z); d.polygon([(X - 8, Y + 3), (X, Y - 6), (X + 8, Y + 3), (X, Y + 1)], fill=(16, 14, 22), outline=(210, 200, 220))
# lối đi
G = (50, 190, 96)
for v in ([(-43, 9), (0, 9), (0, 33)], [(0, 9), (0, -27)], [(0, -14.6), (-14, -20.2), (-27, -20), (-39, -17)], [(0, -14.6), (14, -18), (27, -18), (39, -16)], [(0, 22), (14, 22), (31, 19.6), (35.6, 14), (35.6, 4), (24, -3), (8, 3), (0, 4)], [(0, 24), (-14, 23), (-22, 24.6), (-37, 24), (-37.6, 14)], [(-8, 9), (-12, 2), (-32, 0), (-38, 4), (-38, 9)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(-32.4, -20.6), (23.6, -19.8), (13, -21), (-6.6, -15.6)]; LINH = [(6.6, -15.6), (-34, -13)]; QUY = [(17, 28), (29.4, 23.4), (12.6, 17.4), (-16.6, 20.6), (-27, 25.6)]
for x, z in MOI: tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
d.line([P(-39, -12.6), P(-17.4, -12.6)], fill=(255, 255, 255), width=2)
for x, z in QUY: X, Y = P(x, z); d.polygon([(X - 11, Y + 8), (X + 11, Y + 8), (X, Y - 11)], fill=(214, 40, 50), outline=(255, 230, 230))
L = (244, 236, 250)
chu(0, -37, 'vào Phố Ma (tạm khóa)', 12, L); chu(-37.2, 9.8, 'sang Trại Bệnh\n(tạm khóa)', 11, L); chu(0, 28.6, 'xuống\nVô Đáy Uyên\n(tạm khóa)', 11, L)
chu(35, -19.4, 'TẦNG TRÊN\ncao 4,6', 13, L); chu(-19, 2.4, 'TẦNG DƯỚI: sân đất để trống, chỗ đánh quái', 12); chu(-37.4, -21.8, 'Lão Xếp\nGạch', 11, L); chu(23.6, -18.8, 'Kẻ Mới Tới', 11, L); chu(13.4, -20, 'Cô Lấy Thuốc', 11, L)
NEN = (26, 24, 34); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 34)[1] + 1, W, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (4 hình).  Chấm trắng: thêm lính cùng hình, một người đi tuần theo vạch trắng.  Tam giác đỏ: quỷ nhỏ, game đã có hình.', fill=(150, 230, 250), font=F(13))
DS = [(1, -5, -29.4, 200, 40), (2, 9.8, -22.6, 249, 98), (3, -28, -28.6, 72, 80), (4, 28, -28.6, 352, 84), (5, -21.4, -14.8, 100, 100), (6, -10.4, -10.9, 165, 126), (7, 15.2, -10.6, 306, 104), (8, 0, -5, 211, 158), (9, -26, -8, 118, 154), (10, 0, 16, 212, 240), (11, -26, 9, 60, 199),
      (12, -27.6, 22.6, 66, 224), (13, 25.6, 9.6, 342, 192), (14, -38, -3, 27, 162), (15, 35.4, 22.6, 392, 224), (16, -37, -35.4, 32, 42), (17, 6.4, 25, None, None), (18, -41.4, 4.2, None, None)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/cong_do_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1036)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lầu cổng, nửa mái còn, nửa mái sập', '2  Cánh cửa đinh đồng bị húc văng ra', '3  Tường vỡ phía tây, Lão Xếp Gạch', '4  Tường vỡ phía đông, Kẻ Mới Tới', '5  Trạm gác, giá thương', '6  Hai giỏ lửa tím', '7  Hai cờ Ma Cung đen viền đỏ', '8  Bậc thang rộng nối hai tầng', '9  Tường kè gạch đen tím',
       '10 Đường nam, lát liền tới cổng', '11 Đường tây, nối liền đường nam', '12 Xương sườn quỷ nửa chìm trong đất', '13 Tháp gác đổ', '14 Cây chết trụi lá', '15 Cây chết, thay cây thông trong ảnh', '16 Mái nhà đổ trong sương, chỉ để nhìn', '17 Cọc mốc đá hai bên đường nam (em thêm)', '18 Đèn giấy đầu đường Trại Bệnh (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 470, 732 + (i % 9) * 32), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hac_vuc/cong_do/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(LINH), 'nguoi', len(QUY), 'quy')
