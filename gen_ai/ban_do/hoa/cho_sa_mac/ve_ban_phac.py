"""Bản phác bố cục 3D - Chợ Sa Mạc, Xích Thành (anh chọn bản 2). py -X utf8 gen_ai/ban_do/hoa/cho_sa_mac/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -43, -33; RX, RZ = 86, 62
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
CAM, KV = (238, 132, 48), (246, 224, 178)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CHỢ SA MẠC, XÍCH THÀNH (nhìn từ trên, 86 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Hồng đất và vàng cát: đi được.  Đỏ sẫm: tường.  Mái sạp vẽ đúng màu vải.  Chấm vàng nhỏ: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
r(-43, -33, 43, 29, DO_); r(-43, -33, 43, -21, (240, 206, 136))
for x, z, a in ((-30, -29, 9), (-6, -30, 12), (20, -28, 11), (33, -30, 8)): X, Y = P(x, z); d.arc([X - a * S, Y - 20, X + a * S, Y + 60], 190, 350, fill=(222, 178, 108), width=4)
r(-12.4, -33, -5.6, -20, (228, 176, 120))
r(-39, -19, -14, -5.6, CAT); r(-39, 5.6, -14.4, 23, CAT)                              # hai sân cát
for z in (-4.8, 4.8): r(-39, z - .3, 43, z + .3, KEM)                              # đường đoàn buôn
for x in (-12.2, -5.8): r(x - .3, -19, x + .3, -4.8, KEM)
# tường, tháp canh, hai cổng
r(-43, -22, -13, -19.4, TUONG, VT, 3); r(-5, -22, 43, -19.4, TUONG, VT, 3); r(-43, -22, -40, -5.6, TUONG, VT, 3); r(-43, 5.6, -40, 25, TUONG, VT, 3)
r(-42.8, -23.4, -37.6, -17.6, (170, 80, 62), VT, 5)
r(-13.6, -22.8, -4.4, -18.8, MAI, VM, 4); d.line([P(-13.6, -20.8), P(-4.4, -20.8)], fill=VANG, width=4)
r(-43, -6.4, -39, 6.4, MAI, VM, 4); d.line([P(-41, -6.4), P(-41, 6.4)], fill=VANG, width=4)
# phố đông: hai nhà đất hai bên lối ra
r(39.4, -19, 43, -6.4, NHA, VN, 4); r(39.4, 6.4, 43, 25, NHA, VN, 4)
# dãy nhà đất phía nam
r(-43, 24.4, 43, 29, (190, 142, 98))
for x0, x1, z in ((-42, -30, 25), (-27, -15, 24.6), (-12, -1, 25), (2, 13, 25.4), (16, 27, 24.6), (30, 42, 25)): r(x0, z, x1, 29, NHA, VN, 3)
def sap(x, z, t, mau, c=(255, 240, 210), w=3.7): r(x - w, z - 2.6, x + w, z + 1.2, mau, VG, 3); r(x - w + .4, z + 1.2, x + w - .4, z + 2.4, GO, VG, 2); chu(x, z - 2.2, t, 12, c)
sap(1.6, -14.6, 'THẢM', MAI); sap(12.4, -14.6, 'GIA VỊ', KV, (110, 40, 30)); sap(23, -14.6, 'ĐÈN ĐỒNG', MAI); sap(33.6, -14.6, 'DAO GĂM', MAI)
sap(-5.6, 14.4, 'LÚA GẠO', CAM); sap(9.4, 14.4, 'DƯA, NHO', CAM); sap(25.4, 14.4, 'NƯỚC UỐNG', KV, (110, 40, 30), 4.4)
r(-.8, -11.6, 4, -9.6, (170, 40, 50), VANG, 3)
# bục đá tròn
tron(8.4, 3.4, 4.1 * S, (224, 190, 146), VN, 3); tron(8.4, 3.4, 3.2 * S, KEM, VN, 3); chu(8.4, 2.9, 'BỤC ĐÁ', 11)
# sân lạc đà
def mang(x0, z0, x1, z1): r(x0, z0, x1, z1, KEM, VN, 3); r(x0 + .4, z0 + .4, x1 - .4, z1 - .4, NUOC)
mang(-37, -9.4, -29.6, -7.6); mang(-26, 7, -19, 8.8)
r(-37, 7, -29, 7.4, GO, VG, 2); r(-35.4, -14.6, -29.4, -13.8, GO, VG, 2)
for x, z in ((-34, 10.6), (-24.4, 11.6), (-34.4, 16.6), (-32.4, -12)): r(x - 1.9, z - .8, x + 1.9, z + .8, (170, 116, 70), VG, 3)
for x, z in ((-29.4, 20.4), (-24.4, 20.4)): r(x - 1.3, z - .6, x + 1.3, z + .6, (150, 50, 40), VG, 3)
for x, z in ((-37.4, 21), (-36, 22), (-20.4, -12.4), (-19, -11.4), (-21.6, -11.2)): r(x - .8, z - .7, x + .8, z + .7, (196, 150, 96), VG, 2)
d.rectangle([*P(2, 19.4), *P(21, 23)], outline=(255, 250, 230), width=2); chu(11.5, 20.6, 'chỗ trống cho sạp người chơi sau này', 11)
for x, z, a in ((-34, -17, 26), (-24.4, -17, 26), (37, -17.4, 14), (-14, 27, 16), (14.6, 27, 18)): tron(x, z, a, (244, 190, 50), (170, 110, 40), 2)
for x, z in ((-37.8, -11.6), (38, 9), (-16.6, 21.8), (31.6, 22.4)): tron(x, z, 9, (200, 60, 70), (120, 30, 40), 2)
for x, z in ((-15.2, -17.6), (-2.8, -17.6), (-37.8, 7.6), (-14, 12.4), (17.4, 15.4), (-37.8, -7)): r(x - .5, z - .9, x + .5, z + .9, (220, 40, 40), VANG, 2)
for x, z in ((-15.6, -6.6), (-15.6, 6.6), (18, -6.6), (18, 7), (35.6, -6.6), (35.6, 7)): tron(x, z, 8, (250, 210, 90), VG, 3)
NG = [(5.8, -11.4), (12.4, -11.2), (23, -11.2), (33.6, -11.2), (-5.6, 17.8), (9.4, 17.8), (25.4, 17.8), (30.6, 17.4), (-28.8, 12), (-22.8, -9.4), (-1, -7.6), (15, -8.6), (-9.6, 19), (13.6, 18.8), (-21, 0), (26, -1.4), (-8.8, -15), (-26.6, 18)]
for x, z in NG: tron(x, z, 6, (255, 255, 255), (120, 30, 30))
chu(-9, -32.4, 'đi Hoàng Sa\n(tạm khóa)', 11, DO); chu(-34.6, -1, 'đi Trạm Lạc Đà\n(tạm khóa)', 11, DO); chu(38, -1.2, 'đi Phố Đá Đỏ', 11); chu(38, .2, '(mở, hai chiều)', 11, (20, 110, 40))
DS = [(1, -30, -2.6, 100, 145), (2, 8.4, .2, 287, 146), (3, -2.9, -14.6, 185, 85), (4, 8.2, -14.6, 247, 87), (5, 18.6, -14.6, 304, 85), (6, 29.2, -14.6, 361, 85), (7, -9.9, 13.8, 190, 202), (8, 5, 13.8, 270, 203), (9, 20.2, 13.8, 350, 200), (10, -31, 13.6, 62, 194), (11, -22.4, 9.8, 126, 180), (12, -27, 19, 78, 251), (13, -17.6, -13.6, 146, 114), (14, -41, -3.6, 16, 104), (15, -41, -20.6, 48, 20), (16, 18, -20.7, 250, 45), (17, -9, -23.4, None, None), (18, -30, -30, 170, 14), (19, -29, -16, 100, 62), (20, 20.6, 26.6, 296, 268)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/cho_sa_mac_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Đường đoàn buôn lát đá, từ tây sang đông', '2  Bục đá tròn hai bậc, bước lên được', '3  Sạp thảm, thảm trải trước sạp', '4  Sạp gia vị', '5  Sạp đèn đồng', '6  Sạp dao găm, phi đao', '7  Sạp lúa gạo', '8  Sạp dưa và nho', '9  Sạp nước có lính gác', '10 Lạc đà hai bướu: nằm nghỉ, uống nước',
       '11 Máng nước (đổ đầy, ảnh đang để cạn)', '12 Yên lạc đà trên giá gỗ', '13 Kiện hàng của đoàn buôn', '14 Cổng tây mái ngói, đi Trạm Lạc Đà', '15 Tháp canh góc tây bắc', '16 Tường thành phía bắc', '17 Cổng bắc đi Hoàng Sa (em thêm)', '18 Cồn cát, gió cuốn cát trên đỉnh', '19 Cây hồ dương lá vàng', '20 Mái nhà đất phía nam, giữ thấp']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/hoa/cho_sa_mac/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
