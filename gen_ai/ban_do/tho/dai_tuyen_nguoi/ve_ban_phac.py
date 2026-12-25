"""Bản phác bố cục 3D - Thổ 01, Trường Thành Nam: Đài Tuyển Người (anh chọn bản 2, bậc đất ôm nửa vòng). py -X utf8 gen_ai/ban_do/tho/dai_tuyen_nguoi/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
from math import cos, sin, radians
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -36; RX, RZ = 88, 70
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
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐÀI TUYỂN NGƯỜI, TRƯỜNG THÀNH NAM (nhìn từ trên, 88 × 70 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng đất: sân.  Xám: đá.  Nâu: vách đất, không lên được.  Chấm trắng, chấm xanh nhạt: người.  Đường xanh: lối đi vòng.', fill=(200, 200, 210), font=F(14))
CX, CZ, TZ = 3., 4., .9
pol = lambda R, g: (CX + R * cos(radians(g)), CZ + R * TZ * sin(radians(g)))
r(-44, -36, 44, 34, DAT)
# đồi đất phía bắc và đông, ruộng bậc trên đồi
dg([(-26, -36), (44, -36), (44, 1.4), (30.6, 1.4)] + [pol(27.6, a) for a in range(-6, -147, -4)] + [(-22.4, -10.6), (-23, -14.6)], CO, VACH, 4)
for q in ([(24, -36), (44, -36), (44, -27), (33, -29), (24, -33)], [(34, -26), (44, -23.6), (44, -14), (36.6, -17)], [(35.4, -12.4), (44, -10), (44, -1.4), (35.4, -1.4)], [(-10, -36), (11, -36), (11, -34), (-10, -34)]): dg(q, LUA, VACH, 4)
# ba bậc đất ngồi xem
G0, G1 = -6, -147
for i, R in enumerate((27, 24.4, 21.8)):
    dg([pol(R, a) for a in range(G0, G1, -3)] + [pol(R - 2.6, a) for a in range(G1, G0, 3)], [DATS, (220, 180, 116), (212, 170, 106)][i], DAT_, 4)
for R, a, c in ((23.1, -18, 1), (23.1, -47, 1), (25.7, -33, 1), (20.5, -34, 1), (23.1, -138, 1), (25.7, -126, 1), (20.5, -124, 1), (20.5, -141, 1), (25.7, -76, 0), (23.1, -92, 0), (20.5, -82, 0), (20.5, -106, 0), (25.7, -106, 0)):
    x, z = pol(R, a); r(x - .9, z - .55, x + .9, z + .55, (232, 200, 104), (170, 130, 50), 1)
# Trường Thành bên trái, nghiêng nhẹ để thấy mặt trong
xc = lambda z: -27 - 12 * (z + 36) / 70
dg([(-44, -36), (xc(-36) - 4.2, -36), (xc(34) - 4.2, 34), (-44, 34)], TIM); chu(-38.8, -31.5, 'ngoài tường:\nđất chết', 11, (220, 200, 224))
for x, z in ((-41, -20), (-37.6, -24), (-42.6, -8)): tron(x, z, 8, (54, 44, 60), (30, 24, 34), 2)
dg([(xc(-36) - 4.2, -36), (xc(-36) + 4.2, -36), (xc(34) + 4.2, 34), (xc(34) - 4.2, 34)], DA, VD, 3)
for i in range(24):
    z = -35 + i * 3
    if z < 33:
        for s in (-1, 1):
            if s > 0 and -6.5 < z < 1: continue
            x = xc(z) + s * 3.7; r(x - .5, z, x + .5, z + 1.7, (232, 224, 206), VD, 1)
# tháp canh, khe tường, bậc đá lên mặt tường
r(-34.4, -25, -23.4, -14.6, DAT_, VD, 4); dg([(-35, -25.6), (-22.8, -25.6), (-22.8, -16.4), (-35, -16.4)], MAI, VM, 4); d.line([P(-35, -21), P(-22.8, -21)], fill=VM, width=3); chu(-28.9, -20.4, 'THÁP CANH', 12)
r(-32.6, -15.4, -29.8, -14.2, (96, 60, 40), VD, 2)
d.line([P(-26, -14.4), P(-25.2, -13.4), P(-25.8, -12.6)], fill=(30, 22, 26), width=5); [tron(x, z, 7, (170, 110, 60), (110, 70, 40), 1) for x, z in ((-26.8, -12.8), (-24.4, -12.6))]
r(-28.8, -5.6, -18.2, -.8, DA, VD, 3); [d.line([P(-28 + i * 1.1, -5.6), P(-28 + i * 1.1, -.8)], fill=VD, width=2) for i in range(10)]
# sàn đấu
r(-4.8, -2.6, 10.8, 10.6, DAT_, VD, 4); r(-4, -1.8, 10, 9.8, DA, (150, 138, 118), 2)
for i in range(1, 7): d.line([P(-4 + i * 2, -1.8), P(-4 + i * 2, 9.8)], fill=(188, 178, 158), width=1)
for i in range(1, 6): d.line([P(-4, -1.8 + i * 1.95), P(10, -1.8 + i * 1.95)], fill=(188, 178, 158), width=1)
for x in (-4.8, 10.8):
    for z in (-2.6, 10.6): r(x - .7, z - .7, x + .7, z + .7, (232, 224, 206), VD, 2)
r(-.2, 10.6, 6.2, 13.6, DA, VD, 3); [d.line([P(-.2, 10.6 + i * .75), P(6.2, 10.6 + i * .75)], fill=VD, width=2) for i in (1, 2, 3)]
chu(3, 7.2, 'sàn đấu để trống', 11)
# lầu hai ghế trên đồi
r(-4.4, -30.6, 10.4, -24.8, DA, VD, 3); r(-5, -31.6, 11, -26.8, MAI, VM, 4); d.line([P(-5, -29.4), P(11, -29.4)], fill=VM, width=3); chu(3, -31, 'LẦU HAI GHẾ', 12)
for x in (-1.6, 5.6): r(x, -26.4, x + 2, -25.2, GO, (250, 220, 120), 2)
# đường bắc, đông, nam
dg([(17.6, -36), (24.2, -36), (21.8, -20.6), (15.6, -23.4)], DA, VD, 3)
for i in range(1, 9): d.line([P(17.6 - .22 * i, -36 + 1.5 * i), P(24.2 - .24 * i, -36 + 1.7 * i)], fill=VD, width=2)
r(24, 2.6, 44, 8.4, DA, DAT_, 2); r(-.8, 22, 6.8, 34, DA, DAT_, 2)
for x, z, w, h in ((-1.6, 15.4, 3, 2), (4.2, 16.6, 3.4, 1.8), (-13, 5.4, 3.2, 2), (13.6, 1.6, 3, 1.8), (-9.6, 15, 2.6, 1.6), (8, 19.4, 2.8, 1.6), (17, 4, 4, 2.2), (.6, 19.4, 4, 1.8), (-17, 1.4, 3.4, 2)): r(x, z, x + w, z + h, (222, 200, 160))
# đất phía nam và đông nam: ruộng, đá, cỏ lau
dg([(28, 11), (44, 10), (44, 34), (9.6, 34), (13, 29), (22, 26), (26.6, 20)], CO, VACH, 4); dg([(27.4, 23), (43, 20.4), (43, 33.4), (17.6, 33.4)], LUA, VACH, 3)
dg([(-34.4, 34), (-33.4, 28), (-26, 25.6), (-14, 28), (-4, 31), (-3.4, 34)], CO, VACH, 4)
for x, z, a in ((-30.4, 31), (-22, 31.6), (-12.4, 32.4)) and [(-30.4, 31, 17), (-22, 31.6, 13), (-12.4, 32.4, 11), (30, 14, 13), (40.6, 13, 15), (-14.6, -29.6, 14), (30.6, -21, 14)]: tron(x, z, a, (150, 140, 126), (100, 90, 80), 2)
for x, z in ((-26.6, 28.6), (-17, 29.6), (-8, 32.4), (12.6, 31.6), (20, 27.6), (29.6, 21), (14, -25), (28, -26.6), (-19.6, -27)): tron(x, z, 9, (250, 240, 214), (190, 170, 120), 2)
# cây: thông, trắc bách, hồng, táo tàu
for x, z in ((-18.4, -30.6),): tron(x, z, 30, (70, 104, 62), (40, 60, 40), 3)
for x, z in ((-11, -28.8), (-8.2, -30.4), (13.4, -30), (40.8, 27), (40.4, 31.6), (26.6, -23.6)): tron(x, z, 12, (48, 78, 56), (28, 46, 34), 3)
for x, z in ((26.6, 18), (38.4, -20.2)): tron(x, z, 27, (232, 140, 50), (120, 70, 30), 3)
tron(-22.6, 23.4, 30, (176, 120, 50), (110, 60, 30), 3)
# đồ trong sân
r(-14, 7.2, -9, 8.6, GO, (70, 44, 28), 2); [d.line([P(-13.2 + i * 1.1, 6.4), P(-13.2 + i * 1.1, 9.4)], fill=(230, 232, 240), width=3) for i in range(4)]
tron(16, -3.4, 20, DO, (70, 34, 24), 4); tron(16, -3.4, 11, (246, 228, 190), (150, 110, 60), 2)
r(17.4, 11.4, 22.6, 13.2, GO, (70, 44, 28), 2); r(18, 11.6, 22, 12.2, (170, 96, 50)); r(18, 12.5, 22, 13.1, (170, 96, 50))
for x in (-3.4, 9.4): tron(x, 23.4, 8, (240, 204, 90), (90, 60, 30), 3)
for x, z, c, v in ((-31.6, -9.6, NAU, LUA), (-33.4, 7.4, NAU, LUA), (-35.4, 18, NAU, LUA), (-9.4, -24.6, NAU, LUA), (15.2, -25, KEM, (150, 100, 40)), (28.8, 1.2, KEM, (150, 100, 40)), (30.6, -9, KEM, (150, 100, 40)), (24.4, -16.4, KEM, (150, 100, 40)), (-19, -13.8, NAU, LUA)): r(x - .55, z - 1, x + .55, z + 1, c, v, 3)
# lối đi vòng
G = (50, 180, 90)
for v in ([(3, 33), (3, 17), (-8, 14.8), (-17, 9), (-16.6, -3.2), (-30.6, -3.2), (-30.4, -12.6)], [(-31, -3.2), (-33.6, 14), (-35.6, 26)], [(3, 17), (14.6, 13.6), (22, 5.5), (42, 5.5)], [(14.6, 13.6), (14.6, 3), (12.4, -8), (13.6, -18), (17.6, -23), (20.4, -34)], [(12.4, -8), (3, -11), (3, -23.6)], [(3, 17), (3, 11)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
# người: 1 mới, 0 đã có
MOI = [(-29.2, 9.4), (18.6, 15), (-7.6, -4.6), (12.8, -2.4), (-11.4, 3), (24, -19)]
LINH = [(12.6, 9.4), (-7, 12.6), (-32.2, 2), (-4.4, 25.6)]
NGOI = [pol(23.1, -138), pol(25.7, -126), pol(20.5, -124), pol(20.5, -141), pol(23.1, -18), pol(23.1, -47), pol(25.7, -33), pol(20.5, -34)]
for x, z in MOI: tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (110, 225, 255), (120, 60, 20), 3)
for x, z in NGOI: tron(x, z, 7, (255, 255, 255), (120, 50, 30), 2)
chu(-15.6, -20.2, 'bên Rìu ngồi', 11); chu(28.4, -14.4, 'bên Đàn ngồi', 11); chu(3, -12.6, 'chiếu giữa bỏ trống', 11)
chu(3, 30.4, 'đi Cổng Chính\n(tạm khóa)', 11); chu(38.6, 3.6, 'đi Thạch Sơn Phái\n(tạm khóa)', 11); chu(20.8, -35.4, 'lên thành\n(tạm khóa)', 11); chu(-29.6, -13, 'cửa tháp:\ntạm khóa', 10)
d.text((20, H - 18), 'Chấm xanh nhạt: người mới, phải vẽ thêm (7 hình; viền nâu là lính Thạch Sơn Phái, một hình dùng cho 4 chỗ).  Chấm trắng: khán giả, dùng hình đã có.', fill=(150, 230, 250), font=F(13))
DS = [(1, 6.8, 2, 231, 152), (2, -8.6, -13.8, 200, 97), (3, 12, -28, 243, 42), (4, -36.4, 27, 36, 112), (5, -24.8, -23.6, 108, 28), (6, -23.4, -3.2, 112, 150), (7, -23, -11.4, 117, 92), (8, -7.6, 7.9, 158, 140), (9, 18.4, -5, 296, 126),
      (10, 23.8, 12.4, 301, 170), (11, 18.6, -28.6, 312, 34), (12, 33, 5.4, 400, 154), (13, 3, 28.6, 231, 264), (14, 34, 27, 386, 262), (15, 26.6, 18, 358, 212), (16, -19.8, 23.4, 84, 222), (17, -31.4, 7.6, 62, 96), (18, -40.4, -27.6, 14, 46)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/dai_tuyen_nguoi_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1036)), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Sàn đấu đá, một lối lên phía nam', '2  Ba bậc đất, bước lên và ngồi xem được', '3  Lầu hai ghế ngang nhau', '4  Mặt Trường Thành, đi lại được', '5  Tháp canh, cửa sang đoạn tường tây', '6  Bậc đá lên mặt tường', '7  Khe tường khuất sau bụi khô', '8  Giá rìu hai lưỡi', '9  Trống trận',
       '10 Giá đàn bảy dây', '11 Bậc đá lên Sơn thành', '12 Đường sang Thạch Sơn Phái', '13 Đường ra Cổng Chính, hai cột đèn', '14 Ruộng kê chín vàng', '15 Cây hồng', '16 Cây táo tàu', '17 Cờ hai phái: nâu bên tường, vàng nhạt bên đồi', '18 Đất chết ngoài tường']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 450, 732 + (i % 9) * 32), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/dai_tuyen_nguoi/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(LINH) + len(NGOI), 'nguoi')
