"""Bản phác bố cục 3D - Hắc Vực 04, Ma Cung: Tiền Điện (anh chọn bản 1, một sân rộng). py -X utf8 gen_ai/ban_do/hac_vuc/tien_dien/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(5)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -42, -42; RX, RZ = 84, 80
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
DAT, CAO, SAN, SANN, VIEN, GACH, GACHS, DEN, NGOI, XUONG, TIM, DO = (166, 150, 172), (150, 142, 162), (140, 130, 154), (126, 116, 140), (204, 196, 210), (66, 58, 80), (92, 84, 108), (46, 40, 56), (62, 60, 74), (236, 226, 204), (196, 124, 246), (172, 44, 58)
L = (244, 236, 250); NAU = (120, 84, 62); DONG = (196, 150, 84)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – MA CUNG: TIỀN ĐIỆN (nhìn từ trên, 84 × 80 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Ba độ cao: sân dưới 0, sân chính 2,6, thềm điện 7,4.  Tối: tường, vách, nhà, không qua được.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-42, -42, 42, 38, DAT)
def lat(x0, z0, x1, z1, c, k, b=2.):
    r(x0, z0, x1, z1, c); j = 0; z = z0
    while z < z1:
        d.line([P(x0, z), P(x1, z)], fill=k, width=1); x = x0 + (j % 2) * b / 2
        while x < x1: d.line([P(x, z), P(x, min(z + b, z1))], fill=k, width=1); x += b
        z += b; j += 1
# vách núi
r(-42, -42, 42, -36, (54, 48, 66))
for i in range(60): x = -42 + i * 1.42; h = R.uniform(-39.5, -34.6); dg([(x, -42), (x + 1.7, -42), (x + 1.5, h), (x + .1, h + .6)], R.choice(((72, 64, 88), (62, 55, 77), (84, 75, 101))), DEN, 1)
# sân chính, thềm điện, sân dưới
lat(-34, -26, 34, 15, SAN, (128, 118, 142)); lat(-29, -34, 29, -25, CAO, (136, 128, 148)); r(-29, -25.8, 29, -24.6, GACH, DEN, 2); r(-29, -26.8, 29, -25.8, VIEN, DEN, 1)
lat(-26, 17, 26, 38, SANN, (114, 104, 128)); r(-42, 15.8, 42, 17.2, GACH, DEN, 2); r(-42, 14.8, 42, 15.8, VIEN, DEN, 1)
for x in [v for v in range(-40, 41, 4) if abs(v) > 10]: r(x - .5, 14.6, x + .5, 16, (176, 166, 186), DEN, 2)
for x in [v for v in range(-28, 29, 4) if abs(v) > 11]: r(x - .5, -27, x + .5, -25.6, (176, 166, 186), DEN, 2)
def bac(x0, z0, x1, z1, n): r(x0 - 1.4, z0, x1 + 1.4, z1, GACHS, DEN, 3); r(x0, z0, x1, z1, (170, 160, 180)); [d.line([P(x0, z0 + (z1 - z0) * i / n), P(x1, z0 + (z1 - z0) * i / n)], fill=(104, 96, 118), width=2) for i in range(1, n)]
bac(-9, -26.8, 9, -17.6, 15); bac(-8.5, 14.8, 8.5, 20.6, 8)
# điện
r(-20, -36.6, 20, -31.2, (104, 34, 44), DEN, 3)
for x0, x1, z0, z1 in ((-25, -12, -40, -33.4), (12, 25, -40, -33.4), (-14.5, 14.5, -41.4, -32.4)):
    r(x0, z0, x1, z1, (150, 40, 54), DEN, 3); x = x0 + .6
    while x < x1 - .3: d.line([P(x, z0 + .2), P(x, z1 - .2)], fill=(116, 28, 42), width=2); x += .95
for x in (-23, -18, -13.4, -7, 7, 13.4, 18, 23): tron(x, -31.4, 9, (190, 52, 60), DEN, 3)
r(-3.6, -32.4, 3.6, -31.3, DONG, DEN, 2); d.line([P(0, -32.4), P(0, -31.3)], fill=DEN, width=3)
for x in (-25, 25, -14.5, 14.5): X, Y = P(x, -33); d.arc([X - 16, Y - 16, X + 16, Y + 16], 20 if x > 0 else 90, 90 if x > 0 else 160, fill=XUONG, width=6)
for x in (-10, 10): tron(x, -30.6, 7, TIM, DEN, 2)
# hai nhà phụ
for s in (-1, 1):
    x0, x1 = sorted((s * 42, s * 34.6)); r(x0, -19, x1, 1, NGOI, DEN, 3)
    for i in range(20): z = -18.5 + i; d.line([P(x0 + .3, z), P(x1 - .3, z)], fill=(84, 82, 98), width=2)
    xe = s * 34.4; r(min(xe, xe - s * .9), -18, max(xe, xe - s * .9), 0, (112, 40, 48), DEN, 1); [r(min(xe, xe - s * .9), z, max(xe, xe - s * .9), z + 2.4, (250, 206, 120), DEN, 1) for z in (-16, -11.6, -7.2, -2.8)]
# chậu lửa, giá lưỡi hái, cờ
LUA = [(s * x, z) for s in (-1, 1) for x, z in ((18, -12.6), (19.4, -2.6), (20.8, 7.4))]; GIA = [(s * x, z) for s in (-1, 1) for x, z in ((24.6, -11), (26, -1), (27.4, 9))]
for x, z in LUA: tron(x, z, 23, (176, 146, 204)); tron(x, z, 10, TIM, DONG, 4)
for x, z in GIA:
    r(x - 1.5, z - .8, x + 1.5, z + .8, NAU, DEN, 2); X, Y = P(x, z); d.arc([X - 24, Y - 24, X + 24, Y + 20], 200, 330, fill=XUONG, width=6)
for x in (-24, -17, 17, 24): r(x - .7, -24.4, x + .7, -21.8, (28, 24, 32), DO, 3)
# bậc kín, bình phong, bụi gai
r(-37.6, 17.2, -31.4, 22.6, (30, 26, 38), DEN, 3); [r(-36.6, 17.6 + i * .95, -32.4, 18.2 + i * .95, (120 - i * 16, 112 - i * 16, 132 - i * 16)) for i in range(5)][:0]
for i in range(5): z = 21.6 - i * .95; r(-36.6, z, -32.4, z + .6, (126 - i * 18, 118 - i * 18, 138 - i * 18))
r(-29.6, 18.6, -28.2, 25.4, VIEN, DEN, 3)
# góc đá, cây, xương, cỏ
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-17, -9), (-9, -19), (6, -20), (17, -11), (-15, 8), (15, 9), (2, 18)): d.line([X, Y, X + a, Y + b], fill=(54, 40, 46), width=4)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(54, 40, 46))
for ps in ([(-42, 28), (-38, 30), (-34, 34), (-31, 38), (-42, 38)], [(42, 27), (38, 29), (34, 34), (30, 38), (42, 38)], [(42, 4), (38.6, 5), (37.6, 9), (39, 13), (42, 14.6)], [(-42, 5), (-39, 6), (-38.4, 10), (-42, 13)]): dg(ps, (84, 76, 98), DEN, 3)
for x, z in ((-36, -29), (36, -29), (-37.6, 11.4), (-39, 26.4)): cay(x, z)
for i in range(4): X, Y = P(28.6 + i * 2.5, 24 + i * .7); a = 44 - i * 6; d.arc([X, Y - a, X + a, Y + a * .7], 170, 290, fill=XUONG, width=7)
for x, z in ((-32, -23), (32, -23), (-36, 4), (36, 7), (-27, 34), (28, 33), (36, 20), (-33, 24.4), (-38.8, 22), (31, -28), (-31, -28)): X_, Y_ = P(x, z); [d.line([X_ + k * 4, Y_ + 5, X_ + k * 6, Y_ - 9 - (k % 2) * 3], fill=(222, 212, 206), width=2) for k in range(-2, 3)]
# cửa vào từ Tế Đàn
for s in (-1, 1): r(min(s * 5.4, s * 26), 35.6, max(s * 5.4, s * 26), 38, GACH, DEN, 3); tron(s * 4.8, 36, 10, (190, 52, 60), DEN, 3)
r(-4, 36, 4, 36.7, (112, 40, 48), DEN, 2)
# lối đi
G = (50, 190, 96)
for v in ([(0, 37.4), (0, -30.6)], [(0, 12), (-14, 12), (-14, -14.6), (14, -14.6), (14, 12), (0, 12)], [(-14, 3), (-31, 3), (-31, -20), (-13, -20), (-13, -15)], [(14, 3), (31, 3), (31, -20), (13, -20), (13, -15)], [(0, -29), (-27, -29)], [(0, -29), (27, -29)], [(0, 27), (-26, 27), (-31, 27), (-34.5, 23)], [(0, 27), (24, 27)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(22, -15.4), (-15.6, 5)]; LINH = [(-5.6, -29.8), (5.6, -29.8)]
for x, z in MOI: tron(x, z, 9, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(22.4, -18.4, 'Kẻ Cầm Lưỡi Hái', 12); chu(-7.1, 5.8, 'Người Châm Lửa\n(đi từ chậu này sang chậu kia)', 12); chu(0, -28.6, 'hai lính gác', 12); chu(0, -2, 'SÂN TRỐNG, đủ chỗ đánh trùm', 13)
chu(0, -39.4, 'vào Ngai Ma Vương (cửa đóng, tạm khóa)', 12, L); chu(0, 31.4, 'về Tế Đàn (mở)', 12, L); chu(-32.8, 28.2, 'bậc kín, Hầm Ngục\n(tạm khóa)', 11)
NEN = (26, 24, 34); d.rectangle([P(42, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 38)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, OX - 1, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (2 hình).  Chấm trắng: lính Ma Cung, dùng lại hình cũ.  Đợt này chưa có quái, sân chừa sẵn chỗ đánh trùm.', fill=(150, 230, 250), font=F(13))
DS = [(1, 0, 5, 210, 150), (2, 7, -22, 238, 100), (3, 0, -36, 212, 68), (4, 15, -36, 296, 38), (5, -18, -12.6, 125, 116), (6, -24.6, -11, 98, 120), (7, 17, -23, 280, 74), (8, -38, -9, 28, 122), (9, 6.5, 18, 236, 250), (10, 18, 15.4, 330, 238), (11, -36, 19.6, 38, 250), (12, 34, 27, 380, 258), (13, 30, -38.6, 385, 14), (14, -37.6, 11.4, 22, 196), (15, 13, 27, 210, 276)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/tien_dien_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Sân chính lát đá liền một mạch', '2  Bậc rộng lên điện, cao thêm 4,8', '3  Cửa đồng, trên chỉ có cặp sừng', '4  Mái đỏ sẫm ba khối, đầu đao xương', '5  Sáu chậu lửa tím ba chân', '6  Sáu giá lưỡi hái xương quỷ', '7  Bốn cờ đen viền đỏ, để trơn', '8  Hai nhà phụ cho cận vệ, đèn vàng',
       '9  Bậc nam, cao 2,6', '10 Tường kè chạm sóng, lan can đá', '11 Bậc kín: không đèn, có tường chắn', '12 Xương quỷ góc đông nam', '13 Vách núi đen ôm sau điện', '14 Cây chết, cỏ khô, chỉ ở mép', '15 Sân dưới, ngay sau cổng Ma Cung']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 736 + (i % 8) * 34), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hac_vuc/tien_dien/ban_phac_bo_cuc.png'); print(o.size)
