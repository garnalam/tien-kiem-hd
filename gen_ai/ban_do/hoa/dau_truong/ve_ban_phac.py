"""Bản phác bố cục 3D - Đấu Trường, Xích Thành (anh chọn bản 3). py -X utf8 gen_ai/ban_do/hoa/dau_truong/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -31; RX, RZ = 82, 66
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(50, 40, 40)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def da_giac(q, c, o=None, w=3): d.polygon([P(*p) for p in q], fill=c); o and d.line([P(*p) for p in q + q[:1]], fill=o, width=w, joint='curve')
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CAT, LAT, DA, DAL, TUONG, VT, MAI, VM, VANG = (232, 192, 120), (222, 202, 172), (212, 190, 160), (240, 222, 190), (150, 66, 54), (92, 36, 32), (176, 44, 44), (96, 20, 28), (236, 190, 80)
NHA, GO, VG, DO, XAM = (206, 160, 112), (176, 100, 60), (100, 52, 34), (180, 30, 24), (130, 110, 96)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐẤU TRƯỜNG, XÍCH THÀNH (nhìn từ trên, 82 × 66 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng cát và xám kem: đi được.  Đỏ sẫm: tường.  Đỏ tươi: mái.  Chấm vàng: chậu lửa.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
CZ = 3.; pol = lambda R, g: (R * math.cos(math.radians(g)), CZ + R * .94 * math.sin(math.radians(g)))
r(-41, -31, 41, 35, CAT)
for i in range(6):                                                                    # vệt cát xoáy
    q = [pol(17 + i * 1.7, a) for a in range(12 + i * 9, 160 - i * 7, 6)]; d.line([P(*p) for p in q], fill=(222, 178, 104), width=2)
# thành phố sau tường bắc
r(-41, -31, 41, -21, (190, 142, 98)); r(-3.4, -31, 3.4, -20, LAT)
for x0, z0, x1, z1 in ((-39, -30, -31, -25), (-28, -29, -21, -24), (-17, -30.4, -9, -25.4), (8, -30, 15, -25), (19, -29, 27, -24), (31, -30.4, 39, -25)): r(x0, z0, x1, z1, NHA, (140, 92, 62), 3)
# đường lát: bắc - nam, vòng tây ra cửa sắt, vòng đông ra gốc cây
r(-3.4, -20, 3.4, 26, LAT); r(-41, 26.4, 41, 35, LAT)
da_giac([(-13, .4), (-20, .4), (-24, 5), (-24, 16.6), (-32, 16.6), (-32, 20.4), (-20, 20.4), (-20, 6.6), (-18.4, 5.2), (-13, 5.2)], LAT); da_giac([(13, .4), (22, .4), (28.4, 7), (28.4, 11.4), (24.4, 11.4), (24.4, 8.6), (20.4, 5.2), (13, 5.2)], LAT)
# tường
r(-41, -22, -5.6, -19.4, TUONG, VT, 3); r(5.6, -22, 41, -19.4, TUONG, VT, 3); r(-41, -22, -37.4, 26, TUONG, VT, 3); r(37.4, -22, 41, 26, TUONG, VT, 3)
r(-41, 23.6, -5.6, 26.4, TUONG, VT, 3); r(5.6, 23.6, 41, 26.4, TUONG, VT, 3)
# lầu bắc và cổng nam
r(-6.8, -23.6, 6.8, -18.2, MAI, VM, 4); d.line([P(-6.8, -20.9), P(6.8, -20.9)], fill=VANG, width=4); chu(0, -20.4, 'LẦU CHÀO', 12, (255, 240, 210))
r(-6.8, 22.4, 6.8, 27.4, MAI, VM, 4); d.line([P(-6.8, 24.9), P(6.8, 24.9)], fill=VANG, width=4); chu(0, 25.2, 'CỔNG LỚN', 12, (255, 240, 210))
# khán đài chéo hai góc bắc
def xoay(x, z, xc, zc, g): a = math.radians(g); return xc + x * math.cos(a) - z * math.sin(a), zc + x * math.sin(a) + z * math.cos(a)
GHE = []
for xc, zc, g in ((-27, -11, -27), (27, -11, 27)):
    b = lambda x, z: xoay(x, z, xc, zc, g)
    da_giac([b(-8.4, -4.4), b(8.4, -4.4), b(8.4, 4.4), b(-8.4, 4.4)], DA, XAM, 4)
    for k in range(4): d.line([P(*b(-8.4, .6 + k * 1.2)), P(*b(8.4, .6 + k * 1.2))], fill=XAM, width=2)
    da_giac([b(-8.8, -5), b(8.8, -5), b(8.8, .2), b(-8.8, .2)], MAI, VM, 4)
    for k in range(-2, 3): d.line([P(*b(k * 3.4, -5)), P(*b(k * 3.4, .2))], fill=VM, width=1)
    GHE += [b(-5.6, 3.7), b(-2.6, 2.5), b(.2, 3.7), b(3., 2.5), b(5.8, 3.7), b(-5.4, 1.2)]
# võ đài bát giác, hai bậc
for R, c, o in ((14.4, DA, XAM), (13.2, DA, XAM), (12, DAL, (176, 150, 116))): da_giac([pol(R, 22.5 + 45 * i) for i in range(8)], c, o, 4)
for x0, z0, x1, z1 in ((-3.2, 13.8, 3.2, 17.4), (-3.2, -11.4, 3.2, -7.8), (-15.6, .8, -12.4, 5.2), (12.4, .8, 15.6, 5.2)): r(x0, z0, x1, z1, DAL, XAM, 3)
tron(0, CZ, 8 * S, None, (206, 84, 54), 4)
for i in range(16): a = i * 22.5; da_giac([pol(4.2, a - 8), pol(7.4 if i % 2 else 6.2, a), pol(4.2, a + 8)], (214, 92, 58))
tron(0, CZ, 3.6 * S, (240, 200, 110), (206, 84, 54), 3)
# hầm cửa sắt, gốc hồ dương
r(-34, 11, -25, 15.6, NHA, (110, 70, 50), 4); r(-31, 14.6, -28, 16, (50, 44, 52)); [d.line([P(-30.8 + i * .7, 14.6), P(-30.8 + i * .7, 16)], fill=(170, 170, 180), width=2) for i in range(5)]
tron(28, 14, 38, (200, 170, 130), XAM, 4); tron(28, 14, 30, (244, 190, 50), (200, 140, 30), 3); r(22.4, 16.6, 25.4, 17.6, GO, VG, 2)
for x, z in ((32.6, 14), (33.6, 15), (32.4, 16)): tron(x, z, 7, (190, 110, 70), VG, 2)
# trống, giá đao, giá tiêu, bia tiêu, vách khắc vạch
tron(-9.6, -16, 12, (210, 70, 56), VG, 3); r(8.4, -16.8, 13, -15.4, GO, VG, 2); r(-36.6, 3, -35.4, 7.6, GO, VG, 2)
for z in (1, 4, 7): tron(35.6, z, 9, (240, 224, 196), (190, 50, 40), 3)
r(-37.2, 11.4, -36.2, 17, (210, 190, 160), VT, 2)
CHAU = [pol(13.4, g) for g in (45, 135, 225, 315)] + [pol(16.6, g) for g in (62, 118, 242, 298)]
for x, z in CHAU + [(-9, 28.4), (9, 28.4)]: tron(x, z, 9, (250, 200, 70), (150, 90, 20), 3)
for x, z in ((-13, -18.4), (-18, -18.4), (13, -18.4), (18, -18.4), (-7.6, 28.6), (7.6, 28.6), (-16, 28), (16, 28), (-36.4, -4), (36.4, -4), (-36.4, 20), (36.4, 20)): r(x - .5, z - .9, x + .5, z + .9, (220, 40, 40), VANG, 2)
for x, z, a in ((-19, -23.4, 18), (17, -23.2, 18), (29.4, -23, 16), (-34, 21, 11), (33.6, 21, 12), (-15, 21.6, 10), (18, 21.4, 9), (-34, 30, 12), (34, 30, 12)): tron(x, z, a, (244, 190, 50) if a > 15 else (200, 60, 70), (170, 110, 40), 2)
NG = GHE + [(-6, -14.6), (7.4, -14), (-9.6, -14), (-34, 5.4), (-31.4, 5.4), (33, 2.6), (-26.4, 18), (8, 19.6), (-9, 19.4), (-12, 19.8), (24, 19), (31, 19.4), (-4, 30), (12, 31)]
for x, z in NG: tron(x, z, 6, (255, 255, 255), (120, 30, 30))
chu(0, -30.4, 'đi Hỏa Vương Cung', 11); chu(0, -29.2, '(tạm khóa)', 11, DO); chu(0, 31.4, 'đi Phố Đá Đỏ', 11); chu(0, 32.6, '(tạm khóa)', 11, DO)
chu(0, 11.7, 'giữa võ đài để trống cho sự kiện', 11); chu(-16.4, 18, 'sân cát', 12); chu(19, 14.4, 'sân cát', 12)
DS = [(1, -4.6, 1.6, 210, 143), (2, 4.6, 16.4, 235, 186), (3, -9.8, -8.6, 136, 116), (4, 4.6, -19.6, 210, 50), (5, 0, -16.4, 210, 78), (6, -27, -14.4, 62, 66), (7, 27, -14.4, 358, 66), (8, -4.6, 24.6, 210, 210), (9, -32.4, 13, 33, 190), (10, -35.4, 18.4, None, None), (11, 28, 12.4, 372, 170), (12, -11.6, -17, None, None), (13, 14.4, -16, None, None), (14, -34.6, 2, None, None), (15, 34, 7.6, None, None), (16, -18, -17, 118, 60), (17, -33, -23.6, 60, 14), (18, -22, 10, 52, 148), (19, 21.6, 2.6, 330, 148), (20, 11, 29.6, 262, 250)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/dau_truong_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Mặt võ đài khắc mặt trời, để trống', '2  Bậc đá bốn phía, bước lên được', '3  Tám chậu lửa đồng, đêm sự kiện mới cháy', '4  Lầu chào, hai ghế ngang nhau trên lầu', '5  Lối vòm qua lầu, sang Hỏa Vương Cung', '6  Khán đài tây, mái vải đỏ, người ngồi xem', '7  Khán đài đông', '8  Cổng lớn, mái ngói đỏ, sang Phố Đá Đỏ', '9  Hầm cửa sắt của nô lệ', '10 Vách khắc vạch từng trận (em thêm)',
       '11 Cây hồ dương, ghế, vò nước', '12 Trống trận (em thêm)', '13 Giá đại đao (em thêm)', '14 Góc tập đao (em thêm)', '15 Bia tập phi tiêu (em thêm)', '16 Cờ lửa đỏ viền vàng, phất gió', '17 Nhà đất mái bằng, cây lá vàng', '18 Lối lát tây uốn về hầm cửa sắt (em chỉnh)', '19 Lối lát đông uốn về gốc cây (em chỉnh)', '20 Đường lát ngoài cổng, hai chậu lửa cháy']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/hoa/dau_truong/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
