"""Bản phác bố cục 3D - Xích Viêm Giáo (anh chọn bản 2, sân tập lõm thấp). py -X utf8 gen_ai/ban_do/hoa/xich_viem_giao/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
from math import cos, sin, pi, radians
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -36; RX, RZ = 88, 70
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (26, 26, 36)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c, outline=o, width=w)
def tr(x, z, R, c, o=None, w=2): d.ellipse([*P(x - R, z - R), *P(x + R, z + R)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(240, 226, 210)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
def xoay(cx, cz, w, h, g, c, o=None, wd=2):
    g = radians(g); dg([(cx + a * cos(g) - b * sin(g), cz + a * sin(g) + b * cos(g)) for a, b in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], c, o, wd)
SAN, VANH, LONG, VACH, VT, DA, VD = (124, 92, 100), (150, 112, 112), (78, 66, 86), (112, 50, 46), (66, 26, 28), (190, 160, 140), (92, 66, 66)
VANG, RUOU, CAM, XANH = (236, 180, 80), (110, 26, 40), (250, 150, 50), (120, 230, 130)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – XÍCH VIÊM GIÁO (nhìn từ trên, 88 × 70 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Tím sẫm: lòng sân, thấp hơn 1,5.  Tím nhạt: lối đi vòng quanh.  Nâu đỏ: vách và cột đá.  Chấm trắng: người.  Mũi tên xanh: đường đi vòng.', fill=(200, 200, 210), font=F(14))
r(-44, -36, 44, 34, VACH)
dg([(-24, -23), (-16, -24.6), (16, -24.6), (24, -23), (33, -13), (35.4, -4), (35, 12), (31, 22), (22, 28.6), (10, 30.6), (-10, 30.6), (-22, 28.6), (-30, 22), (-33, 12), (-33, -4), (-32, -13)], SAN)
r(-44, 1.6, -32, 8.6, (176, 134, 122)); r(-32, 1.6, -23, 8.6, (160, 120, 116)); chu(-40.4, 3, 'vào từ\nphía tây', 11, (60, 20, 20))
# cột đá lớn, đá thấp phía nam
for x, z, R in ((-37, -8, 4.4), (-39.4, 15, 3.8), (-36, 23, 3.4), (-34, -22, 5), (34, -23, 5), (39.6, -12, 4), (40, 2, 3.4), (39, 14, 4), (35, 25, 3.6), (-24, -31, 4), (24, -31, 4)): tr(x, z, R, (146, 66, 54), VT, 3)
for x, z, w in ((-25, 31.6, 9), (-3, 32.4, 8), (18, 31.8, 9)): r(x, z, x + w, z + 1.8, (146, 66, 54), VT, 2)
# vành và lòng sân
CX, CZ = 0, 3
tr(CX, CZ, 21.2, VANH, VD, 2)
for i in range(4): tr(CX, CZ, 17 - i, (118 - i * 12, 92 - i * 8, 104 - i * 5), VD, 2)
tr(CX, CZ, 13.4, LONG, VD, 2)
for i in range(16): a = i * pi / 8; d.polygon([P(CX + 5.4 * cos(a), CZ + 5.4 * sin(a)), P(CX + 2 * cos(a + .2), CZ + 2 * sin(a + .2)), P(CX + 2 * cos(a - .2), CZ + 2 * sin(a - .2))], fill=(104, 82, 98))
chu(0, 12.6, 'lòng sân, thấp hơn 1,5', 11); chu(0, 17.1, 'ba bậc vòng quanh, xuống chỗ nào cũng được', 11)
# đường tiêu bay
T, H_ = (-3.4, 7.2), (4.4, 2.6); COT = [(10 * cos(i * pi / 3) + CX, 10 * sin(i * pi / 3) + CZ) for i in range(6)]
duong = [T, COT[5], COT[0], COT[2], H_]
for a, b in zip(duong, duong[1:]):
    n = 16
    for i in range(0, n, 2): d.line([P(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), P(a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)], fill=CAM, width=3)
for x, z in COT: r(x - 1.1, z - 1.1, x + 1.1, z + 1.1, DA, VD, 2); tron(x, z, 10, (214, 196, 182), VD, 2)
# điện thờ khoét trong đá
dg([(-15, -34.6), (15, -34.6), (13, -23), (-13, -23)], (136, 60, 50), VT, 3)
r(-10.6, -31.6, 10.6, -22.4, (184, 112, 84), VT, 3); r(-9, -31.6, 9, -30.6, (230, 130, 60), VANG, 2); chu(0, -34.2, 'ĐIỆN THỜ LỬA, khoét trong đá', 12, (255, 236, 200))
for x in (-9.8, 9.8): r(x - .9, -31.4, x + .9, -29.4, DA, VT, 2)
r(-5.4, -22.4, 5.4, -19, DA, VD, 3); [d.line([P(-5.4, -22.4 + i * .85), P(5.4, -22.4 + i * .85)], fill=VD, width=2) for i in (1, 2, 3)]
tron(0, -26.8, 22, (44, 38, 46), VANG, 3); tron(0, -26.8, 12, CAM, (255, 220, 120), 3)
r(5.6, -30.8, 8.2, -29.8, (96, 92, 100), (30, 26, 34), 3)
for x in (-4.6, 4.6): r(x - .6, -25.4, x + .6, -24.2, DA, VD, 2); tron(x, -24.8, 5, (255, 214, 110))
# hai dãy phòng, giá tiêu, cờ
for s in (-1, 1):
    xoay(s * 26.6, -19.4, 10, 6, s * 38, (136, 60, 50), VT, 3); xoay(s * 25, -17.4, 3, .9, s * 38, RUOU, VANG, 2)
    xoay(s * 17.4, -21.6, 4.4, 1.3, 0, (120, 76, 54), VT, 2)
    for i in range(4): X, Y = P(s * 17.4 - 1.5 + i, -21.6); d.line([X - 4, Y, X + 4, Y], fill=(230, 232, 240), width=2); d.line([X, Y - 4, X, Y + 4], fill=(230, 232, 240), width=2)
    r(s * 13.4 - .5, -21.6, s * 13.4 + .5, -20, RUOU, VANG, 2)
chu(-29, -21.4, 'phòng ở', 11); chu(29, -21.4, 'phòng ở', 11)
for x, z in ((-28.6, .2), (-28.6, 10)): r(x - .5, z - .8, x + .5, z + .8, RUOU, VANG, 2)
# bàn đá
r(27.4, -4.4, 32.6, -2.4, DA, VD, 3); tron(28.6, -3.4, 5, (255, 214, 110)); r(29.6, -4, 31, -2.9, (120, 50, 40), VANG, 1); tron(30, -.9, 8, DA, VD, 2)
# đèn đá quanh vành
for g in (28, 62, 118, 152, 208, 236, 304, 332): x, z = CX + 21.8 * cos(radians(g)), CZ + 21.8 * sin(radians(g)); r(x - .45, z - .45, x + .45, z + .45, DA, VD, 1); tron(x, z, 5, (255, 214, 110))
for x, z in ((-30.6, -12), (31.4, 18.6)): tron(x, z, 21, (232, 160, 50), (150, 90, 40), 2)
for x, z in ((-27, 24), (-30.4, 14.6), (26, 24.6), (33.4, 7), (32, -9.8), (-14, 29), (12, 29.2), (-31, -5)): tron(x, z, 9, (196, 70, 60), (110, 36, 40), 2)
# vòng đi
G = (60, 200, 100); v = [(-38, 5.1), (-19.4, 5.1)] + [(CX + 19.4 * cos(radians(g)), CZ + 19.4 * sin(radians(g))) for g in range(174, 271, 8)] + [(0, -16.4), (0, -21)]
d.line([P(*p) for p in v], fill=G, width=3); d.line([P(CX + 19.4 * cos(radians(g)), CZ + 19.4 * sin(radians(g))) for g in range(174, -91, -6)], fill=G, width=3); d.line([P(0, -16.4), P(0, 0)], fill=G, width=3)
def mt(x, z, dx, dz): a, b = P(x, z); d.polygon([(a + dx * 9, b + dz * 9), (a - dx * 5 + dz * 7, b - dz * 5 - dx * 7), (a - dx * 5 - dz * 7, b - dz * 5 + dx * 7)], fill=G)
mt(-34, 5.1, 1, 0); mt(-16.8, -6.7, .55, -.83); mt(0, -18, 0, -1); mt(0, -9, 0, 1); mt(19.4, 3, 0, -1); mt(0, 22.4, 1, 0)
NG = [(*T, 1), (*H_, 1), (-8, 10.6, 1), (-3.8, -26, 1), (26.2, -3.6, 1), (-26.2, .6, 0), (-19.8, -18.8, 0), (20.6, 18.6, 0)]
for x, z, m in NG: tron(x, z, 7, (255, 255, 255) if not m else (120, 230, 255), (120, 30, 30))
d.text((20, H - 18), 'Chấm xanh nhạt: người mới, phải vẽ thêm (5 người).  Vạch cam: đường phi tiêu dội qua ba cột rồi về tay học trò.', fill=(150, 230, 250), font=F(13))
DS = [(1, -11.6, -29, 188, 30), (2, 2.6, -28.2, 226, 82), (3, 9.6, -28.6, 273, 58), (4, -15.8, 3, 116, 166), (5, 7.2, -4.4, 263, 118), (6, -5.6, 5.2, 0, 0), (7, -21, -21.4, 131, 86), (8, -30, -17, 92, 84), (9, 33.6, -4.6, 402, 134), (10, -41.4, 6.6, 14, 172), (11, 14.8, -19.4, 303, 44), (12, -34.6, -8, 44, 60), (13, 21.4, -9.2, 324, 206), (14, 0, 33.2, 170, 270)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/xich_viem_giao_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1006)), (26, 26, 36)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Điện thờ khoét trong đá, vách khắc lửa', '2  Bệ lửa cháy không tắt', '3  Cửa đá nhỏ, khóa kín', '4  Ba bậc xuống lòng sân', '5  Sáu cột đá đầy vết tiêu', '6  Thầy ném tiêu, học trò tập bắt', '7  Hai giá phi tiêu bốn cánh',
       '8  Hai dãy phòng khoét trong đá, rèm đỏ sẫm', '9  Bàn đá, cuốn sổ cũ, bút, đèn', '10 Cửa tây, hai cột đá lớn kẹp lối vào', '11 Cờ Xích Viêm Giáo (dùng cờ đã có)', '12 Rừng cột đá đỏ bao quanh', '13 Đèn đá quanh vành sân', '14 Đá thấp phía nam, không che sân']
for i, t in enumerate(CHU): d3.text((X2 + (i // 7) * 440, 740 + (i % 7) * 30), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hoa/xich_viem_giao/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
