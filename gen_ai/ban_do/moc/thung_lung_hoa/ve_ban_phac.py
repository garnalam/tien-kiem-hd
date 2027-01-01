"""Mặt bằng Thung Lũng Hoa (ảnh chốt y_tuong/thung_lung_hoa_chot.png, bản 3).  py -X utf8 gen_ai/ban_do/moc/thung_lung_hoa/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 14, 20, 74; X0, ZN, RX, RZ = -36, -32, 72, 64
W, H = RX * S + 40, RZ * S + 94
im = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(im); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def pg(ds, c, o=None, w=3):
    q = [P(*p) for p in ds]; d.polygon(q, fill=c)
    if o: d.line(q + q[:1], fill=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a * S, Y - b * S, X + a * S, Y + b * S], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
d.text((20, 12), 'MẶT BẰNG – THUNG LŨNG HOA (nhìn từ trên, 72 × 64 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(18, True))
d.text((20, 42), 'Xám: đường đá.  Xanh ngọc: mái.  Vàng đất: sân.  Xanh nước: suối.  Viền xám đậm: kè đá.  Chấm trắng: người.  Chấm vàng: đèn.', fill=(200, 200, 210), font=F(14))
CO, DA, NUOC, KE, GO, NGOC, VIEN, DAT, THAN, NAU = (112, 158, 84), (176, 170, 156), (62, 140, 150), (96, 98, 100), (178, 122, 72), (52, 140, 100), (20, 70, 50), (206, 160, 104), (120, 78, 48), (90, 40, 20)
r(-36, -32, 36, 32, CO); r(-36, -32, 36, -23, (74, 118, 62)); d.line([P(-36, -23), P(-3, -23)], fill=KE, width=5); d.line([P(3, -23), P(36, -23)], fill=KE, width=5); r(-36, -32, 36, -29.6, (34, 74, 48))
# suối
pg([(-36, 5.4), (-24, 4.8), (-12, 5.8), (0, 6.6), (12, 6.4), (22, 4.6), (29, 3.2), (32, 4.4), (30, 7), (22, 8.2), (12, 10), (0, 10.4), (-12, 9.8), (-24, 8.6), (-36, 9.2)], NUOC, (206, 200, 182))
for x in (24, 14, 6, -8, -18, -28): X, Y = P(x, 7.4 if abs(x) < 20 else 6.4); d.line([(X + 18, Y), (X - 14, Y)], fill=(220, 244, 246), width=2); d.polygon([(X - 20, Y), (X - 12, Y - 5), (X - 12, Y + 5)], fill=(220, 244, 246))
pg([(26.6, -.6), (34.6, -1), (35, 4), (32, 4.6), (31, 1.8), (28.6, 1.8), (28, 3.6), (26, 3)], (128, 130, 134), (80, 82, 88)); r(28.8, 1, 30.8, 4.4, (200, 236, 242))
# đường
r(-3, -32, 3, 32, DA)
for i in range(9): r(-3, -23 + i * .5, 3, -22.6 + i * .5, (206, 202, 190), (120, 116, 108))
r(-3.4, 5.2, 3.4, 11.6, GO, (90, 56, 32), 3)
for i in range(11): d.line([P(-3.2, 5.7 + i * .55), P(3.2, 5.7 + i * .55)], fill=(120, 78, 46), width=1)
r(3, -10, 21, -8, DA); r(-14, 1.4, -3, 3.2, DA); r(3, 13, 12, 14.8, DA); r(-14, 13, -3, 14.8, DA)
# nhà chữa bệnh
r(6.6, -21.4, 33.4, -10.8, (196, 150, 98), (70, 44, 26), 3); r(7.2, -21, 32.8, -14.4, NGOC, VIEN, 3); d.line([P(7.2, -18.4), P(32.8, -18.4)], fill=(170, 235, 190), width=4); chu(20, -17.8, 'NHÀ CHỮA BỆNH', 15); chu(20, -16.4, 'bước vào được, mái mờ đi khi vào', 11)
for x in (12, 17, 23, 28): r(x - 1.2, -13.6, x + 1.2, -12.4, (238, 230, 206), (110, 140, 90), 2)
for i in range(3): r(17.2, -10.8 + i * .45, 20.8, -10.4 + i * .45, (206, 202, 190), (120, 116, 108))
# sân tập
tron(18, -3, 10.4, 4.7, DAT, (120, 78, 46), 3); chu(18, -3.6, 'SÂN TẬP CÔN', 14, NAU); chu(18, -2.4, 'giữa sân để trống cho đấu tập', 11, NAU)
r(16.6, -8, 20.4, -7, DAT); r(25.4, -7.4, 28, -6.6, GO, (70, 44, 26), 2); tron(9.4, -2.2, .5, .5, THAN, (60, 36, 20))
# ruộng bậc thang trái (ba bậc)
B = [([(-33, -20.6), (-9, -20.6), (-9, -15.4), (-33, -15.4)], (138, 178, 98)), ([(-33, -15.4), (-7, -15.4), (-7, -8.6), (-32, -8.6)], (126, 168, 90)), ([(-32, -8.6), (-6, -8.6), (-7, -1.6), (-30, -1.6)], (116, 160, 84))]
for q, c in B: pg(q, c, KE, 5)
TR, VA, TI, DO = (246, 244, 232), (236, 200, 70), (150, 110, 206), (206, 62, 56)
def luong(x0, z0, x1, z1, c):
    r(x0, z0, x1, z1, (112, 76, 48), (70, 46, 28), 2); n = int((x1 - x0) / .9); m = max(1, int((z1 - z0) / .9))
    for i in range(n):
        for j in range(m): tron(x0 + (i + .5) * (x1 - x0) / n, z0 + (j + .5) * (z1 - z0) / m, .3, .3, c, None)
luong(-20, -19.4, -11, -17.2, VA); luong(-24, -13.6, -16, -11, TR); luong(-13.4, -13.6, -8.6, -11, DO); luong(-29, -6.6, -21, -3.8, DO); luong(-17, -6.6, -8.6, -3.8, TI)
def bac(x, z, n=5):
    for i in range(n): r(x - 1.3, z + i * .4, x + 1.3, z + .34 + i * .4, GO, (90, 56, 32))
bac(-22.6, -15.4); bac(-14.9, -8.6); bac(-12, -1.6, 7)
r(-29.6, -13.6, -25.6, -10.8, (226, 206, 160), (110, 74, 44), 2); chu(-27.6, -12.8, 'giàn phơi', 11, NAU)
# ruộng dưới phải (hai bậc)
pg([(14, 11.6), (34, 10.6), (34.6, 18), (15, 18.6)], (138, 178, 98), KE, 5); pg([(12, 18.6), (34.6, 18), (34, 26.4), (14, 27)], (120, 164, 86), KE, 5)
luong(20, 12.8, 31, 15.6, TR); luong(15.6, 21, 22.6, 24, TI); luong(25, 21, 31.6, 24, DO); bac(16.4, 18.4); bac(18.6, 26.8)
for i in range(5): r(11.9 + i * .5, 12.6, 12.3 + i * .5, 15.2, GO, (90, 56, 32))
# khoảnh rừng mới mở
pg([(-30, 12.6), (-12, 12.4), (-10.6, 23), (-29, 24)], DAT, (150, 110, 70), 2)
for i in range(3): luong_ = (-27.6 + i * 5.4, 15.8, -23.2 + i * 5.4, 21); r(*luong_, (110, 74, 48), (70, 46, 28), 2); [d.line([P(luong_[0] + .3, luong_[1] + k), P(luong_[2] - .3, luong_[1] + k)], fill=(80, 52, 32), width=2) for k in (1, 2, 3, 4)]
for x, z in ((-31.6, 13.8), (-9.4, 21.4), (-14.6, 26), (-32, 20.6)): tron(x, z, 1.2, 1, (212, 172, 112), THAN, 4)
r(-22, 12.8, -18, 14, (134, 92, 60), (70, 44, 26), 2); chu(-20, 23.2, 'đất mới vỡ để trồng thuốc', 11, NAU)
# cổ thụ, rễ
for x, z, R in ((-33.4, -8, 2.8), (-22, -27.6, 2.6), (16, -28.4, 2.8), (28, -28, 2.4), (35, 10, 2.4)):
    for k in range(9): a = math.radians(k * 40 + 12); X, Y = P(x, z); d.line([(X, Y), (X + R * 1.5 * S * math.cos(a), Y + R * 1.3 * S * math.sin(a))], fill=THAN, width=10)
    tron(x, z, R, R * .9, THAN, (70, 44, 26), 3); chu(x, z - .5, 'cổ thụ', 11)
for x, z in ((-34, 28), (-27, 29.4), (-20, 29.6), (-11, 29.4), (9, 29.6), (16, 30), (24, 29.6), (32, 28.6), (-34, 2.6), (34, -6), (9, 23), (-8, 27)): tron(x, z, 1.2, .8, (96, 168, 72), (150, 210, 110))
for x, z in ((-5.4, -12), (5.4, 1.6), (-5.6, 12.4), (8, 11.4), (-7, 17.6), (7.4, 17.6), (5.4, -13.6), (32.6, -8), (-20, 11), (24, 28.4)): tron(x, z, .8, .7, (214, 110, 160), (240, 190, 210))
for s in (-1, 1):
    for z in (-26, -16.4, -5.4, 14.6, 25): tron(s * 4, z, .42, .42, (240, 220, 110), (255, 250, 200))
NG = [(13.4, -11.8), (25.6, -11.8), (14, -4.6), (17, -4.6), (20, -1.4), (23, -1.4), (11.4, -5.6), (-26, -9.8), (-19, -10), (-12, -2.8), (-14.6, 14.4), (-10.6, 15.6), (1.4, 3.6), (18.4, 16.6)]
for x, z in NG: tron(x, z, .42, .42, (250, 250, 255), (30, 90, 60))
chu(0, -31.4, 'lên Đài\nTuyển Người', 12, NAU); chu(0, -28.6, 'vào từ đây', 11, (170, 50, 30)); chu(0, 27.6, 'xuống Làng\nTiều Phu\n(tạm khóa)', 12, NAU)
DS = [(1, 2, -24.6, 172, 57), (2, 9, -20, 303, 45), (3, 30.8, -12.8, 260, 73), (4, 24, -4.8, 326, 107), (5, 26.7, -8.6, 353, 104), (6, 8, -1, 253, 126), (7, 29.8, -.4, 373, 144), (8, -16, 7.2, 110, 172), (9, 0, 8.4, 209, 175), (10, -31, -17.8, 85, 66), (11, -18.6, -7.6, 126, 118), (12, -30.6, -12, 52, 88), (13, 32.6, 14.2, 333, 180), (14, 23.8, 22.6, 300, 226), (15, -28.8, 14.4, 78, 213), (16, -12.4, 22, 144, 218), (17, -33.4, -5, 20, 90), (18, -4, -16.4, 160, 113), (19, -8.6, 14, None, 0), (20, 0, 20, 206, 230)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421; ch = Image.open('gen_ai/ban_do/moc/y_tuong/thung_lung_hoa_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1064)), (34, 36, 44)); o.paste(im, (0, 0)); o.paste(ch, (X2, 74)); q = ImageDraw.Draw(o); q.text((X2, 34), 'ẢNH CHỐT (số trùng với mặt bằng)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Bậc đá từ Đài Tuyển Người xuống', '2  Nhà chữa bệnh mái ngọc, vào được', '3  Chiếu bệnh nhân, tủ thuốc, thuốc treo', '4  Sân tập côn, rào thấp, chừa lối vào', '5  Giá côn', '6  Cọc gỗ tập đánh', '7  Khe đá, thác nhỏ: nguồn của suối', '8  Suối chảy từ đông sang tây', '9  Cầu gỗ rộng bằng mặt đường', '10 Ruộng thuốc ba bậc, kè đá',
       '11 Bậc gỗ nối các tầng, đi lên được', '12 Giàn phơi thuốc, nia', '13 Ruộng nam, bậc trên: cúc trắng', '14 Ruộng nam, bậc dưới: đan sâm, quả đỏ', '15 Khoảnh rừng mới mở, ba luống đất', '16 Gốc cây vừa đốn, củi, xẻng', '17 Cổ thụ, rễ rêu', '18 Cột đèn, cờ xanh như cổng nam Đài', '19 Người Truy Phong Trại sang cãi (em thêm)', '20 Đường đá liền từ bắc xuống nam']
for i, t in enumerate(CHU): q.text((X2 + (i // 10) * 480, 736 + (i % 10) * 29), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/moc/thung_lung_hoa/ban_phac_bo_cuc.png'); print(o.size)
