import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 15, 20, 74; X0, ZN = -34, -32; RX, RZ = 68, 62
W, H = RX * S + 40, RZ * S + 94
pl = Image.new('RGB', (W, H), (34, 36, 44)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - b, X + a, Y + b], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(255, 255, 255)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def cong(q, n=8):                                                   # noi muot qua cac diem (vong kin, Catmull-Rom)
    ra = []; k = len(q)
    for i in range(k):
        a, b, c, e = q[i - 1], q[i], q[(i + 1) % k], q[(i + 2) % k]
        for j in range(n):
            t = j / n; ra.append(tuple(.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - e[m]) * t * t + (3 * b[m] - a[m] - 3 * c[m] + e[m]) * t ** 3) for m in (0, 1)))
    return ra
def vung(q, c, o=None, w=3):
    v = [P(*p) for p in cong(q)]; d.polygon(v, fill=c)
    if o: d.line(v + v[:1], fill=o, width=w, joint='curve')
def duong(q, w, c):
    v = [P(*p) for p in q]; d.line(v, fill=c, width=int(w * S), joint='curve')
    for X, Y in v: d.ellipse([X - w * S / 2, Y - w * S / 2, X + w * S / 2, Y + w * S / 2], fill=c)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2)
    t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – THANH LÂM THÀNH: HOA VIÊN CUNG (nhìn từ trên, 68 × 62 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(18, True))
d.text((20, 42), 'Xanh ngọc: mái 3D.  Nâu: hiên gỗ.  Xanh nước: hồ sen.  Xám: đường đá.  Xanh lá: cỏ, cây.  Chấm vàng: đèn.  Chấm trắng: người.', fill=(200, 200, 210), font=F(14))
CO, VAN, DA, NGOC, VIEN, GO, THAN = (112, 158, 84), (168, 116, 78), (164, 160, 152), (52, 140, 100), (20, 70, 50), (104, 70, 44), (120, 78, 48)
NUOC, BO, DAL, CAY, DO, NAU = (44, 118, 128), (190, 190, 180), (206, 202, 190), (46, 104, 58), (206, 92, 130), (90, 40, 20)
r(-34, -32, 34, 30, CO); r(-34, -32, 34, -28.6, (34, 74, 48))
# duong da: truc giua, ngang truoc them, hai vong quanh ho
for s in (-1, 1):
    duong([(s * 3, -9.6), (s * 11.4, -8.4), (s * 14.4, -3), (s * 14.0, 4.6), (s * 10.4, 8.6), (s * 3, 8.6)], 3.0, DA)
duong([(-13.6, -2.4), (-27.4, -2.4), (-30.2, -7), (-30.2, -13.4)], 2.8, DA); duong([(-27.4, -2.4), (-30.2, 4), (-30, 12), (-26, 17.4), (-12, 18.2), (-3, 18.2)], 2.6, DA)
duong([(11.4, -8.4), (20, -9.4), (27.6, -9.6), (30.2, -6), (29.6, 2.4), (14, 2.4)], 2.8, DA); duong([(29.6, 2.4), (30.2, 8), (29.4, 13.4), (26, 17.4), (12, 18.2), (3, 18.2)], 2.6, DA)
# ho
vung([(-27.6, -15.6), (-14, -15.6), (-12.2, -12.6), (-16.2, -9.4), (-16.8, -5), (-15.8, .4), (-13.2, 6), (-11, 12), (-15, 15), (-22, 15.2), (-27.4, 11.6), (-27, 3.4), (-22.6, -.6), (-21.6, -5), (-25.6, -9.4)], NUOC, BO, 5)
vung([(18.6, -6.4), (25.6, -6.6), (27.2, -3.4), (25.4, 1), (25.8, 5), (27, 10.4), (23.4, 15), (16, 14.8), (12.8, 12), (16.8, 7.2), (19, 3.4), (18.2, -1)], NUOC, BO, 5)
vung([(24, -15.4), (32, -15.4), (32.8, -13), (28.4, -12), (24.4, -13)], NUOC, BO, 4)
r(-4.6, -12.6, 4.6, 30, DA); r(-2.6, -12.6, 2.6, 30, DAL)
# hai bai co giua va ghe dai
for s in (-1, 1):
    vung([(s * 5.2, -6), (s * 9.6, -6), (s * 12, -2), (s * 11.6, 3.6), (s * 8.6, 6.4), (s * 5.2, 6.4), (s * 5.2, 0)], (134, 178, 92), BO, 2)
    r(s * 7.8 - 2.2, -.9, s * 7.8 + 2.2, .5, (190, 130, 76), (80, 50, 30), 2)
chu(-7.8, .9, 'ghế dài', 11); chu(7.8, .9, 'ghế dài', 11)
# cung: nen da, hien, gian giua, hai canh, thuy ta
r(-32, -17.6, -24.6, -14.4, VAN, (70, 44, 26), 3); r(-25, -26, 10, -14.2, VAN, (70, 44, 26), 3); r(19.6, -24, 32.4, -14.6, VAN, (70, 44, 26), 3)
r(-31.4, -20, -24.8, -15.4, NGOC, VIEN, 3); r(-24.4, -26, -8, -16.2, NGOC, VIEN, 3); r(-8.6, -27.6, 8.6, -15.2, (62, 158, 114), VIEN, 4); r(20.2, -24, 32, -16.4, NGOC, VIEN, 3)
for x0, x1, z in ((-31.4, -24.8, -17.8), (-24.4, -8, -21.4), (-8.6, 8.6, -22), (20.2, 32, -20.4)): d.line([P(x0, z), P(x1, z)], fill=(170, 235, 190), width=4)
chu(0, -25.6, 'GIAN GIỮA', 15); chu(0, -19.2, 'bước vào được', 11); chu(-16.4, -19.6, 'cánh tây', 13); chu(-28.1, -17.2, 'thủy tạ', 11); chu(27.6, -18.2, 'cánh đông', 13)
duong([(20.8, -9.6), (20.8, -13)], 2, DA)
for i in range(3): r(19.8, -14.6 + i * .5, 21.8, -14.2 + i * .5, (206, 202, 190), (110, 108, 100)); r(-31.4, -14.4 + i * .5, -29, -14 + i * .5, (206, 202, 190), (110, 108, 100))
for i in range(5): r(-3, -14.2 + i * .42, 3, -13.8 + i * .42, (206, 202, 190), (110, 108, 100))
# co thu moc xuyen cung, canh vat qua mai
def cothu(x, z, R, t, tan=1):
    if tan: tron(x, z, R * 2.1 * S, R * 1.9 * S, None, (190, 235, 150), 2)
    for k in range(9):
        a = math.radians(k * 40 + 12); X, Y = P(x, z); d.line([(X, Y), (X + R * 1.55 * S * math.cos(a), Y + R * 1.3 * S * math.sin(a))], fill=THAN, width=12)
    tron(x, z, R * S, R * .92 * S, THAN, (70, 44, 26), 3); chu(x, z - .9, t, 12)
for q in ([(13, -19), (6, -22.6), (-2, -21), (-9, -23.4), (-17, -21.6)], [(16, -19), (22, -21.6), (29, -21.4)]):
    d.line([P(*p) for p in q], fill=(92, 58, 34), width=16, joint='curve'); d.line([P(*p) for p in q], fill=(132, 88, 54), width=8, joint='curve')
    for p in q[1:]: tron(p[0], p[1], 15, 11, (110, 176, 80), (160, 215, 120))
cothu(14.4, -17.4, 4.3, 'CỔ THỤ\nmọc xuyên cung', 1)
cothu(-33, -5.4, 1.5, '', 0); cothu(32.4, -3.4, 1.9, '', 0)
# cau go
for x, z in ((-19.2, -2.4), (22, 2.4)):
    r(x - 3.9, z - 1.5, x + 3.9, z + 1.5, (196, 140, 84), (80, 50, 28), 3)
    for k in range(-3, 4): d.line([P(x + k, z - 1.4), P(x + k, z + 1.4)], fill=(140, 92, 56), width=2)
chu(-19.2, -3, 'cầu gỗ', 11, NAU); chu(21.4, 1.4, 'cầu gỗ', 11, NAU)
# lan can da quanh ho va mep nam
def lc(q):
    v = [P(*p) for p in q]; d.line(v, fill=(226, 224, 214), width=6); d.line(v, fill=(150, 148, 140), width=2)
    for X, Y in v: d.ellipse([X - 5, Y - 5, X + 5, Y + 5], fill=(240, 238, 228), outline=(110, 108, 100))
lc([(-28.6, 8), (-27.8, 12.8), (-23, 16.2), (-18, 16.2), (-13, 16)]); lc([(28.2, 8), (27.6, 12.8), (23.6, 16.2), (18, 16.2), (14, 16)])
for s in (-1, 1): lc([(s * x, 23.4) for x in (5.4, 11, 17, 23, 29, 34)])
# la sen, hoa sen, ca
for x, z in ((-24, 6), (-22, 9), (-19, 4.6), (-17, 11), (-25, 11), (-19.6, -8), (21, -3.6), (23.6, -1.6), (17.4, 11.6), (21, 8), (24, 11.6), (28, -14)): tron(x, z, 10, 7, (90, 160, 84), (140, 200, 110), 1)
for x, z in ((-23, 7.4), (-18.4, 8.6), (-20.6, 12.2), (22.6, -3), (19.4, 12.4), (23.4, 8.8)): tron(x, z, 5, 5, (244, 150, 186), (255, 220, 230), 1)
for x, z in ((-20.6, 6.4), (-15.6, 8.6), (21.4, 11), (22, -.6)): X, Y = P(x, z); d.polygon([(X - 8, Y), (X + 5, Y - 4), (X + 5, Y + 4)], fill=(250, 120, 50))
# den, cay hoa, da, bui thap
for x, z in ((-4.4, -15), (4.4, -15), (-5.6, -11.4), (5.6, -11.4), (-5.6, 10.4), (5.6, 10.4), (-5.6, 21.8), (5.6, 21.8), (-24.2, -4.6), (27, 4.6), (-20, -15), (25, -15.4), (-27.2, -15)): tron(x, z, 6, 6, (190, 240, 120), (255, 250, 190))
for x, z, c in ((-10.4, -11, DO), (-32, 8.6, DO), (12, 15.2, DO), (12.4, .6, DO), (-9, 13.4, (236, 226, 196)), (17, -11.4, (236, 226, 196)), (-10.4, 3.6, (232, 196, 96)), (9.6, 4, (232, 196, 96)), (22, -11.6, (232, 196, 96)), (-8, -4.2, (200, 206, 110)), (7.4, -4.4, (60, 120, 108)), (-20, 20.6, DO), (20, 25.6, DO), (-14, 26, DO), (12, 25.6, (232, 196, 96))): tron(x, z, 13, 11, c, (250, 235, 235))
for x, z, a in ((-19.8, -11.4, 1.3), (-14.6, 5.4, 1), (15.6, 6.2, .9), (26.6, -1, 1.2), (-8, 20.6, 1), (12.6, 20.4, 1.4), (16, 20.8, 1.2), (-6.6, 4.8, .8), (6.8, 4.8, .8)): tron(x, z, 17 * a, 13 * a, (140, 144, 146), (200, 204, 206))
for x, z in ((-31.6, -24), (-26, -29), (-12, -29.4), (12, -29.6), (24, -28.6), (32, -27), (-33, -1), (33, 6), (-33, 17), (33, 15)): tron(x, z, 24, 20, CAY, (90, 160, 90))
for x, z in ((-31, 27.4), (-24, 28), (-17, 28.2), (-9, 28), (9, 28), (17, 28.2), (24, 28), (31, 27.4)): tron(x, z, 18, 13, (96, 168, 72), (150, 210, 110))
for s in (-1, 1):                                                    # re lon hai goc duoi
    for k in range(3): d.line([P(s * 33.6, 18.6 + k * 1.3), P(s * 28, 19.2 + k * 1.1), P(s * (22.6 + k * 1.6), 20.8 + k * .7)], fill=THAN, width=9, joint='curve')
# nguoi
for x, z in ((-13, -15.2), (23, -15.4), (1.4, -17.4), (-7.8, -.2), (-10.6, 10.2), (2.4, 4.6), (-26.4, 16.8), (19.2, 3), (-3.4, 24.6), (3.4, 24.6)): tron(x, z, 6, 6, (250, 250, 255), (30, 90, 60))
chu(0, 12.4, 'đường trục, để trống', 11, NAU); chu(0, 26.6, 'đi Đài Tuyển Người', 12, NAU); chu(0, 28, 'vào từ đây', 11, (170, 50, 30)); chu(-20, 13, 'hồ tây', 12); chu(20.6, 13, 'hồ đông', 12)
DS = [(1, 5.6, -20.8, 318, 62), (2, 3.6, -12.4, 318, 128), (3, 18.4, -20.6, 446, 62), (4, -4.6, -23.4, 232, 60), (5, -20.6, -23.6, 112, 60), (6, -28.2, -14.2, 78, 92), (7, 30.6, -23.2, 558, 66), (8, -10.4, -15.2, 200, 112), (9, 0, 8, 318, 330), (10, -10.2, .4, 264, 232), (11, -23.6, 3.4, 110, 258), (12, 18.6, 9.2, 512, 270), (13, -16.2, -1.2, 160, 178), (14, 25, 1.2, 532, 218), (15, -28.8, 11, 92, 298), (16, 10, 23.4, 440, 396), (17, 14.6, 19.4, 432, 358), (18, -30, 19.8, 74, 344), (19, -30.4, 7, None, 0), (20, 2.6, 2.8, None, 0)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 632
ch = Image.open('gen_ai/ban_do/moc/y_tuong/hoa_vien_cung_chot.png').convert('RGB').resize((948, 636), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS:
    if a: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), (34, 36, 44)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Gian giữa mái ngọc hai tầng, khối 3D', '2  Bậc đá lên hiên, cột đầu tròn', '3  Cổ thụ khổng lồ mọc xuyên cung', '4  Cành rêu 3D vắt qua mái', '5  Cánh tây, cửa sổ sáng đèn', '6  Thủy tạ trống, chân cột dưới nước', '7  Cánh đông bên kia cổ thụ', '8  Hiên gỗ có lan can, đi dọc được', '9  Đường trục đá lát, xuống phía nam', '10 Hai ghế dài quay ra trước, như ảnh',
       '11 Hồ tây: nước động, sen, cá chép', '12 Hồ đông: như hồ tây', '13 Cầu gỗ vòm hồ tây, đi qua được', '14 Cầu gỗ vòm hồ đông, đi qua được', '15 Lan can đá quanh hồ', '16 Tường lan can đá mép nam', '17 Đá rêu, hoa, dương xỉ, bụi thấp', '18 Rễ lớn hai góc dưới, nằm thấp', '19 Lối đá vòng ngoài hai hồ (em thêm)', '20 Cung nữ, quản gia, người làm vườn']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 736 + (i % 10) * 28), t, fill=(225, 225, 235), font=F(16))
o.save('gen_ai/ban_do/moc/hoa_vien_cung/ban_phac_bo_cuc.png'); print(o.size)
