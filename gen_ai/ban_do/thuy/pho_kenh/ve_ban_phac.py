"""Ban phac bo cuc 3D - Pho Kenh cua Thuy Do (anh chot: ban 3). py -X utf8 gen_ai/ban_do/thuy/pho_kenh/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -32; RX, RZ = 82, 62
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
NUOC, DA, DAL, LAM, VIENL, GO, VG = (30, 128, 150), (190, 186, 178), (214, 210, 200), (44, 74, 138), (20, 36, 76), (196, 132, 82), (104, 62, 34)
TOI, DO, XAM, VUON, DAMV = (50, 46, 60), (170, 40, 30), (120, 116, 112), (112, 158, 92), (84, 122, 72)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHỐ KÊNH, THỦY ĐÔ (nhìn từ trên, 82 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xám: đá, đi được.  Xanh lá: vườn thấp.  Lam đậm: mái ngói.  Xanh: nước.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
A, B, CZ = 21., 12., 1.                                                            # ho tron: nua truc, tam
el = lambda g, k=0.: ((A + k) * math.cos(math.radians(g)), CZ + (B + k) * math.sin(math.radians(g)))      # 0 = dong, 90 = nam, 180 = tay
def duong(q, n=30):                                                              # duong cong Catmull qua cac diem
    q = [q[0]] + q + [q[-1]]; o = []
    for i in range(1, len(q) - 2):
        for j in range(n):
            t = j / n; o.append(tuple(.5 * (2 * q[i][k] + (q[i + 1][k] - q[i - 1][k]) * t + (2 * q[i - 1][k] - 5 * q[i][k] + 4 * q[i + 1][k] - q[i + 2][k]) * t * t + (3 * q[i][k] - q[i - 1][k] - 3 * q[i + 1][k] + q[i + 2][k]) * t ** 3) for k in (0, 1)))
    return o + [q[-1]]
TAY, DONG = duong([(-14, 0), (-22, -5), (-26.6, -15), (-31, -23), (-46, -26)]), duong([(14, 2), (21, 3), (28, 4), (46, 6)])
def kenh(q, w, c):
    for p in q: tron(*p, w * S, w * S, c, None)
r(-41, -32, 41, 30, VUON)
# pho da
r(-41, -18.4, 41, -10.4, DA); r(-3.6, -32, 3.6, -14, DA)                         # pho bac, loi bac
d.polygon([P(*el(g, 7)) for g in range(0, 360, 4)], fill=DA); r(19, -14, 41, -1, DA); r(-3.6, 18, 3.6, 30, DA); da_giac([(20, 9), (34, 9), (34, 13.6), (30, 15), (24, 16.4), (17, 18.2), (10, 18)], DA)
da_giac([(-41, -18.4), (-41, -10.4), (-27, 6), (-20, 14), (-18, -18)], DA)
for x0, x1, zz in ((-19.5, -4.6, -27.4), (5, 19.6, -27.4)): r(x0, zz, x1, -18, DA)
da_giac([(21, -22), (30, -26), (35, -16), (28, -12)], DA); r(-3.2, -32, 3.2, -12, DAL); r(-3.2, 14, 3.2, 30, DAL)
# nuoc: vien ke truoc, nuoc sau
kenh(TAY, 4.5, XAM); kenh(DONG, 4.3, XAM); d.polygon([P(*el(g, .4)) for g in range(0, 360, 4)], fill=XAM); kenh(TAY, 4.1, NUOC); kenh(DONG, 3.9, NUOC); d.polygon([P(*el(g)) for g in range(0, 360, 4)], fill=NUOC)
r(-70, -40, X0, 40, (34, 36, 44)); d.rectangle([0, 0, OX - 1, H], fill=(34, 36, 44)); d.rectangle([OX + RX * S + 1, 0, W, H], fill=(34, 36, 44))
for x, z in ((-15, 3), (-12, 8), (-9, -6), (9, 6), (12, 3), (17, 1), (34, 6), (-24, -8), (-31, -22), (4, -8), (-6, 9), (36, 4), (-18, -2)): d.line([P(x, z), P(x + 1.8, z)], fill=(96, 176, 190), width=2)
# cau
def cau(q, o): da_giac(q, DAL, XAM, 4); [d.line([P(*a), P(*b)], fill=XAM, width=1) for a, b in o]
cau([(-32.4, -18), (-21.2, -18), (-21.2, -12), (-32.4, -12)], [((-32 + i * .9, -17.8), (-32 + i * .9, -12.2)) for i in range(13)])
cau([(25, -1.6), (31, -1.6), (31, 9.6), (25, 9.6)], [((25.2, -1.2 + i * .9), (30.8, -1.2 + i * .9)) for i in range(12)])
tron(0, 0, 5.6 * S, 5. * S, DA, XAM, 4); r(-1.7, 4.6, 1.7, 13.4, DAL, XAM, 3)
# choi soat thuyen, xa chan, xich
da_giac([(-2.9, -3.6), (2.9, -3.6), (2.9, 1.4), (-2.9, 1.4)], LAM, VIENL, 4); d.line([P(-2.9, -3.6), P(2.9, 1.4)], fill=(230, 190, 90), width=3); d.line([P(2.9, -3.6), P(-2.9, 1.4)], fill=(230, 190, 90), width=3)
r(10.8, -2.4, 13.4, -.2, DA, XAM, 3); d.line([P(5.2, -1.3), P(11.4, -1.3)], fill=(150, 90, 50), width=9); d.line([P(13.2, -2), P(16.4, -7)], fill=(60, 58, 64), width=4)
d.line([P(5.2, -1.3), P(11.4, -1.3)], fill=(196, 132, 82), width=4)
# bac xuong nuoc
for q in ([(-13.4, -11), (-8.6, -11), (-8.6, -7.6), (-13.4, -7.6)], [(13.2, -9.4), (17.2, -7), (15.4, -4.2), (11.4, -6.6)], [(-19.6, 9.6), (-16.4, 12), (-14.2, 9.2), (-17.4, 6.8)]): da_giac(q, (170, 166, 160), XAM, 3); [d.line([P(q[0][0] + (q[3][0] - q[0][0]) * t, q[0][1] + (q[3][1] - q[0][1]) * t), P(q[1][0] + (q[2][0] - q[1][0]) * t, q[1][1] + (q[2][1] - q[1][1]) * t)], fill=XAM, width=1) for t in (.25, .5, .75)]
# nha
def nha(xc, zc, w, h, g, t):
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); T = lambda x, z: (xc + x * c + z * s, zc - x * s + z * c)
    da_giac([T(-w / 2, -h / 2), T(w / 2, -h / 2), T(w / 2, h / 2), T(-w / 2, h / 2)], LAM, VIENL, 4); d.line([P(*T(-w / 2, 0)), P(*T(w / 2, 0))], fill=(230, 190, 90), width=4); da_giac([T(-w * .05, h / 2), T(w * .4, h / 2), T(w * .4, h / 2 + 1.1), T(-w * .05, h / 2 + 1.1)], (214, 224, 244), (70, 100, 190), 2); chu(xc, zc - 2.4 if g == 0 else zc - 1.6, t, 12)
nha(-12.2, -22.6, 12, 6.6, 0, 'TIỆM ĐÈN LỒNG'); nha(12.4, -22.6, 12, 6.6, 0, 'QUÁN TRÀ'); nha(28.6, -19.2, 10, 6, -34, 'TIỆM THUỐC'); nha(35, -28.6, 10, 5, 0, 'nhà dân')
# cay lieu, hoa, vuon da
for x, z, a, c in ((-20.4, -27.4, 30, 1), (20.8, -26.6, 32, 0), (-36.6, -29, 30, 0), (38, -18, 26, 0), (-5.8, -28.6, 22, 1), (-38.6, -5, 26, 0), (-35.6, 2.6, 26, 1)): tron(x, z, a, a * .85, (240, 160, 190) if c else (168, 206, 92), (250, 210, 225) if c else (110, 150, 60))
for i in range(46):
    x = -39 + (i * 7 % 23) * 1.25 if i % 2 else 12 + (i * 5 % 23) * 1.2; z = 20 + (i * 3 % 10)
    if (x / 28) ** 2 + ((z - 1) / 19) ** 2 > 1.06 and abs(x) > 4.6: tron(x, z, 11, 9, (DAMV, (150, 148, 146), (240, 160, 190))[i % 3])
# thuyen
def thuyen(x, z, w, h, g, mui=1):
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); T = lambda a, b: (x + a * c + b * s, z - a * s + b * c)
    da_giac([T(-h / 2, 0), T(-h / 4, -w / 2), T(h / 4, -w / 2), T(h / 2, 0), T(h / 4, w / 2), T(-h / 4, w / 2)], (130, 74, 44), (70, 38, 24), 3); mui and da_giac([T(-h / 6, -w / 2), T(h / 5, -w / 2), T(h / 5, w / 2), T(-h / 6, w / 2)], (214, 224, 244), (70, 100, 190), 2)
thuyen(-5.0, -9.4, 1.9, 6, 0); thuyen(-16.2, 5.2, 2., 6, -30); thuyen(18, -2.4, 2., 5.6, 40, 0); thuyen(35.6, 5.4, 2.2, 6.4, -4)
for x, z in ((-18, -4.4), (-13, 8.4), (8, 10.6), (14.6, 7), (-6.4, 11.2)): tron(x, z, 13, 9, (84, 160, 90), (50, 110, 70)); tron(x + .3, z, 4, 4, (250, 170, 200))
for x, z in ((-4.4, -11.4), (4.4, -11.4), (-4.4, 14.4), (4.4, 14.4), (-20.6, -19), (-33, -11.4), (24.4, -2.8), (31.8, -2.8), (24.4, 10.6), (31.8, 10.6), el(118, 1), el(55, 1), el(195, 1.4), (-4.4, 24), (4.4, 24), (-4.6, -24), (4.6, -24)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for x, z in ((-4.6, -28), (4.6, -28), (-4.6, -2.6), (4.4, -3.6), (20.6, -12), el(160, 1.2), el(30, 1.2), (-5, 20), (5, 20), (-19, -12.6)): r(x - .45, z - .9, x + .45, z + .9, (240, 244, 255), (70, 100, 190), 3)
NG = [(-1.4, 2.6), (3.6, 2.2), (-13, -17.6), (9.8, -17.4), (14.6, -16.8), (16.2, -17.4), (25.4, -14.4), (-9.6, -8.8), (-16.6, 8.2), (-4.6, -9.4), (18, -2.4), (-8, -14), (1.6, -20), (-2, -13.6), (7.6, -13.4), (20, -10.4), (33.6, -7), (28, 4), (-27, -15), (-36, -14.4), el(150, 4), el(128, 4), el(108, 4.4), el(70, 4), el(48, 4), el(24, 4.4), (1.8, 16.6), (-1.8, 25), (0, 8.4), (12.2, -6.2)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
def loi(x, z, t): chu(x, z, t, 11, TOI); chu(x, z + 1.2, '(tạm khóa)', 11, DO)
chu(0, -31.4, 'từ Đài Tuyển\nNgười vào', 12, DO); loi(0, 27, 'đi Ải Thủy Môn'); loi(-37.4, -17.6, 'đi Chợ Nổi'); loi(37.2, -11.6, 'đi Cầu\nCổng Đông' if 0 else 'đi Cầu Cổng Đông')
chu(-36.6, -25.4, 'nước từ hồ vào', 11); chu(37, 7, 'chảy sang đông', 11); chu(-12.4, 15.8, 'đường vòng bờ nam', 11, TOI)
DS = [(1, 0, -1, 211, 120), (2, 8.4, -2.9, 272, 137), (3, 17.4, -5.6, 327, 163), (4, 0, 8.4, 211, 187), (5, -26.8, -10.8, 45, 40), (6, 28, 1, 382, 138), (7, -16.6, -25, 140, 28), (8, 7.8, -25, 270, 28), (9, 31.6, -22, 390, 48), (10, 39, -28.4, 366, 16), (11, -11, -6.4, 133, 92), (12, -1.4, -9.2, 167, 105), (13, -14, 3.6, 78, 163), (14, 22.4, -24, 332, 22), (15, -17.2, -2.8, 92, 106), (16, -9, 18.6, 100, 226), (17, -30, 24, 33, 250), (18, 6.2, 20.6, 244, 252), (19, 5.8, -11.4, 160, 195), (20, 23.4, 3.6, 345, 140)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/pho_kenh_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Chòi soát thuyền trên đảo tròn', '2  Xà gỗ chắn kênh, có thuyền là nhấc lên', '3  Dây xích chắn nốt khe hở (em thêm)', '4  Cầu nhỏ từ bờ nam ra chòi', '5  Cầu vòm tây, sang Chợ Nổi', '6  Cầu vòm đông, nối hai bờ', '7  Tiệm đèn lồng', '8  Quán trà, có bàn ngồi', '9  Tiệm thuốc, đặt chéo theo bờ', '10 Nhà dân phía sau',
       '11 Bậc đá xuống nước, giặt áo, múc nước', '12 Thuyền đậu sát bờ', '13 Đò có mui, có chiếc chạy dọc kênh', '14 Liễu rủ, cây hoa hồng', '15 Sen sát bờ (nước ngọt)', '16 Đường vòng bờ nam, đi hết vòng', '17 Vườn đá thấp, không che người', '18 Cờ sóng hai bên lối nam', '19 Đèn trụ dọc phố, dọc bờ', '20 Kênh chảy tiếp sang đông (em sửa)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/pho_kenh/ban_phac_bo_cuc.png'); print(o.size)
