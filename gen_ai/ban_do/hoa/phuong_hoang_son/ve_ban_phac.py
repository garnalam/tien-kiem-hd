"""Bản phác bố cục 3D - Phượng Hoàng Sơn (anh chọn bản 2, hai tầng). py -X utf8 gen_ai/ban_do/hoa/phuong_hoang_son/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -36; RX, RZ = 88, 70
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(50, 30, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
SAN, THEM, KEM, VACH, VD, VT = (232, 158, 112), (244, 188, 138), (238, 212, 170), (150, 70, 56), (140, 92, 62), (92, 36, 32)
MAI, VM, VANG, DA, GO, XANH = (176, 44, 44), (96, 20, 28), (236, 190, 80), (222, 200, 164), (140, 84, 52), (20, 110, 40)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHƯỢNG HOÀNG SƠN (nhìn từ trên, 88 × 70 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Cam: sân dưới.  Cam nhạt: thềm đá trên cao.  Nâu đỏ: vách núi.  Khung đỏ rỗng: mái phủ.  Chấm trắng: người.  Mũi tên xanh: đường đi vòng.', fill=(200, 200, 210), font=F(14))
r(-44, -36, 44, 34, VACH)
dg([(-38, -12), (38, -12), (38, 24), (34, 30), (14, 31.4), (-12, 31.4), (-32, 30), (-38, 24)], SAN)
for x, z, w, h in ((-43, -34, 5, 9), (-43, -20, 4.4, 10), (-43, -4, 4, 12), (39, -18, 4.4, 12), (39.4, 0, 4, 12), (39, 18, 4.4, 9), (-43, 22, 5, 8), (-28, 31.6, 9, 2), (2, 32, 8, 1.6), (22, 31.6, 8, 2)): r(x, z, x + w, z + h, (128, 56, 46), VT, 2)
# thềm trên
dg([(-36, -31.4), (31, -31.4), (31, -12), (-36, -12)], THEM, VT, 4)
for i in range(34): x = -36 + i * 2.02; (abs(x) > 5.4 and abs(x + 2) > 4.6) and r(x, -12, x + 1.8, -10.8, (168, 76, 58), VT, 1)
chu(-26, -14.6, 'thềm đá cao 4 (hơn đầu người một chút)', 11)
def bac(x0, x1, z0, z1, n):
    r(x0, z0, x1, z1, DA, VD, 3)
    for i in range(1, n): z = z0 + (z1 - z0) * i / n; d.line([P(x0, z), P(x1, z)], fill=VD, width=2)
bac(-4.8, 4.8, -12, -3.4, 13)
# đường dốc đông
r(31, -31.4, 38, -14, THEM, VT, 3); r(31.3, -31.2, 37.8, -14, KEM)
for i in range(26): z = -14 + i; r(31.3, z, 37.8, z + 1, tuple(int(a + (b - a) * i / 25) for a, b in zip(KEM, (224, 170, 124))))
r(31, -14, 31.5, 12, (168, 76, 58), VT, 1); r(30.7, -26, 31.6, -14.2, THEM)
chu(33.2, -3, 'dốc\nthoải', 11); chu(34.6, -33.8, 'lên Biển Lửa (đang khóa)', 11, (255, 220, 160))
# nhà phái
r(-14, -30.8, 14, -21.4, (120, 62, 46)); r(-6.6, -28.8, 6.6, -22.6, (150, 36, 44), VANG, 3); d.rectangle([*P(-16.4, -32.6), *P(16.4, -20.6)], outline=MAI, width=5)
for x in (-13.4, -9.4, -5.4, 5.4, 9.4, 13.4): tron(x, -21.6, 8, (190, 40, 36), VANG, 3)
bac(-7, 7, -20.4, -18.9, 3); r(-1.3, -28.4, 1.3, -26.6, (190, 60, 50), VANG, 2); r(-4, -25.6, 4, -24.2, GO, VT, 3); r(-12.4, -30.4, -7.4, -29.4, GO, VANG, 2); chu(0, -30.8, 'NHÀ PHÁI, mở mặt nam', 11, (255, 240, 210))
# trống, ghế thuốc bỏng
r(18.4, -20.8, 22.4, -18, GO, VT, 3); tron(20.4, -19.4, 17, (240, 214, 170), (170, 30, 30), 4); r(24.6, -28.4, 29, -27, GO, VT, 3)
# đài đấu
r(-25.4, -1.6, -9.4, 11, DA, VT, 4); r(-24.4, -.6, -10.4, 10, (196, 84, 66), VANG, 3); chu(-17.4, 1.2, 'phượng hoàng vàng', 11, (250, 214, 110)); bac(-20, -14.8, 11, 13.6, 4); r(-9.4, 2, -7, 7.4, DA, VD, 3); [d.line([P(-9.4 + i * .6, 2), P(-9.4 + i * .6, 7.4)], fill=VD, width=2) for i in (1, 2, 3)]
chu(-17.4, 8.4, 'đài đấu, cao 1,3', 11, (255, 236, 200))
# cọc gỗ
for x in (13.4, 22.4):
    for z in (-3, 2.4, 7.8, 13.2): tron(x, z, 8, GO, VT, 3)
# bàn rượu, giá đao, đá mài
r(-16.4, -9.4, -12.4, -7.6, DA, VD, 3); [tron(x, z, 7, DA, VD, 2) for x, z in ((-17.6, -8.5), (-11.2, -8.5), (-14.4, -6.3))]; tron(-14.4, -8.5, 6, (150, 70, 40), VT, 2)
r(25.6, -10, 30, -8.6, GO, VT, 3); [d.line([P(26.4 + i, -9.9), P(26.4 + i, -8.7)], fill=(220, 226, 236), width=4) for i in range(4)]; tron(21.4, -8.4, 9, (176, 176, 180), VT, 3)
# đường tây
r(-44, 15.4, -38, 21.4, KEM); r(-38, 15.4, -30, 21.4, (242, 190, 142)); chu(-41, 17, 'từ Phố\nĐá Đỏ', 11, (120, 30, 30)); chu(-40.6, 19.6, '(mở)', 11, XANH)
for z in (14.6, 22.2): r(-38.8, z - .7, -37.2, z + .7, DA, VD, 2); tron(-38, z, 7, VANG, VT, 2)
# cờ, cây, bụi
for x, z in ((-8, -9.6), (8, -9.6), (-11.4, -17.4), (11.4, -17.4), (-34, 25), (30, 22), (29.4, -15.6)): r(x - .5, z - .9, x + .5, z + .9, (220, 40, 40), VANG, 2)
for x, z in ((-25, -25), (-32.6, -6.6), (-24, 27.4), (32, 25.6)): tron(x, z, 21, (244, 190, 50), (170, 110, 40), 2)
for x, z in ((-29.6, -20.4), (-35, -1), (-30, 28.6), (27, 28), (35, 18), (27.4, -23.6), (-22, -9.8), (10, 28.8)): tron(x, z, 10, (200, 60, 70), (120, 30, 40), 2)
# vòng đi
v = [(-29, 18.4), (0, 18.4), (0, -13.6), (0, -16.4), (28, -16.4), (36, -16.4), (36, 15.4), (28, 18.4), (2, 18.4)]; d.line([P(*p) for p in v], fill=(20, 140, 60), width=3)
for x, z, dx, dz in ((-10, 18.4, 1, 0), (0, 4, 0, -1), (14, -16.4, 1, 0), (36, 6, 0, 1), (18, 18.4, -1, 0)): a, b = P(x, z); d.polygon([(a + dx * 9 , b + dz * 9), (a - dx * 5 + dz * 7, b - dz * 5 + dx * 7), (a - dx * 5 - dz * 7, b - dz * 5 - dx * 7)], fill=(20, 140, 60))
NG = [(-20.2, 5.2, 0), (-14.6, 5.2, 1), (17.9, 5.2, 1), (12, 3.6, 0), (23.8, 9, 1), (12, 14.6, 1), (20, -7.4, 1), (17.2, -18.4, 0), (23.6, -25.4, 1), (-9.4, -24.4, 0), (-33.4, 13.6, 0), (-24, 20.6, 0)]
for x, z, m in NG: tron(x, z, 7, (255, 255, 255) if not m else (120, 230, 255), (120, 30, 30))
d.text((20, H - 18), 'Chấm xanh nhạt: người mới, phải vẽ thêm (5 người, tính cả đệ tử nữ đứng hai chỗ).', fill=(150, 230, 250), font=F(13))
DS = [(1, 7.6, -26.6, 212, 28), (2, 0, -28.9, 0, 0), (3, 22.6, -21.4, 316, 60), (4, 0, -8, 210, 130), (5, -34, -29.4, 60, 100), (6, -23.6, 1.2, 128, 206), (7, 17.9, -.6, 292, 200), (8, 30.4, -10.9, 372, 188), (9, -10.4, -9.8, 146, 156), (10, 33.2, 3, 398, 120), (11, -36.6, 17, 18, 212), (12, -5.6, -9.6, 156, 126), (13, -27.6, -26.8, 96, 30), (14, 30, -27.6, 0, 0), (15, -7.2, -29.9, 0, 0), (16, -20, 32.6, 120, 274)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/phuong_hoang_son_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1006)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Nhà phái, phượng hoàng vàng trên nóc', '2  Ghế Viêm Bá, đang để trống', '3  Trống lớn trên thềm', '4  Bậc thang dài lên thềm', '5  Thềm đá cao, vách núi đỏ', '6  Đài đấu, hai người đang đấu tập', '7  Hai hàng cọc gỗ tập chém', '8  Giá đao và đá mài',
       '9  Bàn đá, vò rượu', '10 Dốc thoải, đi vòng lên thềm được', '11 Cửa tây, nối Phố Đá Đỏ', '12 Cờ phượng hoàng', '13 Hồ dương, liễu đỏ mọc sát vách', '14 Chỗ bôi thuốc bỏng cho người qua Biển Lửa', '15 Kệ vòng vàng của người đã qua lửa', '16 Đá thấp phía nam, không che sân']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 440, 740 + (i % 8) * 30), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hoa/phuong_hoang_son/ban_phac_bo_cuc.png'); print(o.size, len(NG), 'nguoi')
