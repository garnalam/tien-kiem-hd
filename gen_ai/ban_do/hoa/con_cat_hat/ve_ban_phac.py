"""Bản phác bố cục 3D - Hỏa 14, Cồn Cát Hát (người dùng chốt Bản 1 ngày 31/12/2026: y_tuong/con_cat_hat_chot.png). py -X utf8 gen_ai/ban_do/hoa/con_cat_hat/ve_ban_phac.py"""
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
CAT, SANG, TOI, DUONG, DA_ = (244, 200, 124), (252, 224, 160), (198, 142, 92), (222, 166, 100), (164, 76, 54)
d.rectangle([*P(-54, -43), *P(54, 43)], fill=CAT)
def con(dinh, toi, sang):
    da(dinh + toi[::-1], TOI); da(dinh + sang[::-1], SANG); net(dinh, (255, 244, 206), 4)
# ======================== cồn cát ========================
con([(-54, -38), (-40, -35), (-28, -39), (-14, -34), (0, -38), (14, -35), (30, -40), (42, -35), (54, -38)], [(-54, -43), (54, -43)], [(-54, -25), (-40, -22), (-24, -23), (-8, -24), (8, -24), (24, -23), (40, -23), (54, -24)])
for x0, x1, z0, z1, k in ((-46, -33, -35, -24, 7), (-19, -8, -35, -25, 7), (13, 25, -35.6, -25, 7), (41, 51, -35, -26, 6)): da([(x0, z0), (x0 + 4, z0 - 1.6), (x1, (z0 + z1) / 2), (x1 - 3, z1), (x0 + 1, z1 - 1)], TOI); net([(x0, z0), (x0 + 4, z0 - 1.6), (x1, (z0 + z1) / 2), (x1 - 3, z1)], (255, 244, 206), 4)
con([(-54, 12), (-42, 15), (-32, 19), (-24, 24), (-22, 32), (-30, 43)], [(-54, 43), (-30, 43)], [(-54, 6), (-40, 9), (-28, 13.6), (-19.6, 20), (-19, 33), (-24, 43)])
con([(54, 10), (44, 14), (33, 17), (24, 22), (21.6, 32), (28, 43)], [(54, 43), (28, 43)], [(54, 5), (42, 8.6), (30, 12.6), (18.6, 20), (18.4, 33), (23, 43)])
con([(-24, 41), (-8, 40), (8, 40.6), (23, 41)], [(-24, 43), (23, 43)], [(-22, 38.6), (-8, 37.8), (8, 38), (22, 38.6)])
# ======================== đường ========================
TAY, DONG, NAM = [(-54, -6), (-42, -6.6), (-30, -8), (-18, -8), (-7, -4)], [(7, -4), (16, -8), (27, -9), (40, -10.6), (54, -12)], [(0, 4), (.6, 13), (-.4, 22), (0, 30)]
for p in (TAY, DONG, NAM): net(p, DUONG, 44)
bau(0, -3, 9, 5.4, DUONG)
for p in (TAY, DONG):
    for a in (-1.1, 0, 1.1): net([(x, z + a) for x, z in p], (190, 132, 78), 1)
for x, z in ((-1.4, 9), (1.8, 12), (-1.2, 15.6), (1.6, 18.6), (-1.6, 21.4)): bau(x, z, .9, .5, (206, 176, 140), (130, 98, 74), 1)
# ======================== vùng quái ========================
DO, TIM, NAU, XANH = (210, 46, 40), (150, 40, 120), (120, 70, 20), (60, 70, 150)
VUNG = [(0, -5.4, 8, 5, (20, 16, 20)), (-23, 2.4, 8, 5, DO), (16, -15.8, 7.4, 3.8, DO), (23, 2.4, 8, 5, TIM), (-26, -15.6, 8.6, 3.8, TIM), (36, -17, 8, 3.6, XANH), (0, 32, 16.6, 5, NAU)]
for x, z, a, b, c in VUNG: bau(x, z, a, b, None, c, 3)
# ======================== đồ đạc ========================
def bui(x, z): [tron(x + a, z + b, 10, (206, 62, 66), (110, 26, 40), 2) for a, b in ((-.9, .3), (.9, .3), (0, -.6))]
def lau(x, z): A, B = P(x, z); [(d.line([A + i * 6, B, A + i * 6 + 4, B - 20], fill=(150, 146, 60), width=2), d.line([A + i * 6 + 4, B - 20, A + i * 6 + 9, B - 27], fill=(255, 250, 232), width=5)) for i in range(-3, 4)]
def lo(x, z, a=20): X, Y = P(x, z); d.ellipse([X - a, Y - a * .7, X + a, Y + a * .7], fill=(150, 84, 62), outline=(70, 34, 30), width=3); d.ellipse([X - a * .35, Y - a * .28, X + a * .35, Y + a * .28], fill=(255, 220, 150))
def gach(x, z, a=3.2, b=1.5): d.rectangle([*P(x - a, z - b), *P(x + a, z + b)], fill=(186, 92, 62), outline=(80, 36, 30), width=3); net([(x - a, z), (x + a, z)], (120, 54, 42), 2); net([(x, z - b), (x, z)], (120, 54, 42), 2); net([(x - a / 2, z), (x - a / 2, z + b)], (120, 54, 42), 2)
def leu(x, z, a, b):
    for i in range(6): d.rectangle([*P(x - a + i * a / 3, z - b), *P(x - a + (i + 1) * a / 3, z + b)], fill=((178, 62, 50), (232, 212, 176))[i % 2])
    d.rectangle([*P(x - a, z - b), *P(x + a, z + b)], outline=(70, 34, 30), width=3); net([(x - a, z - b), (x, z), (x + a, z - b)], (90, 44, 36), 2); net([(x - a, z + b), (x, z), (x + a, z + b)], (90, 44, 36), 2); d.rectangle([*P(x - .9, z + b - .5), *P(x + .9, z + b + .2)], fill=(40, 22, 24))
def thap(x, z, a): d.rectangle([*P(x - a, z - a), *P(x + a, z + a)], fill=(140, 84, 66), outline=(50, 26, 26), width=4); d.rectangle([*P(x - a * .45, z - a * .45), *P(x + a * .45, z + a * .45)], fill=(90, 50, 44))
def kien(x, z): d.rectangle([*P(x - .8, z - .55), *P(x + .8, z + .55)], fill=(236, 222, 176), outline=(110, 88, 58), width=2)
def thung(x, z): d.rectangle([*P(x - .7, z - .6), *P(x + .7, z + .6)], fill=(132, 86, 56), outline=(60, 36, 28), width=2)
def coc(x, z): A, B = P(x, z); d.line([A, B, A, B - 22], fill=(70, 46, 36), width=5); d.polygon([(A, B - 22), (A - 18, B - 17), (A, B - 12)], fill=(206, 44, 46))
for q in ((-37, -18.6), (-14.6, -18.6), (22.6, -20), (45, -3.4), (37, 10.4), (-34, 11.6), (-13, 16.4), (13, 15.6), (22, 14.6), (-46, 3)): bui(*q)
for q in ((-31, -13), (-15, -20.4), (-45, 7), (-24, 20.4), (24, 17.6), (17, 17), (-20, 27)): lau(*q)
lo(-27, -17.6, 27); lo(-21, -17.2, 17); lo(18, 12, 26); gach(13.6, 12.6, 1.7, 1.2)
gach(-19, 12.6, 4, 1.8); gach(-15.6, 21.6, 2.6, 1.4); gach(41.6, -1, 3.4, 2); gach(43.6, 3.6, 2.8, 1.6); gach(38, 7, 1.4, .9); gach(32.6, 12.4, 1.2, .8)
thap(38, -17.4, 2.2); thap(32, -18, 1.4); thap(43, -18.4, 1.2)
leu(-3, -13.4, 4.4, 2.6); leu(-18, -2, 3.2, 2); leu(18, -2, 3.2, 2)
for q in ((-9.6, 4.6), (-7.8, 4.6), (-8.7, 3.4), (-5.6, 5.4), (-19.6, 1.2), (21.6, 1.2), (22.8, .4)): kien(*q)
for q in ((-8.6, -13.6), (-6.4, -10), (-4.8, -10), (3, -11.4), (-22.4, .6), (13.2, -.4), (13.4, .9)): thung(*q)
tron(0, -2, 19, (120, 112, 104), (60, 50, 48), 3); tron(0, -2, 11, (250, 130, 40), (120, 40, 20), 2); [tron(e * 3.6, -1.6, 7, (120, 78, 50), (60, 36, 28), 2) for e in (-1, 1)]
A, B = P(4.6, -13.6); d.line([A, B, A, B - 40], fill=(50, 34, 30), width=6); d.polygon([(A, B - 40), (A - 46, B - 34), (A - 34, B - 28), (A - 42, B - 20), (A, B - 18)], fill=(34, 28, 34))
d.rectangle([*P(7.4, -13.4), *P(12.2, -12.6)], fill=(104, 66, 44), outline=(50, 30, 24), width=2); [d.line([*P(8 + i * .95, -12.8), P(8 + i * .95, -12.8)[0], P(0, -14.6)[1]], fill=(210, 214, 224), width=5) for i in range(5)]
for q in ((-49, -9.4), (-36, -10.4), (47, -15.4)): coc(*q)
# ======================== lối đi ========================
XL = (30, 170, 74); net([(-53, -6), (-42, -6.6), (-30, -8), (-18, -8), (-7, -4), (0, 1.4), (7, -4), (16, -8), (27, -9), (40, -10.6), (53, -12)], XL, 3); net([(0, 1.4), (.6, 13), (-.4, 22), (0, 28)], XL, 3)
AN = [(-42, -6.6), (-37, 1), (-31, 8.6), (-12, 9.4), (.4, 9), (11, 9), (28, 9), (34.6, 2), (36, -9.8)]
for a, b in zip(AN, AN[1:]):
    n = int(math.dist(a, b) / 1.6)
    for i in range(0, n, 2): net([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)], (20, 110, 220), 4)
# ======================== quái, người ========================
QUAI = {DO: [(-28, .4), (-25.6, 4.8), (-21.6, 3.4), (-17.8, 4.4), (-22, 6), (-29, 3.4), (11.4, -17.4), (15, -14), (18.6, -17.6), (21, -14.6)], TIM: [(18, 3.4), (22, 5.6), (26, 4.4), (28.6, 1), (24.6, .6), (-32, -15), (-28, -13.4), (-23, -13.8), (-19.4, -14)], XANH: [(30, -15.4), (35, -15), (41, -15.4), (35, -19.4)], NAU: [(-12, 32), (-7, 29.6), (-6, 34.6), (-1, 32), (4, 35), (6, 30), (11, 32.6), (13.4, 31)]}
for c, ds in QUAI.items(): [tron(x, z, 8, c, (255, 236, 210), 3) for x, z in ds]
tron(-2, -8.2, 15, (20, 16, 20), (255, 210, 90), 4)
for q in ((-43, -11.4), (-46.6, -1.2)): tron(*q, 9, (110, 225, 255), (10, 50, 110), 3)
chu(-43, -15.4, 'Người Chép Tiếng Cát', 12); chu(-46.6, .2, 'Lái Buôn Mất Hàng', 12)
chu(0, -6.4, 'ĐẦU LĨNH CƯỚP', 12, (150, 20, 20)); chu(-29, -4.2, 'LỀU TÂY: 6 cướp', 13, DO); chu(17, -21.6, 'GIÁ ĐAO: 4 cướp', 13, DO); chu(29, -4.6, 'LỀU ĐÔNG: 5 cung thủ', 13, TIM); chu(-26, -22, 'ĐÁ HÁT: 4 cung thủ', 13, TIM); chu(37, -23, 'THÁP ĐỔ: 4 đại bàng', 13, XANH); chu(0, 36, 'HỐC CÁT NAM: 8 sâu cát', 13, NAU)
chu(-48, -4.4, 'về Hoàng Sa', 12); chu(45.4, -9.2, 'đi Phế Tích Cổ Quốc (khóa)', 11); chu(-1, 23.4, 'đường cụt, không có map phía nam', 11)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CỒN CÁT HÁT (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Nét xanh lá: đường chính, xuyên qua trại cướp.  Nét đứt xanh dương: lối lách mép nam, không chạm vùng quái nào.', fill=(205, 205, 200), font=F(14))
d.text((20, H - 19), 'Vòng: vùng quái, mỗi vùng một loài.  Chấm đỏ: cướp.  Tím: cung thủ.  Nâu: sâu cát.  Xanh đậm: đại bàng.  Đen: trùm.  Xanh nhạt: người.', fill=(150, 230, 250), font=F(14))
DS = [(1, -52, -8.4, 14, 118), (2, 5, -31, 164, 22), (3, -30.6, -18.6, 88, 58), (4, -6.8, -15.4, 190, 82), (5, -20.6, -4.6, 100, 126), (6, 20.6, -4.6, 320, 128), (7, 2.6, -.4, 214, 146), (8, 12.6, -11.4, 262, 96), (9, 41, -20, 402, 62), (10, -23.4, 13.6, 94, 212), (11, 21.4, 11, 324, 200), (12, 2.8, 17, 212, 262), (13, 51.6, -14.4, 410, 112), (14, 46, -2.6, 410, 148), (15, -48, 6.4, 20, 238)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421; ch = Image.open('gen_ai/ban_do/hoa/y_tuong/con_cat_hat_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1010)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây về Hoàng Sa', '2  Cồn cao phía bắc, cát bay trên đỉnh', '3  Đá hát, có lỗ cho gió thổi qua', '4  Lều đầu lĩnh', '5  Lều tây', '6  Lều đông', '7  Bếp lửa, nồi treo', '8  Cờ đen, giá đao', '9  Tháp đổ', '10 Bậc đá đỏ tây nam', '11 Đá hát đông nam', '12 Lối nam xuống hốc cát', '13 Lối đông sang Phế Tích Cổ Quốc', '14 Bậc đá đỏ phía đông', '15 Lau trắng, bụi liễu đỏ']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 480, 726 + (i % 8) * 28), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 958), 'Đổi so với ảnh chốt: đống kiện hàng đưa về cạnh bếp lửa như ảnh gốc; thêm cọc vải đỏ ở hai cổng cho liền', fill=(150, 230, 250), font=F(15)); d3.text((X2, 980), 'với đường bên Hoàng Sa; lối nam dẫn xuống một hốc cát kín vì phía đó không có map.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hoa/con_cat_hat/ban_phac_bo_cuc.png'); print(o.size)
