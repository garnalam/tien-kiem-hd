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
def da_giac(q, c, o=None, w=3): d.polygon([P(*p) for p in q], fill=c); o and d.line([P(*p) for p in q + q[:1]], fill=o, width=w, joint='curve')
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
BIEN, NONG, DA, DAL, LAM, VIENL, GO, VG = (28, 112, 152), (60, 160, 176), (190, 186, 178), (214, 210, 200), (44, 74, 138), (20, 36, 76), (196, 132, 82), (104, 62, 34)
CAT, CO, TOI, DO = (232, 206, 150), (120, 168, 92), (50, 46, 60), (170, 40, 30)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – BẾN CẢNG, THỦY ĐÔ (nhìn từ trên, 82 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xám: bờ kè đá.  Nâu: cầu tàu (đi ra được).  Xanh: nước.  Vàng nhạt: cát.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
r(-41, -34, 41, 28, BIEN)
for i in range(60): x, z = -40 + (i * 37 % 80), -33 + (i * 23 % 26); d.line([P(x, z), P(x + 1.6, z)], fill=(70, 150, 184), width=2)
for x, z, a in ((-26, -33, 3), (-4, -33.4, 4), (20, -33.2, 3)): tron(x, z, a * 22, 15, CO, (110, 130, 110))
da_giac([(30, -8), (34, -13), (41, -17), (41, 28), (31, 28), (32, 14)], NONG); da_giac([(31, -5), (35, -10), (41, -13), (41, 18), (36, 19), (31, 12)], CAT); da_giac([(31, 4), (41, 5), (41, 17), (36, 18), (31, 11)], CO)
# bo ke
r(-30, -8, 32.6, 11, DA, (120, 116, 112), 4); r(-41, -22, -19, -6, DA, (120, 116, 112), 4); r(-19.2, -8, -18, -6, DA); r(-9.6, 11, 10.8, 28, DA, (120, 116, 112), 4); r(-9.4, 10, 10.6, 12, DA)
r(-41, 24, -9.6, 28, DA, (120, 116, 112), 4); r(10.8, 24, 32, 28, DA, (120, 116, 112), 4); r(-9.4, 24.2, 10.6, 28, DA)
r(-5, -5, 6.2, 28, DAL); [tron(.6, z, 34, 24, None, (150, 160, 180), 3) for z in (15.6, 22)]
r(31, -1.6, 41, 4, (222, 190, 130)); r(-39, 0.4, -29.6, 6, GO, VG, 3)
for z in range(6): d.line([P(-39, 1 + z * .9), P(-29.6, 1 + z * .9)], fill=VG, width=1)
# cau tau
def cau(x, z0, w, t=''):
    r(x - w / 2, z0, x + w / 2, -7.6, GO, VG, 3)
    for i in range(int(-8 - z0)): d.line([P(x - w / 2, z0 + 1 + i), P(x + w / 2, z0 + 1 + i)], fill=VG, width=1)
    for z in (z0, (z0 - 8) / 2, -8.6): tron(x - w / 2, z, 5, 5, VG); tron(x + w / 2, z, 5, 5, VG)
    t and chu(x, z0 / 2 - 6, t, 11, TOI)
cau(-10.6, -23, 4.6, 'cầu 1'); cau(-.4, -26, 6, 'cầu 2'); cau(13, -23, 4.6, 'cầu 3'); cau(29.8, -23, 4.6, 'cầu 4')
tron(34, -26, 62, 54, (206, 202, 194), (110, 106, 104), 4); tron(34, -26, 34, 30, (240, 238, 230), (120, 116, 112), 3); tron(34, -26, 22, 19, LAM, (240, 200, 90), 3)
d.line([P(-4, -25.4), P(3.2, -25.4)], fill=(230, 180, 80), width=9)
def thuyen(x, z, w, h, buom, t=''):
    da_giac([(x, z - h / 2), (x + w / 2, z - h / 4), (x + w / 2, z + h / 2.4), (x + w / 4, z + h / 2), (x - w / 4, z + h / 2), (x - w / 2, z + h / 2.4), (x - w / 2, z - h / 4)], (130, 74, 44), (70, 38, 24), 3)
    buom and da_giac([(x - w * .55, z - h * .1), (x + w * .5, z - h * .26), (x + w * .5, z + .2), (x - w * .55, z + h * .12)], buom, (110, 100, 90), 2); t and chu(x, z + h * .18, t, 10)
thuyen(-16.4, -16.4, 5.4, 11, (240, 226, 196)); thuyen(18.5, -18.6, 5, 10, (56, 92, 168))
thuyen(24.4, -14.6, 4.6, 9, (240, 226, 196)); thuyen(6.8, -16, 2.4, 8, None); d.line([P(6.8, -20), P(6.8, -22.6)], fill=(255, 240, 120), width=3); da_giac([(6.8, -23.4), (6.2, -22.2), (7.4, -22.2)], (255, 240, 120))
chu(6.8, -11.6, 'thuyền Tạ Lãng\nmũi ra khơi', 10); thuyen(-35.6, 9.4, 2.4, 5.4, None); chu(-35.6, 12.4, 'đò', 10)
# nha trong ben
r(-36, -20.6, -22.6, -10.6, LAM, VIENL, 4); d.line([P(-36, -15.6), P(-22.6, -15.6)], fill=(230, 190, 90), width=4); chu(-29.3, -14.4, 'NHÀ TRÔNG BẾN', 13)
for x, z, w, h in ((-22.4, 2.6, 6, 3.4),): r(x, z, x + w, z + h, (244, 236, 224), (150, 90, 70), 3); tron(x + w / 2, z + h / 2, 13, 13, (236, 130, 160))
chu(-19.4, 6.4, 'sạp cá', 11, TOI)
for x, z in ((-15, 3), (-13.2, 3.4), (26.8, 2.6), (28.4, 2.6), (27.6, 1), (-17, -5), (25.4, -5.2)): r(x, z, x + 1.5, z + 1.5, (176, 116, 66), VG, 2)
def luoi(x, z, w): r(x, z, x + w, z + .6, GO, VG, 1); [d.line([P(x + i * .7, z + .6), P(x + i * .7, z + 2)], fill=(110, 110, 120), width=2) for i in range(int(w / .7) + 1)]
luoi(-14.6, 6.2, 4); luoi(12.4, 3.6, 4.2)
for x, z in ((20.4, 4), (22.6, 5.2), (18.4, 5.8)): tron(x, z, 12, 10, (150, 190, 210), VG, 3)
for x, z in ((-14.6, -4.6), (22.8, -4.8), (10, 5.6)): tron(x, z, 13, 10, None, (214, 170, 90), 4)
for x in (-17, -6, 4, 9.6, 19.6, 24): tron(x, -7, 7, 7, (120, 110, 100), (70, 60, 56))
for x, z in ((-28.2, -3.4), (-9, 12), (10.2, 12), (31.4, -4.6), (31.4, 6.6), (-3.8, -25.6), (3, -25.6), (-23.6, -9.4), (-36.6, .2)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for x, z in ((-12.8, 14.4), (14, 14.4)): r(x - 2, z - 1.4, x + 2, z + 1.4, (200, 196, 188), (110, 106, 104), 2); [tron(x - 1.1 + i * 1.1, z, 7, 7, (240, 140, 180)) for i in range(3)]
for x, z in ((-38.6, -10), (38, 9)): tron(x, z, 26, 22, (240, 160, 190), (250, 210, 225))
for x, z in ((-37, -4), (-33, -3), (-39, 8), (-33, 16), (-26, 19), (-19, 16), (-38, 20), (18, 17), (24, 20), (27, 15)): tron(x, z, 10, 7, (70, 150, 90)); tron(x + .3, z - .2, 4, 4, (245, 160, 195))
for x, z in ((37.6, -9), (34.6, -7.4), (39.4, -5)): tron(x, z, 12, 10, (240, 120, 130), (255, 190, 180))
for x, z, a in ((34, 8.6, 1), (37, 13, 1.3), (33.6, -10.6, .8), (39.6, -20, 1)): tron(x, z, 16 * a, 12 * a, (140, 140, 146), (200, 204, 206))
NG = [(-30.6, -8.4), (-20, 1.4), (-17.4, 8), (-11.8, 8.8), (-10.4, -15), (-1.6, -20), (1.6, -9.6), (4.8, -6), (13, -13.6), (12, 7), (21, 7.4), (25, 4), (29.8, -12), (-31, 4.8), (-25, -2), (-6.6, 3), (8.6, 1), (2.6, 18), (-4, 23), (34.4, 2.9), (-27.6, 8)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
def loi(x, z, t): chu(x, z, t, 11, TOI); chu(x, z + 1.2 * (t.count(chr(10)) + 1), '(tạm khóa)', 11, DO)
loi(.6, 24.6, 'đi Đài Tuyển Người'); loi(37.4, -1.2, 'Bãi San Hô'); loi(-34.4, 1.8, 'Long Vương Huyệt'); chu(-.4, -30.4, 'thuyền đi Làng chài Vân Đảo', 11); chu(-.4, -29.1, '(tạm khóa)', 11, (255, 170, 150)); chu(.6, 4.6, 'vào từ đây', 12, DO)
DS = [(1, -33, -18, 92, 85), (2, -16.4, -19.4, 192, 80), (3, -10.6, -20.4, 222, 130), (4, 4.4, -23.6, 294, 66), (5, 9.2, -17.4, 350, 132), (6, 13, -20.6, 408, 132), (7, 18.5, -21, 438, 96), (8, 37, -28, 552, 60), (9, -8.4, -6, 440, 186), (10, -23.6, 3.6, 150, 262), (11, -12.2, 5, 216, 280), (12, 14.4, 2.4, 398, 276), (13, 23.6, 2.6, 462, 270), (14, -25.6, -5, 100, 208), (15, -37.6, 5, 34, 232), (16, 6, 17, 306, 336), (17, -14, 16.6, 190, 384), (18, 22, 23, 530, 372), (19, 36.6, -11, 596, 160), (20, 34, 5.4, 560, 268)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 1.5
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/ben_cang_chot.png').convert('RGB').resize((948, 636), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Nhà trông bến, mái ngói lam, khối 3D', '2  Thuyền buồm kem, nhấp nhô theo sóng', '3  Cầu tàu 1, đi ra tận đầu cầu', '4  Cầu tàu 2, cổng đèn, chỗ lên thuyền', '5  Thuyền Tạ Lãng, mũi quay ra khơi', '6  Cầu tàu 3', '7  Thuyền buồm lam hoa sen', '8  Hải đăng đá, đèn quay, đi quanh được', '9  Cọc neo, dây thừng dọc mép kè', '10 Sạp cá vải sen, phủ kín mái',
       '11 Giàn phơi lưới, lưới phất gió', '12 Giàn phơi mực', '13 Giỏ cá, chum, thùng gỗ', '14 Cột đèn, cờ xanh phất gió', '15 Bến đò tây, đò nhỏ có mui', '16 Phố đá ra cổng nam, hoa văn sen', '17 Bồn sen, lan can đá', '18 Hồ sen hai góc, không nhà che', '19 Bãi cát, san hô, sóng vỗ bờ', '20 Đường cát ra Bãi San Hô']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/ben_cang/ban_phac_bo_cuc.png'); print(o.size)
