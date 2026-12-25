"""Bản phác bố cục 3D - Hắc Vực 03, Tế Đàn (anh chọn bản 1, đàn tròn một bậc). py -X utf8 gen_ai/ban_do/hac_vuc/te_dan/ve_ban_phac.py"""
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
DAT, CAO, DUONG, SAN, VIEN, GACH, GACHS, DEN, NGOI, XUONG, TIM, DO = (166, 150, 172), (138, 130, 152), (112, 106, 128), (138, 128, 152), (204, 196, 210), (66, 58, 80), (92, 84, 108), (46, 40, 56), (62, 60, 74), (236, 226, 204), (196, 124, 246), (172, 44, 58)
L = (244, 236, 250); CX, CZ, RD, RC = 0, 2, 21, 15.4
MAU = [('KIM', (250, 240, 196), 1), ('MỘC', (120, 220, 100), 0), ('THỦY', (104, 146, 246), 1), ('HỎA', (222, 70, 66), 1), ('THỔ', (244, 172, 76), 0)]
Q = [(CX + RC * math.sin(2 * math.pi * i / 5), CZ - RC * math.cos(2 * math.pi * i / 5)) for i in range(5)]
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHẾ THÀNH: TẾ ĐÀN (nhìn từ trên, 84 × 80 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Tím nhạt: đất tro, đi được.  Xám: đá lát.  Tối: tường, gạch đổ, không qua được.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-42, -42, 42, 38, DAT)
# nền cổng Ma Cung, tường đổ hai bên
r(-42, -42, 42, -31, GACH); r(-19, -42, 19, -30, CAO, DEN, 3)
for x0, x1 in ((-42, -19), (19, 42)):
    for j in range(3): d.line([P(x0, -33.4 + j), P(x1, -33.4 + j)], fill=GACHS, width=1)
    for _ in range(26): x, z = R.uniform(x0 + .4, x1 - 2), R.uniform(-32, -28.6); s = R.uniform(.8, 1.9); r(x, z, x + s, z + s * .7, R.choice(((138, 130, 150), (118, 110, 132), (88, 80, 102))), DEN, 1)
# đường nam, bậc nam
r(-4.7, 26, 4.7, 38, VIEN); r(-4.2, 26, 4.2, 38, DUONG)
for j in range(10): z = 26 + j * 1.2; d.line([P(-4.2, z), P(4.2, z)], fill=(98, 92, 114), width=1); [d.line([P(x + (j % 2) * 1.05, z), P(x + (j % 2) * 1.05, z + 1.2)], fill=(98, 92, 114), width=1) for x in (-3.2, -1.1, 1, 3)]
# đàn tròn
X, Y = P(CX, CZ); a = RD * S; d.ellipse([X - a - 9, Y - a - 9, X + a + 9, Y + a + 9], fill=GACH, outline=DEN, width=3); d.ellipse([X - a, Y - a, X + a, Y + a], fill=VIEN); a -= 12; d.ellipse([X - a, Y - a, X + a, Y + a], fill=SAN)
for k in range(-19, 20, 2):
    h = math.sqrt(max(0, 20 ** 2 - k * k)); d.line([P(CX - h, CZ + k), P(CX + h, CZ + k)], fill=(126, 116, 140), width=1)
a = 17.6 * S; d.ellipse([X - a, Y - a, X + a, Y + a], outline=(166, 156, 178), width=3)
for i in range(5): d.line([P(*Q[i]), P(*Q[(i + 2) % 5])], fill=(240, 226, 226), width=6)
# trụ lan can
for g in range(0, 360, 15):
    if min(abs(g - t) for t in (0, 180, 360)) < 22: continue
    x, z = CX + RD * math.sin(math.radians(g)), CZ - RD * math.cos(math.radians(g)); r(x - .55, z - .55, x + .55, z + .55, (176, 166, 186), DEN, 2)
def bac(x0, z0, x1, z1, n): r(x0 - 1.2, z0, x1 + 1.2, z1, GACHS, DEN, 3); r(x0, z0, x1, z1, (170, 160, 180)); [d.line([P(x0, z0 + (z1 - z0) * i / n), P(x1, z0 + (z1 - z0) * i / n)], fill=(104, 96, 118), width=2) for i in range(1, n)]
bac(-6, 21.6, 6, 26, 5); bac(-9, -30.6, 9, -17.4, 15)
# cổng Ma Cung
r(-15, -38, 15, -33.6, NGOI, DEN, 3); [d.line([P(-14.4 + i * 1.1, -37.8), P(-14.4 + i * 1.1, -33.8)], fill=(84, 82, 98), width=2) for i in range(27)]; r(-13, -33.6, 13, -32.2, (112, 40, 48), DEN, 2); r(-3, -33.6, 3, -32.2, (60, 22, 30), DEN, 2)
# cột
for (x, z), (t, c, nut) in zip(Q, MAU):
    tron(x, z, 29, (178, 168, 182), DEN, 3); tron(x, z, 19, c, DEN, 2); tron(x, z, 13, (214, 204, 206))
    if nut: X_, Y_ = P(x, z); d.line([X_ - 9, Y_ - 12, X_ - 2, Y_ - 3, X_ - 6, Y_ + 3, X_ + 6, Y_ + 13], fill=DEN, width=3)
# đèn, cờ
for x, z in ((-8.8, 24.6), (8.8, 24.6), (-11.8, -18.4), (11.8, -18.4), (-11, -31.4), (11, -31.4), (-18, -13.6), (18, -13.6)): tron(x, z, 23, (170, 142, 196)); tron(x, z, 9, TIM, DEN, 3)
for x, z in ((-13, 29.4), (13, 29.4), (-28, 4), (28, 4), (-16.4, -26.4), (16.4, -26.4)): r(x - .7, z - 1.4, x + .7, z + 1.4, (28, 24, 32), DO, 3)
# xương, cây, cỏ, đá
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-17, -9), (-9, -19), (6, -20), (17, -11), (-15, 8), (15, 9), (2, 18)): d.line([X, Y, X + a, Y + b], fill=(54, 40, 46), width=4)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(54, 40, 46))
for x, z in ((-33, -20), (-24.6, -24), (34, -16), (-35, 10), (-30, 25), (33, -25)): cay(x, z)
for x0, z0, n in ((-36, -11, 3), (30, 21, 4)):
    for i in range(n): X, Y = P(x0 + i * 2.4, z0 + i * .8); a = 44 - i * 6; d.arc([X, Y - a, X + a, Y + a * .7], 170, 290, fill=XUONG, width=7)
for ps in ([(-42, 26), (-36, 29), (-30, 34), (-24, 38), (-42, 38)], [(42, 28), (37, 30), (31, 34), (24, 38), (42, 38)], [(42, -8), (38.4, -6), (37.4, 0), (39, 6), (42, 8)], [(-42, -8), (-39, -5), (-38.6, 0), (-42, 3)]): dg(ps, (84, 76, 98), DEN, 3)
for x, z in ((-27, -12), (-31, 1), (-26, 14), (-20, 27), (-16, 34), (18, 34), (22, 26), (26, 13), (31, -4), (26, -14), (24, -24), (-19.6, -21), (20, -21), (35, 14), (-36, 18)): X_, Y_ = P(x, z); [d.line([X_ + k * 4, Y_ + 5, X_ + k * 6, Y_ - 9 - (k % 2) * 3], fill=(222, 212, 206), width=2) for k in range(-2, 3)]
# lối đi
G = (50, 190, 96)
for v in ([(0, 37), (0, -8), (4.2, -13.4), (0, -18), (0, -31.6)], [(0, 6), (-18, 6), (-18, -4)], [(0, 6), (18, 6), (18, -4)], [(0, 30), (-24, 25), (-31, 12), (-29, -8), (-22, -18), (-22, -26)], [(0, 30), (24, 25), (32, 12), (31, -8), (22, -18), (22, -26)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(5, -10.6), (-5.4, 17.4)]; LINH = [(-5.6, -31.4), (5.6, -31.4)]
for x, z in MOI: tron(x, z, 9, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(5.6, -9.4, 'Thầy Đo Cột', 12); chu(-3.6, 18.4, 'Kẻ Xa Quê', 12); chu(0, -29.6, 'hai lính gác', 12)
chu(0, -40.8, 'lên Ma Cung (cửa đóng, tạm khóa)', 12, L); chu(0, 33.2, 'về Phố Ma\n(mở)', 12, L)
for (x, z), (t, c, n) in zip(Q, MAU): chu(x + (0 if t != 'KIM' else -5), z + (2.5 if t != 'KIM' else -.4), t, 13, L if t != 'KIM' else (34, 26, 44))
NEN = (26, 24, 34); d.rectangle([P(42, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 38)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, OX - 1, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (2 hình).  Chấm trắng: lính Ma Cung, dùng lại hình cũ.  Map không có quái.', fill=(150, 230, 250), font=F(13))
DS = [(1, 0, 3, 211, 155), (2, *Q[0], 210, 74), (3, *Q[1], 311, 100), (4, *Q[2], 289, 158), (5, *Q[3], 130, 158), (6, *Q[4], 110, 100), (7, 3, 24, 211, 237), (8, -5, -24, 190, 62), (9, 10, -36, 235, 18), (10, -8.8, 24.6, 143, 208), (11, -13, 29.4, 107, 222), (12, 20.6, 6, 362, 152), (13, 32.4, 23, 388, 205), (14, -30, 25, 45, 215), (15, 32, -31.6, 352, 30), (16, -2.4, 30, 211, 268)]
for n, x, z, a, b in DS: so(d, n, *(P(x, z) if n not in (2, 3, 4, 5, 6) else (P(x, z)[0] + 26, P(x, z)[1] - 22)))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/te_dan_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Ngôi sao đá trắng, chạm chân năm cột', '2  Cột Kim, vàng nhạt, nứt nặng', '3  Cột Mộc, xanh lá, còn gần nguyên', '4  Cột Thủy, xanh lam, nứt nặng', '5  Cột Hỏa, đỏ, nứt nặng', '6  Cột Thổ, cam, còn gần nguyên', '7  Bậc nam, cao 1,6', '8  Bậc rộng lên cổng Ma Cung, cao thêm 4,8',
       '9  Cổng Ma Cung, mái ngói đen', '10 Tám chậu lửa tím trên trụ đá', '11 Sáu cờ Ma Cung đen viền đỏ', '12 Lan can đá vòng quanh đàn', '13 Xương quỷ hai góc', '14 Cây chết, cỏ khô', '15 Tường thành đổ, sương phía sau', '16 Đường lát liền từ Phố Ma lên']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 736 + (i % 8) * 34), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hac_vuc/te_dan/ban_phac_bo_cuc.png'); print(o.size)
