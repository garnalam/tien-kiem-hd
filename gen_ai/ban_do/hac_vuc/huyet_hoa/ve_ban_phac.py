"""Bản phác bố cục 3D - Hắc Vực 05, Cánh Đồng Huyết Hoa (anh chọn bản 3, đường uốn qua biển hoa). py -X utf8 gen_ai/ban_do/hac_vuc/huyet_hoa/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(5)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -40; RX, RZ = 88, 80; NEN = (26, 24, 34)
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def bau(x, z, a, b, c, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(34, 26, 44)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
DATH, DAT, DUONG, GO, DEN, NGOI, BAC, HOA, HOAN = (112, 92, 116), (150, 130, 150), (200, 184, 200), (176, 156, 160), (46, 40, 56), (62, 60, 74), (204, 196, 210), (196, 36, 56), (232, 78, 92)
L, NAU = (244, 236, 250), (120, 84, 62)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CÁNH ĐỒNG HUYẾT HOA (nhìn từ trên, 88 × 80 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Đất phẳng, gò giữa cao 1,4.  Đỏ: hoa, chỉ đi quanh, không giẫm vào.  Tối: đồi đá, nhà, không qua được.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
# lối đi: vòng đường, ba khoảng đất trước nhà, hai cửa ra
VONG = [(0, 25), (-12, 21.5), (-20.6, 15), (-22.6, 6), (-19.8, -4), (-15, -13), (-6, -17.4), (7, -17.4), (18, -14.5), (25, -8), (26.5, 2), (23, 12), (13, 20.5), (0, 25)]
CONG = [[(0, 24), (0, 31)], [(25, 5), (34, 7.4), (44, 8.4)]]; BAI = [(0, -19.5, 15, 5.2), (-28, 5.4, 9.4, 6.4), (26, -11, 9, 5.6)]; GX, GZ, GA, GB = 0, 2, 13.4, 9.6
def cat(ps, n=10): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(ps, ps[1:]) for i in range(n + 1)]
VC = cat(VONG) + cat(CONG[1])
def tren_duong(x, z, le=0.): return min(math.hypot(x - a, z - b) for a, b in VC) < 3.3 + le or any(((x - a) / (p + le)) ** 2 + ((z - b) / (q + le)) ** 2 < 1 for a, b, p, q in BAI) or abs(x) < 2.6 + le and z > 22
r(-44, -40, 44, 40, DATH)
def day(ps, w, c): d.line([P(*p) for p in ps], fill=c, width=int(w * S), joint='curve'); [tron(*p, w * S / 2, c) for p in ps]
for le, c in ((.7, DAT), (0, DUONG)):
    day(VONG, 6.6 + le * 2, c); day(CONG[1], 5.6 + le * 2, c); [bau(a, b, p + le, q + le, c) for a, b, p, q in BAI]; r(-2.4 - le, 24, 2.4 + le, 40, c)
# nhà
NHA = [(0, -29.4, 20, 8.4), (-31.6, -6.4, 13.6, 6.8), (28, -19.4, 13.6, 6.8)]
def trong_nha(x, z, le=1.2): return any(abs(x - a) < w / 2 + le and abs(z - b) < h / 2 + le for a, b, w, h in NHA)
# đồi đá bao quanh
def da(ps): dg(ps, (84, 76, 98), DEN, 3)
DOI = [[(-44, -40), (44, -40), (44, -27), (38, -29), (33, -31.6), (20, -33.6), (12, -36), (-12, -36), (-20, -33), (-30, -31), (-37, -26), (-40, -18), (-44, -14)], [(44, -27), (40, -22), (39, -12), (41, -4), (40, 2), (44, 3.6)], [(44, 13), (39, 15), (37.6, 24), (31, 30), (20, 32.4), (10, 34), (3.4, 30.6), (2.6, 35), (3, 40), (44, 40)], [(-44, -14), (-41, -4), (-42, 8), (-39, 18), (-36, 26), (-27, 31), (-14, 33.4), (-5.4, 31), (-2.6, 32.6), (-3, 40), (-44, 40)]]
def trong_dg(x, z, ps): c = False; [None for (a, b), (e, f) in zip(ps, ps[1:] + ps[:1]) if (b > z) != (f > z) and x < (e - a) * (z - b) / (f - b) + a and (c := not c)]; return c
# hoa
N = 0
for _ in range(5200):
    x, z = R.uniform(-43, 43), R.uniform(-34, 34)
    if tren_duong(x, z, .9) or trong_nha(x, z) or any(trong_dg(x, z, q) for q in DOI) or ((x - GX) / (GA + 1.)) ** 2 + ((z - GZ) / (GB + 1.)) ** 2 < 1 or abs(x) < 3.6 and z > 10: continue
    X, Y = P(x, z); d.ellipse([X - 5, Y - 5, X + 5, Y + 5], fill=HOA); d.ellipse([X - 2, Y - 3, X + 1, Y], fill=HOAN); N += 1
for q in DOI: da(q)
for i in range(46): x = -43 + i * 1.9; dg([(x, -40), (x + 2.1, -40), (x + 1.6, R.uniform(-38.4, -36.6)), (x + .2, -37.4)], R.choice(((72, 64, 88), (62, 55, 77), (94, 85, 110))), DEN, 1)
for x, z in ((-2.9, 32), (3.0, 31.4)): tron(x, z, 17, (106, 97, 122), DEN, 3)
# gò và cột xích
bau(GX, GZ + .9, GA, GB, (92, 80, 100), DEN, 3); bau(GX, GZ, GA, GB, GO, DEN, 2)
r(-3.6, 10.4, 3.6, 14.2, (170, 160, 180), DEN, 3); [d.line([P(-3.6, z), P(3.6, z)], fill=(104, 96, 118), width=2) for z in (11.4, 12.4, 13.3)]; r(-2.6, 14.2, 2.6, 22.6, DUONG)
COT = [(GX + 9.7 * math.cos(math.radians(k)), GZ + 6.2 * math.sin(math.radians(k))) for k in (222, 180, 138, 42, 0, 318)]
for x, z in COT:
    s = 1 if x < 0 else -1; r(x - .7, z - .6, x + .7, z + .6, BAC, DEN, 3); d.line([P(x + s * .7, z), P(x + s * 1.7, z + .4)], fill=(60, 60, 70), width=3); bau(x + s * 2.6, z + .7, 1.1, .7, (214, 180, 110), DEN, 2); tron(x + s * .4, z + 1.5, 6, (110, 76, 60), DEN, 2)
# nhà, đèn bạc, dây nút, cờ
for i, (a, b, w, h) in enumerate(NHA):
    r(a - w / 2 - .8, b - h / 2, a + w / 2 + .8, b + h / 2 + 1.2, (150, 142, 162), DEN, 2); r(a - w / 2, b + h / 2 - 1, a + w / 2, b + h / 2 + .3, (112, 74, 60), DEN, 1); r(a - w / 2 - .6, b - h / 2, a + w / 2 + .6, b + h / 2 - .8, NGOI, DEN, 3); x = a - w / 2
    while x < a + w / 2: d.line([P(x, b - h / 2 + .2), P(x, b + h / 2 - 1)], fill=(84, 82, 98), width=2); x += .9
    zt = b + h / 2; r(a - 1.3, zt - .9, a + 1.3, zt + .3, (244, 206, 130), DEN, 1); r(a - 2.4, zt + 1.2, a + 2.4, zt + 2.6, (170, 160, 180), DEN, 2)
    for s in (-1, 1): tron(a + s * (w / 2 - .8), zt + .8, 8, (190, 214, 255), DEN, 2); X, Y = P(a + s * 3.2, zt + .1); [d.ellipse([X - 3, Y - 8 + k * 6, X + 3, Y - 3 + k * 6], fill=(240, 236, 240), outline=DEN) for k in range(3)]
for x, z in ((-12.6, -24), (12.6, -24)): r(x - .8, z - .7, x + .8, z + 2, (76, 58, 150), DEN, 2); X, Y = P(x, z + .6); d.arc([X - 6, Y - 7, X + 6, Y + 7], 60, 300, fill=(230, 230, 245), width=3)
# nồi cháo, ghế, bàn thuốc, chum nước mưa
tron(-8.4, -21, 17, (112, 104, 124), DEN, 3); tron(-8.4, -21, 9, (246, 150, 60), DEN, 2); [tron(x, z, 6, NAU, DEN, 2) for x, z in ((-11.4, -20.6), (-8.8, -18.5), (-5.8, -20.4))]
r(-35.4, 4.6, -30.8, 7, BAC, DEN, 3); r(-35.4, 3.6, -30.8, 4.1, NAU, DEN, 1); [tron(x, z, 5, (96, 140, 84), DEN, 1) for x, z in ((-34.4, 5.8), (-33.2, 5.6), (-31.8, 5.9))]
for x in (8.4, 10.2): tron(x, -22.6, 11, (110, 76, 60), DEN, 3); tron(x, -22.6, 6, (120, 150, 190))
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-17, -9), (-9, -19), (6, -20), (17, -11), (-15, 8), (15, 9), (2, 18)): d.line([X, Y, X + a, Y + b], fill=(54, 40, 46), width=4)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(54, 40, 46))
CAY = [(-36.4, -14), (-34.6, 20.4), (36.4, 14.6), (15.4, -29.6), (-15.6, -29)]; [cay(*c) for c in CAY]
for x, z in ((-39, 3), (-30, 28.4), (-8.6, 30), (9, 30.6), (30, 27), (37.4, -8), (36.8, 3.2), (-20, -30), (21.4, -31), (-38.6, -20), (37, -25)): X_, Y_ = P(x, z); [d.line([X_ + k * 4, Y_ + 5, X_ + k * 6, Y_ - 9 - (k % 2) * 3], fill=(222, 212, 206), width=2) for k in range(-2, 3)]
# lối đi, người
G = (50, 190, 96)
for v in (VONG, [(0, 38.6), (0, 4)], [(25, 5), (34, 7.4), (43.4, 8.4)], [(0, -17.4), (0, -24)], [(-22.6, 6), (-31, 2.4), (-31.6, -.4)], [(25, -8), (28, -14)], [(-6, 2), (6, 2)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
MOI = [(-4.6, -2.2), (4.6, -23)]; CU = [(12.4, -18.6), (-5.6, -19.4)]
for x, z in MOI: tron(x, z, 9, (110, 225, 255), (10, 50, 110), 3)
for x, z in CU: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
def nhan(x, z, t, s=12):                                                                    # nhãn có nền để đọc được trên hoa
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(244, 236, 246), outline=DEN); chu(x, z, t, s)
nhan(-1.4, -.9, 'Chín Mươi Chín'); nhan(8.6, -21.2, 'Người Thắt Nút'); nhan(19.4, -20.2, 'người gánh nước\n(đi lên gò, về)'); nhan(-1.2, -16.2, 'người mới bỏ thuốc')
chu(0, -31.4, 'NHÀ CHUNG', 13, L); chu(-31.6, -8.6, 'NHÀ THUỐC', 13, L); chu(28, -21.6, 'NHÀ NGHỈ', 13, L); nhan(37.6, 9.8, 'đi Trại Bệnh (xem ghi chú)', 11); nhan(9.6, 36.4, 'Vô Đáy Uyên (tạm khóa)', 11)
d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 40)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, OX - 1, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (2 hình).  Chấm trắng: dùng lại hình cũ.  Map này không có quái.', fill=(150, 230, 250), font=F(13))
DS = [(1, -30, 19, 40, 225), (2, 21, 14.6, 305, 200), (3, 0, 6.4, 225, 155), (4, *COT[4], 268, 142), (5, 0, 12.4, 223, 187), (6, 5, -29.6, 211, 32), (7, -27, -8.6, 86, 118), (8, 32.6, -19.6, 340, 62), (9, -8.4, -21, 198, 97), (10, -33.1, 5.8, 52, 158), (11, 12.6, -23, 264, 52), (12, 9.4, -24.6, 252, 74), (13, 0, 32.8, 213, 262), (14, 39.6, 7.9, 405, 166), (15, -30, -34.6, 110, 18), (16, -34.6, 20.4, 40, 212)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/huyet_hoa_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Biển hoa bỉ ngạn đỏ, lay theo gió', '2  Đường đất uốn vòng, rộng 6,6', '3  Gò đất cao 1,4 giữa biển hoa', '4  Sáu cột xích: mái nhỏ, chiếu, chum nước', '5  Bậc đá lên gò, chỉ một lối', '6  Nhà chung', '7  Nhà thuốc', '8  Nhà nghỉ (thêm đèn bạc và dây nút)',
       '9  Nồi cháo, ba ghế gỗ', '10 Bàn thuốc (chỉ một, bỏ cái thừa)', '11 Hai cờ tím than có trăng khuyết', '12 Chum hứng nước mưa', '13 Lối kín phía nam, giữa hai tảng đá', '14 Đường ra phía đông', '15 Đồi đá che kín mép bắc, không có trời', '16 Cây chết, cỏ khô, chỉ ở mép']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 480, 736 + (i % 8) * 34), t, fill=(225, 225, 235), font=F(17))
d3.text((X2, 1024), 'Ghi chú: Trại Bệnh chưa dựng nên đường đông tạm nối thẳng tới cổng tây của Cổng Đổ, có Trại Bệnh thì chèn vào giữa.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hac_vuc/huyet_hoa/ban_phac_bo_cuc.png'); print(o.size, 'hoa', N)
