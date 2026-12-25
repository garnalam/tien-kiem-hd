"""Bản phác bố cục 3D - Thổ 06, Hoàng Thổ Cung (anh chọn bản 3, sân ba mặt nhà). py -X utf8 gen_ai/ban_do/tho/hoang_tho_cung/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -44, -31; RX, RZ = 88, 65
W, H = RX * S + 40, RZ * S + 98
pl = Image.new('RGB', (W, H), (34, 34, 42)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): a, b = P(min(x0, x1), min(z0, z1)); e, f = P(max(x0, x1), max(z0, z1)); d.rectangle([a, b, e, f], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(60, 44, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
DAT, DOI, KE, KE2 = (222, 182, 116), (178, 166, 96), (236, 194, 72), (206, 158, 52)
DA, DAT_, VD, SAN, RANH = (212, 204, 184), (176, 164, 142), (112, 100, 84), (206, 198, 172), (182, 172, 146)
NGOI, NGD, GO, NAU, KEM, DONG, THONG = (222, 166, 54), (150, 98, 30), (112, 74, 46), (122, 74, 40), (244, 230, 196), (150, 122, 70), (58, 90, 58)
HN, HB, HD = 2.2, .9, 4.6                                                                    # nền điện chính cao 2,2; nền hai gian bên cao 0,9; bậc nam xuống 4,6
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – HOÀNG THỔ CUNG (nhìn từ trên, 88 × 65 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Xám vàng: sân lát liền một mạch.  Vàng đất: sân đất.  Khung vàng nghệ: phần mái phủ.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-44, -31, 44, 34, DOI); r(-40, -22, 40, 18, DAT)
# ---- ruộng kê hai bên bậc nam, thấp dần xuống phố
def ruong(x0, z0, x1, z1):
    r(x0, z0, x1, z1, KE, VD, 3); n = int(z1 - z0)
    for i in range(1, n + 1): X, Y = P(min(x0, x1), z0 + i - .4); d.line([(X + 3, Y), (P(max(x0, x1), 0)[0] - 3, Y)], fill=KE2, width=2)
for e in (-1, 1): ruong(e * 44, 9.6, e * 26, 18); ruong(e * 44, 18.8, e * 5.6, 25.4); ruong(e * 44, 26.2, e * 5.6, 34)
# ---- sân lát, hai góc nam vát chéo
SANP = [(-24, -7), (24, -7), (24, 13), (18.6, 18), (-18.6, 18), (-24, 13)]
dg(SANP, SAN, VD, 3)
for i in range(-23, 24, 2): d.line([P(i, -6.8), P(i, 12.8 if abs(i) > 18 else 17.8)], fill=RANH, width=1)
for j in range(-5, 18, 2): k = 23.8 if j < 13 else 23.8 - (j - 13) * 1.08; d.line([P(-k, j), P(k, j)], fill=RANH, width=1)
# hoa văn núi khắc nổi quanh bệ, không chui dưới vật nào
X, Y = P(-8.4, -2.6); d.rectangle([X, Y, P(8.4, 0)[0], P(0, 10.6)[1]], outline=(150, 130, 96), width=4); d.rectangle([X + 9, Y + 9, P(8.4, 0)[0] - 9, P(0, 10.6)[1] - 9], outline=(150, 130, 96), width=2)
for x, z in ((-6.3, -.6), (6.3, -.6), (-6.3, 9.6), (6.3, 9.6), (0, 9.6), (-6.3, 4.6), (6.3, 4.6)): d.line([P(x - 1.4, z), P(x - .6, z - 1), P(x - .1, z - .4), P(x + .5, z - 1.2), P(x + 1.4, z)], fill=(150, 130, 96), width=3)
# ---- tường cung lợp ngói
for a in ((-41, -23.4, -15.4, -21.6), (15.4, -23.4, 41, -21.6), (-41, -23.4, -39.2, 9), (39.2, -23.4, 41, 9)): r(*a, NGOI, NGD, 3)
# ---- điện chính: nền, bậc, mái
r(-15, -21.6, 15, -8.6, DA, VD, 3); r(-14, -20.4, 14, -16.8, (92, 66, 48))
def bac(x0, x1, z0, z1, n): r(x0 - .7, z0, x1 + .7, z1, DAT_, VD, 2); r(x0, z0, x1, z1, (230, 222, 204)); [d.line([P(x0, z0 + (z1 - z0) * i / n), P(x1, z0 + (z1 - z0) * i / n)], fill=VD, width=2) for i in range(n)]
bac(-3.6, 3.6, -8.6, -4.9, 6)
r(-17, -22.6, 17, -16.8, NGOI, NGD, 3); d.line([P(-16, -19.6), P(16, -19.6)], fill=NGD, width=5); chu(0, -21.6, 'MÁI NGÓI HAI TẦNG', 12)
for x in (-12.8, -7.8, 7.8, 12.8): tron(x, -11.6, 6, GO, (60, 36, 24), 2)
for x in (-4.8, 4.8): r(x - 1.3, -15.6, x + 1.3, -13.6, (238, 234, 222), (90, 84, 74), 3)
for x in (-1.5, 1.5):                                                                           # vết hai ghế từng kê sát nhau
    a, b = P(x - 1.2, -15.5), P(x + 1.2, -13.7)
    for i in range(int(a[0]), int(b[0]), 7): d.line([(i, a[1]), (i + 3, a[1])], fill=(130, 110, 84), width=2); d.line([(i, b[1]), (i + 3, b[1])], fill=(130, 110, 84), width=2)
    for j in range(int(a[1]), int(b[1]), 7): d.line([(a[0], j), (a[0], j + 3)], fill=(130, 110, 84), width=2); d.line([(b[0], j), (b[0], j + 3)], fill=(130, 110, 84), width=2)
# ---- hai gian bên: nền, bậc nhỏ quay vào sân, mái
for e, ten in ((-1, 'GIAN RÌU'), (1, 'GIAN ĐÀN')):
    r(e * 25.6, -1.6, e * 37.6, 6.6, DA, VD, 3); r(e * 26, -4, e * 37.2, 1.4, NGOI, NGD, 3); d.line([P(e * 26.6, -1.4), P(e * 36.6, -1.4)], fill=NGD, width=4); chu(e * 31.6, -3.8, ten, 12)
    r(e * 23.9, 3., e * 25.6, 5.8, (230, 222, 204), VD, 2); [d.line([P(e * (24.4 + i * .5), 3.), P(e * (24.4 + i * .5), 5.8)], fill=VD, width=2) for i in range(3)]
    for x in (26.4, 36.8): tron(e * x, 5.8, 5, GO, (60, 36, 24), 2)
    for bx, z in ((22.2, -5.2), (24.2, 1.2)): r(e * bx - .5, z - .9, e * bx + .5, z + .9, NAU if e < 0 else KEM, (70, 44, 26) if e < 0 else NAU, 3)
r(-33.6, 2.3, -28.6, 3.3, GO, (60, 36, 24), 2); [d.line([P(-33.2 + i * 1.1, 1.9), P(-33.2 + i * 1.1, 3.7)], fill=(228, 232, 236), width=4) for i in range(5)]
for x in (29.6, 33.8): r(x - 1.7, 2.5, x + 1.7, 3.3, (150, 54, 40), (60, 24, 20), 2)
# ---- vườn đá dựng, khánh đá
for x, z, a in ((-32., -18.6, 1.4), (-26.8, -19.2, 1.8), (-22.6, -15.6, 1.3), (-18.4, -17.2, .8)): dg([(x - a, z + a * .7), (x - a * .7, z - a * .7), (x + a * .3, z - a), (x + a, z - a * .1), (x + a * .8, z + a * .8)], (170, 166, 154), (90, 86, 78), 3)
r(17.4, -14.6, 23.8, -14., GO, (60, 36, 24), 2); [r(17.9 + i * 1.2, -14., 18.6 + i * 1.2, -13.1, (224, 222, 212), (90, 86, 78), 2) for i in range(5)]
# ---- đỉnh kê
dg([(-3.1, 3.), (-2.3, 1.8), (2.3, 1.8), (3.1, 3.), (3.1, 6.), (2.3, 7.2), (-2.3, 7.2), (-3.1, 6.)], DA, VD, 3); r(-2.1, 2.8, 2.1, 6., DONG, (78, 60, 34), 4); r(-1.7, 3.2, 1.7, 5.6, (248, 208, 92)); [r(x - .4, z - .4, x + .4, z + .4, DONG, (78, 60, 34), 2) for x in (-2, 2) for z in (2.9, 5.9)]
# ---- trắc bách trong bồn, đèn đá, cỏ
for x, z in ((-12.4, -5.2), (12.4, -5.2), (-20.2, 13.2), (20.2, 13.2), (36.4, -19), (-37, -19)): r(x - 1.4, z - 1.2, x + 1.4, z + 1.2, DAT_, VD, 2); tron(x, z, 12, THONG, (32, 52, 36), 2)
for x, z in ((-5.4, 16.8), (5.4, 16.8), (-5.4, -4.4), (5.4, -4.4)): r(x - .5, z - .5, x + .5, z + .5, (255, 226, 140), (110, 90, 60), 2)
for x, z in ((-37.6, -13.4), (-17.6, -13.), (18, -13), (37.6, -12.6), (-36, -27), (-12, -27.4), (9, -27), (30, -27)): tron(x, z, 8, (238, 230, 200), (150, 140, 100), 2)
for x, z in ((-41, -28), (-24, -27.6), (-2, -28), (20, -27.8), (41, -28)): tron(x, z, 13, THONG, (32, 52, 36), 2)
bac(-4, 4, 18, 27.6, 12); r(-4.7, 27.6, 4.7, 34, DA, VD, 2)
# ---- lối đi
G = (50, 180, 90); CAU = [(23, 4.4), (10, 4.4), (5.4, 9.4), (-5.4, 9.4), (-10, 4.4), (-23, 4.4)]
for v in ([(0, 33), (0, 11.4)], [(0, 11.4), (-5.4, 9), (-5.4, 0), (0, -3.6), (0, -12.4)], [(0, 11.4), (5.4, 9), (5.4, 0), (0, -3.6)], [(-9.4, 0), (-16.6, -3), (-18, -10.6), (-22, -12.6), (-28, -14.4)], [(9.4, 0), (16.6, -3), (18, -9.6), (20.6, -12)], [(-5.4, 0), (-9.4, 0)], [(5.4, 0), (9.4, 0)], [(-23, 4.4), (-30.6, 4.9)], [(23, 4.4), (30.6, 4.9)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
d.line([P(*p) for p in CAU], fill=(40, 150, 220), width=3, joint='curve')
# ---- người: (x, z, cao độ chân)
MOI = {'Lão giữ điện': (-2.6, -11.4, HN), 'Trưởng làng nông trại': (4.9, 5.2, 0), 'Cậu đưa lời (đi lại)': (-14, 4.4, 0)}
CU = {'Lính canh gian rìu': (-35, 4.6, HB), 'Đệ tử trông đàn': (27.6, 4.6, HB), 'Bà góp kê': (-3.6, 13., 0)}
for x, z, _ in MOI.values(): tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z, _ in CU.values(): tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(0, 30, 'về Phố Bậc Thang\n(mở hai chiều)', 11); chu(-15, 15.6, 'SÂN CUNG (cao 0)', 12); chu(24.6, 21, 'ruộng kê, thấp dần xuống phố', 12); chu(-31, -12.4, 'vườn đá dựng', 12); chu(28.4, -14.6, 'chỗ gõ khánh', 12); chu(0, -30.4, 'đồi cỏ lau, trắc bách', 12)
NEN = (34, 34, 42); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 34)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, P(-44, 0)[0] - 1, H], fill=NEN)
d.text((20, H - 20), 'Chấm xanh nhạt: người mới, phải vẽ thêm (3 hình).  Chấm trắng: hình đã có, dùng lại (3 người).  Đường xanh dương: lối cậu đưa lời đi.', fill=(150, 230, 250), font=F(13))
# ---- soát che khuất: vật ở phía nam cao hơn tia nhìn thì che (máy quay nghiêng 33 độ, 1 đơn vị cao che 1,54 đơn vị về bắc)
VAT = {'đỉnh kê': (-2.4, 2.4, 6., 4.2, 0), 'mái gian rìu': (-39, -24.6, -1.4, 8.6, 0), 'mái gian đàn': (24.6, 39, -1.4, 8.6, 0), 'diềm gian rìu': (-39, -24.6, 7.4, 99, -6.3), 'diềm gian đàn': (24.6, 39, 7.4, 99, -6.3), 'diềm điện': (-17, 17, -10., 99, -8.6)}
for i, (x, z) in enumerate(((-12.4, -5.2), (12.4, -5.2), (-20.2, 13.2), (20.2, 13.2))): VAT[f'trắc bách {i}'] = (x - 1.1, x + 1.1, z, 6.2, 0)
for x, z in ((-22.2, -5.2), (22.2, -5.2), (-24.2, 1.2), (24.2, 1.2)): VAT[f'cờ {x},{z}'] = (x - .8, x + .8, z, 5.2, 0)
for x in (-12.8, -7.8, 7.8, 12.8): VAT[f'cột điện {x}'] = (x - .35, x + .35, -11.6, 8., 0)
for x in (-36.8, -26.4, 26.4, 36.8): VAT[f'cột gian {x}'] = (x - .25, x + .25, 5.8, 6., 0)
DIEM = {'ghế tây': (-4.8, -13.6, HN, 2.8), 'ghế đông': (4.8, -13.6, HN, 2.8), 'giá rìu': (-31, 3.3, HB, 2.6), 'đàn': (31.6, 3.3, HB, 1.4), 'khánh đá': (20.6, -14., 0, 3.2), 'chỗ gõ khánh': (20.6, -12., 0, 2.9), 'đá dựng': (-22.6, -15., 0, 3.4), 'đá dựng 2': (-26.8, -18.4, 0, 4.4), 'đá dựng 3': (-32., -18., 0, 3.8)}
loi = 0
def soat(t, x, z, y, cao):
    global loi
    for v, (a, b, zv, h, y0) in VAT.items():
        if not (a - .6 < x < b + .6 and zv > z): continue
        if h == 99 and zv - z > 9: continue                                                      # đứng hẳn phía sau nhà: chỉ mái mới che, đã tính riêng
        if h == 99:                                                                              # diềm mái treo: chỉ che phần đầu cao hơn tia nhìn
            if y + cao + (zv - z) / 1.54 > -y0: print('MÁI CHE ĐẦU', t, 'bởi', v, round(y + cao + (zv - z) / 1.54, 1), '>', -y0); loi += 1
        elif h > y + .5 + (zv - z) / 1.54: print('CHE', t, 'bởi', v); loi += 1
for t, (x, z, y) in {**MOI, **CU}.items(): soat(t, x, z, y, 2.9)
for t, (x, z, y, c) in DIEM.items(): soat(t, x, z, y, c)
for i in range(len(CAU) - 1):                                                                               # đường cậu đưa lời: từng điểm một
    (a, b), (c, e) = CAU[i], CAU[i + 1]
    for k in range(21): soat(f'cậu đưa lời đoạn {i}', a + (c - a) * k / 20, b + (e - b) * k / 20, 0, 2.9)
print('lỗi che khuất:', loi)
DS = [(1, 0, -19, 210, 32), (2, 7.6, -14.6, 231, 64), (16, 0, -14.6, 207, 72), (3, 0, -6.8, 210, 113), (4, 0, 4.4, 210, 155), (5, -9.8, 3.4, 172, 177), (6, -31.4, -1.4, 28, 100), (7, 31.4, -1.4, 393, 100), (8, -26.8, -19.2, 68, 46), (9, 22.8, -15.4, 343, 70), (10, -19.8, -5.2, 79, 114), (11, 19.8, -5.2, 341, 114), (12, -20.2, 13.2, 127, 200), (13, 27, -22.5, 360, 14), (14, 15, 22, 300, 262), (15, 0, 22.6, 210, 258)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/hoang_tho_cung_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 74 + 635 + 330)), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Điện chính, mái ngói hai tầng', '2  Hai ghế đá kê xa nhau', '3  Bậc thang lên điện', '4  Đỉnh đồng vuông đựng kê', '5  Hoa văn núi khắc quanh bệ', '6  Gian phái Rìu, giá rìu đẽo đá', '7  Gian phái Đàn, hai cây đàn bảy dây', '8  Vườn đá dựng',
       '9  Giá khánh đá, gõ được', '10 Cờ phái Rìu, hình núi', '11 Cờ phái Đàn, hình sóng', '12 Trắc bách trong bồn đá', '13 Tường cung lợp ngói', '14 Ruộng kê hai bên bậc', '15 Bậc xuống Phố Bậc Thang', '16 Vết hai ghế từng kê sát nhau (em thêm)']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 732 + (i % 8) * 36), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/hoang_tho_cung/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(CU), 'nguoi')
