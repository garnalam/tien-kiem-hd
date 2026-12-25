"""Bản phác bố cục 3D - Mộc 10, Rừng Tro (anh chọn bản 2, ngã ba, hai bãi quái). py -X utf8 gen_ai/ban_do/moc/rung_tro/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(7)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 10, 20, 74; X0, ZN = -54, -43; RX, RZ = 108, 86; NEN = (24, 26, 24)
W, H = RX * S + 40, RZ * S + 96
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def bau(x, z, a, b, c=None, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=13, c=(40, 34, 30), nen=(250, 248, 238)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(90, 80, 70))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
TRO, RUNG, DUONG, DEN, THAN = (176, 172, 178), (62, 98, 58), (208, 190, 164), (44, 36, 40), (66, 56, 60)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – RỪNG TRO (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Xám: tro, đi được khắp nơi.  Xanh: rừng còn sống, không qua được.  Nét xanh lá: lối đi.  Viền đỏ: vùng yêu mộc.  Viền tím: vùng quỷ nhỏ.', fill=(205, 205, 200), font=F(14))
r(-54, -43, 54, 43, RUNG)
d.polygon([P(*p) for p in ((-54, -17), (-47, -19), (-44, -27), (-36, -33), (-20, -35), (-4, -36), (-4, -43), (4.4, -43), (4.4, -36), (18, -35), (34, -34), (44, -28), (47, -14), (46, -4), (54, -2), (54, 7.4), (47, 9), (46, 26), (41, 34), (20, 36), (-10, 36.6), (-34, 35), (-45, 30), (-48, 14), (-46, -3), (-54, -5))], fill=TRO)
def duong(ps, w): d.line([P(*p) for p in ps], fill=DUONG, width=int(w * S), joint='curve'); [tron(*p, w * S / 2, DUONG) for p in ps[1:-1]]
BAC = [(0, -43), (.4, -30), (-.6, -16), (0, -4), (-.6, 2)]; TAY = [(-.6, 2), (-12, 1.4), (-24, -3), (-38, -9.6), (-54, -11)]; DONG = [(-.6, 2), (10, 4.6), (24, 5), (38, 3), (54, 2.7)]
for p, w in ((BAC, 6), (TAY, 5.6), (DONG, 5.6)): duong(p, w)
# hai bãi quái
bau(24, -17, 17, 12.5, None, (210, 56, 46), 3); bau(-26, 18.6, 17, 12.5, (188, 174, 196), (128, 70, 190), 3)
for x, z, a, b in ((-27, 19, 13, 8.6), (-33, 24, 8, 5), (-21, 15, 8, 4.6)): bau(x, z, a, b, (170, 132, 192))
for x, z, a, b in ((35, -26, 4, 2), (-18, -21, 5, 2.2), (15, 12, 3.4, 1.4), (-6, 31, 4, 1.8)): bau(x, z, a, b, (176, 146, 194))
# cổ thụ cháy, gốc đen, cây khô, rễ
def than(x, z, a):
    X, Y = P(x, z)
    for i in range(9): g = i * .7 + x; d.line([X, Y, X + math.cos(g) * a * S * 1.7, Y + math.sin(g) * a * S * 1.5], fill=THAN, width=9)
    d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=DEN, outline=(20, 16, 18), width=3)
    for i in range(4): g = i * 1.6 + .5; d.line([X + math.cos(g) * a * 4, Y + math.sin(g) * a * 4, X + math.cos(g + .2) * a * 9, Y + math.sin(g + .2) * a * 9], fill=(240, 118, 40), width=3)
def kho(x, z):
    X, Y = P(x, z)
    for a, b in ((-13, -9), (-4, -16), (10, -13), (14, 0), (-12, 7), (7, 11)): d.line([X, Y, X + a, Y + b], fill=THAN, width=3)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=DEN)
for q in ((-29, -25, 4.4), (42.4, -26, 3.2), (-43, 9.5, 2.8)): than(*q)
VONG = [(10.6, -20.6, 1.5), (13, -9.4, 1.3), (22, -6.4, 1.2), (31.6, -7.6, 1.5), (38.6, -14.6, 1.6), (16, -28.4, 1.5), (26, -29.6, 1.3)]
for q in VONG + [(-15, -13, 1.9), (8.6, 21, 1.9), (-8.6, 12.6, 1.3), (-13.4, 27.4, 1.4), (-6, 24, 1.2)]: than(*q)
for q in ((-10, -26), (-38, -18), (-20, -11), (8.6, -31), (3, 28), (-36.6, 8.8), (-17.6, 8.4), (44, -9), (9, 32)): kho(*q)
def go(x0, z0, x1, z1, w): d.line([P(x0, z0), P(x1, z1)], fill=(20, 16, 18), width=w + 6); d.line([P(x0, z0), P(x1, z1)], fill=(84, 70, 70), width=w)
go(-43, 29, -20, 35, 24); go(-4, 36, 12, 33.4, 20); go(-46, 17, -43, 27, 12)
for x, z in ((-49, 27), (-14, 37.6), (18, 37), (30, 37.4), (6, 38), (-30, 38)): bau(x, z, 2.6, 1.5, (122, 120, 124), (60, 58, 62))
# vườn cây non
r(16.8, 14.4, 40.6, 29.4, (116, 146, 76)); r(18.6, 16.4, 38.8, 27.4, (104, 76, 54), (70, 50, 36), 2)
for i in range(6):
    for j in range(3): x, z = 20.8 + i * 3.2, 18.6 + j * 3.4; X, Y = P(x, z); d.line([X, Y, X, Y - 10], fill=(232, 212, 164), width=3); d.ellipse([X - 7, Y - 16, X + 7, Y - 4], fill=(124, 214, 74), outline=(46, 96, 34))
tron(17.6, 28.2, 8, (255, 206, 96), DEN); r(39.2, 27, 41, 28.8, (150, 104, 64), DEN, 2)
# rừng sống bao quanh
for _ in range(2600):
    x, z = R.uniform(-54, 54), R.uniform(-43, 43); X, Y = P(x, z)
    if pl.getpixel((int(min(X, W - 1)), int(min(Y, H - 1)))) == RUNG and all(pl.getpixel((int(min(max(X + a, 0), W - 1)), int(min(max(Y + b, 0), H - 1)))) not in (TRO, DUONG) for a, b in ((14, 0), (-14, 0), (0, 14), (0, -14))): c = R.choice(((78, 124, 62), (96, 144, 66), (60, 104, 58))); d.ellipse([X - 13, Y - 12, X + 13, Y + 12], fill=c, outline=(40, 70, 38))
for x, z, a in ((-50, -21.6, 3.2), (-51, -1.4, 2.8), (51, -6, 3.4), (51, 11.6, 3)): bau(x, z, a, a * .85, (120, 86, 56), (58, 40, 26), 3); bau(x, z, a * .5, a * .4, (150, 110, 72))
G = (30, 170, 74)
for v in ([(0, -42), (.4, -30), (-.6, -16), (0, -4), (-.6, 2)], [(-.6, 2), (-12, 1.4), (-24, -3), (-38, -9.6), (-53, -11)], [(-.6, 2), (10, 4.6), (24, 5), (38, 3), (53, 2.7)], [(0, -8), (7, -12), (14, -15), (22, -11.6), (32, -14), (30, -23), (20, -24), (14, -15)], [(-10, 1.6), (-14, 9), (-21, 13), (-36, 15), (-36, 25), (-22, 27.4), (-14, 20), (-14, 9)], [(12, 5), (13, 14), (13, 25), (4, 24), (-4, 18), (-6, 6)], [(13, 25), (15, 31), (24, 31.6), (39, 31.6), (43.2, 25), (43.2, 12), (39, 5)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
tron(24, -18.4, 15, (92, 48, 110), (244, 120, 255), 4)
for x, z in ((36.4, -18.6), (13.4, -23.4), (28.4, -9.2)): tron(x, z, 9, (92, 48, 110), (244, 120, 255), 3)
for x, z in ((-33, 15), (-25, 13), (-36, 21), (-27, 23), (-19, 20)): tron(x, z, 8, (240, 230, 250), (110, 50, 170), 4)
tron(42, 8, 9, (110, 225, 255), (10, 50, 110), 3); tron(6.6, -5.6, 9, (110, 225, 255), (10, 50, 110), 3); tron(25, 15.4, 9, (255, 255, 255), (40, 70, 160), 3)
chu(41.4, 9.6, 'Người Canh Tro'); chu(12.4, -4.6, 'Người Trại\nbị thương'); chu(25, 11.4, 'Học Trò Bách Thảo Cốc'); chu(24, -33.4, 'BÃI YÊU MỘC: 1 lớn, 3 nhỏ', 14, (170, 30, 30)); chu(-26, 4.2, 'HỐ KHÓI ĐỘC: 5 quỷ nhỏ', 14, (90, 40, 150))
chu(0, -42.4, 'đi Thiên Niên Lâm (khóa)', 12); chu(-46, -14.8, 'đi Mẫu Thụ (khóa)', 12); chu(48, -1.4, 'về Thụ Ốc', 13)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 62, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, H - 19), 'Chấm tím hồng: yêu mộc.  Chấm trắng viền tím: quỷ nhỏ (hình đã có).  Chấm xanh nhạt: người vẽ mới.  Chấm trắng viền xanh: dùng lại hình cũ.', fill=(150, 230, 250), font=F(14))
DS = [(1, 0, -21, 206, 40), (2, -44, -10.4, 45, 118), (3, 32, 4.4, 372, 150), (4, 24, -13.4, 300, 88), (5, 38.6, -11, 352, 105), (6, -26, 19, 105, 205), (7, 35.6, 22, 322, 212), (8, -29, -20.6, 92, 62), (9, 8.6, 25, 243, 200), (10, 48, -9.6, 405, 84), (11, -32, 34, 70, 262), (12, -22, -36.6, 260, 22)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/moc/y_tuong/rung_tro_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1010)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối bắc vào Thiên Niên Lâm', '2  Lối tây sang Mẫu Thụ, rễ rêu', '3  Đường đất về Thụ Ốc, rộng 5,6', '4  Bãi yêu mộc, trống giữa để đánh', '5  Vòng gốc cây cháy đen', '6  Hố khói độc, quỷ nhỏ trồi từ tro',
       '7  Vườn cây non, cọc, đèn, thùng nước', '8  Cổ thụ cháy, vết than còn đỏ', '9  Gốc cháy và cây khô rải rác', '10 Cây sống, cầu dây treo trên cao', '11 Thân cây đổ chắn mép nam', '12 Rừng còn xanh bao quanh']
for i, t in enumerate(CHU): d3.text((X2 + (i // 6) * 480, 732 + (i % 6) * 32), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 940), 'Đổi so với ảnh chốt: vòng gốc cháy nới rộng cho có chỗ đánh; hố khói lùi khỏi đường; vườn cây non có lối đi quanh cả bốn phía.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/moc/rung_tro/ban_phac_bo_cuc.png'); print(o.size)
