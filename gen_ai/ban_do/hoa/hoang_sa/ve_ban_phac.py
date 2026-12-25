"""Bản phác bố cục 3D - Hỏa 09, Hoàng Sa (anh chọn bản 2, hai lòng chảo). py -X utf8 gen_ai/ban_do/hoa/hoang_sa/ve_ban_phac.py"""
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
# cồn cát: ps = đường đỉnh; sườn tối (dốc) một bên, sườn sáng (thoải) một bên
def con(dinh, toi, sang):
    da(dinh + toi[::-1], TOI); da(dinh + sang[::-1], SANG); net(dinh, (255, 244, 206), 4)
con([(-54, -36), (-30, -38), (-10, -36), (10, -39), (30, -36), (54, -38)], [(-54, -43), (54, -43)], [(-54, -30), (-34, -29), (-20, -31), (-6, -29), (10, -31), (28, -29), (54, -29)])
# đụn giữa: hai khúc, chừa khe thông
con([(4, -30), (6, -22), (3.4, -15), (7, -9), (5, -4.6)], [(-1, -30), (0, -22), (-2.4, -15), (.6, -9), (1.6, -4.6)], [(12, -30), (15, -22), (13, -15), (14.6, -9), (9, -4.6)])
con([(5, 7.6), (3, 14), (7, 21), (4, 29), (8, 43)], [(1.6, 7.6), (-2.6, 14), (.6, 21), (-1, 29), (0, 43)], [(9, 7.6), (13, 14), (16, 21), (17, 30), (22, 43)])
con([(-54, 31), (-44, 29), (-34, 33), (-26, 37), (-22, 43)], [(-54, 43), (-22, 43)], [(-54, 24), (-44, 23), (-32, 27), (-21, 34), (-17, 43)])
con([(22, 43), (30, 34), (40, 28), (54, 24)], [(22, 43), (54, 43)], [(19, 40), (27, 29), (38, 22.6), (54, 18)])
# núi đá đỏ
def nui(ps, mat): da(ps, DA_); da(mat, (196, 104, 72)); net(ps + ps[:1], (88, 40, 34), 3)
nui([(-54, -43), (-34, -43), (-31, -33), (-24, -29), (-28, -26), (-40, -24), (-54, -21)], [(-54, -43), (-36, -43), (-35, -35), (-44, -31), (-54, -29)])
nui([(34, -43), (54, -43), (54, -21), (46, -22), (40, -26), (30, -27), (29, -31), (35, -34)], [(38, -43), (54, -43), (54, -29), (47, -30), (40, -34)])
# đường đoàn buôn
net([(-54, -1), (-44, -1), (-37, 1)], DUONG, 46); net([(-9, 1.4), (0, 1.6), (10, .4), (22, -3), (36, -9), (54, -12)], DUONG, 46); net([(-19, 13), (-17, 22), (-11, 32), (-8, 43)], DUONG, 46)
for a in (-1.1, 0, 1.1):
    net([(-54, -1 + a), (-44, -1 + a), (-37, 1 + a)], (190, 132, 78), 1); net([(-9, 1.4 + a), (0, 1.6 + a), (10, .4 + a), (22, -3 + a), (36, -9 + a), (54, -12 + a)], (190, 132, 78), 1); net([(-19 + a, 13), (-17 + a, 22), (-11 + a, 32), (-8 + a, 43)], (190, 132, 78), 1)
# ao lau sậy
bau(-54, -13, 9.6, 6.6, (132, 160, 70), (80, 100, 44)); bau(-54, -13, 6.4, 4.2, (62, 168, 200), (30, 110, 140))
# vòng cát cháy
X, Y = P(-23, 1)
for i in range(420): g = R.uniform(0, 6.283); k = 1 + R.gauss(0, .035); q = R.uniform(1.5, 5.5); a, b = X + math.cos(g) * 140 * k, Y + math.sin(g) * 104 * k; d.ellipse([a - q, b - q * .7, a + q, b + q * .7], fill=R.choice(((84, 56, 56), (112, 74, 66), (64, 44, 48))))
# hai vùng quái
bau(-35, 15.4, 14, 9.6, None, (210, 56, 46), 3); bau(33, 4, 17, 13.4, None, (238, 140, 40), 3)
# cọc vải đỏ
def coc(x, z): A, B = P(x, z); d.line([A, B, A, B - 22], fill=(70, 46, 36), width=5); d.polygon([(A, B - 22), (A + 18, B - 17), (A, B - 12)], fill=(206, 44, 46))
for q in ((-48, -4.4), (-40, -3), (-7, -2.4), (11, -3.4), (22, -7), (34, -12.6), (46, -15.4), (-23.4, 19), (-13, 21.6), (-15.8, 31), (-4.6, 36.4)): coc(*q)
# xe gãy, xương, hồ dương khô, liễu đỏ, đá, cỏ
def xe(x, z): A, B = P(x, z); d.polygon([(A - 36, B + 2), (A + 26, B - 16), (A + 34, B + 8), (A - 26, B + 22)], fill=(124, 80, 52), outline=(60, 38, 28)); d.ellipse([A - 10, B, A + 18, B + 28], outline=(60, 38, 28), width=5)
xe(-41, 15)
A, B = P(26, 11); d.line([A - 40, B, A + 36, B], fill=(252, 246, 230), width=6); [d.arc([A - 20 + i * 9, B - 3, A - 8 + i * 9, B + 22], 90, 270, fill=(252, 246, 230), width=3) for i in range(5)]; d.ellipse([A - 56, B - 9, A - 36, B + 6], fill=(252, 246, 230), outline=(120, 104, 90))
A, B = P(37, 3); d.ellipse([A - 16, B - 6, A + 16, B + 10], fill=(150, 128, 108)); [d.line([A, B, A + p, B + q], fill=(238, 224, 204), width=w) for p, q, w in ((0, -46, 9), (-32, -66, 5), (30, -70, 5), (-14, -74, 5), (18, -48, 5))]
def lieu(x, z): [tron(x + a, z + b, 11, (226, 148, 178), (150, 84, 112), 2) for a, b in ((-1, .3), (1, .3), (0, -.7))]
for q in ((-10, -24), (18, -23), (44, 13), (18, 17.4), (-49, 20.4), (-28, 26), (-32, -20), (47, -3)): lieu(*q)
for x, z, a, b in ((-22, -24.6, 1.8, 1.2), (25, -23, 2, 1.3), (-44, -18.4, 1.8, 1.1), (41, 7, 1.7, 1), (-50, 9, 1.6, 1), (30, 20, 2, 1.2)): bau(x, z, a, b, (160, 96, 74), (90, 50, 42))
for _ in range(46):
    x, z = R.uniform(-50, 50), R.uniform(-24, 26); X, Y = P(x, z)
    if pl.getpixel((int(X), int(Y))) == CAT: [d.line([X, Y, X + a, Y - 8], fill=(196, 158, 60), width=2) for a in (-5, 0, 5)]
# lối đi
G = (30, 170, 74)
for v in ([(-53, -1), (-42, 0), (-33, 0), (-23, 1), (-9, 1.4), (4, 1.4), (14, -.6), (28, -6), (40, -11), (53, -12)], [(-23, 1), (-20, 12), (-17, 22), (-11, 32), (-8, 42)], [(-20, 12), (-30, 14), (-40, 11), (-42, 0)], [(-23, 1), (-22, -14), (-12, -19), (-8, -8), (-9, 1.4)], [(14, -.6), (20, 8), (30, 14), (42, 8), (44, -6), (40, -11)], [(28, -6), (24, -16), (36, -19), (40, -11)], [(14, -.6), (14, -12), (6.4, -18)]): net(v, G, 3)
for x, z in ((-44, 11.4), (-37, 19.4), (-34, 11.4), (-29, 18)): tron(x, z, 10, (92, 40, 60), (255, 120, 120), 4)
for x, z in ((22, 3), (31, 7), (43, 1.4), (35, 13), (27, -3)): tron(x, z, 9, (214, 120, 60), (90, 40, 20), 3)
bau(-19.4, -3.4, 2.4, 1.3, (170, 116, 70), (96, 62, 38)); tron(-23.6, -3, 9, (110, 225, 255), (10, 50, 110), 3); tron(9.4, 4, 9, (110, 225, 255), (10, 50, 110), 3); tron(-4, 29.4, 9, (255, 255, 255), (40, 70, 160), 3)
chu(-23.4, -8, 'Người Dẫn Đường + lạc đà nằm'); chu(10.6, 5.4, 'Người Buộc Vải'); chu(-4, 25.4, 'Lính Gác'); chu(-36, 24.6, 'XE GÃY: 4 tên cướp', 14, (170, 30, 30)); chu(33, 16, 'BÃI XƯƠNG: 5 bọ cạp cát', 14, (170, 84, 10))
chu(-46.4, 2.2, 'đi Lục Châu (khóa)', 12); chu(-8, 38.4, 'về Chợ Sa Mạc', 13); chu(46.4, -9, 'đi Cồn Cát Hát (khóa)', 11); chu(8, -21, 'leo lên được\ntừ phía đông', 11)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – HOÀNG SA (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Vàng: cát bằng, đi và đánh được.  Vàng sáng, nâu: sườn cồn.  Nét xanh lá: lối đi.  Viền đỏ, viền cam: hai vùng quái.', fill=(205, 205, 200), font=F(14))
d.text((20, H - 19), 'Chấm đỏ sẫm: cướp sa mạc.  Chấm cam: bọ cạp cát.  Chấm xanh nhạt: người vẽ mới.  Chấm trắng viền xanh: dùng lại hình cũ.', fill=(150, 230, 250), font=F(14))
DS = [(1, -51, -4.4, 16, 98), (2, -9.6, 34.6, 180, 270), (3, 50, -14.6, 408, 98), (4, -13, -6, 172, 116), (5, -45.6, 15.4, 32, 218), (6, 5, 12, 224, 190), (7, 40.4, -3, 350, 132), (8, 21.4, 9.6, 316, 174), (9, -49.4, -15, 12, 134), (10, -44, -34, 40, 40), (11, 18, -25.6, 278, 72), (12, -26, -37, 180, 24)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hoa/y_tuong/hoang_sa_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1010)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây sang Ốc đảo Lục Châu', '2  Lối nam về Chợ Sa Mạc', '3  Lối đông sang Cồn Cát Hát', '4  Vòng cát cháy, cướp không dám vào', '5  Xe gãy, chỗ bọn cướp lục đồ', '6  Đụn cát giữa, có khe thông',
       '7  Hồ dương khô', '8  Xương lạc đà, lưng thẳng', '9  Ao nhỏ, lau sậy', '10 Núi đá đỏ', '11 Bụi liễu đỏ', '12 Cồn cao phía bắc, gió cuốn cát']
for i, t in enumerate(CHU): d3.text((X2 + (i // 6) * 480, 732 + (i % 6) * 32), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 940), 'Đổi so với ảnh chốt: ao dời lên phía bắc lối tây để lau sậy không che đường; hai cọc lẻ trên đường cũ phía bắc', fill=(150, 230, 250), font=F(15)); d3.text((X2, 962), 'bỏ đi vì phía bắc không có lối; bộ xương lạc đà làm lưng thẳng.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hoa/hoang_sa/ban_phac_bo_cuc.png'); print(o.size)
