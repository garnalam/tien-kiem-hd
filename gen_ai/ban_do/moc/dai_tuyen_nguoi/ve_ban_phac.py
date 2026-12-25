import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 15, 20, 74; X0, ZN = -34, -32; RX, RZ = 68, 62
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - b, X + a, Y + b], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – THANH LÂM THÀNH: ĐÀI TUYỂN NGƯỜI (nhìn từ trên, 68 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(18, True))
d.text((20, 42), 'Vàng đất: sân đấu.  Nâu: ván gỗ.  Xám: đường đá.  Xanh ngọc: mái 3D.  Xanh lá: cỏ, cây.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
CO, VAN, DA, NGOC, VIEN, GO, THAN, DAT = (112, 158, 84), (168, 116, 78), (164, 160, 152), (52, 140, 100), (20, 70, 50), (104, 70, 44), (120, 78, 48), (206, 152, 96)
CAY, DO, NAU = (46, 104, 58), (206, 92, 130), (90, 40, 20)
r(-34, -32, 34, 30, CO); r(-34, -32, 34, -29.6, (34, 74, 48))
CZ = 5
# duong da: bac (sau dai), vong hai ben dai, tay, dong, nam
r(-2.8, -32, 2.8, -18.6, DA); r(-11.6, -21, 11.6, -18.2, DA)
for s in (-1, 1): r(min(s * 8.6, s * 11.6), -21, max(s * 8.6, s * 11.6), -5, DA)
r(-34, 2.6, -13, 7.4, DA); r(13, 2.6, 34, 7.4, DA); r(-3, 18, 3, 30, DA)
# san tron
tron(0, CZ, 14 * S, 14 * S, VAN, (90, 62, 40), 3)
for k in range(72):
    a = math.radians(k * 5); X, Y = P(0, CZ); d.line([(X + 10.6 * S * math.cos(a), Y + 10.6 * S * math.sin(a)), (X + 14 * S * math.cos(a), Y + 14 * S * math.sin(a))], fill=(140, 94, 62))
tron(0, CZ, 10.6 * S, 10.6 * S, DAT, (190, 186, 176), 4)
for k in range(48):                                                  # rao coc + re, ho 6 loi
    g = k * 7.5; a = math.radians(g); x, z = 14.3 * math.cos(a), CZ + 14.3 * math.sin(a)
    if any(abs((g - h + 180) % 360 - 180) < t for h, t in ((0, 11), (90, 13), (180, 11), (270, 14), (314, 9), (226, 9))): continue
    tron(x, z, 5, 5, (134, 92, 58), (60, 38, 22), 1)
# co thu
def cothu(x, z, R, t):
    tron(x, z, R * 2.1 * S, R * 1.9 * S, None, (190, 235, 150), 2)
    for k in range(9):
        a = math.radians(k * 40 + 12); X, Y = P(x, z); d.line([(X, Y), (X + R * 1.65 * S * math.cos(a), Y + R * 1.4 * S * math.sin(a))], fill=THAN, width=12)
    tron(x, z, R * S, R * .92 * S, THAN, (70, 44, 26), 3); chu(x, z - .5, t, 12)
for s in (-1, 1): cothu(s * 14.8, -25, 2.6, 'cổ thụ'); cothu(s * 22.4, -14, 3.6, 'cổ thụ')
# khan dai bac re
for s in (-1, 1):
    for i in range(3):
        x, z = s * (15.6 + i * 2.0), -5.6 - i * 2.0; r(x - 2.6, z - .7, x + 2.6, z + .7, (150, 108, 70), (80, 52, 30), 2)
        for k in (-1.5, 0, 1.5):
            if (i + k) % 2 != .5: tron(x + k, z, 5, 5, (250, 250, 255), (30, 90, 60))
    chu(s * 18.6, -3.4, 'khán đài bậc rễ', 11)
# dai giam khao
r(-7.6, -17.6, 7.6, -10.6, (140, 92, 58), (70, 44, 26), 3); r(-6.2, -17.4, 6.2, -12.4, NGOC, VIEN, 3); d.line([P(-6.2, -15), P(6.2, -15)], fill=(170, 235, 190), width=4)
chu(0, -17, 'ĐÀI GIÁM KHẢO', 14); chu(0, -14.4, 'bước lên được', 11)
for i in range(5): r(-2.2, -10.6 + i * .42, 2.2, -10.2 + i * .42, (186, 140, 98), (90, 60, 38))
# nha cay (Thu Oc o xa), dang ky, bia, gia vu khi
for x, z in ((-30, -24), (-26.4, -28)): tron(x, z, 24, 22, (176, 128, 74), (90, 60, 30), 3)
chu(-29, -22, 'chòi cây (xa)', 11)
r(-23.6, 13.6, -18.6, 16.6, (150, 200, 140), (60, 110, 60), 2); chu(-21.1, 14.5, 'bàn ghi danh', 11, (30, 70, 30)); r(-17.8, 16.4, -15.6, 17.4, (150, 104, 64), (70, 44, 26), 2)
for x, z in ((17.4, -1.8), (18.6, -.2), (19.6, 1.4)): tron(x, z, 9, 9, (240, 226, 190), (200, 60, 50), 3)
chu(23.0, -1.2, 'bia tên', 11); r(15.4, 11.4, 18, 12.6, (150, 104, 64), (70, 44, 26), 2); chu(18.6, 13, 'giá cung, côn', 11)
# den, co, day
for x, z in ((-3.6, -24), (3.6, -24), (-12.6, -17), (12.6, -17), (-12.6, -8), (12.6, -8), (-17.4, 1.6), (-17.4, 8.4), (17.4, 8.4), (23, 1.6), (-4, 21.6), (4, 21.6), (-28, 1.6), (28, 8.4), (-6.6, -11.4), (6.6, -11.4)): tron(x, z, 6, 6, (190, 240, 120), (255, 250, 190))
for a, b in (((-19.6, -15), (-7, -16)), ((7, -16), (19.6, -15))):
    (x0, y0), (x1, y1) = P(*a), P(*b); q = [(x0 + (x1 - x0) * t / 20, y0 + (y1 - y0) * t / 20 + 14 * math.sin(math.pi * t / 20)) for t in range(21)]; d.line(q, fill=(220, 190, 120), width=3)
    for t in (6, 13): X, Y = q[t]; d.rectangle([X - 5, Y, X + 5, Y + 18], fill=(60, 170, 100), outline=(230, 210, 110), width=2)
# cay, hoa, da
for x, z in ((-31.6, -13), (-31, -6), (31.6, -27), (25, -28.6), (31.4, -20), (31.8, -8), (-21, -28.8), (8.6, -29), (-8.6, -29), (-31.4, 12), (31.4, 13), (-30, 19), (30, 20)): tron(x, z, 24, 20, CAY, (90, 160, 90))
for x, z in ((-31, 27), (-24, 27.6), (-17, 28), (-10, 28), (10, 28), (17, 28), (24, 27.6), (31, 27)): tron(x, z, 18, 13, (96, 168, 72), (150, 210, 110))
for x, z in ((-8, 22.6), (8, 22.6), (-27, 13), (27, -4), (-13, -13), (13, -13), (6.4, -22.6), (-6.4, -22.6), (-27, -3)): tron(x, z, 12, 10, DO, (240, 170, 190))
for x, z in ((-14, 21.6), (-11.4, 23), (17, 20), (22, 17), (25, 22.6)): tron(x, z, 17, 12, (140, 144, 146), (200, 204, 206))
# nguoi
for x, z in ((-4.4, -13.2), (0, -13.2), (4.4, -13.2), (-5.4, 2.4), (-3, 3.2), (12, 1.2), (-21, 12.6), (-18.4, 13.4), (-16.8, 12.4), (6.4, 13), (-24, 5), (25, 5), (1.6, 23), (-1, -24)): tron(x, z, 6, 6, (250, 250, 255), (30, 90, 60))
chu(0, 5, 'SÂN ĐẤU', 16, (110, 60, 30)); chu(0, 6.4, 'để trống giữa sân cho trận đấu, sự kiện', 11, (110, 60, 30)); chu(-4.2, .2, 'đấu côn thử', 11, (110, 60, 30)); chu(9.2, -.6, 'bắn thử', 11, (110, 60, 30))
chu(0, -31.4, 'đi Hoa Viên Cung', 12, NAU); chu(-28.6, 4.4, 'đi Thụ Ốc', 12, NAU); chu(28.6, 3.6, 'đi Cổng Chính', 12, NAU); chu(28.6, 5.4, 'vào từ đây', 11, (170, 50, 30)); chu(0, 25.6, 'đi Thung Lũng\nHoa', 12, NAU)
DS = [(1, 0, 9.6, 320, 240), (2, 8.6, -14.2, 372, 78), (3, 3.4, -9.4, 345, 146), (4, 1.8, -27, 320, 40), (5, -10.1, -13, 222, 122), (6, -19.6, -17.4, 100, 70), (7, -21.8, -8.6, 128, 146), (8, -30, 6.6, 42, 226), (9, 31.6, 6.4, 596, 226), (10, 1.6, 21, 320, 396), (11, -9.9, 15.1, 182, 320), (12, -14, -16.6, 192, 74), (13, 21, .8, 508, 212), (14, 17.6, 10.8, 498, 272), (15, -24.4, 15, 64, 290), (16, 2, -12.2, 316, 106), (17, -32, -26.6, 22, 88), (18, -10, 20.6, 170, 372), (19, -7.4, 3, None, 0), (20, 29, -30.6, 384, 14)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 632
ch = Image.open('gen_ai/ban_do/moc/y_tuong/dai_tuyen_nguoi_chot.png').convert('RGB').resize((948, 636), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Sân đấu đất nện, vành ván nan quạt', '2  Đài giám khảo mái ngọc, khối 3D', '3  Bậc thang lên đài', '4  Đường bắc sau đài, như ảnh chốt', '5  Lối đá vòng hai bên đài (em thêm)', '6  Bốn cổ thụ, rễ 3D, tán thưa dần', '7  Khán đài bậc rễ, người ngồi xem', '8  Đường đá sang Thụ Ốc', '9  Đường đá từ Cổng Chính vào', '10 Đường xuống Thung Lũng Hoa',
       '11 Rào cọc quấn rễ, hở đúng các lối', '12 Dây thừng treo cờ xanh, bay', '13 Ba bia tên', '14 Giá cung, côn, thùng tên', '15 Bàn ghi danh, hũ, ghế gỗ', '16 Hai đoàn trưởng và người ghi sổ', '17 Chòi trên cây phía Thụ Ốc', '18 Hoa, dương xỉ, đá rêu, bụi thấp', '19 Thí sinh đấu côn, bắn bia (em thêm)', '20 Khói mỏng ở xa sau rừng']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/moc/dai_tuyen_nguoi/ban_phac_bo_cuc.png'); print(o.size)
