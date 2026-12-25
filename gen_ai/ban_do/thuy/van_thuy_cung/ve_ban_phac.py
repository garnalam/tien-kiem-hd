"""Ban phac bo cuc 3D - Van Thuy Cung (anh chot: ban 2). py -X utf8 gen_ai/ban_do/thuy/van_thuy_cung/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -34; RX, RZ = 82, 62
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
NUOC, DA, DAL, VDA, LAM, VIENL = (30, 128, 150), (214, 204, 188), (232, 224, 210), (150, 140, 126), (44, 74, 138), (20, 36, 76)
GO, VG, TOI, DO, XAM, THEM, HO = (206, 150, 100), (104, 62, 34), (50, 46, 60), (170, 40, 30), (128, 126, 124), (236, 206, 150), (60, 196, 206)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – VÂN THỦY CUNG (nhìn từ trên, 82 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Kem: sân đá, đi được.  Nâu: cầu gỗ.  Lam đậm: mái ngói.  Ngọc: hồ tập.  Chấm vàng: đèn.  Chấm trắng: người.  Nâu nhạt: em thêm.', fill=(200, 200, 210), font=F(14))
r(-41, -34, 41, 28, NUOC)
for i in range(60):
    x, z = -39 + (i * 17 % 77), -30 + (i * 11 % 57); d.line([P(x, z), P(x + 1.8, z)], fill=(96, 176, 190), width=2)
def lat(x0, z0, x1, z1, c=DA):
    r(x0, z0, x1, z1, c, VDA, 3)
    for z in range(int(z0) + 2, int(z1), 2): d.line([P(x0 + .2, z), P(x1 - .2, z)], fill=(196, 186, 170))
# nui da suong phia tay bac (phong nen)
for x, z, a in ((-36, -32.6, 40), (-28, -33.2, 30), (30, -33.4, 26)): tron(x, z, a, 18, (96, 130, 110), (70, 100, 84)); tron(x - 1, z + .6, a + 8, 8, (236, 240, 244))
# san chinh
lat(-32, -19, 32, 14)
for x in (-32, 32): d.line([P(x, -19), P(x, 14)], fill=(250, 250, 250), width=4)
d.line([P(-32, 14), P(-21, 14)], fill=(250, 250, 250), width=4); d.line([P(21, 14), P(32, 14)], fill=(250, 250, 250), width=4)
# bac nam xuong ho
for i in range(5): r(-21 + 0, 14 + i * .8, 21, 14.8 + i * .8, (222 - i * 12, 212 - i * 10, 196 - i * 6), VDA, 1)
chu(0, 15, 'BẬC ĐÁ XUỐNG HỒ', 12, TOI)
# nen cao + cung
lat(-18, -31, 18, -19, DAL); r(-18, -20.4, -3, -19, (200, 190, 172), VDA, 2); r(3, -20.4, 18, -19, (200, 190, 172), VDA, 2)
for i in range(5): r(-3, -23 + i * .8, 3, -22.2 + i * .8, (226 - i * 8, 216 - i * 8, 200 - i * 6), VDA, 1)
r(-10, -31, 10, -24.4, LAM, VIENL, 4); r(-16.5, -30, -10, -25.4, (60, 96, 166), VIENL, 3); r(10, -30, 16.5, -25.4, (60, 96, 166), VIENL, 3)
d.line([P(-10, -27.6), P(10, -27.6)], fill=(230, 190, 90), width=4); chu(0, -30.4, 'CHÍNH ĐIỆN', 13); chu(0, -28.4, '(ba tầng mái)', 11)
chu(-13.3, -28.6, 'điện phụ', 11); chu(13.3, -28.6, 'điện phụ', 11)
for x in (-16.4, 16.4): tron(x, -23, 30, 24, (240, 160, 190), (250, 210, 225))
for x in (-7.4, 7.4): tron(x, -22.2, 13, 11, (60, 120, 70), (40, 90, 50))
r(-1.2, -18.6, 1.2, -17, (180, 140, 60), (110, 80, 30), 2)
# ho tap
r(-10, -13, 10, 2, (168, 158, 142), VDA, 3); r(-8.6, -11.6, 8.6, .6, HO, (40, 150, 170), 3)
for (a, b, c, e) in ((-3, -11.6, 3, -9.4), (-3, -1.6, 3, .6), (-8.6, -7, -6.4, -3), (6.4, -7, 8.6, -3)): r(a, b, c, e, (120, 220, 226), (40, 150, 170), 1)
tron(0, -5, 34, 26, None, (230, 250, 250), 2); chu(0, -8.3, 'HỒ TẬP DƯỚI NƯỚC', 12, TOI)
# bia da: 4 cot x 6 hang
for x in (-27, -21.4, 21.4, 27):
    for z in (-14.6, -10.6, -6.6, -2.6, 1.4, 5.4): r(x - 1.1, z - .45, x + 1.1, z + .45, (150, 150, 156), (80, 80, 90), 2)
chu(-24.2, 7.4, '24 bia đá trơn\n(trăm điều luật)', 11, TOI); chu(24.2, 7.4, '', 11)
# kho tren nen rieng giua nuoc
lat(21, -32, 39, -21, (196, 192, 186)); r(24, -31.4, 36, -25, (150, 148, 146), (90, 90, 94), 4); r(25, -31.4, 35, -28.6, LAM, VIENL, 3)
r(28.6, -25.4, 31.4, -24.6, (100, 60, 34), (60, 34, 20), 3); chu(30, -28, 'KHO NIÊM PHONG', 11)
r(18, -23.6, 21, -21.4, (120, 120, 124), (70, 70, 74), 2); d.line([P(19.5, -23.6), P(19.5, -21.4)], fill=(40, 40, 44), width=3); chu(19.6, -21, 'cổng sắt', 10, TOI)
# thuy ta tay bac + cau go
r(-40, -30, -32, -23, GO, VG, 3); r(-39.4, -29.6, -32.6, -25, LAM, VIENL, 3); r(-35, -23, -32, -19, GO, VG, 2)
chu(-36, -29, 'thủy tạ', 11)
# ben dong
r(32, -6, 41, 4, GO, VG, 3)
for z in range(-5, 4): d.line([P(32.2, z), P(40.8, z)], fill=(176, 120, 76))
def thuyen(x, z, w, h, mai=None):
    T = lambda a, b: P(x + a, z + b); d.polygon([T(-w / 2, 0), T(-w * .36, -h / 2), T(w * .36, -h / 2), T(w / 2, 0), T(w * .36, h / 2), T(-w * .36, h / 2)], fill=(130, 74, 44), outline=(70, 38, 24))
    if mai: r(x - w * .22, z - h * .4, x + w * .22, z + h * .3, mai, (60, 80, 140), 2)
thuyen(36.6, -8.4, 8, 2.6, (230, 236, 250)); thuyen(36.6, 6.4, 8, 2.6, (230, 236, 250)); thuyen(-37, -21.6, 6, 2.2, (230, 236, 250))
thuyen(-14, 20.4, 6.4, 2.2, (230, 236, 250)); thuyen(14, 20.4, 6.4, 2.2, (230, 236, 250))
# em them: gia binh khi, chieu chep luat, lu huong
for x in (-30.4, 30.4): r(x - .5, -3, x + .5, 3, THEM, VG, 2)
for x in (-24.2, 24.2): r(x - 1.4, 9.6, x + 1.4, 11.6, THEM, VG, 2)
# sen goc nam
for x, z in ((-38, 18), (-35, 24), (-29, 25), (38, 18), (35, 24), (29, 25), (-38, 6), (39, 12)): tron(x, z, 17, 11, (84, 160, 90), (50, 110, 70)); tron(x + .3, z, 5, 5, (250, 170, 200))
for x, z in ((-11, -13.6), (11, -13.6), (-11, 2.6), (11, 2.6), (-4, -18), (4, -18), (-32, -19), (32, -19), (-32, 14), (32, 14), (32.4, -5.4), (32.4, 3.4), (22, -21), (38, -21)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for x, z in ((-25, -19.4), (-19, -19.4), (19, 14.4), (-19, 14.4), (-32, -9), (32, -9)): r(x - .45, z - .9, x + .45, z + .9, (240, 244, 255), (70, 100, 190), 3)
NG = [(0, -17), (-2, -5), (2, -7), (-4, -3), (4, -4), (-6, 6), (-4, 6.6), (5, 6), (7, 6.6), (-24.2, 10), (24.2, 10), (-30, 0), (19.6, -20.4), (20.4, -22.4), (34, -2), (-34, -21), (0, 12.6), (-12, 10), (11.6, -14.8), (0, -26), (14, 16.6)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
chu(37, -1.6, 'thuyền đi\nĐài Tuyển Người', 11, DO); chu(-36.4, -17, 'thuyền đi Sương Hồ', 11, TOI); chu(-36.4, -15.6, '(tạm khóa)', 11, DO); chu(0, 21.6, 'bến đò, không phải lối ra', 11, TOI)
DS = [(1, 0, -32.6, 210, 22), (2, 0, -21, 210, 70), (3, -9, -12, 170, 115), (4, -24.2, -16.8, 95, 95), (5, 34, -33, 380, 40), (6, 18.4, -25, 317, 60),
      (7, -38, -31.6, 30, 48), (8, 39, -7.6, 400, 125), (9, -19, 15.4, 120, 212), (10, -14, 22.6, 125, 232), (11, -18.6, -27, 150, 12), (12, -26, -21.2, 70, 50),
      (13, -38, 21, 15, 262), (14, 8, 9, 230, 185), (15, -6, -14, 0, 0), (16, -30.4, -5, 0, 0), (17, -21, 11.4, 0, 0), (18, 2.6, -16.4, 0, 0), (19, -30, -33.4, 0, 0)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/van_thuy_cung_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Chính điện ba tầng mái, hai điện phụ', '2  Nền cao, bậc giữa lên điện', '3  Hồ tập: đệ tử múa trượng dưới nước', '4  Bốn dãy bia đá trơn (trăm điều luật)', '5  Kho niêm phong, cửa xích, nền riêng',
       '6  Cổng sắt, lối duy nhất vào kho', '7  Thủy tạ, bến thuyền đi Sương Hồ', '8  Bến đông, thuyền về Đài Tuyển Người', '9  Bậc đá rộng xuống hồ', '10 Hai đò đậu (bến cụt)',
       '11 Hoa đào, tùng cảnh bên điện', '12 Cờ sóng, đèn đá vàng', '13 Sen ở góc hồ (nước ngọt)', '14 Sân trống tập trượng từng cặp', '15 Trầm Uyên đứng mép hồ xem tập (em thêm)',
       '16 Giá trượng hai bên sân (em thêm)', '17 Chiếu đệ tử mới chép luật (em thêm)', '18 Lư hương trước bậc điện (em thêm)', '19 Núi đá, sương phía tây bắc (Sương Hồ)', '']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/van_thuy_cung/ban_phac_bo_cuc.png'); print(o.size)
