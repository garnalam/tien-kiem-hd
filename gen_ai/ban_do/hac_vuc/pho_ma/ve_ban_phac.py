"""Bản phác bố cục 3D - Hắc Vực 02, Phố Ma (anh chọn bản 3, sân giếng). py -X utf8 gen_ai/ban_do/hac_vuc/pho_ma/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random; R = random.Random(7)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 74
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (26, 24, 34)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(34, 26, 44)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
DAT, CAO, DUONG, SAN, VIEN, GACH, GACHS, DEN, NGOI, GO, XUONG, TIM, DO, CAM = (166, 150, 172), (138, 130, 152), (112, 106, 128), (120, 114, 136), (204, 196, 210), (66, 58, 80), (92, 84, 108), (46, 40, 56), (62, 60, 74), (112, 70, 58), (236, 226, 204), (196, 124, 246), (172, 44, 58), (250, 186, 96)
L = (244, 236, 250)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHẾ THÀNH: PHỐ MA (nhìn từ trên, 88 × 74 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Tím nhạt: đất.  Xám: đá lát.  Tối: tường, gạch đổ, không qua được.  Đường xanh: lối đi.  Bóng mờ: Ma Ảnh.', fill=(200, 200, 210), font=F(14))
r(-44, -38, 44, 36, DAT)
def lat(x0, z0, x1, z1):
    r(x0, z0, x1, z1, DUONG); n = int((z1 - z0) / 1.2)
    for j in range(n + 1):
        z = z0 + j * 1.2; d.line([P(x0, z), P(x1, z)], fill=(98, 92, 114), width=1); x = x0 + (j % 2) * 1.05
        while x < x1: d.line([P(x, z), P(x, min(z + 1.2, z1))], fill=(98, 92, 114), width=1); x += 2.1
# đường, sân tám cạnh
lat(-4.2, -26, 4.2, 36); lat(-31, -4, 44, 2)
for a in (-4.7, 4.2): r(a, -26, a + .5, 36, VIEN)
for z in (-4.5, 2): r(-31, z, 44, z + .5, VIEN)
bg = lambda a, b, k: [(-a + k, -b), (a - k, -b), (a, -b + k * .8), (a, b - k * .8), (a - k, b), (-a + k, b), (-a, b - k * .8), (-a, -b + k * .8)]
mv = lambda ps, z: [(x, y + z) for x, y in ps]
dg(mv(bg(15, 10.4, 6), -1), SAN, VIEN, 6); dg(mv(bg(7.4, 5.4, 3.4), -1), SAN, VIEN, 5)
for j in range(9): z = -10.2 + j * 2.3; w = 15 - max(0, abs(z + 1) - 5.6) * 1.2; d.line([P(-w + .4, z), P(w - .4, z)], fill=(108, 102, 124), width=1)
# đầu phố bắc: kè, bậc lên Tế Đàn
r(-44, -38, 44, -31, CAO); r(-44, -31, 44, -27.6, GACH, DEN, 3); r(-44, -31.6, 44, -30.9, VIEN)
for j in range(3): d.line([P(-44, -30 + j * .85), P(44, -30 + j * .85)], fill=GACHS, width=1)
r(-7.4, -34, 7.4, -25, GACHS, DEN, 3); r(-6.2, -33.8, 6.2, -25.2, (164, 156, 176)); [d.line([P(-6.2, -33.2 + i * .82), P(6.2, -33.2 + i * .82)], fill=(104, 96, 118), width=2) for i in range(10)]
r(-4.2, -38, 4.2, -34, DUONG)
for x in (-9.4, 9.4): tron(x, -34.4, 22, (164, 136, 192)); tron(x, -34.4, 10, TIM, DEN, 3)
for x in (-13, 13): r(x - .7, -36, x + .7, -33.2, (28, 24, 32), DO, 3)
# gạch đổ hai mép
def do_gach(x0, z0, x1, z1, n):
    for _ in range(n): x, z = R.uniform(x0, x1), R.uniform(z0, z1); s = R.uniform(.8, 1.9); r(x, z, x + s, z + s * .7, R.choice(((138, 130, 150), (118, 110, 132), (88, 80, 102))), DEN, 1)
for ps in ([(-44, -27), (-39, -26), (-38, -20), (-39.6, -13), (-44, -11)], [(44, -27), (40.4, -26), (39, -19), (40.4, -10), (44, -8)], [(-44, 7), (-41, 9), (-40, 18), (-38, 26), (-29, 31), (-16, 33.4), (-8, 34.4), (-8, 36), (-44, 36)], [(44, 7), (41.4, 10), (40, 19), (38, 27), (28, 31.4), (16, 33.4), (8, 34.4), (8, 36), (44, 36)]): dg(ps, (84, 76, 98), DEN, 3)
do_gach(-43.4, -26, -40, -13, 26); do_gach(40.4, -25, 42.6, -10, 22); do_gach(-43, 11, -41, 34, 26); do_gach(-37, 30.6, -14, 34.4, 30); do_gach(41, 11, 42.6, 34, 24); do_gach(17, 32.8, 40, 34.4, 26)
# mặt trong tường thành ở mép nam: hai trụ cổng, cánh cửa còn lại mở ép vào tường
for a, b in ((-13, -5.4), (5.4, 13)): r(a, 33, b, 36, GACH, DEN, 3)
for x in (-6, 6): r(x - .9, 32, x + .9, 36, GACHS, DEN, 2)
r(-12.2, 32, -7.2, 33, (134, 92, 62), DEN, 2)
# nhà: mái nhìn từ trên + mặt tiền phía nam
def nha(x, z, w, s, mo, ten):
    dg([(x - w / 2 - 1.2, z - s), (x + w / 2 + 1.2, z - s), (x + w / 2 + 1.2, z + 1.4), (x - w / 2 - 1.2, z + 1.4)], NGOI, DEN, 3)
    k = int(w / 1.1); [d.line([P(x - w / 2 - .6 + i * 1.1, z - s + .2), P(x - w / 2 - .6 + i * 1.1, z + 1.2)], fill=(84, 82, 98), width=2) for i in range(k + 1)]; d.line([P(x - w / 2 - 1, z - s * .5), P(x + w / 2 + 1, z - s * .5)], fill=(124, 122, 138), width=4)
    r(x - w / 2, z + 1.4, x + w / 2, z + 3.6, CAM if mo else (74, 60, 68), DEN, 2)
    if not mo: d.line([P(x - 2, z + 1.6), P(x + 2, z + 3.4)], fill=GO, width=5); d.line([P(x - 2, z + 3.4), P(x + 2, z + 1.6)], fill=GO, width=5)
    chu(x, z - s + 1, ten, 13, L)
nha(-27, -15, 13, 8, 0, 'NHÀ BỎ HOANG'); nha(26, -15, 14, 8, 1, 'TIỆM THUỐC'); nha(-26, 19, 15, 8, 1, 'TIỆM MÀI XƯƠNG'); nha(26, 19, 13, 8, 1, 'NHÀ VẼ BÙA')
tron(-28.6, 21.2, 9, (214, 206, 196), DEN, 2); [d.line([P(-24.6 + i * .9, 20.6), P(-24 + i * .9, 22.2)], fill=(250, 246, 232), width=3) for i in range(5)]
r(22.6, -12.6, 29.4, -11.8, GO, DEN, 1); [r(24 + i * 1.6, -13.4, 24.4 + i * 1.6, -12.8, DO) for i in range(3)]
[r(21.4 + i * 1.7, 20.5, 22.3 + i * 1.7, 22.2, (250, 214, 90), (150, 110, 30), 1) for i in range(6)]
# cổng sắt xuống Hầm Ngục, bậc đi xuống về phía tây
r(-44, -6.4, -31, 4.4, GACH, DEN, 3)
for i in range(11): c = 150 - i * 11; r(-32.4 - i * 1.05, -4, -31.4 - i * 1.05, 2, (c, c - 6, c + 10), DEN, 1)
for z in (-5.2, 3.2): r(-32.2, z - .9, -30.4, z + .9, GACHS, DEN, 2); tron(-31.3, z, 9, TIM, DEN, 2)
d.line([P(-30.4, -4.4), P(-26.6, -6.2)], fill=(24, 22, 30), width=6); d.line([P(-30.4, 2.4), P(-26.6, 4.2)], fill=(24, 22, 30), width=6)
# giếng, đèn, cây, chum, xương, cỏ
tron(0, -1, 26, (150, 142, 160), DEN, 3); r(-1.5, -1.9, 1.5, -.1, GO, DEN, 2)
for x, z in ((-12.4, -9), (12.4, -9), (-12.4, 7), (12.4, 7)): tron(x, z, 26, (164, 136, 192)); tron(x, z, 8, TIM, DEN, 3)
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-17, -9), (-9, -19), (6, -20), (17, -11), (-15, 8), (15, 9), (2, 18)): d.line([X, Y, X + a, Y + b], fill=(54, 40, 46), width=4)
    d.ellipse([X - 6, Y - 6, X + 6, Y + 6], fill=(54, 40, 46))
r(-13.4, 19.6, -9.4, 23.6, VIEN, DEN, 3); r(-12.6, 20.4, -10.2, 22.8, DAT); cay(-11.4, 21.6)
for x, z in ((-37, -23), (37.4, -23.4), (37.4, 8.4), (-37, 11.4)): cay(x, z)
for x, z in ((34.4, -11.6), (35.6, -12.4), (-17.4, 22.2), (33.6, 22.4), (34.8, 21.6)): tron(x, z, 8, (150, 96, 74), DEN, 2)
for i in range(4): x, z = -36 + i * 2.2, -9 + i * .2; a = 34 - i * 5; X, Y = P(x, z); d.arc([X, Y - a, X + a, Y + a * .7], 170, 290, fill=XUONG, width=6)
for x, z in ((-20, -8), (-16, -20), (15, -21), (18, -8), (33, 6), (-20, 8), (-34, 25), (18, 9), (14, 27), (33, 28), (-20, 29), (9, 14), (-8, 12), (36, -4 + 9.4), (-14, 14)): X, Y = P(x, z); [d.line([X + k * 4, Y + 5, X + k * 6, Y - 9 - (k % 2) * 3], fill=(222, 212, 206), width=2) for k in range(-2, 3)]
# lối đi, đường Ma Ảnh
G = (50, 190, 96)
for v in ([(0, 35), (0, 4), (3.4, -1), (0, -5), (0, -36)], [(-42, -1), (-3.4, -1)], [(3.4, -1), (43, -1)], [(0, 25.6), (-26, 25.6)], [(0, 25.6), (26, 25.6)], [(-26, -1), (-26, -9)], [(26, -1), (26, -9)], [(-26, 25.6), (-35.6, 22), (-35.6, 9), (-23, 8), (-21, 1)], [(26, 25.6), (35.4, 22), (35.4, 7), (30, 4), (28, 0)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
for v in ([(-2.6, 30), (-2.6, 9), (-6.6, 4)], [(38, .6), (18, .6)]):
    for a, b in zip(v, v[1:]):
        n = 12; [d.line([P(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), P(a[0] + (b[0] - a[0]) * (i + .5) / n, a[1] + (b[1] - a[1]) * (i + .5) / n)], fill=(230, 214, 255), width=2) for i in range(n)]
for x, z in ((-2.6, 16), (30, .6)): tron(x, z, 10, (96, 84, 124), (230, 214, 255), 2)
MOI = [(-26.6, 22.8), (26, 22.9), (26, -13.6), (20.4, -8.6)]; LINH = [(-27, 6), (10, -20)]
for x, z in MOI: tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z in LINH: tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
d.line([P(8, -22.6), P(34, -24.6)], fill=(255, 255, 255), width=2) if 0 else None
chu(0, -37.4, 'lên Tế Đàn\n(tạm khóa)', 11, L); chu(37.6, -7.6, 'sang Luyện Huyết\nĐường (tạm khóa)', 10, (34, 26, 44)); chu(0, 30.6, 'về Cổng Đổ\n(mở)', 12, L); chu(-37.6, 4.9, 'xuống Hầm Ngục Ma\n(tạm khóa)', 10, L)
chu(-26.6, 26.4, 'Thợ Mài Xương', 11); chu(26, 26.4, 'Bà Vẽ Bùa', 11); chu(20.8, -7.6, 'Người Đợi Thuốc', 11); chu(26, -10.8, 'Người Giữ Quầy', 11); chu(-24, 5.4, 'lính gác', 11); chu(13.6, -20.6, 'lính', 11); chu(-7.6, 15.4, 'Ma Ảnh', 11, (70, 40, 110)); chu(23, 2.9, 'Ma Ảnh', 11, (70, 40, 110))
NEN = (26, 24, 34); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 36)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, OX - 1, H], fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (4 hình).  Chấm trắng: lính Ma Cung, dùng lại hình cũ.  Vạch đứt: đường Ma Ảnh đi, không đánh người.', fill=(150, 230, 250), font=F(13))
DS = [(1, 0, 3.6, 210, 141), (2, -12.4, -11.4, 146, 107), (3, -33.6, 17, 105, 200), (4, 33.6, 17, 318, 200), (5, 34.4, -17, 318, 78), (6, -34.6, -17, 115, 84), (7, -35.6, -1, 45, 145), (8, 5.4, -29.4, 210, 44), (9, 13, -31.8, 287, 12), (10, -11.4, 24.6, 158, 246), (11, 2.4, 20, 210, 215), (12, 21, -1, 345, 143),
      (13, -9.6, 30.8, None, None), (14, 36.8, -11, None, None), (15, -26, -7.6, None, None), (16, 30, -1.6, None, None)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/pho_ma_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: a and so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1036)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Giếng đậy nắp giữa sân tám cạnh', '2  Bốn đèn tím ở bốn góc sân', '3  Tiệm mài xương: cối đá, giá lưỡi xương', '4  Nhà vẽ bùa: dây bùa vàng một nét', '5  Tiệm thuốc: quầy dài, kệ gần trống', '6  Nhà bỏ hoang, cửa đóng ván', '7  Cổng sắt, bậc xuống Hầm Ngục Ma', '8  Bậc lên Tế Đàn, tường kè',
       '9  Hai cờ Ma Cung, hai đèn đầu bậc', '10 Cây chết trong bồn đá', '11 Đường chính, lát liền nam lên bắc', '12 Đường ngang, lát liền tây sang đông', '13 Cánh cửa thành còn lại (em thêm)', '14 Chum hứng nước mưa cạnh nhà (em thêm)', '15 Xương quỷ chờ mài, dựa tường hầm', '16 Hai Ma Ảnh đi dọc phố (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 736 + (i % 8) * 34), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/hac_vuc/pho_ma/ban_phac_bo_cuc.png'); print(o.size)
