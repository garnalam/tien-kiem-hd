"""Bản phác bố cục 3D - Thổ 10, Đồng Cỏ Chăn Thả (anh chọn bản 1). py -X utf8 gen_ai/ban_do/tho/dong_co/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(9)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 10, 20, 74; X0, ZN = -54, -43; RX, RZ = 108, 86; NEN = (22, 26, 32)
W, H = RX * S + 40, RZ * S + 96
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def bau(x, z, a, b, c=None, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def da(ps, c): d.polygon([P(*p) for p in ps], fill=c)
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=w, joint='curve')
def chu(x, z, t, s=13, c=(40, 34, 30), nen=(250, 248, 238)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(90, 80, 70))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CO, CO2, DUONG, DAT, VACH, NUOC, DA = (188, 196, 96), (168, 180, 80), (206, 198, 178), (216, 172, 112), (176, 120, 66), (112, 172, 204), (164, 160, 150)
d.rectangle([*P(-54, -43), *P(54, 43)], fill=CO)
for _ in range(1500): x, z = R.uniform(-54, 54), R.uniform(-43, 30); X, Y = P(x, z); d.line([X, Y, X + R.choice((-5, -4)), Y - 5], fill=R.choice(((160, 172, 74), (206, 208, 112), (222, 200, 104))), width=1)
da([(24, -43), (54, -43), (54, 29), (30, 29), (27, 20), (23, 8), (22, -8), (22, -24)], (172, 178, 92))                       # bờ đông cỏ hoang
# vách đất phía nam và khoảng trời dưới vực; lối nam là bậc đá đi xuống trong khe
da([(-54, 31), (-38, 30), (-22, 32), (-5, 30.6), (-5, 43), (-54, 43)], VACH); da([(5, 30.6), (16, 31.4), (27, 30), (27, 43), (5, 43)], VACH); da([(35, 30), (44, 31.6), (54, 30), (54, 43), (35, 43)], VACH)
for x in range(-54, 54, 3): net([(x, 32.6), (x + R.uniform(-.4, .4), 43)], (150, 98, 54), 2)
# đồi thông đông bắc, sườn thoải
bau(43, -34, 13, 8, (200, 206, 112), (150, 158, 74)); bau(44, -35.4, 7, 4, (210, 214, 124))
# suối: từ khe đá xuống, qua dưới cầu, đổ thành thác
SU = [(24, -38), (21, -30), (17.4, -21), (17, -11), (19, 0), (22, 11), (27, 21), (31, 30)]
net(SU, (150, 126, 88), 78); net(SU, NUOC, 62); net([(a + .8, b) for a, b in SU], (196, 226, 240), 5)
d.rectangle([*P(27.4, 30), *P(34.6, 43)], fill=(214, 236, 246)); [net([(x, 30), (x, 43)], (168, 206, 226), 3) for x in (28.6, 30, 31.4, 33)]
bau(12.6, -11, 4.6, 3.4, (212, 196, 160), (176, 156, 116))                                                        # bãi sỏi bò xuống uống
for x, z, a, b in ((20, -38, 3, 2), (28, -38, 3, 2.2), (24, -40.4, 4, 2), (18, -34, 1.6, 1.1), (27, -32, 1.6, 1.1)): bau(x, z, a, b, DA, (96, 92, 86))
# rãnh nước: suối -> máng -> ruộng
net([(18, -23), (4, -21.4), (-13, -20.6), (-30, -20), (-44, -17)], (120, 104, 80), 13); net([(18, -23), (4, -21.4), (-13, -20.6), (-30, -20), (-44, -17)], NUOC, 7)
# đường: lát đá liền từ cổng đông qua cầu, rẽ xuống nam; nhánh tây và lối vào nhà là đường đất
net([(-54, 2), (-42, .6), (-28, -1), (-12, .6), (0, .6)], DAT, 54); net([(-33, -23.6), (-32.6, -15), (-32, -9), (-30, -1)], DAT, 28); d.rectangle([*P(-35, -21.6), *P(-31, -18.4)], fill=(188, 184, 174), outline=(96, 92, 86), width=3)
net([(54, -7), (44, -6), (34, -2), (24, 0), (12, .4), (0, .6), (-1, 10), (.6, 20), (0, 30)], DUONG, 62)
for t in ((-1, 0), (1, 0)): net([(54, -7 + t[0]), (44, -6 + t[0]), (34, -2 + t[0]), (24, t[0]), (12, .4 + t[0]), (2, .6 + t[0])], (176, 166, 144), 1)
d.rectangle([*P(-3.4, 30), *P(3.4, 43)], fill=(196, 188, 170)); [net([(-3.4, z), (3.4, z)], (140, 132, 116), 2) for z in range(31, 43)]
d.rectangle([*P(13.4, -4), *P(25, 4.2)], fill=(188, 184, 174), outline=(96, 92, 86), width=3); [net([(x, -4), (x, 4.2)], (120, 116, 108), 2) for x in (17.2, 21)]
# ruộng kê bậc thang
for x, z, a, b in ((-54, -28, 11, 5), (-54, -19, 12.6, 5), (-54, -10, 11, 4.4), (-54, 13, 9.6, 5)): bau(x, z, a, b, (150, 142, 124), (96, 90, 80)); bau(x, z, a - 1, b - .9, (236, 192, 72))
# nhà, chuồng, đống rơm, máng
def hop(x0, z0, x1, z1, c, o=(70, 60, 50), w=3): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
hop(-40, -35, -26, -25, (206, 170, 82)); net([(-40, -30), (-26, -30)], (160, 124, 56), 3); hop(-35, -25, -31, -23.6, (120, 84, 56))
hop(-17, -36, 3, -24.6, (196, 164, 110), (124, 120, 112), 9); net([(-10, -24.6), (-4, -24.6)], (150, 104, 62), 8); bau(-20.6, -28, 2.6, 2.2, (232, 190, 84), (150, 112, 50)); hop(-16, -21.8, -10, -19.6, NUOC, (110, 106, 100), 4)
# khoảng đất bò húc nhau, khúc gỗ ngồi xem
bau(-27, 15, 10, 6.4, DAT, (186, 142, 88)); [net([a, b], (124, 84, 54), 9) for a, b in (((-37, 7.8), (-33.4, 6.8)), ((-30, 6.4), (-26, 6.2)), ((-39, 20), (-37.4, 23)))]
# tường đá thấp giữ bò khỏi vực
for p in ([(-54, 28.4), (-38, 27.6), (-22, 29.2), (-5, 28)], [(5, 28), (16, 28.8), (25, 27.6)]): net(p, (128, 122, 112), 9); net(p, (192, 186, 174), 5)
# lau, đá, cây
def lau(x, z): X, Y = P(x, z); [d.line([X + a, Y, X + a - 11, Y - 15], fill=(250, 244, 220), width=2) for a in (-6, -2, 2, 6)]
for x, z in ((28, -26), (31, -14), (28, -9), (47, -12), (51, -24), (29, 7), (33, 12), (30, 17), (46, 6), (50, 13), (36, 25), (48, 25), (41, 9), (52, 2), (35, -27), (11, 24), (-45, 25), (-10, 25), (-48, -36), (7, -37)): lau(x, z)
for x, z, a, b in ((44, 17, 3, 2), (47, 19.4, 2, 1.4), (30, -19, 1.6, 1.1), (34, 22, 1.4, 1), (-46, 20, 1.6, 1.1), (8, 13, 1.3, .9), (50, -17, 1.8, 1.2)): bau(x, z, a, b, DA, (96, 92, 86))
def cay(x, z, r, c): tron(x, z, r, c, (50, 60, 40), 2)
for x, z in ((-46, -36), (-43.4, -38), (-22, -38.4), (6, -39), (9, -37.4), (50, 4)): cay(x, z, 13, (52, 92, 62))
cay(44, -36, 26, (58, 104, 58)); cay(-45, -29.4, 18, (232, 138, 52)); cay(-22.6, -34, 17, (232, 138, 52))
for x, z in ((-41, -22.6), (12, -33), (-12, 24.6), (32, -31), (48, -1)): cay(x, z, 9, (236, 150, 50))
# hai vùng quái
bau(41, 15.6, 12, 9.4, None, (210, 56, 46), 3); bau(38, -19, 12, 6.8, None, (238, 110, 30), 3)
# lối đi
G = (30, 150, 64)
for v in ([(53, -7), (34, -2), (20, 0), (0, .6), (-28, -1), (-53, 2)], [(0, .6), (-1, 10), (.6, 20), (0, 41)], [(-30, -1), (-32, -12), (-32, -22)], [(-32, -16), (-16, -17), (2, -16), (10, -9), (8, 0)], [(-14, .6), (-18, 9), (-27, 21), (-42, 14), (-42, 1)], [(-1, 12), (10, 18), (16, 24)], [(34, -2), (36, 8), (42, 22), (50, 9), (46, -6)], [(34, -2), (28, -14), (40, -23), (50, -14), (46, -6)], [(40, -23), (43, -31)]): net(v, G, 3)
# bò
def bo(x, z, r=9, c=(188, 124, 58)): X, Y = P(x, z); d.ellipse([X - r * 1.5, Y - r * .8, X + r * 1.5, Y + r * .8], fill=c, outline=(96, 58, 28), width=2)
for x, z, r in ((-12, -31, 9), (-3, -30, 9), (-24, -10, 9), (-21, -8.6, 5), (-8, -10, 9), (-5, -8.6, 5), (11, -13, 9), (12, -9, 9), (9.4, -10.6, 5), (-44, 23, 9), (-41, 24, 5), (10, 9, 9), (7, 21, 9), (9.8, 22.4, 5)): bo(x, z, r)
bo(-29.4, 15, 12, (150, 90, 42)); bo(-24.6, 15, 12, (150, 90, 42))
for x, z in ((36, 12), (43, 10.6), (49, 17), (38, 20), (44, 22.4)): tron(x, z, 10, (110, 110, 116), (255, 120, 120), 4)
for x, z in ((33, -19), (43, -18)): bo(x, z, 13, (120, 60, 36)); tron(x, z, 5, (255, 140, 40))
tron(-17, 13, 9, (110, 225, 255), (10, 50, 110), 3); tron(4.6, -11, 9, (110, 225, 255), (10, 50, 110), 3); tron(10, 5.6, 9, (255, 255, 255), (40, 70, 160), 3)
chu(-17, 14.6, 'Ông Chăn Bò'); chu(1, -15.6, 'Bé Lùa Bê'); chu(5.4, 6.8, 'Lính Giữ Cầu')
chu(41, 25.6, 'BÃI ĐÁ: 5 sói đồng cỏ', 14, (170, 30, 30)); chu(38, -12.6, 'CỎ HOANG: 2 bò hoang', 14, (170, 84, 10)); chu(-27, 22.6, 'hai bò mộng húc nhau', 12)
chu(-46.6, 4, 'đi Đồi Bậc Thang (khóa)', 11); chu(0, 37, 'xuống Thác Đá (khóa)', 12); chu(47, -4.6, 'về Cao Nguyên Gió', 12); chu(-13, -19, 'máng nước', 11); chu(-41, -14.6, 'phiến đá qua rãnh', 11); chu(43, -40, 'gò thông, leo lên được', 11)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐỒNG CỎ CHĂN THẢ (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Xanh: cỏ, đi và đánh được.  Xám sáng: đường lát đá.  Vàng nâu: đường đất.  Nét xanh lá: lối đi.  Viền đỏ, viền cam: hai vùng quái.', fill=(205, 205, 200), font=F(14))
d.text((20, H - 19), 'Bầu nâu: bò, bê.  Chấm xám viền đỏ: sói.  Bầu nâu chấm cam: bò hoang.  Chấm xanh nhạt: người vẽ mới.  Chấm trắng viền xanh: dùng lại hình cũ.', fill=(150, 230, 250), font=F(14))
DS = [(1, -51.6, -1.6, 10, 145), (2, 3, 34, 212, 262), (3, 51.6, -9.6, 408, 124), (4, -38, -33, 74, 34), (5, 1, -34, 236, 38), (6, -26, 11, 126, 168), (7, 24.8, -5.6, 312, 136), (8, 23.4, -35, 304, 34), (9, 31, 36, 384, 246), (10, -51, -23.6, 14, 88), (11, -34, 26.2, 60, 214), (12, 12.6, -15.4, 254, 108), (13, 48, -36, 366, 14), (14, 34, 15, 356, 172)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/dong_co_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1030)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây sang Đồi Bậc Thang', '2  Bậc đá nam xuống Thác Đá', '3  Lối đông về Cao Nguyên Gió', '4  Nhà người chăn bò', '5  Chuồng bò, đống rơm', '6  Khoảng đất bò húc nhau', '7  Cầu đá phiến',
       '8  Khe đá, đầu nguồn suối', '9  Thác đổ xuống vực', '10 Ruộng kê bậc thang', '11 Tường đá thấp giữ bò', '12 Bãi sỏi bò xuống uống', '13 Gò thông già', '14 Cỏ lau, chỗ sói rình']
for i, t in enumerate(CHU): d3.text((X2 + (i // 7) * 480, 726 + (i % 7) * 30), t, fill=(225, 225, 235), font=F(18))
for i, t in enumerate(('Đổi so với ảnh chốt: đường uốn nhẹ thay vì thẳng đuột; sói chỉ ở bờ đông; rãnh nước lấy từ suối, qua máng rồi chảy về ruộng', '(ảnh chốt nước tự chảy ra từ lỗ tường); đường lát đá chạy liền từ Cao Nguyên Gió qua cầu xuống nam, khớp với đường bên map kia.')): d3.text((X2, 946 + i * 22), t, fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/tho/dong_co/ban_phac_bo_cuc.png'); print(o.size)
