"""Bản phác bố cục 3D - Thổ 03, Cao Nguyên Gió (anh chọn bản 2, hai tầng). py -X utf8 gen_ai/ban_do/tho/cao_nguyen_gio/ve_ban_phac.py"""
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

d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CAO NGUYÊN GIÓ (nhìn từ trên, 88 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xanh ngả vàng: cỏ.  Xám: đá lát.  Nâu: vách đá.  Tím nâu: hẻm sâu.  Chấm trắng, chấm xanh nhạt: người.  Đường xanh: lối đi vòng.', fill=(200, 200, 210), font=F(14))
CO1, CO2, VUC, SUONG, THONG = (176, 180, 112), (160, 166, 98), (104, 84, 78), (150, 146, 150), (62, 92, 58)
r(-44, -38, 44, 34, VUC)
dg([(33, -38), (38, -20), (33, -4), (28, 12), (24, 34), (30, 34), (34, 14), (39, -4), (43, -20), (39, -38)], SUONG)
# vách bên kia hẻm + trụ đá cắm cờ
dg([(44, 2), (40, 8), (36, 20), (33, 34), (44, 34)], CO2, VACH, 5); dg([(44, -38), (41, -38), (43, -31), (44, -31)], CO2, VACH, 4)
# ---- tầng dưới: bãi cỏ, mép đông lùi dần về tây khi xuống nam
DUOI = [(-44, -12), (27, -12), (27.6, -3), (24.6, 4), (25, 11), (20.6, 17), (19.4, 23.6), (12, 26.4), (-1.6, 25.6), (-1.6, 34), (-13.4, 34), (-13.4, 25.6), (-24, 27), (-36, 25), (-44, 26.4)]
dg([(x + (.9 if x > 0 else 0), z + 1.7) for x, z in DUOI], VACH); dg([(-44, 26), (-13.4, 26), (-13.4, 34), (-44, 34)], (138, 128, 84)); dg([(-1.6, 26), (12, 27), (17, 34), (-1.6, 34)], (138, 128, 84)); dg(DUOI, CO1, VACH, 4)
# ---- tầng trên: thềm cỏ lộng gió + mũi đá nhô ra hẻm
TREN = [(-44, -38), (17, -38), (20, -32), (27, -30.4), (31, -26), (30.6, -21), (25, -18), (19, -16.4), (18, -11.4), (-44, -11.4)]
dg([(18, -11.4), (19, -16.4), (25, -18), (30.6, -21), (31, -26), (32, -20), (31, -15.6), (25, -11), (21, -7.4), (-44, -7.4), (-44, -11.4)], VACH, (120, 84, 44), 3); dg(TREN, CO2, (222, 214, 160), 4)
# bậc thang lớn + đường lát liền
r(-12, -11.4, -3, -1, DAT_, VD, 3); r(-11.2, -11.4, -3.8, -1, DA); [d.line([P(-11.2, -10.8 + i * .88), P(-3.8, -10.8 + i * .88)], fill=VD, width=2) for i in range(11)]
r(-44, 9, -16, 15, DA, VD, 3); r(-10.6, -1, -4.4, 4, DA, VD, 3); r(-10.6, 20, -4.4, 25.4, DA, VD, 3)
for j in range(5): d.line([P(-44, 10 + j), P(-17, 10 + j)], fill=(178, 166, 144), width=1)
for i in range(19): d.line([P(-43 + i * 1.44, 9 + (i % 2)), P(-43 + i * 1.44, 14 + (i % 2))], fill=(178, 166, 144), width=1)
# bậc nam xuống hẻm
r(-12.4, 25.4, -2.6, 34, DAT_, VD, 3); r(-11.4, 25.4, -3.6, 34, DA); [d.line([P(-11.4, 26.2 + i * .88), P(-3.6, 26.2 + i * .88)], fill=VD, width=2) for i in range(9)]
# sàn nghe đàn
tron(-7.5, 12, 10 * S, DAT_, VD, 3); tron(-7.5, 12, 9.2 * S, (222, 212, 190), VD, 2)
for k in range(5):
    q = [P(-7.5 + (i / 20 - 1) * 6.4, 12 + sin(i / 40 * 6.28) * 2.7 + (k - 2) * 1.15) for i in range(41)]; d.line(q, fill=(176, 160, 132), width=2)
for a in (35, 145, 215, 325): tron(-7.5 + 9.6 * cos(radians(a)), 12 + 9.6 * sin(radians(a)), 7, DAT_, VD, 2)
for x, z in ((-13.6, 16.4), (-11.4, 18), (-2.6, 5.8), (-.6, 7.4), (-14, 7.2)): tron(x, z, 10, (232, 196, 110), (160, 110, 50), 2)
# ba nhà đá tròn
def nha(x, z):
    tron(x, z, 5.8 * S, DA, VD, 3); tron(x, z, 5.4 * S, MAI, VM, 3)
    for i in range(12): d.line([P(x, z), P(x + 5.4 * cos(i * .5236), z + 5.4 * sin(i * .5236))], fill=VM if i % 2 else (246, 236, 210), width=2)
    for i in range(0, 12, 2): tron(x + 6.1 * cos(i * .5236), z + 6.1 * sin(i * .5236), 5, (150, 140, 126), (90, 80, 70), 2)
    tron(x, z, 9, DA, VD, 2); r(x - 1, z + 5, x + 1, z + 6.2, GO)
for x, z in ((-36, -.6), (-20.4, -1.6), (9.6, -1.4)): nha(x, z)
# mũi đá: bàn đá đặt đàn, ghế đá mòn; cờ bên kia hẻm
r(23, -27, 27.4, -24.4, (190, 184, 172), VD, 3); r(23.6, -26.2, 26.8, -25.2, (150, 76, 36), (90, 40, 20), 2); tron(24.8, -22.4, 11, (176, 170, 158), VD, 2)
dg([(36.6, -27.4), (40.6, -28), (42.4, -24.6), (40.6, -21.4), (37, -21.6), (35.6, -24.4)], CO2, VACH, 6)
def dai(x, z, n=1, c=(236, 160, 50)):
    d.line([P(x, z), P(x, z - .1)], fill=GO, width=6); tron(x, z, 5, GO)
    for i in range(n): d.line([P(x - t * .32, z + i * 1.1 - .5 + sin(t * .62 + i) * .42) for t in range(0, 15)], fill=c, width=5)
dai(39, -24.6, 2, (250, 200, 70))
for x, z in ((-22, -32), (12.6, -34), (-33, -17.6)): dai(x, z, 2)
# giá căng dây tơ
r(16.6, 5.4, 22.4, 6.2, GO, (70, 44, 28), 2); [d.line([P(17, 5.55 + i * .12), P(22, 5.55 + i * .12)], fill=(250, 244, 226), width=1) for i in range(4)]
# cây, đá, cỏ lau, cờ phái
for x, z in ((-40, -31), (-31, -35), (.6, -34.4), (22.4, -8.6), (-39, 21.6)): tron(x - 1, z, 22, THONG, (36, 56, 38), 3); d.line([P(x + 1.4, z + .6), P(x - 1, z)], fill=GO, width=5)
tron(15.4, 17, 25, (232, 140, 50), (120, 70, 30), 3)
for x, z, a in ((-36.6, -27.6, 15), (-9, -35.4, 14), (6.4, -31.4, 11), (18.4, -33.4, 13), (-42, -14.4, 12), (-29, 21.6, 14), (6.4, 23.2, 12), (22, 13.4, 11), (-41.4, 6.4, 11)): tron(x, z, a, (150, 140, 126), (100, 90, 80), 2)
for x, z in ((-27, -30), (-15, -29), (-39, -21), (-24, -15.4), (4, -26), (9, -17), (-15, -35), (-30, 8 - 1.4), (-23, 6), (-40, 17.6), (-24, 19.4), (-31, 24), (4.6, 7), (9.6, 13), (10, 22.6), (17.6, 21), (22.4, -.4)): tron(x, z, 9, (250, 240, 214), (190, 170, 120), 2)
for x, z in ((-14.6, 23.4), (-.4, 23.4), (-40, 7.4), (-40, 16.8)): r(x - .55, z - 1, x + .55, z + 1, KEM, NAU, 3)
# gió
for x, z in ((40, -33), (31, -7), (8, -22), (-26, -23), (-28, 3.6), (4, 29.6)):
    A, B = P(x, z), P(x - 4.6, z); d.line([A, B], fill=(236, 248, 255), width=3); d.polygon([B, (B[0] + 11, B[1] - 6), (B[0] + 11, B[1] + 6)], fill=(236, 248, 255))
# lối đi vòng
G = (50, 180, 90)
for v in ([(-43, 12), (-17, 12), (-7.5, 12), (-7.5, 33)], [(-7.5, 12), (-7.5, -14), (-7.5, -22), (8, -23.6), (21, -23)], [(-7.5, -22), (-36, -23)], [(-7.5, 1), (-14, 4.8), (-28.4, 6.6), (-28.4, 12)], [(-7.5, 1), (2.4, 5), (14, 9.6), (13, 13.4), (4, 19), (-3, 23.4)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(-12.6, 9.4), (19.6, 7.4), (-13.6, 3.4 - .2), (-37.4, 8)]; CU = [(21.6, -21.4), (-1, 24 - 1.4), (-26, -21)]
MOI[2] = (-27.6, 1.8)
for x, z in MOI: tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z in CU: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(-37, 10.6, 'đi Đồng Cỏ Chăn Thả\n(tạm khóa)', 11); chu(-7.5, 29.4, 'xuống Hẻm Hoàng Thạch\n(tạm nối Thạch Sơn Phái)', 10); chu(38, 22, 'bên kia hẻm\n(chỉ để ngắm)', 11); chu(30, 27, 'đáy hẻm khô,\nsương mỏng', 10, (240, 236, 230))
chu(-15, -19, 'TẦNG TRÊN, cao 4,6, để trống cho gió', 12); chu(-30, 18, 'TẦNG DƯỚI', 12); chu(39, -20.6, 'gió thổi\nsang tây', 11, (240, 240, 246))
NEN = (34, 34, 42); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 34)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, P(-44, 0)[0] - 1, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: người mới, phải vẽ thêm (4 hình).  Chấm trắng: đệ tử Đàn, dùng hình đã có.', fill=(150, 230, 250), font=F(13))
DS = [(1, -7.5, 15.4, 176, 190), (2, -7.5, -6.4, 178, 100), (3, -20.4, -4.6, 120, 118), (4, 28.6, -27.6, 326, 44), (5, 39, -28.4, 392, 62), (6, -22, -29.4, 124, 24), (7, -42, -29, 12, 50), (8, 20.2, 3.8, 292, 168), (9, -26, 12, 30, 188), (10, -7.5, 28, 178, 254),
      (11, 32, 2, 345, 170), (12, 41, 14, 380, 262), (13, 17.6, 18.6, 268, 196), (14, 11.8, 14.6, 252, 162), (15, .8, 21.4, 228, 216), (16, 2.6, -9.6, 222, 98)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/cao_nguyen_gio_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1036)), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Sàn nghe đàn, khắc vân sóng âm', '2  Bậc thang lớn nối hai tầng', '3  Ba nhà đá tròn, mái treo đá chống gió', '4  Mũi đá: bàn đá, đàn bảy dây, ghế đá mòn', '5  Trụ đá bên kia hẻm, cờ đứt đôi', '6  Cột dây vải dài, bay về tây', '7  Thông già bị gió uốn về tây', '8  Giá căng dây đàn (em thêm)',
       '9  Đường lát liền từ cổng tây tới sàn', '10 Bậc nam xuống hẻm', '11 Hẻm sâu, đáy khô, sương mỏng', '12 Vách bên kia hẻm, chỉ để ngắm', '13 Cây hồng (một cây, chỗ khuất gió)', '14 Cỏ lau rạp theo gió', '15 Cờ phái Đàn (như Đài Tuyển Người)', '16 Vách đá chắn gió cho ba nhà']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 732 + (i % 8) * 34), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/cao_nguyen_gio/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(CU), 'nguoi')
