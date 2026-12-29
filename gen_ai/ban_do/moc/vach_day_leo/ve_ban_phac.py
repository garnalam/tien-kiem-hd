"""Mặt bằng Vách Dây Leo (ảnh chốt y_tuong/vach_day_leo_chot.png, bản 2).  py -X utf8 gen_ai/ban_do/moc/vach_day_leo/ve_ban_phac.py"""
import math, random
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 14, 20, 74; X0, ZN, RX, RZ = -48, -24, 96, 52
W, H = RX * S + 40, RZ * S + 94
im = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(im); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S); R = random.Random(4)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def pg(ds, c, o=None, w=3):
    q = [P(*p) for p in ds]; d.polygon(q, fill=c)
    if o: d.line(q + q[:1], fill=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a * S, Y - b * S, X + a * S, Y + b * S], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
def vung(x, z, a, b, c):                      # vùng quái: viền đứt
    for k in range(0, 360, 12):
        p = [P(x + a * math.cos(math.radians(k + i)), z + b * math.sin(math.radians(k + i))) for i in (0, 7)]; d.line(p, fill=c, width=4)
d.text((20, 12), 'MẶT BẰNG – VÁCH DÂY LEO (nhìn từ trên, 96 × 52 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(18, True))
d.text((20, 42), 'Vàng đất: đường.  Xanh nước: suối.  Xám: vách đá.  Xanh sương: vực.  Vòng đỏ, vòng cam: vùng quái.  Chấm trắng: người.  Chấm vàng: đèn.', fill=(200, 200, 210), font=F(14))
CO, DAT, NUOC, DA, GO, LA, THAN, SUONG, NAU = (112, 158, 84), (206, 164, 108), (62, 140, 150), (104, 106, 108), (178, 122, 72), (62, 116, 56), (120, 78, 48), (120, 152, 158), (90, 40, 20)
r(-48, -24, 48, 28, CO); r(-48, -24, 48, -12, (76, 82, 78))
# vách bắc phủ dây leo
for _ in range(620): tron(R.uniform(-47, 47), R.uniform(-23.5, -12.6), R.uniform(.4, 1.1), R.uniform(.4, .9), R.choice([LA, (74, 132, 62), (54, 100, 52), (90, 148, 70)]))
bac = [(x, -12 + .7 * math.sin(x / 5) + .5 * math.sin(x / 2.3)) for x in range(-48, 49)]; d.line([P(*p) for p in bac], fill=(60, 62, 64), width=6)
# mép nam và vực
nam = [(x, 14.6 + .9 * math.sin(x / 6 + 1) + .5 * math.sin(x / 2.1)) for x in range(-48, 49)]
pg(nam + [(48, 28), (-48, 28)], SUONG); pg(nam + [(x, z + 4.6) for x, z in nam[::-1]], DA, (60, 62, 64), 3)
for _ in range(90): x = R.uniform(-47, 47); tron(x, 16 + R.uniform(0, 3), .35, .9, R.choice([LA, (74, 132, 62)]))
for _ in range(46): tron(R.uniform(-46, 46), R.uniform(22.4, 27), R.uniform(1, 2), R.uniform(.7, 1.1), R.choice([(66, 116, 108), (80, 130, 112), (58, 102, 100)]))
# đường
tim = [(-48, 1.4), (-38, 1), (-26, -.4), (-12, -1), (2, -.4), (10, 0), (20, -.6), (32, -1), (48, -1.4)]; q = [P(*p) for p in tim]; d.line(q, fill=DAT, width=6 * S, joint='curve')
for p in q[1:-1]: d.ellipse([p[0] - 3 * S, p[1] - 3 * S, p[0] + 3 * S, p[1] + 3 * S], fill=DAT)
tron(-6, 1.6, 9, 4.8, DAT); tron(27, 3, 8, 4.4, DAT); tron(-28, 3.6, 8, 4.4, DAT); pg([(-6.4, -4), (-3, -4), (-3.6, -9.6), (-6, -9.6)], DAT)
# suối
pg([(6.2, -11.6), (13.8, -11.8), (14.4, -8.6), (12.6, -6), (12, -1), (12.4, 4), (11.6, 9), (12, 14.8), (8, 14.8), (8, 9), (8.6, 4), (8, -1), (7.4, -6), (5.6, -8.6)], NUOC, (206, 200, 182), 3)
r(8.8, -17, 11.2, -10.6, (200, 236, 242)); tron(10, -17.4, 1.9, 1, (24, 26, 30)); r(8.4, 14.8, 11.6, 22, (200, 236, 242))
for i in range(7):
    for j in range(3): tron(7.6 + i * .82, -2 + j * 1.9 + (i % 2) * .3, .36, .7, (190, 184, 168), (110, 106, 98), 1)
for z in (-5, 6, 11): X, Y = P(10, z); d.line([(X, Y - 14), (X, Y + 12)], fill=(225, 246, 248), width=2); d.polygon([(X, Y + 18), (X - 5, Y + 9), (X + 5, Y + 9)], fill=(225, 246, 248))
# gờ nhà, bậc gỗ
pg([(-21, -13.4), (-9.6, -13.4), (-10, -9.8), (-20.6, -9.8)], (132, 132, 126), (60, 62, 64), 4); r(-19.6, -13, -10.6, -10.2, GO, (90, 56, 32), 2); r(-18.8, -17.4, -11.6, -11.8, (96, 164, 84), (40, 80, 44), 3); chu(-15.2, -15.8, 'NHÀ\nTHANH NHA', 13)
for i in range(11): r(-10 + i * .56, -11.6, -9.56 + i * .56, -9.7, GO, (90, 56, 32))
# cổ thụ, rễ
for x, z, a in ((-36, -11, 3), (35, -11.4, 3.2), (22, -14.6, 2.4), (-27, -16, 2.2), (0, -17, 2.2)):
    for k in range(9): g = math.radians(k * 40 + 12); X, Y = P(x, z); d.line([(X, Y), (X + a * 1.5 * S * math.cos(g), Y + a * 1.2 * S * math.sin(g))], fill=THAN, width=10)
    tron(x, z, a, a * .9, THAN, (70, 44, 26), 3); chu(x, z - .5, 'cổ thụ', 11)
for x in (-24, 30): [d.line([P(x + k, 14), P(x + k * 2 + R.uniform(-1, 1), 20.6)], fill=THAN, width=6) for k in (-1.6, -.6, .5, 1.5)]
# dây đu
for x0, z0, x1, z1 in ((3.4, -4.6, 16.6, -4.6),):
    X, Y = P(x0, z0); X1, Y1 = P(x1, z1); d.arc([X, Y - 34, X1, Y1 + 34], 180, 360, fill=(240, 230, 120), width=3); [d.rectangle([a - 9, b - 3, a + 9, b + 3], fill=GO, outline=(90, 56, 32)) for a, b in ((X, Y), (X1, Y1))]
for x, z in ((-25, -9), (-30.4, -8.4), (26, -8.8)): X, Y = P(x, z); d.line([(X, Y - 40), (X, Y)], fill=(180, 200, 90), width=3); d.rectangle([X - 9, Y - 3, X + 9, Y + 3], fill=GO, outline=(90, 56, 32))
# bụi, hoa, bồ công anh, nấm sáng
for x in range(-45, 47, 4):
    if not 6 < x < 14: tron(x + R.uniform(-1, 1), 13 + R.uniform(-.4, .5), 1, .6, (96, 168, 72), (150, 210, 110))
for x, z in ((-40, -7.6), (-22.6, -8), (-2, -8.6), (16.6, -8.6), (29.4, -9), (43, -7.8), (-13, 12), (3.4, 11.4), (17, 12), (41, 11.8)): tron(x, z, .8, .6, (214, 110, 160), (240, 190, 210))
for x, z in ((-1, 9.6), (-3.4, 10.6), (1.4, 10.4), (-16.6, 9.8), (17.6, 8.6), (19.4, 9.8)): tron(x, z, .45, .45, (250, 250, 250), (200, 210, 200), 1)
for x, z in ((-45.6, -5.4), (-43.6, -7), (-46, 7), (-44, 9.4), (-46.4, 11)): tron(x, z, .7, .6, (80, 224, 214), (190, 255, 246))
# vùng quái
for x, z, a, b, c, t in ((-28, 8.2, 10, 4.4, (214, 50, 44), 'MỘC TÍCH leo vách: 7 con'), (29, 8.2, 11, 4.4, (214, 50, 44), 'MỘC TÍCH leo vách: 8 con'), (31, -7.2, 8.4, 2.9, (236, 130, 40), 'HẦU YÊU: 5 con')):
    vung(x, z, a, b, c); chu(x, z - .6, t, 13, NAU)
    n = int(t.split(': ')[1].split()[0])
    for k in range(n): tron(x - a * .7 + k * a * 1.4 / (n - 1), z + (1.9 + .8 * (k % 2) if b > 3 else 1.4), .4, .4, c)
for x, z in ((-13, 8), (-7, -7.4)): tron(x, z, .5, .5, (250, 250, 255), (30, 90, 60))
for x, z in ((-19.2, -10.4), (-3.2, -10.2)): tron(x, z, .45, .45, (240, 220, 110), (255, 250, 200))
for t, x, z in (('sang Linh Mộc\nCấm Địa\n(tạm khóa)', -43.6, -.6), ('sang Thiên\nNiên Lâm', 43.6, -2.8), ('VỰC: sương và ngọn cây dưới sâu, không rơi xuống được', 0, 23.4)): chu(x, z, t, 12, NAU)
DS = [(1, 46, 1.4, 412, 122), (2, -46, 4, 8, 122), (3, -22, -19, 88, 58), (4, -8.6, -14.6, 122, 72), (5, -5.4, -12.4, 146, 122), (6, 12.8, -18, 276, 62), (7, 5, -10, 238, 126), (8, 13.6, 1.4, 278, 152), (9, 13, 18, 270, 205), (10, 3.4, -6.4, None, 0), (11, -39.4, 8.2, 86, 216), (12, 41.6, 8.2, 344, 214), (13, 40.8, -7.2, None, 0), (14, -9.4, -7.4, 176, 140), (15, -15.4, 8, 205, 172), (16, -1, 12, 206, 98), (17, 31.4, -14, 392, 66), (18, -42, 7, 12, 172), (19, 30, 18, 126, 194)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421; ch = Image.open('gen_ai/ban_do/moc/y_tuong/vach_day_leo_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
CHU = ['1  Lối đông: từ Thiên Niên Lâm sang', '2  Lối tây: sang Linh Mộc Cấm Địa, tạm khóa', '3  Vách bắc cao, phủ dây leo và tử đằng', '4  Nhà Thanh Nha trên gờ đá, đèn còn sáng', '5  Bậc gỗ men vách, đi lên hiên nhà được', '6  Khe đá trên vách: nguồn nước', '7  Vũng nước chân thác',
       '8  Suối nông, đá kê, đường vẫn liền', '9  Suối rơi qua mép vực', '10 Dây đu có thanh gỗ, đu qua suối được', '11 Vùng quái tây: Mộc Tích leo từ vực lên', '12 Vùng quái đông: Mộc Tích', '13 Vùng quái bắc: Hầu Yêu', '14 Bác Bện Dây (vẽ mới)',
       '15 Người Truy Phong Trại soi dấu chân (hình có sẵn)', '16 Bồ công anh, hạt bay theo gió', '17 Cổ thụ, cành vắt ngang trên vách', '18 Nấm sáng xanh, dấu hiệu Cấm Địa', '19 Rễ cây thò ra vách vực, quái bám leo']
o = Image.new('RGB', (W, H + 700), (34, 36, 44)); o.paste(im, (0, 0)); o.paste(ch, (20, H + 40)); q = ImageDraw.Draw(o); q.text((20, H + 6), 'ẢNH CHỐT, BẢN 2 (số trùng với mặt bằng)', fill=(240, 220, 150), font=F(20, True))
for i, t in enumerate(CHU): q.text((986, H + 42 + i * 33), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/moc/vach_day_leo/ban_phac_bo_cuc.png'); print(o.size)
