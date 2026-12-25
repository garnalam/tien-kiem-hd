"""Bản phác bố cục 3D - Hỏa Vương Cung (anh chọn bản 2). py -X utf8 gen_ai/ban_do/hoa/hoa_vuong_cung/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -42, -36; RX, RZ = 84, 68
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(50, 30, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
SAN, KEM, DO_, NEN1, NEN2, SAN_D = (236, 190, 142), (250, 224, 178), (196, 88, 70), (240, 206, 162), (247, 218, 178), (190, 128, 92)
TUONG, VT, MAI, VM, VANG, DA, VD = (150, 66, 54), (92, 36, 32), (176, 44, 44), (96, 20, 28), (236, 190, 80), (222, 200, 164), (140, 92, 62)
NGOAI, GO, DOC, XAM = (178, 104, 82), (176, 100, 60), (120, 30, 30), (206, 176, 136)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – HỎA VƯƠNG CUNG (nhìn từ trên, 84 × 68 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Màu kem và cam nhạt: đi được.  Đỏ sẫm: tường.  Khung đỏ rỗng: phần mái phủ.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
r(-42, -36, 42, 32, NGOAI)
for x, z, w, h in ((-39, -34, 9, 4), (-22, -35, 8, 3), (28, -34, 10, 4), (-41, 28.6, 8, 3), (-24, 29.6, 7, 2), (18, 29.4, 7, 2), (33, 28.4, 8, 3)): r(x, z, x + w, z + h, (156, 82, 66), VT, 2)
r(-40, -33, 40, 27.4, SAN); r(-31, -9, 31, 25, SAN)
r(-40, -33, 40, -31, TUONG, VT, 3); r(-40, -33, -37.8, 27.4, TUONG, VT, 3); r(37.8, -33, 40, 27.4, TUONG, VT, 3); r(-40, 25, -6, 27.4, TUONG, VT, 3); r(6, 25, 40, 27.4, TUONG, VT, 3)
# hai tầng nền đá, bậc thang
r(-27, -31, 27, -12, NEN1, VD, 4); r(-21, -31, 21, -18.6, NEN2, VD, 4)
def bac(x0, x1, z0, z1, n):
    r(x0, z0, x1, z1, DA, VD, 3)
    for i in range(1, n): z = z0 + (z1 - z0) * i / n; d.line([P(x0, z), P(x1, z)], fill=VD, width=2)
bac(-5, 5, -12, -8.4, 6); bac(-5, 5, -18.6, -15, 6)
for x0, x1, z in ((-27, -5.6, -12), (5.6, 27, -12), (-21, -5.6, -18.6), (5.6, 21, -18.6)): r(x0, z - .35, x1, z + .1, KEM, VD, 2)
chu(-16.4, -14.9, 'tầng một, cao 1,6', 11); chu(0, -20.6, 'tầng hai, cao 3,2', 11)
# điện chính
r(-17, -31, 17, -21.6, SAN_D, None); r(-7, -29.4, 7, -22.4, (150, 36, 44), VANG, 3)
d.rectangle([*P(-19, -32.6), *P(19, -21)], outline=MAI, width=5)
for x in (-16.4, -11.6, -7, 7, 11.6, 16.4): tron(x, -21.8, 8, (190, 40, 36), VANG, 3)
for x in (-2.7, 2.7): r(x - 1.1, -28.2, x + 1.1, -26.4, (236, 224, 200), VD, 3)
r(-4.6, -25.2, 4.6, -23.8, GO, VT, 3); chu(0, -30.8, 'ĐIỆN CHÍNH, mở mặt nam', 11, (255, 240, 210))
# hai hành lang
for s in (-1, 1):
    a, b = sorted((s * 37.8, s * 31.6)); r(a, -13, b, 21, SAN_D, None); a, b = sorted((s * 37.8, s * 30.8)); d.rectangle([*P(a, -13.8), *P(b, 21.8)], outline=MAI, width=5)
    for z in (-12.4, -5.8, .8, 7.4, 14, 20.4): tron(s * 31.8, z, 7, (190, 40, 36), VANG, 2)
    for z in (-3, 11): r(s * 36.6 - .5, z - 1.5, s * 36.6 + .5, z + 1.5, GO, VT, 2)
chu(-34.6, -10.8, 'hành lang\nPhượng\nHoàng Sơn', 11, (255, 240, 210)); chu(34.6, -10.8, 'hành lang\nXích Viêm\nGiáo', 11, (255, 240, 210))
# đường chính
r(-4.6, -8.4, 4.6, 27.4, KEM); r(-5.2, -8.4, -4.6, 25, DO_); r(4.6, -8.4, 5.2, 25, DO_)
tron(0, 6.4, 8.4 * S, DO_); tron(0, 6.4, 7.8 * S, KEM); tron(0, 6.4, 3.4 * S, (240, 200, 150), DO_, 4); tron(0, 6.4, 2.1 * S, DA, VD, 3); tron(0, 6.4, 1.5 * S, (250, 170, 60), VT, 4)
for s in (-1, 1): d.line([P(s * 2.4, 4), P(s * 5.4, 6.4), P(s * 2.4, 8.8)], fill=(20, 120, 60), width=3)
chu(0, 1.1, 'lối đi vòng rộng 5,5 mỗi bên', 11, (20, 110, 40))
# cổng nam
r(-6.6, 24.4, 6.6, 28, MAI, VM, 4); d.line([P(-6.6, 26.2), P(6.6, 26.2)], fill=VANG, width=4); bac(-4.4, 4.4, 28, 31, 4)
for s in (-1, 1):
    for z in (-4.6, 17.4): tron(s * 7.8, z, 9, (196, 140, 60), VT, 3)
    for x, z in ((21, -4.6), (22, 17.6)): r(s * x - 1.7, z - 1.4, s * x + 1.7, z + 1.4, DA, VD, 3); tron(s * x, z, 19, (244, 190, 50), (170, 110, 40), 2)
    for z in (-1, 6.4, 13.6): r(s * 28.4 - .5, z - .9, s * 28.4 + .5, z + .9, (220, 40, 40) if s < 0 else DOC, VANG, 2)
    for x in (9.3, 14): r(s * x - .5, -20.8, s * x + .5, -19.4, (220, 40, 40) if s < 0 else DOC, VANG, 2)
    tron(s * 7.4, 24, 7, (250, 210, 90), VG := VT, 2); tron(s * 33.4, 23.6, 10, (200, 60, 70), (120, 30, 40), 2); tron(s * 24, -28, 10, (200, 60, 70), (120, 30, 40), 2)
NG = [(-5.4, -23), (3.6, 6.4 + 3.4), (7, -14), (-34, -1), (-33.6, 13), (-20, 8), (34, 3), (33.6, 16), (20, 4), (-7.8, 22.6), (7.8, 22.6), (10.4, -24.4), (-14, 14.6)]
for x, z in NG: tron(x, z, 6, (255, 255, 255), (120, 30, 30))
chu(0, 29, 'về Đấu Trường', 11, DOC); chu(0, 30.2, '(mở, hai chiều)', 11, (20, 110, 40))
DS = [(1, -14.6, -26, 212, 38), (2, 0, -27.3, 185, 36), (3, 5.9, -24.5, 198, 44), (4, 0, -16.8, 205, 72), (5, 0, -10.2, 205, 100), (6, -23.6, -10.9, 120, 98), (7, 2.8, 5, 224, 152), (8, -2.6, 16, 205, 200), (9, -7.8, -2.6, 170, 128), (10, -31, 5, 18, 118), (11, 31, 5, 402, 112), (12, -28.4, 9.8, 54, 142), (13, 28.4, 9.8, 368, 140), (14, -22, 20.4, 104, 190), (15, 0, 25, 205, 238), (16, -24, 26.2, 70, 245), (17, -34, -34, 10, 60)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/hoa_vuong_cung_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1000)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Điện chính, mái ngói hai tầng, mở mặt nam', '2  Hai ghế đá ngang nhau, đang để trống', '3  Bàn dài, thảm đỏ', '4  Bậc thang trên', '5  Bậc thang dưới', '6  Hai tầng nền đá có lan can chạm', '7  Chảo lửa lớn, lửa cháy thật', '8  Đường chính lát đá kem, viền đỏ', '9  Bốn chảo nhỏ, không đốt',
       '10 Hành lang Phượng Hoàng Sơn, đi vào được', '11 Hành lang Xích Viêm Giáo, đi vào được', '12 Cờ phượng hoàng vàng', '13 Cờ lửa bốn cánh', '14 Bốn cây hồ dương trong bồn đá', '15 Cổng nam mái ngói, về Đấu Trường', '16 Tường thành có lỗ châu mai, giữ thấp', '17 Vách đá sa mạc phía ngoài']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 480, 736 + (i % 9) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/hoa/hoa_vuong_cung/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
