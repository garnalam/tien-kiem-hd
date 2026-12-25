"""Bản phác bố cục 3D - Thổ 02, Thạch Sơn Phái (anh chọn bản 2, hai tầng). py -X utf8 gen_ai/ban_do/tho/thach_son_phai/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
from math import cos, sin, radians
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 72
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 34, 42)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(60, 44, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
DAT, DATS, VACH, DA, DAT_, VD = (216, 174, 112), (228, 190, 126), (164, 118, 66), (206, 196, 176), (176, 164, 142), (112, 100, 84)
MAI, VM, GO, CO, LUA, TIM, NAU, KEM, DO = (222, 166, 52), (140, 92, 24), (120, 78, 48), (150, 156, 84), (238, 196, 70), (92, 78, 98), (122, 74, 40), (240, 220, 160), (190, 40, 30)

d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – THẠCH SƠN PHÁI (nhìn từ trên, 88 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng đất: sân.  Xám: đá.  Nâu: vách đất, không lên được.  Chấm trắng, chấm xanh nhạt: người.  Đường xanh: lối đi vòng.', fill=(200, 200, 210), font=F(14))
XANH = (62, 92, 58)
r(-44, -38, 44, 34, DAT)
# ---- tầng trên: rừng thông trên dốc, thềm đất có nhà chính
r(-44, -38, 44, -9, CO); dg([(-44, -38), (44, -38), (44, -27.4), (34, -26), (24, -30), (13.4, -30.6), (-14, -31), (-25, -29.6), (-36, -25), (-44, -24)], (112, 126, 72), VACH, 4)
dg([(-28, -26.6), (-12, -28.4), (14, -28.4), (27, -27), (31.6, -20), (27, -12.4), (-24, -12.4), (-31, -18)], DATS, None)
for x, z in ((-41, -34), (-35.6, -36), (-37.6, -29.6), (-30.4, -33.4), (-24.6, -36), (-19.4, -33), (-13, -36), (-6.4, -34), (.4, -36), (6.6, -34), (12, -36.2), (27.4, -35), (32.6, -31), (37.6, -35), (41, -30)): tron(x, z, 19, XANH, (36, 56, 38), 3)
# nhà chính
r(-9.4, -29.4, 9.4, -18.8, DA, VD, 3); r(-9, -30, 9, -21.4, MAI, VM, 4); d.line([P(-9, -26), P(9, -26)], fill=VM, width=3); r(-2.8, -18.8, 2.8, -16.6, DA, VD, 2); [d.line([P(-2.8, -18.8 + i * .72), P(2.8, -18.8 + i * .72)], fill=VD, width=2) for i in (1, 2)]
chu(0, -25, 'NHÀ CHÍNH', 13)
# bậc thang lên rừng thông
r(15.2, -38, 20.8, -27.6, DA, VD, 3); [d.line([P(15.2, -37 + i * 1.05), P(20.8, -37 + i * 1.05)], fill=VD, width=2) for i in range(9)]
# vách đất có sáu nhà hang + bậc thang lớn
r(-44, -11.4, 44, -6.4, VACH, (120, 84, 44), 3); r(-44, -11.8, 44, -11, (222, 206, 150))
for x in (-29.6, -20.6, -11.6, 11.6, 20.6, 29.6):
    X, Y = P(x, -6.4); d.pieslice([X - 40, Y - 56, X + 40, Y + 56], 180, 360, fill=DA, outline=VD, width=3); r(x - 1, -8.9, x + 1, -6.4, GO); r(x - 2.6, -8.3, x - 1.5, -7.3, (250, 220, 130)); r(x + 1.5, -8.3, x + 2.6, -7.3, (250, 220, 130))
r(-4.6, -11.4, 4.6, -1.2, DAT_, VD, 3); r(-3.8, -11.4, 3.8, -1.2, DA); [d.line([P(-3.8, -10.8 + i * .88), P(3.8, -10.8 + i * .88)], fill=VD, width=2) for i in range(11)]
# ---- tầng dưới: đường lát liền từ cổng tây tới chân bậc
r(-44, -1.2, 4.6, 5, DA, VD, 3)
for j in range(5): d.line([P(-44, -.2 + j * 1.1), P(4.6, -.2 + j * 1.1)], fill=(178, 166, 144), width=1)
for j in range(5):
    for i in range(34):
        x = -44 + i * 1.44 + (j % 2) * .72
        if x < 4.4: d.line([P(x, -.2 + (j - .9) * 1.1 + .1), P(x, -.2 + j * 1.1)], fill=(178, 166, 144), width=1)
# lối đất sang đông
dg([(30, -1), (44, -2), (44, 4.4), (30, 4.6)], (232, 200, 140))
# khoảng khuất sau tháp canh: bãi cỏ, đá, không cho vào
dg([(29, 17), (31, 11.4), (37, 8.6), (44, 8), (44, 15), (30, 23)], CO, VACH, 3)
# đất chết ngoài tường, Trường Thành chéo góc đông nam, tháp canh
dg([(44, 23), (44, 34), (27, 34)], TIM); chu(40.6, 30.6, 'ngoài tường:\nđất chết', 11, (220, 200, 224))
A, B = (14.4, 38), (48, 16.6); L = ((B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2) ** .5; ux, uz = (B[0] - A[0]) / L, (B[1] - A[1]) / L; nx, nz = -uz, ux; tg = lambda s, t: (A[0] + ux * s + nx * t, A[1] + uz * s + nz * t)
dg([tg(0, -4.1), tg(L, -4.1), tg(L, 4.1), tg(0, 4.1)], DA, VD, 3)
for i in range(16):
    for t in (-3.7, 3.7):
        s = 1.4 + i * 3
        if t < 0 and 10.6 < s < 16.4: continue
        dg([tg(s, t - .45), tg(s + 1.7, t - .45), tg(s + 1.7, t + .45), tg(s, t + .45)], (232, 224, 206), VD, 1)
dg([tg(22, -5.2), tg(33, -5.2), tg(33, 5.2), tg(22, 5.2)], DAT_, VD, 4); dg([tg(23, -4.2), tg(32, -4.2), tg(32, 4.2), tg(23, 4.2)], MAI, VM, 4); d.line([P(*tg(23, 0)), P(*tg(32, 0))], fill=VM, width=3); chu(*[a + b for a, b in zip(tg(27.5, 0), (0, -.8))], 'THÁP CANH', 12)
dg([tg(11, -4.1), tg(16, -4.1), tg(16, -9.6), tg(11, -9.6)], DA, VD, 3); [d.line([P(*tg(11, -4.9 - i * .9)), P(*tg(16, -4.9 - i * .9))], fill=VD, width=2) for i in range(6)]
# ruộng kê hai bậc thấp dần ở góc tây nam, bờ đá
dg([(-44, 21.6), (-30, 20.6), (-20, 23), (-6.4, 24.4), (-4, 34), (-44, 34)], CO, None); dg([(-44, 24.4), (-29, 23.6), (-21, 25.4), (-22, 28.4), (-44, 28.8)], LUA, VD, 4); dg([(-44, 30.6), (-20, 30), (-8.4, 27.4), (-7.4, 34), (-44, 34)], LUA, VD, 4)
for x in (-17.4, -15, -12.6): tron(x, 25.8, 9, (236, 206, 110), (170, 130, 50), 2)
# tảng đá bổ đôi
dg([(8.4, 16), (8.6, 12), (11, 9.8), (13.2, 9.4), (13, 16.4)], (150, 148, 146), (90, 88, 86), 3); dg([(14, 16.4), (14.2, 10), (16.6, 11), (18, 13.6), (17.4, 16.2)], (128, 126, 124), (90, 88, 86), 3)
for i in range(16): d.line([P(9 + (i % 4), 11.6 + (i // 4) * 1.1), P(9.5 + (i % 4), 12.2 + (i // 4) * 1.1)], fill=(84, 82, 82), width=2)
# đồ trong sân
r(-36, 9.4, -31, 10.8, GO, (70, 44, 28), 2); [d.line([P(-35.2 + i * 1.1, 8.6), P(-35.2 + i * 1.1, 11.6)], fill=(230, 232, 240), width=3) for i in range(4)]
r(-23, 9.4, -16.4, 10.8, GO, (70, 44, 28), 2); [tron(-22 + i * 1.6, 10, a, (180, 176, 168), (110, 106, 100), 2) for i, a in enumerate((8, 9, 11, 12, 0)[:4])]
for x, z in ((-33.4, 17.4), (-28.6, 18.4)): tron(x, z, 11, (222, 180, 116), (110, 70, 40), 3)
r(-10, 16.2, -1.4, 18.2, GO, (70, 44, 28), 2); [tron(x, 17.2, 9, (52, 50, 54), (230, 120, 50), 3) for x in (-7.6, -4)]; [r(x, 19, x + 3.4, 19.7, (170, 96, 50)) for x in (-9.6, -5.2)]
# cờ, cây, đá, bụi
for x, z in ((-6.4, -17), (6.4, -17), (-40, -3), (-40, 6.8), (40, -4.4), tg(8.4, -5), tg(36, -5)): r(x - .55, z - 1, x + .55, z + 1, NAU, LUA, 3)
for x, z in ((-12.4, -23), (12.4, -23), (-41, -13.4), (36.6, -13.6), (39.6, -14.4), (-41.6, 14.6)): tron(x, z, 12, (48, 78, 56), (28, 46, 34), 3)
for x, z in ((-26.6, -20.4), (30, -21.4), (-38.6, 24.6 - 3.4)): tron(x, z, 26, (232, 140, 50), (120, 70, 30), 3)
for x, z, a in ((-36.4, -14.6, 14), (25.4, -23.6, 13), (40.4, 13.4, 15), (35, 11.6, 11), (3.4, 31, 13), (24.6, -14, 10)): tron(x, z, a, (150, 140, 126), (100, 90, 80), 2)
for x, z in ((-20, -26), (22.4, -25.6), (34, -17.4), (-33, -22), (.4, 27.4), (6.6, 30.6), (-2.4, 31.6), (-25.4, 21.6), (38.4, 10.4), (32, 14.2)): tron(x, z, 9, (250, 240, 214), (190, 170, 120), 2)
# lối đi vòng
G = (50, 180, 90)
for v in ([(-43, 2), (0, 2), (0, -14), (0, -17.6)], [(0, -14), (12, -16.4), (18, -21), (18, -37)], [(0, 2), (4, 12), (4, 22), tg(13.5, -9), tg(13.5, 0), tg(21, 0)], [(0, 2), (22, 1.6), (43, 1.2)], [(22, 1.6), (22, 14), (15, 20.6), (4, 22)], [(4, 22), (-13, 21.6), (-26, 14.4), (-26, 2)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(5.8, 14.2), (-12.2, 17.2), (-31, 19.2), (-19.6, 13)]; LINH = [(-37.4, -3.2), (7.6, -14.6), (35.6, -3.4), tg(17.6, -1)]
for x, z in MOI: tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(-36.6, .8, 'sang Đài Tuyển Người\n(mở, đi được hai chiều)', 11); chu(38.4, -.2, 'đi Hẻm Hoàng Thạch\n(tạm khóa)', 10); chu(18, -36.6, 'Rừng Thông\n(tạm khóa)', 10); chu(13, 5.6, 'sân đất để trống', 12)
chu(-26, -16.4, 'TẦNG TRÊN, cao 4,6', 12); chu(-26, 6.2, 'TẦNG DƯỚI', 12)
NEN = (34, 34, 42); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 34)[1] + 1, W, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: người mới, phải vẽ thêm (4 hình).  Chấm trắng: lính Thạch Sơn Phái, dùng hình đã có.', fill=(150, 230, 250), font=F(13))
DS = [(1, 13.6, 13.4, 262, 190), (2, 0, -5.4, 210, 128), (3, 0, -28.4, 210, 38), (4, -29.6, -9.8, 72, 122), (5, 18, -31.4, 295, 34), (6, -20, 2, 96, 164), (7, -33.6, 7.6, 49, 184), (8, -19.8, 7.8, 113, 175), (9, -35.6, 17.6, 86, 207), (10, -5.8, 14.8, 167, 200),
      (11, *tg(27.5, -3), 366, 226), (12, 21.6, 32.4, 312, 268), (13, -34, 26.4, 40, 262), (14, 6.4, -18.9, 248, 84), (15, -26.6, -22.6, 48, 72), (16, 39, 3.6, 400, 180), (17, 41.6, 28.6, 414, 262), (18, *tg(13.5, -8.6), 322, 240)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/thach_son_phai_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1036)), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Tảng đá bổ đôi, đầy vết rìu', '2  Bậc thang lớn nối hai tầng', '3  Nhà chính mái ngói vàng đất', '4  Sáu nhà hang đào trong vách', '5  Bậc đá lên Rừng Thông Núi', '6  Đường lát liền từ cổng tây tới chân bậc', '7  Giá rìu hai lưỡi', '8  Giá đá tập nâng', '9  Thớt gỗ bổ củi',
       '10 Bàn ăn chung, hai nồi cháo kê', '11 Tháp canh, thêm mái ngói', '12 Mặt Trường Thành, đi lại được', '13 Ruộng kê hai bậc, bờ đá', '14 Cờ Thạch Sơn Phái (như map trước)', '15 Cây hồng, trắc bách, cỏ lau', '16 Lối đất sang Hẻm Hoàng Thạch', '17 Đất chết ngoài tường', '18 Bậc đá lên mặt tường (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 470, 732 + (i % 9) * 32), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/thach_son_phai/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(LINH), 'nguoi')
