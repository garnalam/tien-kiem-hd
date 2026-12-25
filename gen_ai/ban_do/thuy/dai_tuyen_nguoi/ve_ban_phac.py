"""Ban phac bo cuc 3D - Dai Tuyen Nguoi cua Thuy Do (anh chot: ban 3). py -X utf8 gen_ai/ban_do/thuy/dai_tuyen_nguoi/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -36; RX, RZ = 82, 72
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
BIEN, SAU, DA, DAL, LAM, VIENL, GO, VG = (28, 112, 152), (16, 78, 116), (190, 186, 178), (214, 210, 200), (44, 74, 138), (20, 36, 76), (196, 132, 82), (104, 62, 34)
TOI, DO, XAM = (50, 46, 60), (170, 40, 30), (120, 116, 112)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐÀI TUYỂN NGƯỜI, THỦY ĐÔ (nhìn từ trên, 82 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xám: đá, đi được.  Nâu: sàn gỗ, đi được.  Lam đậm: mái ngói.  Xanh: nước.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
CZ = 4.; R1, RN, RT, RV = 10.6, 17.2, 17.0, 22.4            # tam dai, ban kinh dai, mep trong vong, khan dai, mep ngoai vong
r(-41, -36, 41, 36, BIEN); tron(0, CZ, 17.2 * S, 17.2 * S, SAU)
for i in range(70):
    x, z = -40 + (i * 37 % 80), -35 + (i * 29 % 70); d.line([P(x, z), P(x + 1.6, z)], fill=(70, 150, 184), width=2)
pol = lambda R, g: (R * math.cos(math.radians(g)), CZ + R * math.sin(math.radians(g)))      # 0 = dong, 90 = nam, 180 = tay
def cung(R0, R1_, a, b, c, o=None, w=3): da_giac([pol(R0, a + (b - a) * i / 40) for i in range(41)] + [pol(R1_, b - (b - a) * i / 40) for i in range(41)], c, o, w)
# vong ngoai: hai canh tay
cung(17.2, 22.4, -38, 80, DA, XAM, 4); cung(17.2, 22.4, 100, 222, DA, XAM, 4)
# ke bac + cau
r(-41, -36, 14, -23, DA, XAM, 4); r(-27, -24, -8.4, -15, DA, XAM, 4); r(-26.8, -25, -8.6, -22, DA); r(-3.4, -24, 3.4, -5.6, DA, XAM, 3); r(-3.2, -36, 3.2, -6, DAL); r(-3.4, 13, 3.4, 36, DA, XAM, 3); r(-3.2, 13, 3.2, 36, DAL)
# san go noi vong tay voi nen nha giam khao, ben do
r(-21.4, -15.4, -14.2, -8.2, GO, VG, 3); r(-41, -14.6, -21.4, -10.6, GO, VG, 3)
for i in range(12): z = -14.6 + i * .6; d.line([P(-21.2, z), P(-14.4, z)], fill=VG, width=1)
for i in range(6): z = -14 + i * .6; d.line([P(-40.8, z), P(-21.6, z)], fill=VG, width=1)
# dai
tron(0, CZ, R1 * S, R1 * S, DA, XAM, 5); tron(0, CZ, 8.6 * S, 8.6 * S, DAL, (150, 160, 184), 3); r(-3.1, -7.6, 3.1, -5.4, DAL); r(-3.1, 13.2, 3.1, 15.4, DAL)
for k in range(3):
    q = [P(-6.5 + i * .4, CZ + 2.6 + k * 1.5 + 1.1 * math.sin(i * .36 + k)) for i in range(33)]; d.line(q, fill=(140, 158, 190), width=6, joint='curve')
# khan dai cong
cung(14.6, 18.6, -26, 40, LAM, VIENL, 4); cung(14.6, 18.6, 140, 206, LAM, VIENL, 4)
for a, b in ((-26, 40), (140, 206)):
    d.line([P(*pol(16.6, a + (b - a) * i / 30)) for i in range(31)], fill=(230, 190, 90), width=4); [d.line([P(*pol(14.6, g)), P(*pol(18.6, g))], fill=VIENL, width=1) for g in range(a, b + 1, 6)]
    cung(13.6, 14.6, a, b, GO, VG, 2)
# nha giam khao
r(-24.6, -23.4, -11.4, -17.4, LAM, VIENL, 4); d.line([P(-24.6, -20.4), P(-11.4, -20.4)], fill=(230, 190, 90), width=4); chu(-18, -22.6, 'NHÀ GIÁM KHẢO', 13); r(-20, -17.2, -16, -14.8, (170, 166, 160), XAM, 2)
for i in range(3): d.line([P(-20, -16.6 + i * .6), P(-16, -16.6 + i * .6)], fill=XAM, width=1)
def thuyen(x, z, w, h, buom):
    da_giac([(x - h / 2, z), (x - h / 4, z - w / 2), (x + h / 2.4, z - w / 2), (x + h / 2, z), (x + h / 2.4, z + w / 2), (x - h / 4, z + w / 2)], (130, 74, 44), (70, 38, 24), 3); buom and da_giac([(x - 1.6, z - w * .7), (x + 1.2, z - w * .5), (x + 1.2, z + w * .6), (x - 1.6, z + w * .7)], (240, 226, 196), (110, 100, 90), 2)
thuyen(21, -29, 3.4, 9, 1); thuyen(33.6, -24.6, 4.2, 11, 1); thuyen(-33, -8.4, 2.4, 6, 0)
# cay, hang, trong, gia vu khi
for x, z, a in ((-37, -29, 30), (-30.6, -31.6, 34), (-24, -33.6, 26), (-10, -32.6, 24)): tron(x, z, a, a * .85, (240, 160, 190), (250, 210, 225))
for x, z in ((8, -26), (9.8, -26), (8.9, -27.6), (-7, -26)): r(x - .7, z - .7, x + .7, z + .7, (176, 116, 66), VG, 2)
tron(-7.2, -2.6, 11, 11, (200, 70, 60), VG, 3); r(6.2, -3.4, 8.4, -2.4, GO, VG, 2)
for x, z in ((-4.4, -21), (4.4, -21), (-4.4, -8.4), (4.4, -8.4), (-4.4, 17), (4.4, 17), (-4.4, 29), (4.4, 29), pol(21.8, 12), pol(21.8, 60), pol(21.8, 168), pol(21.8, 120), (-25.6, -16), (-9.6, -16), (-39, -15.4)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for g in (-62, -118, 28, 152, 62, 118): x, z = pol(10.9, g); r(x - .45, z - .9, x + .45, z + .9, (240, 244, 255), (70, 100, 190), 3)
for x, z in ((-9, 17.4), (-12.6, -2.4), (9.6, 17.8), (12.4, -4.6), (13, 12.6), (-13.2, 11.6), (27, -14), (30.6, -10), (-30, 6), (30, 30), (-29, 31), (-14, 33), (16, 32)): r(x - .5, z - .5, x + .5, z + .5, (255, 206, 110), (150, 80, 40), 2)
tron(9.2, -8.6, 9, 7, None, (190, 230, 240), 2); tron(8.6, -9.4, 5, 4, None, (190, 230, 240), 2)
NG = [(-19.6, -18.6), (-16.4, -18.6), (-14.2, -17), (-21.8, -16.4), (-3.6, 2.2), (2.2, 2), (0, -2.6), (-6.2, -1.4), (-1.8, -12), (1.8, 20), (-1.6, 27), (-17.6, -10.6), (-31.4, -12.4), (5.4, -27.4), (-5.8, -24.6), pol(20.6, 20), pol(20.4, 55), pol(20.6, 160), pol(20.2, 112), pol(20.2, -32)]
NG += [pol(14.9, g) for g in (-18, -6, 6, 18, 30, 150, 162, 174, 186, 198)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
def loi(x, z, t): chu(x, z, t, 11, TOI); chu(x, z + 1.2, '(tạm khóa)', 11, DO)
chu(0, -34.6, 'từ Bến Cảng\nvào từ đây', 12, DO); loi(0, 32.6, 'đi Phố Kênh'); loi(-36.4, -14, 'đi Vân Thủy Cung')
chu(0, 4.2, 'ĐÀI ĐẤU', 15, TOI); chu(0, 10.4, 'giữa đài để trống cho sự kiện', 10, TOI); chu(-17.4, 26.8, 'đường đá vòng ngoài,\nđi được hết vòng', 11); chu(26, -17.6, 'biển, thuyền đậu', 11)
DS = [(1, 0, 7.8, 317, 205), (2, -8.8, 9.8, 200, 235), (3, 2, -15, 320, 80), (4, 2, 23.4, 322, 330), (5, -16.4, 4, 100, 205), (6, 16.4, 4, 528, 205), (7, *pol(20.4, 90 + 28), 62, 290), (8, -11.6, -22.6, 178, 45), (9, -18, -14, 192, 112), (10, -27, -12.6, 20, 100), (11, -30.4, -8.4, 62, 125), (12, 33.6, -22, 540, 40), (13, -4.4, -18, 250, 90), (14, *pol(12.6, -62), 388, 115), (15, 12.4, -7, 426, 78), (16, -8.8, -3.4, 232, 165), (17, 8.2, -1.2, 400, 165), (18, -34, -29, 88, 30), (19, 10.6, -24.6, 368, 32), (20, 10.4, -10, 470, 150)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 1.5
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/dai_tuyen_chot.png').convert('RGB').resize((948, 636), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Đài đấu tròn, nền đá khảm sóng', '2  Vành nước sâu quanh đài, có cá biển', '3  Cầu đá bắc, từ Bến Cảng vào', '4  Cầu đá nam, xuống Phố Kênh', '5  Khán đài cong tây, người ngồi xem', '6  Khán đài cong đông', '7  Đường đá vòng ngoài, lan can, trụ', '8  Nhà giám khảo, hai đoàn trưởng', '9  Bậc thang, sàn gỗ nối vòng tây (em thêm)', '10 Bến đò đi Vân Thủy Cung',
       '11 Đò nhỏ có mui', '12 Hai thuyền buồm, nhấp nhô theo sóng', '13 Cột đèn, dọc hai cầu', '14 Cờ sóng trắng lam, phất gió', '15 Đèn vuông thả nổi, trôi nhẹ', '16 Trống trận (em thêm)', '17 Giá trượng, quạt thi đấu (em thêm)', '18 Cây hoa hồng, trồng trên kè', '19 Hàng hóa từ cảng chở sang', '20 Chỗ bọt sủi lạ dưới nước (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/dai_tuyen_nguoi/ban_phac_bo_cuc.png'); print(o.size)
