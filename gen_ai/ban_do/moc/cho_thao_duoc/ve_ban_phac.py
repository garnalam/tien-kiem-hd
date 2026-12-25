import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 15, 20, 74; X0, ZN = -34, -32; RX, RZ = 68, 60
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - b, X + a, Y + b], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def da_giac(q, c, o=None, w=3): d.polygon([P(*p) for p in q], fill=c); o and d.line([P(*p) for p in q + q[:1]], fill=o, width=w, joint='curve')
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – THANH LÂM THÀNH: CHỢ THẢO DƯỢC (nhìn từ trên, 68 × 60 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xanh ngọc: mái ngói 3D.  Xanh lá sáng: mái lá.  Nâu: gỗ.  Xám: sân đá.  Chấm xanh: trúc.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
CO, DA, DAL, NGOC, VIEN, GO, THAN = (112, 158, 84), (164, 160, 152), (196, 192, 182), (52, 140, 100), (20, 70, 50), (104, 70, 44), (120, 78, 48)
LA, VLA, BAN, CAY, HONG, TRANG, NAU = (128, 186, 78), (62, 110, 44), (190, 134, 82), (46, 104, 58), (226, 110, 160), (240, 240, 226), (90, 40, 20)
r(-34, -32, 34, 28, CO); r(-34, -32, 34, -27, (34, 74, 48))
# san da, loi bac, loi nam
da_giac([(-3.4, -32), (3.4, -32), (3.6, -19), (6, -10.6), (17, -10.6), (18.4, -6), (24.6, -4), (25.4, 4), (27, 7), (27, 17), (9, 18.4), (5.4, 20), (5.4, 28), (-5.4, 28), (-5.4, 20), (-9, 18.4), (-27, 16.6), (-27, 5), (-24.6, 2), (-24.6, -8.6), (-9, -13), (-3.6, -19)], DA, (126, 122, 114), 2)
r(-2.6, -32, 2.6, 28, DAL)
# rung truc hai ben loi bac
for s in (-1, 1):
    for i in range(26):
        x = s * (4.6 + (i * 37 % 60) / 10); z = -31 + (i * 53 % 110) / 10
        if s < 0 and x < -8.4 and z > -27 or s > 0 and z > -23.4: continue
        X, Y = P(x, z); d.ellipse([X - 4, Y - 4, X + 4, Y + 4], fill=(96, 168, 72), outline=(30, 80, 40))
def cothu(x, z, R, t):
    tron(x, z, R * 1.95 * S, R * 1.7 * S, None, (190, 235, 150), 2)
    for k in range(9):
        a = math.radians(k * 40 + 12); X, Y = P(x, z); d.line([(X, Y), (X + R * 1.5 * S * math.cos(a), Y + R * 1.25 * S * math.sin(a))], fill=THAN, width=12)
    tron(x, z, R * S, R * .9 * S, THAN, (70, 44, 26), 3); chu(x, z - .6, t, 12)
cothu(-21, -20.6, 4.8, 'CỔ THỤ TÂY'); cothu(-10, -24.4, 2, ''); cothu(28.4, -20, 4.4, 'CỔ THỤ ĐÔNG')
# nha thuoc
r(6.4, -14.2, 18.6, -11.2, (206, 202, 190), (110, 108, 100), 2); r(5.6, -22, 19.4, -13.6, NGOC, VIEN, 4); d.line([P(5.6, -18), P(19.4, -18)], fill=(170, 235, 190), width=4)
chu(12.5, -21, 'NHÀ THUỐC', 15); chu(12.5, -16.8, 'quầy mở, khối 3D', 11)
for i in range(2): r(8.6, -11.4 + i * .5, 16.4, -11 + i * .5, (206, 202, 190), (110, 108, 100))
# dong go cam ban
for i in range(6): r(20.6, -11.8 + i * .75, 29.6, -11.2 + i * .75, (164, 108, 66), (90, 54, 30), 1)
q = [P(19.4, -6), P(22.4, -5.4), P(26, -5.3), P(30.6, -6)]; d.line(q, fill=(236, 210, 150), width=5, joint='curve')
for X, Y in (q[0], q[-1]): d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=GO, outline=(240, 220, 170))
chu(25, -14.2, 'đống gỗ, chăng dây', 11)
# gian phoi
for z in (-12.2, -9.6):
    d.line([P(-19.4, z), P(-9.6, z)], fill=(120, 80, 46), width=6)
    for k in range(12): tron(-19 + k * .82, z + .5, 4, 7, ((96, 160, 70), (214, 180, 80), (96, 160, 70), (160, 110, 190))[k % 4])
chu(-14.5, -14.2, 'giàn phơi', 11)
# bon sap mai la, moi sap dung rieng
def sap(x, z, w, h, t, ban=1):
    r(x - w / 2, z - h / 2, x + w / 2, z + h / 2 - .9, LA, VLA, 3); d.line([P(x - w / 2, z - .5), P(x + w / 2, z - .5)], fill=(206, 240, 150), width=3)
    for k in range(int(w)): X, Y = P(x - w / 2 + k + .5, z + h / 2 - .9); d.polygon([(X - 8, Y), (X + 8, Y), (X, Y + 9)], fill=LA, outline=VLA)
    r(x - w / 2 + .3, z + h / 2 - .2, x + w / 2 - .3, z + h / 2 + 1.1, BAN, (80, 50, 30), 2); chu(x, z - h / 2 + .4, t, 12, (30, 60, 20))
sap(-18, -2.6, 8.4, 5.6, 'SẠP LỌ THUỐC'); sap(-20.6, 9.4, 8.4, 5.6, 'SẠP NẤM, QUẢ'); sap(19, 1.4, 8.4, 5.6, 'SẠP SÂM, CỦ'); sap(21, 13, 8.4, 5.4, 'SẠP HOA KHÔ')
for x, z, c in ((-12.4, 0, (150, 100, 190)), (-15.2, 12.4, (200, 60, 70)), (-25.8, 12.6, (110, 70, 170)), (-15, 10.6, (236, 220, 190)), (13.4, 3.6, (214, 180, 120)), (24.6, 4.6, (240, 170, 60)), (26, 4, (210, 60, 70)), (15.6, 15, (240, 170, 60))): tron(x, z, 10, 8, c, (110, 70, 40), 2)
r(9.4, -6.4, 13.4, -4.6, BAN, (80, 50, 30), 2); chu(11.4, -4.4, 'bàn giã thuốc', 10, NAU)
for x, z in ((-8.4, -8.2), (-8.2, -5.8)): tron(x, z, 13, 10, (214, 186, 130), (130, 90, 50))
chu(-8.2, -4.9, 'nia phơi', 10, NAU)
# den, hoa, da, bui
for x, z in ((-6.4, 19.4), (6.4, 19.4), (7, -13.4), (18, -13.4), (-14.4, -1.2), (-17, 10.8), (15.4, 2.6), (25.4, 14.2), (-4.6, -17), (4.6, -17)): tron(x, z, 6, 6, (250, 220, 90), (255, 250, 190))
for x, z, c, k in ((-26.4, 20.4, HONG, 1.5), (-22, 21.6, HONG, 1.1), (27.4, 18.6, HONG, 1), (-14.6, 20.6, TRANG, 1), (12.4, 20.4, TRANG, 1), (19, 20.8, TRANG, .8), (-28.6, -11, TRANG, 1), (-27.6, 2.6, TRANG, .8), (5, -16, HONG, .9), (-5.2, -20.6, HONG, .9), (19.8, -5, TRANG, .7), (29, 3, TRANG, .9), (5.2, -12.6, TRANG, .7)): tron(x, z, 14 * k, 11 * k, c, (250, 235, 235))
for x, z, a in ((-17.4, 23.6, 1.5), (-12, 24.2, 1.1), (16, 24, 1.2), (21.6, 23.6, 1.4), (26.4, 24.4, 1.1), (-13.4, -18, 1), (18, -8, .9), (30.6, -1.6, 1.3)): tron(x, z, 17 * a, 13 * a, (140, 144, 146), (200, 204, 206))
for x, z in ((-31.6, -26), (-27, -29.6), (-15.4, -30), (20, -29), (25, -29.6), (32, -28), (-33, -6), (33, -8), (-33, 8), (33, 9), (-32.6, 17)): tron(x, z, 24, 20, CAY, (90, 160, 90))
for x, z in ((-31, 25.6), (-24, 26.4), (-8, 25.8), (8.4, 25.8), (30, 25.6)): tron(x, z, 18, 13, (96, 168, 72), (150, 210, 110))
tron(16.2, 17.2, 12, 8, (226, 140, 70), (120, 60, 30)); chu(16.2, 17.8, 'chó ngủ', 10, NAU)
# nguoi
for x, z in ((12.5, -14.6), (-19, .2), (-22, 12), (19.6, 4), (22, 15.6), (-13.4, 3), (12, 5.8), (14.6, 12.6), (10, -7.6), (21.6, -3.6), (23.4, -3.4), (-3, -9), (4.4, 8), (-9.6, 14), (2.6, 22.6)): tron(x, z, 6, 6, (250, 250, 255), (30, 90, 60))
chu(0, 1, 'SÂN CHỢ\nđể trống, đi lại thoải mái', 13, NAU); chu(0, -30.8, 'đi Rừng Trúc', 11, NAU); chu(0, -29.4, '(tạm khóa)', 11, (170, 50, 30)); chu(0, 24.4, 'đi Cổng Chính', 12, NAU); chu(0, 25.8, 'vào từ đây', 11, (170, 50, 30))
DS = [(1, 18.4, -21, 416, 50), (2, 17.6, -11.8, 404, 124), (3, -24.6, -17.2, 72, 60), (4, 31, -16.6, 570, 62), (5, -8, -28.4, 250, 40), (6, 0, -22.6, 296, 62), (7, 29.8, -9, 566, 150), (8, -19.8, -8.2, 160, 120), (9, -22.8, -4, 66, 150), (10, -25.6, 7.4, 48, 220), (11, 24, 0, 506, 208), (12, 26, 11.6, 586, 246), (13, 0, 5, 300, 300), (14, -6.4, 17.4, 229, 356), (15, 13.6, -7.4, 428, 194), (16, 18, 16.6, 548, 372), (17, -29, 21.6, 52, 372), (18, 24.2, 21.6, 530, 404), (19, 24.8, -2.2, None, 0), (20, 6, 7, None, 0)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 1.5
ch = Image.open('gen_ai/ban_do/moc/y_tuong/cho_thao_duoc_chot.png').convert('RGB').resize((948, 636), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Nhà thuốc mái ngọc, khối 3D, đầu mái cuộn', '2  Quầy mở, bậc đá, chum, chậu hoa', '3  Cổ thụ tây, rễ rêu 3D', '4  Cổ thụ đông, rễ ôm đống gỗ', '5  Rừng trúc 3D, lá rung', '6  Lối bắc, tạm khóa tới khi có Rừng Trúc', '7  Đống gỗ 3D, dây thừng chắn ngang', '8  Giàn phơi: bó thuốc 3D đung đưa', '9  Sạp lọ thuốc, mái lá 3D', '10 Sạp nấm, quả mọng',
       '11 Sạp sâm, củ, cối giã', '12 Sạp hoa khô, khoai', '13 Sân chợ đá lát, để trống', '14 Hai trụ đèn lối nam', '15 Bàn giã thuốc nhỏ', '16 Chó ngủ, bụng phập phồng', '17 Khóm hoa hồng, hoa trắng', '18 Đá rêu, bụi thấp mép nam', '19 Hai thợ rèn Kim đứng trước dây (em thêm)', '20 Người bán, người mua đi lại']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/moc/cho_thao_duoc/ban_phac_bo_cuc.png'); print(o.size)
