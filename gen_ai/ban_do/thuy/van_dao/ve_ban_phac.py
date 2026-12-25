"""Ban phac bo cuc 3D - Van Dao (anh chot: ban 2). py -X utf8 gen_ai/ban_do/thuy/van_dao/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -41, -34; RX, RZ = 82, 62
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2):
    q = [P(*p) for p in ps]; d.polygon(q, fill=c)
    if o: d.line(q + [q[0]], fill=o, width=w, joint='curve')
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - b, X + a, Y + b], fill=c, outline=o, width=w)
def xo(cx, cz, w, h, g, c, o=None, k=2):
    a = math.radians(g); dg([(cx + u * math.cos(a) - v * math.sin(a), cz + u * math.sin(a) + v * math.cos(a)) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], c, o, k)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
def muot(ps, n=6):                                                       # duong cong kin qua cac diem
    o = []; m = len(ps)
    for i in range(m):
        a, b, c, e = (ps[(i + k) % m] for k in (-1, 0, 1, 2))
        for j in range(n):
            t = j / n; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * t ** 3) for k in (0, 1)))
    return o
BIEN, NONG, CO, COD, VACH, CAT, DA = (36, 122, 178), (92, 190, 200), (158, 188, 74), (184, 180, 104), (128, 124, 132), (236, 210, 150), (214, 204, 188)
GO, VG, TOI, DO, LAM, VL, THEM, MAY = (206, 150, 100), (104, 62, 34), (50, 46, 60), (170, 40, 30), (44, 74, 138), (214, 170, 80), (236, 206, 150), (236, 242, 250)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – VÂN ĐẢO, BĂNG TÂM CÁC (nhìn từ trên, 82 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Lục: cỏ, đi được.  Vàng nhạt: cát thấp.  Xám: vách đá.  Nâu: gỗ.  Lam đậm: mái quạt.  Chấm trắng: người.  Nâu nhạt: em thêm.', fill=(200, 200, 210), font=F(14))
r(-41, -34, 41, 28, BIEN)
for i in range(70):
    x, z = -39 + (i * 17 % 77), -33 + (i * 11 % 60); d.line([P(x, z), P(x + 1.8, z)], fill=(110, 176, 214), width=2)
DAO = [(-37, -4), (-36.4, -14), (-34, -23), (-27, -29.4), (-14, -31.4), (-4, -27), (1, -21.6), (8, -22.6), (18, -23.4), (24, -18), (28.4, -11.4), (30, -4), (33.6, 4), (32.4, 10.6), (31, 15), (22, 15.6), (10, 17.4), (-3, 18), (-9, 15.4), (-10.6, 10), (-14.6, 4.4), (-23, 1.4), (-31, 4.6), (-37.4, 3)]
CATP = [(-30, 3.6), (-22.6, .6), (-14, 3.6), (-9.8, 10), (-9, 16), (-13.6, 19.6), (-22, 19), (-29, 15), (-32, 9.4)]
dg([(x * 1.0 + (x + 20) * .10, z + (z - 10) * .16) for x, z in muot(CATP)], NONG); dg(muot(CATP), CAT, (250, 246, 230), 3)
dg([(x, z + 1.6) for x, z in muot(DAO)], VACH); dg(muot(DAO), CO, (108, 104, 112), 3); dg(muot(CATP[:4] + [(-13, 9), (-20, 6.6), (-27, 8)]), CAT)
for x, z, a, b in ((-2, -4, 150, 84), (12, -2, 110, 60), (17, 9, 70, 30)): tron(x, z, a, b, COD)
# loi nam: them da + bac go, chay toi mep
dg([(20.4, 15), (29, 15), (30.6, 21), (31.4, 28), (21, 28), (20, 21)], VACH); dg([(21.4, 17.4), (28.4, 17.4), (29.4, 28), (22, 28)], CO, (108, 104, 112), 2)
for i in range(5): r(23, 13.8 + i * .8, 27.4, 14.6 + i * .8, (GO[0] - i * 8, GO[1] - i * 8, GO[2] - i * 6), VG, 1)
for x, z in ((14, 2.6), (16, 5), (18.4, 7.4), (21, 9.6), (23.4, 11.6), (25.2, 20), (25.6, 23), (25.8, 26)): tron(x, z, 15, 8, DA, (160, 150, 136), 1)
# go cao + dinh quat (xoay -16 do)
GOC = [(-34.6, -12), (-34, -22), (-27, -29), (-14, -31), (-4.6, -27), (-5.4, -21), (-10, -16.6), (-18, -13), (-26, -10.4)]
dg([(x, z + 1.8) for x, z in muot(GOC)], VACH); dg(muot(GOC), (174, 200, 96), (108, 104, 112), 3)
xo(-19.9, -19.6, 22.4, 11.4, -16, DA, VACH, 3); c0 = (-19.0, -15.2)
fan = [(c0[0] + (13.4 * math.cos(math.radians(a - 16))), c0[1] - 1 - (11.6 * math.sin(math.radians(a + 16)) if 1 else 0)) for a in range(8, 173, 11)]
dg(fan + [(-29.6, -13.4), (-9.6, -19.2)][::1], LAM) if 0 else None
CX, CZ, A0 = -19.6, -15.4, -16
q = lambda g, R: (CX + R * math.cos(math.radians(g + A0)) * 1.0, CZ + R * math.sin(math.radians(g + A0)) * .92)
dg([q(g, 11.6) for g in range(190, 351, 8)] + [q(g, 2.4) for g in range(350, 189, -16)], LAM, VL, 4)
for g in range(200, 350, 10): d.line([P(*q(g, 2.4)), P(*q(g, 11.4))], fill=(96, 132, 196), width=2)
dg([q(g, 4.6) for g in range(190, 351, 16)] + [q(270, .2)], (240, 240, 246), VL, 2); chu(-21.8, -23.8, 'ĐÌNH MÁI QUẠT\n(mở bốn bề)', 13)
for i in range(5): xo(-13.4 + i * .42, -12.6 + i * .86, 5.4, .9, -28, (232 - i * 9, 224 - i * 9, 208 - i * 8), VACH, 1)
# cay
for x, z, a in ((-35.4, -20.6, 34),): tron(x, z, a, a * .8, (244, 164, 200), (250, 214, 230))
for x, z in ((-8, -29), (10.4, -23.4), (18.6, -21)): tron(x, z, 30, 20, (52, 118, 62), (34, 84, 46))
for x, z in ((-34.6, -9.6), (-33.6, -5.6), (-35, -2)): tron(x, z, 20, 18, (40, 104, 70), (26, 74, 50))
# vong + ban tra
d.line([P(11, -21.4), P(18, -19.2)], fill=(230, 238, 250), width=6); xo(11.8, -15.8, 7, 4.2, 10, (196, 214, 226), (250, 250, 250), 2); xo(11.8, -15.8, 3.6, 1.7, 10, GO, VG, 2)
# khung quat, bia giay, chong chong
for x, z, g in ((1.4, -13.2, 4), (6, -12.6, 6), (12.6, -10.4, 10), (17, -8.8, 12), (-1.4, 9, 6), (3, 9.8, 6)): xo(x, z, 4, .5, g, GO, VG, 2)
for x, z in ((19.6, -2.2), (-9, 1.4), (22.6, -14.6)): tron(x, z, 9, 9, (90, 140, 220), (250, 250, 255), 3)
# xuong thuyen + duong truot
for i in range(4): xo(-13.2 + i * .5, 5.4 + i * 1.1, 1.1, 3.4, -28, (222 - i * 6, 200 - i * 4, 130 + i * 4))
chu(-8.4, 6.2, 'dốc cát', 11, TOI)
for u in (-1.5, 1.5): dg([(-15.6 + u * .5, 5 + u * .9), (-15.2 + u * .5, 5.8 + u * .9), (-27.2 + u * .5, 17.6 + u * .9), (-27.8 + u * .5, 17 + u * .9)], GO, VG, 1)
for i in range(7): xo(-17.4 - i * 1.6, 7.2 + i * 1.6, 5.2, .5, 48, VG)
def thuyen(x, z, w, h, g=0, mai=None, c=(130, 74, 44)):
    a = math.radians(g); T = lambda u, v: (x + u * math.cos(a) - v * math.sin(a), z + u * math.sin(a) + v * math.cos(a))
    dg([T(-w / 2, 0), T(-w * .34, -h / 2), T(w * .34, -h / 2), T(w / 2, 0), T(w * .34, h / 2), T(-w * .34, h / 2)], c, (70, 38, 24), 2)
    if mai: dg([T(-w * .2, -h * .42), T(w * .2, -h * .42), T(w * .2, h * .42), T(-w * .2, h * .42)], mai, (60, 80, 140), 2)
thuyen(-19, 8.8, 12.4, 4.4, -45, None, (186, 126, 76))
for i in range(6): xo(-15.6 - i * 1.4, 5.4 + i * 1.4, .4, 3.4, -45, (120, 74, 40))
xo(-27.6, .4, 8, 4.4, -6, (240, 244, 252), (150, 160, 190), 2); chu(-27.6, -.6, 'mái vải xưởng', 11, TOI)
# ben dong
r(28, -11, 41, -6.4, GO, VG, 3)
for z in range(-10, -6): d.line([P(28.2, z), P(40.8, z)], fill=(176, 120, 76))
for i in range(3): r(26.4 + i * .8, -11, 27.2 + i * .8, -6.4, (GO[0] - i * 10, GO[1] - i * 10, GO[2] - i * 8), VG, 1)
thuyen(35.6, -13.4, 9, 3, 0, (120, 160, 230)); thuyen(35.6, -4, 9, 3, 0, (120, 160, 230))
# co, den, bui hoa
for x, z in ((-16, -8.8), (-5, -14.4), (-18, -1.8), (20.6, -6.2), (22.4, 1.6), (9, 6.6), (27.4, -13.4)): r(x - .45, z - .9, x + .45, z + .9, (240, 244, 255), (70, 100, 190), 3)
for x, z in ((21.6, 13), (28.8, 13), (-29.4, -13.8), (-7.6, -21.6), (30, -11.6), (30, -5.8), (40.4, -11.6), (40.4, -5.8)): tron(x, z, 7, 7, (250, 220, 90), (255, 250, 190))
for x, z in ((-28, -8), (-9, -17), (-3, 14.8), (8, 15), (30.6, 6), (26, 5), (5, -20.6)): tron(x, z, 14, 9, (92, 150, 70), (240, 170, 200), 2)
# may thap, dao da xa
for x, z, a, b in ((-37, 24, 70, 34), (-28, 27, 60, 20), (38, 24, 60, 30), (-37, -31, 60, 20), (22, -32.6, 80, 14)): tron(x, z, a, b, MAY, (255, 255, 255), 1)
tron(36.4, -28, 34, 24, VACH, (90, 86, 96)); tron(36.4, -29, 24, 12, (92, 150, 70)); tron(-36, -29.6, 0, 0, VACH)
for k in ((0, 0, 19, H), (OX + RX * S + 1, 0, W, H), (0, 70, W, 73), (0, OY + RZ * S + 1, W, H)): d.rectangle(k, fill=(34, 36, 44))
# em them
r(-20.6, -18.4, -17.4, -17, THEM, VG, 2); r(-12.8, 12.4, -10.8, 14, THEM, VG, 2); r(24.2, -8.8, 25.6, -7.2, THEM, VG, 2)
NG = [(-19, -16.4), (-3, -5), (2.4, -4.6), (8, -1), (13, -.6), (-1, 5.4), (4, -9.8), (10, -13.4), (14.6, -16.4), (-22.8, 5), (-14, 12.6), (29.6, -8.6), (24.4, 12.2), (-9, -3), (16, 3.4), (38, -9.6)]
for x, z in NG: tron(x, z, 6, 6, (250, 250, 255), (30, 70, 120))
chu(1, -2.6, 'BÃI TẬP CỎ (để trống)', 13, TOI); chu(35, -9.6, 'thuyền về Bến Cảng', 11, DO); chu(35, -1.8, 'thuyền đi Xoáy Nước', 11); chu(35, -.6, '(tạm khóa)', 11, (255, 210, 200)); chu(25.6, 24.4, 'xuống Làng chài\n(tạm khóa)', 11, DO); chu(-22, 20.4, 'vịnh hạ thủy', 11)
DS = [(1, -30.4, -24, 90, 14), (2, -11, -10.6, 158, 100), (3, -5.6, -1.4, 190, 140), (4, 9.4, -10.4, 253, 88), (5, -3.8, 10.6, 190, 178), (6, -23.4, 12.6, 90, 205), (7, -30.6, -1.4, 62, 158), (8, 15.6, -18.2, 283, 50),
      (9, 7.4, -17, 247, 78), (10, 33, -11, 385, 95), (11, 28.4, 16, 337, 222), (12, 21.4, -.6, 300, 142), (13, -37.4, -20.4, 30, 70), (14, -36.6, -6, 24, 118), (15, 1, 19.4, 230, 262), (16, 36.4, -25.4, 405, 34),
      (17, -21.8, -17.2, 0, 0), (18, -9.2, 13.4, 0, 0), (19, 23, -9.4, 0, 0), (20, 10.6, -3.4, 0, 0)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/thuy/y_tuong/van_dao_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1034)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Đình mái quạt khối 3D, dải lụa, chuông gió', '2  Bậc đá cong từ gò cao xuống bãi', '3  Bãi tập cỏ rộng, bốn đệ tử tập quạt', '4  Bốn khung quạt đứng', '5  Bia giấy tròn đung đưa',
       '6  Thuyền đóng dở trên đường trượt xuống biển', '7  Mái vải xưởng, gỗ ván, dụng cụ', '8  Võng giữa hai thông, có người ngủ', '9  Chiếu bàn trà, thương lái ngồi', '10 Bến đông: thuyền khách về Bến Cảng',
       '11 Bậc gỗ, lối xuống Làng chài (mở rộng)', '12 Chong chóng quay theo gió', '13 Hoa đào sau đình', '14 Rặng thông sát vách tây', '15 Vách đá biển, sóng vỗ, không thác',
       '16 Đảo đá xa, mây thấp trôi', '17 Bàn sổ nợ trong đình (em thêm)', '18 Giá dụng cụ thợ thuyền (em thêm)', '19 Hàng chờ xuống thuyền (em thêm)', '20 Quạt ném đi vòng về tay (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/thuy/van_dao/ban_phac_bo_cuc.png'); print(o.size)
