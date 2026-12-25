"""Bản phác bố cục 3D - Thủy 10, Bãi San Hô (anh chọn bản 2). py -X utf8 gen_ai/ban_do/thuy/bai_san_ho/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(7)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 10, 20, 74; X0, ZN = -54, -43; RX, RZ = 108, 86; NEN = (22, 26, 32)
W, H = RX * S + 40, RZ * S + 96
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def bau(x, z, a, b, c=None, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def da(ps, c, o=None, w=3): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps], fill=o, width=w, joint='curve')
def chu(x, z, t, s=13, c=(40, 34, 30), nen=(250, 248, 238)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(90, 80, 70))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CAT, NONG, VUA, SAU, VACH, CO, DEN, BOT = (232, 206, 152), (142, 214, 200), (66, 176, 184), (28, 92, 140), (74, 72, 84), (124, 150, 74), (62, 24, 40), (250, 252, 250)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – BÃI SAN HÔ (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Vàng: cát.  Xanh nhạt: nước tới cổ chân, lội được.  Xanh đậm: nước sâu, không ra được.  Nét xanh lá: lối đi.  Viền đỏ, viền cam: hai vùng quái.', fill=(205, 205, 200), font=F(14))
r(-54, -43, 54, 43, CAT)
BT = [(-54, -10.6), (-46, -9.6), (-40, -5), (-33, .6), (-25, 4), (-18, 9), (-12, 15), (-7.4, 21), (-6, 27), (-6.4, 43)]; BD = [(54, -8.6), (44, -7), (35, -3.4), (28, 1), (23.6, 7.6), (18.6, 13.6), (14.4, 19.6), (13, 27), (13.4, 43)]
da(BT + [(-54, 43)], NONG); da(BD + [(54, 43)], NONG)
da([(-54, 6), (-44, 8), (-36, 13), (-27, 18), (-20, 25), (-15, 32), (-12, 43), (-54, 43)], VUA); da([(54, 15), (46, 15), (38, 19), (31, 21.6), (24, 26), (20, 33), (19, 43), (54, 43)], VUA)
da([(-54, 17), (-45, 20), (-39, 28), (-37, 43), (-54, 43)], SAU); da([(54, 30), (46, 33), (42, 43), (54, 43)], SAU)
for ps in (BT, BD): d.line([P(*p) for p in ps], fill=BOT, width=5, joint='curve')
da([(-54, -3.6), (-44, -2.6), (-36, 1), (-28, 1.6), (-20, -.6), (-15.4, -3.6), (-14.4, -2), (-18, 2.6), (-26, 6.4), (-36, 7), (-46, 4), (-54, 4)], DEN); da([(-20, -.6), (-15.4, -3.6), (-12.6, -6), (-12, -4.6), (-14.4, -2), (-18, 2.6)], (104, 66, 76))
# vách đá phía bắc
VA = [(-54, -27), (-46, -25.4), (-36, -25), (-29, -20.6), (-23, -16.6), (-17, -17), (-12, -20.6), (-4, -21.4), (6, -21), (16, -22), (24, -25.6), (38, -25.6), (46, -21), (54, -17.6)]
da(VA + [(54, -43), (-54, -43)], VACH); da([(-54, -33), (-40, -34), (-26, -28), (-12, -31), (6, -31.6), (20, -34), (40, -34), (54, -28), (54, -43), (-54, -43)], CO)
for i in range(70): x = R.uniform(-53, 53); z = R.uniform(-31, -22); X, Y = P(x, z); pl.getpixel((int(X), int(Y))) == VACH and d.line([X, Y, X, Y + 30], fill=(52, 50, 62), width=3)
for _ in range(46): x, z = R.uniform(-52, 52), R.uniform(-42, -35.4); bau(x, z, 1.5, 1.2, (94, 134, 60), (56, 86, 44), 1)
# hai vùng quái
bau(-28, -4.6, 16, 11.6, None, (210, 56, 46), 3); bau(29, -4.4, 17, 12.6, None, (238, 140, 40), 3)
# chòi gác, cờ
r(26, -25, 36, -18.8, (236, 230, 218), (60, 60, 70), 2); da([(25, -25.6), (37, -25.6), (35.6, -20.6), (26.4, -20.6)], (46, 58, 92), (24, 30, 50), 2)
for x in (23.4, 38.8): r(x - .5, -20.6, x + .5, -18, (60, 110, 190), (240, 240, 250), 2)
# vũng triều, củi, vỏ ốc
for x, z, a, b in ((26.4, -12, 2.8, 1.5), (17.4, -5, 2.8, 1.6), (13.4, 3.6, 2, 1.2)): bau(x, z, a, b, (84, 196, 196), (176, 146, 100), 3)
def cui(x, z, q=1): X, Y = P(x, z); [d.line([X + a * q, Y + b, X + c_ * q, Y + e], fill=(120, 84, 52), width=w) for a, b, c_, e, w in ((-26, 10, 24, -8, 9), (-4, 2, 14, 14, 5), (6, -2, 16, -18, 5))]
cui(12.6, -13); cui(36, -11.4, -1); cui(11.4, 13); cui(-10, -12, -1)
def oc(x, z): X, Y = P(x, z); d.ellipse([X - 18, Y - 13, X + 18, Y + 13], fill=(250, 216, 192), outline=(170, 116, 96), width=2); d.arc([X - 10, Y - 8, X + 12, Y + 9], 0, 300, fill=(190, 120, 100), width=2)
oc(-32, -20.6 + 1.6); oc(46.6, -13.6); oc(-1.6, 24)
# san hô (chỉ mọc dưới nước), đá
def sh(x, z, c, a=1.):
    X, Y = P(x, z); d.ellipse([X - 17 * a, Y - 6 * a, X + 17 * a, Y + 12 * a], fill=(96, 104, 92), outline=(56, 62, 60))
    for i in range(7): g = math.pi * (.08 + i * .14); d.line([X, Y + 2, X + math.cos(g) * 20 * a, Y - math.sin(g) * 24 * a], fill=c, width=max(3, int(5 * a)))
DO, HO, VG = (222, 78, 62), (238, 138, 180), (246, 172, 84)
for q in ((36.6, 5, DO, 1.1), (46.6, .6, DO, 1.5), (50.4, 5, HO, 1.), (43, 9.6, VG, 1.), (30, 12, VG, 1.), (36, 14.4, HO, 1.1), (47.4, 14.6, DO, 1.4), (27, 21.4, VG, .9), (40, 23.6, HO, 1.2), (50, 24, VG, 1.1), (33, 29, DO, 1.), (-46, 14.6, DO, 1.2), (-33, 21, VG, 1.), (-39, 11.6, HO, .8), (-26, 29, DO, 1.)): sh(*q)
for x, z, a, b in ((-49, -20.6, 3.2, 1.8), (-45, -23.4, 2.4, 1.4), (-25.4, -14.8, 2.4, 1.6), (17.6, 17.8, 2, 1.2), (-50, 10.6, 2.2, 1.4), (-30, 34, 3.4, 2.2)): bau(x, z, a, b, (104, 104, 108), (52, 52, 60)); bau(x, z - .3, a * .7, b * .5, (128, 150, 82))
for x, z in ((-50.4, -17.4), (-52, -23.6), (21.6, -18.4), (40.6, -18), (-41, -22)): bau(x, z, 1.8, 1.3, (110, 158, 70), (56, 86, 44))
# đước phía nam
def duoc(x, z, a):
    X, Y = P(x, z); [d.line([X, Y, X + math.cos(g) * a * 13, Y + math.sin(g) * a * 11], fill=(104, 70, 48), width=4) for g in [i * .79 + x for i in range(8)]]; d.ellipse([X - a * 10, Y - a * 8.6, X + a * 10, Y + a * 8.6], fill=(94, 154, 62), outline=(44, 84, 40), width=3); [d.ellipse([X + a * p - 3, Y + a * q - 3, X + a * p + 3, Y + a * q + 3], fill=(250, 246, 226)) for p, q in ((-4, -3), (3, 2), (5, -4))]
for q in ((-12, 27.6, 2.8), (-18.6, 33.4, 3), (-11.4, 37, 3), (-25, 40, 2.8), (18, 28, 2.8), (24.6, 34.6, 3), (18, 38, 3), (32, 40, 2.8), (-32.6, 41, 2.4)): duoc(*q)
# cá chết dọc mép nước phía tây
for x, z in ((-44, -10.4), (-40.6, -7.6), (-37.4, -4.2), (-34, -1.4), (-24.6, 2.4), (-21, 5), (-17.2, 7.6), (-13.8, 11), (-11, 14), (-8.4, 17.6), (22.4, 6.4)): X, Y = P(x, z); d.ellipse([X - 9, Y - 4, X + 7, Y + 4], fill=(206, 214, 226), outline=(90, 96, 112)); d.polygon([(X + 6, Y), (X + 12, Y - 5), (X + 12, Y + 5)], fill=(180, 190, 206))
G = (30, 170, 74)
for v in ([(-53, -18), (-42, -17), (-32, -13), (-18, -12), (-4, -8), (3, 2), (3.6, 16), (3.4, 30), (3.6, 42)], [(-18, -12), (-26, -7), (-38, -11), (-42, -17)], [(-26, -7), (-10, 0), (-3, 9), (3, 12)], [(-4, -8), (8, -15), (20, -15.6), (31, -16.4)], [(31, -16.4), (42, -14.6), (45, -11)], [(3, 2), (12, -1), (21, -1), (24, -8), (31, -14)], [(21, -1), (30, 6), (39, 2), (40, -5), (36, -8)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
for x, z in ((-41, .4), (-32, 3.6), (-24, 3.4), (-17, -1.4)): tron(x, z, 10, (92, 40, 60), (255, 120, 120), 4)
for x, z in ((20, -10), (28.6, -7), (38, -8.6), (24, 2.6), (33, 1)): tron(x, z, 9, (214, 120, 60), (90, 40, 20), 3)
tron(-7.6, 12.4, 9, (110, 225, 255), (10, 50, 110), 3); tron(9.4, 6.4, 9, (110, 225, 255), (10, 50, 110), 3); tron(23, -16.8, 9, (255, 255, 255), (40, 70, 160), 3)
chu(-1.4, 9.4, 'Bà Nhặt Cá'); chu(9.4, 8, 'Người Cào Nghêu'); chu(14.6, -19.4, 'Lính Chòi Gác'); chu(-28, -18.4 + 3.4, 'LẠCH NƯỚC ĐEN: 4 kỳ nhông đen', 14, (170, 30, 30)); chu(33, 9, 'VƯỜN SAN HÔ: 5 cua đá', 14, (170, 84, 10))
chu(-47.4, -15.6, 'về Bến Cảng', 13); chu(3.6, 38.6, 'đi Rừng Ngập Mặn (khóa)', 12)
for q in ((P(54, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 62, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – BÃI SAN HÔ (nhìn từ trên, 108 × 86 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, H - 19), 'Chấm đỏ sẫm: kỳ nhông đen.  Chấm cam: cua đá.  Chấm xanh nhạt: người vẽ mới.  Chấm trắng viền xanh: dùng lại hình cũ.', fill=(150, 230, 250), font=F(14))
DS = [(1, -51, -20.4, 30, 78), (2, 3.6, 34, 223, 262), (3, -45, 1, 45, 132), (4, -36.6, -8.6, 78, 118), (5, 41, 5, 348, 168), (6, 26.4, -12, 311, 103), (7, 31, -22.6, 315, 58), (8, -9.4, -14, 268, 98), (9, -21, 36.6, 135, 245), (10, 2, -27, 190, 40), (11, -32, -22, 96, 80), (12, -49, 30, 28, 215)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/bai_san_ho_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1010)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây về Bến Cảng, đá và bụi cây', '2  Lối nam vào Rừng Ngập Mặn', '3  Lạch nước đen ăn vào bãi', '4  Hàng cá chết dọc mép nước', '5  Vườn san hô, nước lội được', '6  Vũng nước đọng khi triều rút',
       '7  Chòi gác, hai cờ', '8  Củi trôi dạt', '9  Cây đước, rễ chống', '10 Vách đá phía bắc, cỏ trên đỉnh', '11 Vỏ ốc lớn', '12 Biển sâu, sứa trôi ngoài xa']
for i, t in enumerate(CHU): d3.text((X2 + (i // 6) * 480, 732 + (i % 6) * 32), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 940), 'Đổi so với ảnh chốt: lạch nước đen và bãi cát quanh nó nới rộng cho có chỗ đánh; san hô chừa lối lội ở giữa;', fill=(150, 230, 250), font=F(15)); d3.text((X2, 962), 'cây đước lùi ra hai bên để không che lối nam.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/thuy/bai_san_ho/ban_phac_bo_cuc.png'); print(o.size)
