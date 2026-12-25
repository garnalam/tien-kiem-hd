"""Bản phác bố cục 3D - Phố Đá Đỏ, Xích Thành (anh chọn bản 3). py -X utf8 gen_ai/ban_do/hoa/pho_da_do/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -31; RX, RZ = 82, 66
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(50, 30, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CAT, DO_, KEM, TUONG, VT, MAI, VM, VANG = (232, 192, 120), (216, 132, 104), (244, 206, 156), (150, 66, 54), (92, 36, 32), (176, 44, 44), (96, 20, 28), (236, 190, 80)
NHA, VN, GO, VG, DO, LA, NUOC = (214, 164, 116), (140, 92, 62), (176, 100, 60), (100, 52, 34), (180, 30, 24), (120, 160, 60), (70, 160, 200)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHỐ ĐÁ ĐỎ, XÍCH THÀNH (nhìn từ trên, 82 × 66 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Hồng đất và kem: đi được.  Đỏ sẫm: tường.  Đỏ tươi: mái.  Chấm vàng nhỏ: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
r(-41, -31, 41, 35, DO_); r(-41, 25.6, 41, 35, CAT)
r(-41, -31, 41, -21, (190, 142, 98)); r(-3.6, -31, 3.6, -19, DO_)
for x0, z0, x1, z1 in ((-39, -30, -30, -25), (-27, -29, -19, -24), (-16, -30.4, -8, -25.4), (7, -30, 15, -25), (19, -29, 27, -24), (31, -30.4, 39, -25)): r(x0, z0, x1, z1, NHA, VN, 3)
# bốn đường viền đá kem
for e in (-1, 1): r(e * 3.4 - .35, -20, e * 3.4 + .35, -11, KEM); r(e * 3.4 - .35, 11, e * 3.4 + .35, 35, KEM); r(-37, e * 3.4 - .35, -11, e * 3.4 + .35, KEM); r(11, e * 3.4 - .35, 37, e * 3.4 + .35, KEM)
# vòng hoa văn, bệ giếng, máng, giếng
tron(0, 0, 11.6 * S, None, KEM, 6); tron(0, 0, 9.4 * S, None, KEM, 4)
for i in range(24): a = math.radians(i * 15); X, Y = P(10.5 * math.cos(a), 10.5 * math.sin(a)); d.ellipse([X - 8, Y - 8, X + 8, Y + 8], outline=KEM, width=3)
tron(0, 0, 7.2 * S, (224, 190, 146), VN, 3); tron(0, 0, 6.5 * S, (236, 204, 160), VN, 3); tron(0, 0, 3.6 * S, None, NUOC, 5); tron(0, 0, 2.5 * S, (240, 214, 174), VN, 4); tron(0, 0, 1.7 * S, NUOC, VN, 3)
r(-2.9, -.3, 2.9, .3, GO, VG, 2)
for x, z in ((4.6, -1.4), (5.3, -.3), (4.6, .8)): tron(x, z, 7, (190, 110, 70), VG, 2)
r(-4.6, 3.3, -2.4, 4.2, GO, VG, 2); r(2.4, 3.3, 4.6, 4.2, GO, VG, 2)
# tường thành
for a, b in ((-41, -4), (4, 41)): r(a, -21.4, b, -19, TUONG, VT, 3); r(a, 23.2, b, 25.6, TUONG, VT, 3)
for e in (-1, 1):
    a, b = sorted((e * 38.4, e * 41)); r(a, -21, b, -4.4, TUONG, VT, 3); r(a, 4.4, b, 25, TUONG, VT, 3); r(*((a, -5.6, b, -3.8)), KEM, VT, 3); r(a, 3.8, b, 5.6, KEM, VT, 3)
r(37.6, -5.6, 41, 5.6, MAI, VM, 4); d.line([P(39.3, -5.6), P(39.3, 5.6)], fill=VANG, width=4)
d.line([P(-4, 25.4), P(-5.4, 28)], fill=VG, width=6); d.line([P(4, 25.4), P(5.4, 28)], fill=VG, width=6)
# lò rèn đao
r(-37, -19, -23, -12, NHA, VN, 4); r(-35, -12, -25, -8.4, MAI, VM, 3); tron(-32.6, -11, 12, (250, 150, 50), VG, 3); r(-29.6, -9.8, -28, -9, (80, 80, 92), VG, 2); chu(-30, -17, 'LÒ RÈN ĐAO', 12)
r(-19.6, -17.6, -14, -16.4, GO, VG, 2)
# quán trọ
r(18, -19, 33.4, -10.6, MAI, VM, 4); d.line([P(18, -15), P(33.4, -15)], fill=VANG, width=4); r(19.4, -10.6, 32, -8.8, GO, VG, 3); chu(25.7, -18, 'QUÁN TRỌ (hai tầng)', 12, (255, 240, 210)); r(14.4, -18.6, 18, -12.4, NHA, VN, 3)
# quán mì
r(-38, 10.6, -31, 21, NHA, VN, 4); r(-31, 10.6, -18.6, 16.6, (246, 224, 178), VN, 3); chu(-24.6, 11, 'QUÁN MÌ (mái vải cao)', 11)
tron(-28.8, 15.4, 12, (200, 200, 206), VG, 3)
for x, z in ((-25, 18.6), (-20.6, 18.6)): r(x - 1.3, z - .7, x + 1.3, z + .7, GO, VG, 2); r(x - 1.2, z + 1.2, x + 1.2, z + 1.7, GO, VG, 1)
# vườn nho
d.rectangle([*P(16.4, 9.6), *P(36, 21.4)], fill=CAT, outline=VT, width=7); r(21.6, 9.2, 25, 10.2, DO_); r(18, 13, 27, 19.6, LA, (70, 100, 40), 3)
for i in range(4): d.line([P(18 + i * 3, 13), P(18 + i * 3, 19.6)], fill=(150, 100, 60), width=3)
for i in range(9): tron(18.8 + i * .95, 14.4 + (i % 3) * 1.8, 5, (110, 60, 140))
tron(31.4, 15, 36, (244, 190, 50), (200, 140, 30), 3); chu(22.4, 11.2, 'VƯỜN NHO', 12)
# cây, cờ, đèn, bụi
for x, z, a in ((-19, -23.4, 18), (16.6, -23.4, 18), (36, -23, 16), (-20, 30, 24), (-31, 31.6, 24), (-11.4, 32, 18), (12, 31.8, 20), (21.4, 29.8, 24), (33, 31.4, 24)): tron(x, z, a, (244, 190, 50), (170, 110, 40), 2)
for x, z in ((-12, 21.6), (13.6, 20.8), (35, 7.4), (-26.4, 28.4), (27.4, 28.2)): tron(x, z, 10, (200, 60, 70), (120, 30, 40), 2)
for x, z in ((-5.4, -18), (-10.6, -18), (5.4, -18), (10.6, -18), (-22.4, -9.4)): r(x - .5, z - .9, x + .5, z + .9, (220, 40, 40), VANG, 2)
for x, z in ((-34, -5.8), (-30, 6), (34, -5.8), (14, 7.6), (-8, 19), (8, 19)): tron(x, z, 8, (250, 210, 90), VG, 3)
NG = [(-31, -7.4), (-26.6, -7), (-17, -14.8), (-1, 2.9), (6.4, 1.6), (-6.8, -5.4), (-28.8, 17), (-25, 20.6), (-20.6, 20.6), (-17.6, 20), (25.6, -7.4), (14.6, -10), (22.4, 20.4), (28.6, 18.6), (-33, 8), (6, 21), (-15, 2), (18, -2)]
for x, z in NG: tron(x, z, 6, (255, 255, 255), (120, 30, 30))
r(-37.4, 6.6, -34.2, 8, (170, 116, 70), VG, 2)                                   # lạc đà hai bướu
chu(0, -30.4, 'đi Đấu Trường', 11); chu(0, -29.2, '(mở, hai chiều)', 11, (20, 110, 40)); chu(-32.4, -.6, 'đi Chợ Sa Mạc\n(tạm khóa)', 11, DO); chu(31.6, -1.2, 'đi Phượng Hoàng\nSơn (tạm khóa)', 11, DO); chu(0, 31.4, 'đi Rừng Hồ Dương', 11); chu(0, 32.6, '(tạm khóa)', 11, DO)
DS = [(1, 0, -1.8, 209, 136), (2, -5.4, -3, 176, 160), (3, -3.6, 3.7, 168, 172), (4, 8.2, 6.4, 262, 176), (5, -33, -13.4, 78, 88), (6, -14.6, -18, 151, 74), (7, 24, -13.4, 344, 70), (8, -34, 12.6, 20, 212), (9, -28.6, 13.6, 68, 232), (10, -19.6, 17, 100, 238), (11, 19.4, 16.4, 314, 214), (12, 31.4, 13, 366, 184), (13, 7.6, -20.2, 262, 62), (14, -39.6, 0, 14, 128), (15, 39.4, 0, 402, 112), (16, 5.6, 26.4, 228, 262), (17, -36, -5.8, 53, 104), (18, -7.6, -17, 193, 50), (19, -26, 30, None, None), (20, -36, 5.4, None, None)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/pho_da_do_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Giếng đá khắc, trục quay, gàu, nước trong', '2  Bệ tròn hai bậc, bước lên được', '3  Máng hứng nước rơi, ghế đá, vò nước', '4  Vòng hoa văn khảm trên nền đá đỏ', '5  Lò rèn đao, lửa cháy, mái vải đỏ', '6  Giá đao trước tường', '7  Quán trọ hai tầng, ban công gỗ', '8  Nhà bếp quán mì', '9  Nồi mì bốc khói dưới mái vải cao', '10 Bàn ăn đặt ngoài mái cho khỏi che người',
       '11 Vườn nho tường thấp, giàn nho có ghế', '12 Cây hồ dương lá vàng', '13 Tường bắc, lối sang Đấu Trường', '14 Cổng tây sang Chợ Sa Mạc', '15 Cổng đông mái ngói', '16 Cổng nam hai cánh gỗ mở', '17 Đèn đồng treo hai bên phố', '18 Cờ lửa đỏ viền vàng', '19 Mép rừng hồ dương ngoài cổng (em thêm)', '20 Lạc đà hai bướu nghỉ chân (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/hoa/pho_da_do/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
