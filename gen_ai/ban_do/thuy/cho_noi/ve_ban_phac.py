"""Ban phac bo cuc 3D - Cho Noi cua Thuy Do (anh chot: ban 2). py -X utf8 gen_ai/ban_do/thuy/cho_noi/ve_ban_phac.py"""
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
NUOC, GO, GOL, LAM, VIENL, VG = (30, 128, 150), (206, 150, 100), (226, 178, 126), (44, 74, 138), (20, 36, 76), (104, 62, 34)
TOI, DO, XAM, VUON, THEM = (50, 46, 60), (170, 40, 30), (120, 116, 112), (112, 158, 92), (236, 206, 150)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CHỢ NỔI, THỦY ĐÔ (nhìn từ trên, 82 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Nâu: sàn gỗ, đi được.  Nâu nhạt: cầu phao em thêm.  Lam đậm: mái ngói.  Xanh: nước.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
r(-41, -34, 41, 28, NUOC)
for i in range(60):
    x, z = -39 + (i * 17 % 77), -22 + (i * 11 % 49); d.line([P(x, z), P(x + 1.8, z)], fill=(96, 176, 190), width=2)
# bo bac: dat, tuong da
r(-41, -34, 41, -29.4, VUON); r(-41, -29.8, 41, -28.8, (176, 172, 166), XAM, 2)
def san(x0, z0, x1, z1, c=GO, o=VG):
    r(x0, z0, x1, z1, c, o, 3); doc = x1 - x0 < z1 - z0
    if doc: [d.line([P(x0 + .2, z), P(x1 - .2, z)], fill=(176, 120, 76)) for z in [z0 + i * .9 for i in range(1, int((z1 - z0) / .9) + 1)] if z < z1]
    else: [d.line([P(x, z0 + .2), P(x, z1 - .2)], fill=(176, 120, 76)) for x in [x0 + i * .9 for i in range(1, int((x1 - x0) / .9) + 1)] if x < x1]
# cau phao phu (them)
san(-33.4, 2, -30.6, 13.2, THEM); san(-33.4, 10.6, -17, 13.2, THEM); san(30.6, 2, 33.4, 13.2, THEM); san(17, 10.6, 33.4, 13.2, THEM)
san(-17.4, 17.6, -3, 20.4, THEM); san(3, 17.6, 17.4, 20.4, THEM)
# cau chinh, san bat giac
san(-41, -4.4, -11, 2.2); san(11, -4.4, 41, 2.2); san(-3.5, -18, 3.5, -7); san(-3.3, 7, 3.3, 20); san(-6, 19.4, 6, 23.6)
Q = [(-13, -4.6), (-6.6, -10), (6.6, -10), (13, -4.6), (13, 3.6), (6.6, 9), (-6.6, 9), (-13, 3.6)]; da_giac(Q, GO, VG, 4)
for k in (.86, .72): da_giac([(x * k, (z + .5) * k - .5) for x, z in Q], GO if k < .8 else GOL, (176, 120, 76), 2)
tron(0, -.5, 34, 30, GOL, (150, 96, 56), 3); [d.line([P(0, -.5), P(2.5 * math.cos(math.radians(g)), -.5 + 2.2 * math.sin(math.radians(g)))], fill=(150, 96, 56), width=2) for g in range(0, 360, 45)]
chu(0, 3.4, 'sàn trống, người chơi bày sạp', 12, TOI)
# tra lau
san(-14, -28, 14.6, -17.2); r(-5.4, -27.6, 13.8, -20.6, LAM, VIENL, 4); d.line([P(-5.4, -24.1), P(13.8, -24.1)], fill=(230, 190, 90), width=4); r(-5, -20.8, 5, -18.2, (60, 96, 166), VIENL, 3); d.line([P(-5, -19.5), P(5, -19.5)], fill=(230, 190, 90), width=3)
r(6, -23.2, 13.6, -18.4, (196, 140, 92), VG, 3)
for x, z in ((8.2, -21), (11.6, -21)): tron(x, z, 14, 12, (246, 238, 220), (190, 170, 140)); 
for x in (-12, -9.2): tron(x, -20.6, 9, 8, (226, 178, 126), VG)
chu(1, -26.6, 'TRÀ LÂU HAI TẦNG', 12); r(-3, -17.8, 3, -16.4, (224, 222, 216), XAM, 2)
# cay, nha bo bac
for x, z, a, c in ((-33, -31.4, 30, 1), (-25.6, -30.6, 24, 1), (-18.6, -30.4, 28, 0), (21, -30.2, 30, 0), (29, -31.4, 30, 1), (37, -31, 26, 1)): tron(x, z, a, a * .8, (240, 160, 190) if c else (168, 206, 92), (250, 210, 225) if c else (110, 150, 60))
r(-41, -27.6, -33.6, -21.4, (176, 172, 166), XAM, 3); r(-41, -27.2, -34.4, -22.4, LAM, VIENL, 4); chu(-37.6, -25.4, 'nhà thuyền', 11)
# thuyen hang: than, mai, hang
def thuyen(x, z, w, h, mai, hang=None):
    T = lambda a, b: (x + a, z + b); da_giac([T(-w / 2, 0), T(-w * .36, -h / 2), T(w * .36, -h / 2), T(w / 2, 0), T(w * .36, h / 2), T(-w * .36, h / 2)], (130, 74, 44), (70, 38, 24), 3)
    if mai: r(x - w * .27, z - h * .46, x + w * .27, z + h * .12, mai, (90, 70, 70), 2); r(x - w * .27, z + h * .12, x + w * .27, z + h * .4, hang)
KEM, XL, HG = (246, 238, 220), (120, 150, 226), (244, 178, 200)
TH = [(-20.6, -7.2, XL, (240, 150, 60), 'trái cây'), (20.6, -7.2, KEM, (150, 170, 200), 'cá tươi'), (-23.4, 7.8, XL, (70, 110, 190), 'gốm sứ'), (23.4, 7.8, HG, (210, 70, 130), 'bà lão bán vải'), (-10.6, 14.8, KEM, (200, 70, 40), 'gia vị'), (10.6, 14.8, HG, (250, 180, 80), 'đèn lồng')]
for x, z, m_, h_, t in TH: thuyen(x, z, 12.4, 4.6, m_, h_); chu(x, z - 1.5, t, 12, TOI)
thuyen(0, 25.6, 7, 2.4, None); thuyen(19, -21.4, 7.4, 2.8, (90, 84, 80), (60, 56, 56)); thuyen(-25, 20.6, 5.6, 2.2, None); tron(-25, 20.6, 8, 7, (250, 170, 200)); d.line([P(14.6, -21), P(16.2, -21)], fill=(196, 132, 82), width=8)
# sen, vit, co, den, chau hoa
for x, z in ((-38, 8), (-38.6, 22), (-35, 25), (-28, 24.4), (-14, 25), (38, 9), (37.6, 18), (34, 25), (24, 24.6), (29, -23), (36, -19), (-27, -22), (-22.6, -18), (14.6, 25.4)): tron(x, z, 17, 11, (84, 160, 90), (50, 110, 70)); tron(x + .3, z, 5, 5, (250, 170, 200))
for x, z in ((-4.6, -13.6), (4.6, -13.6), (-14, -5.2), (14, -5.2), (-14, 3), (14, 3), (-4, 11), (4, 11), (-4, 17), (4, 17), (-29, -5), (29, -5), (-29, 2.8), (29, 2.8), (-6.4, -18), (6.4, -18), (-30.2, 13.6), (30.2, 13.6)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for x, z in ((-7.6, -10.4), (7.6, -10.4), (-13.8, -.4), (13.8, -.4), (-6.6, 21), (6.6, 21), (-36, -5), (36, -5)): r(x - .45, z - .9, x + .45, z + .9, (240, 244, 255), (70, 100, 190), 3)
NG = [(x, z - .2) for x, z, *_ in TH] + [(-19, -2.8), (-22, -3), (19.4, -2.8), (-24, 11.6), (22, 11.6), (24.6, 12), (-9, 18.8), (9, 18.8), (12, 19), (-2, -15), (0, -19), (8, -20.2), (12, -20.2), (-11, -19), (18.6, -21), (-25, 20.2), (-1, 24.6), (3, 21.6), (-37, -1), (37, -1), (-29, 0), (28, -2), (-6, -4), (5, -6), (8, 1), (-8, 3), (0, 14)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
chu(-36.6, .2, 'đi Liên Hoa Trạch', 11, TOI); chu(-36.6, 1.3 - .1, '(tạm khóa)', 11, DO); chu(37, .4, 'từ Phố Kênh vào', 11, DO); chu(0, 21.8, 'bến đò', 11, TOI); chu(19.4, -24.6, 'thuyền mui kín', 11)
DS = [(1, 0, -7.4, 212, 118), (2, 9, -25.6, 238, 16), (3, 13.2, -22.6, 290, 42), (4, -20.6, -10.4, 97, 84), (5, 20.6, -10.4, 335, 84), (6, -23.4, 4.4, 72, 146), (7, 23.4, 4.4, 356, 146), (8, -16.4, 14.2, 106, 188), (9, 16.4, 14.2, 308, 188), (10, -27, -2.6, 30, 131), (11, 27, -3.6, 400, 131), (12, -5, 22.4, 188, 238), (13, 4.4, 26.4, 220, 264), (14, -22, -32, 130, 10), (15, -34.6, -21, 36, 44), (16, -33, 23, 28, 254), (17, 6.2, 12, 172, 182), (18, -26, 14.4, 60, 190), (19, 23.6, -20.6, 324, 62), (20, -28.4, 20, 62, 228)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/cho_noi_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Sàn bát giác, chừa trống để bày sạp', '2  Trà lâu hai tầng, mái ngói lam', '3  Hiên uống trà, che ô vải', '4  Thuyền trái cây', '5  Thuyền cá tươi', '6  Thuyền gốm sứ', '7  Thuyền vải của bà lão, treo quạt giấy', '8  Thuyền gia vị', '9  Thuyền đèn lồng', '10 Cầu gỗ tây, đi Liên Hoa Trạch',
       '11 Cầu gỗ đông, từ Phố Kênh vào', '12 Bến đò, không phải lối ra', '13 Đò đậu, nhấp nhô theo sóng', '14 Bờ bắc: tường đá, liễu, cây hoa hồng', '15 Nhà thuyền ven hồ', '16 Sen, cá chép, vịt (nước ngọt)', '17 Đèn trụ, cờ sóng, chậu hoa', '18 Cầu phao ra trước mặt thuyền (em thêm)', '19 Thuyền mui kín bán hàng lậu (em thêm)', '20 Cô chèo thuyền bán sen, đi vòng (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/cho_noi/ban_phac_bo_cuc.png'); print(o.size)
