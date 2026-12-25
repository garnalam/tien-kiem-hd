"""Bản phác bố cục 3D - Thổ 05, Chợ Gốm (anh chọn bản 2, hai tầng). py -X utf8 gen_ai/ban_do/tho/cho_gom/ve_ban_phac.py"""
import math
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -44, -36; RX, RZ = 88, 76
W, H = RX * S + 40, RZ * S + 98
pl = Image.new('RGB', (W, H), (34, 34, 42)); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def r(x0, z0, x1, z1, c, o=None, w=1): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def chu(x, z, t, s=12, c=(60, 44, 30)):
    X, Y = P(x, z); f = F(s, True)
    for i, l in enumerate(t.split('\n')): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
D1, D2, DOI, DUOI, VACH, DA, DAT_, VD = (216, 174, 112), (226, 188, 124), (190, 170, 96), (178, 150, 96), (150, 100, 62), (206, 196, 176), (176, 164, 142), (112, 100, 84)
CH, CHT, DEN, VANG, KEM, DO, CAM, GO, NAU, THONG = (164, 100, 64), (70, 42, 30), (64, 52, 52), (222, 170, 60), (240, 224, 186), (178, 60, 44), (206, 112, 66), (120, 78, 48), (122, 74, 40), (62, 92, 58)
HT = 4.6; ZD = 9.; TC = (0., 9.); RC = 12.                                                   # tầng trên cao 4,6; tim đường; tâm và bán kính sân mảnh sành
V1 = [(-44, -1.6), (-38, -3), (-32, -6), (32, -6), (38, -4.6), (44, -3)]                      # mép vách chum
V2 = [(-44, -22.6), (-30, -24), (30, -24), (44, -22.6)]                                       # vách đất có nhà hang
NAM = [(-44, 16.6), (-37, 18.4), (-31, 26.6), (31, 26.6), (37, 21), (44, 18.4)]               # tường chum thấp mé nam
BT = (0., -1., -11.2); BX = 4.2
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CHỢ GỐM (nhìn từ trên, 88 × 76 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng: đất nện.  Xám: đường lát liền một mạch.  Vòng tròn: sân lát mảnh sành.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-44, -36, 44, 40, D1); dg([(-44, -36), (44, -36)] + V1[::-1], D2); dg([(-44, -36), (44, -36)] + V2[::-1], DOI); dg(NAM + [(44, 40), (-44, 40)], DUOI)
# ---- đường lát
def lat(x0, z0, x1, z1):
    r(x0, z0, x1, z1, DA)
    for j in range(int(z1 - z0)): d.line([P(x0, z0 + j + 1), P(x1, z0 + j + 1)], fill=(180, 168, 146), width=1)
lat(-44, ZD - 3.1, 44, ZD + 3.1); lat(-33, -15.8, 33, -11.2); lat(-4.2, -2, 4.2, 0); lat(-37.6, -21.8, -33, -11.2); lat(33, -21.8, 37.6, -11.2)
for i in range(12): k = RC - i; tron(*TC, k * S, ((196, 136, 92), (150, 92, 66), (226, 200, 156), (120, 78, 62))[i % 4])
# ---- vách chum nằm: ba hàng miệng chum
for a, b in zip(V2, V2[1:]): dg([a, b, (b[0], b[1] + 1.6), (a[0], a[1] + 1.6)], VACH)
for a, b in zip(V1, V1[1:]):
    dg([a, b, (b[0], b[1] + 1.7), (a[0], a[1] + 1.7)], VACH if a[0] in (-44, 38) else CH); L = math.hypot(b[0] - a[0], b[1] - a[1])
    if a[0] not in (-44, 38):
        for i in range(int(L / 1.15)):
            t = (i + .5) / int(L / 1.15); x, z = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            if abs(x) > 5: tron(x, z + .85, 6, CHT, (206, 150, 108), 2)
x, z0, z1 = BT; r(x - BX - .8, z1, x + BX + .8, z0, DAT_, VD, 2); r(x - BX, z1, x + BX, z0, (226, 218, 200)); [d.line([P(x - BX, z1 + (z0 - z1) * i / 11), P(x + BX, z1 + (z0 - z1) * i / 11)], fill=VD, width=2) for i in range(11)]
# ---- tường chum mé nam, tường thành thấp ở tầng dưới (chạy tiếp từ Phố Bậc Thang)
r(-44, 34, 44, 37, DAT_, VD, 3); [r(-43.6 + i * 1.9, 36.2, -42.6 + i * 1.9, 37, (206, 198, 180), VD) for i in range(47)]
for a, b in zip(NAM, NAM[1:]):
    n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 1.2)
    for i in range(n): t = (i + .5) / n; tron(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + .3, 7, CH, (96, 56, 36), 2)
# ---- nhà hang
for x in (-35.3, 35.3): r(x - 2.7, -23.8, x + 2.7, -21.7, DAT_, VD, 2); r(x - 1.9, -23.2, x + 1.9, -21.7, GO)
# ---- sạp: tâm x, tâm z, nửa rộng, màu, tầng
SAP = {'bát, ấm': (-17., -19.4, 4.4, KEM, 1), 'thỏ đất': (17., -19.4, 4.4, VANG, 1), 'hạt giống': (-26.5, -1., 4.2, CAM, 0), 'cháo niêu': (26.5, -1., 4.2, DO, 0), 'vải': (-23., 21., 4.4, KEM, 0), 'bình men': (23., 21., 4.4, VANG, 0)}
for k, (x, z, w, c, t) in SAP.items():
    r(x - w, z - 2.2, x + w, z + 1.6, c, NAU, 3); [d.line([P(x - w + i * 1.2, z - 2.1), P(x - w + i * 1.2, z + 1.5)], fill=tuple(int(v * .86) for v in c), width=3) for i in range(1, int(2 * w / 1.2) + 1)]; [r(q - .25, z + 1.4, q + .25, z + 1.9, GO) for q in (x - w, x + w)]
# ---- khối chum nước, chum rượu, cây
for x, z, c, n, s, q in ((-33.6, -13.8 + 5.0, CH, 4, 1.9, 2), (29., -13.8 + 5.1, DEN, 5, 1.6, 2)):
    for j in range(q):
        for i in range(n): tron(x + i * s + (j % 2) * .7, z + j * 1.5 - 1.2, s * 5.6, c, (40, 26, 20), 2); c == DEN and tron(x + i * s + (j % 2) * .7, z + j * 1.5 - 1.2, 5, DO)
for x, c, g_ in ((-7.4, (176, 170, 66), (178, 40, 34)), (7.4, (160, 160, 70), (238, 140, 50))): tron(x, -20.6, 1.9 * S, DAT_, VD, 2); tron(x, -20.8, 30, c, (96, 92, 30), 3); [tron(x + a, -20.8 + b, 4, g_) for a, b in ((-1.5, -1), (.4, -1.7), (1.6, .2), (-.4, 1.2), (-1.7, .9), (1.2, 1.5))]
for x, z in ((-41, -20), (41, -20), (-24, -27), (0, -27.4), (24, -27), (-41.4, 3), (41.4, 1.6), (-41, 30), (41, 30), (-12, 31), (14, 31)): tron(x, z, 12, THONG, (36, 56, 38), 2)
for x, z in ((-38, 14.6), (38, 16.4), (-26, -21.6), (26, -21.6), (-12, -3), (12, -3), (-29, 15.4), (31, 16), (-28, 30), (4, 31), (30, 31)): tron(x, z, 8, (150, 156, 84), (90, 96, 50), 2)
# ---- bệ bảy chum
tron(*TC, 3.5 * S, DAT_, VD, 3); tron(*TC, 3.1 * S, (226, 216, 196), VD, 1); q = -2.65
for rr, c in ((.62, CH), (.52, VANG), (.46, DEN), (.40, DO), (.34, KEM), (.28, (120, 144, 92)), (.22, CAM)): q += rr; tron(q, 9, rr * S, c, (40, 26, 20), 2); q += rr + .02
for x, z in ((-13.6, 3.4), (13.6, 3.4), (-6.4, -12.6), (6.4, -12.6)): r(x - .5, z - .9, x + .5, z + .9, KEM, NAU, 3)      # cờ hoa gốm
for x, z in ((-6, .2), (6, .2), (-6, -10.2), (6, -10.2)): tron(x, z, 6, (255, 226, 140), (110, 90, 60), 2)
# ---- lối đi
G = (50, 180, 90)
for v in ([(-43, 9), (-5, 9)], [(5, 9), (43, 9)], [(-5, 9), (0, 3.6), (5, 9)], [(-5, 9), (0, 14.6), (5, 9)], [(0, 3.6), (0, -13.4), (-35.3, -13.4), (-35.3, -20.6)], [(0, -13.4), (35.3, -13.4), (35.3, -20.6)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
# ---- người: (x, z, tầng)
MOI = {'Cô bán bát': (-11.4, -16.4, 1), 'Ông nặn thỏ đất': (11.6, -16.4, 1), 'Ông bán chum': (-25.8, -8.6, 1), 'Bé gõ chum': (-1.8, 13.1, 0)}
CU = {'Bán hạt giống': (-21., 1.2, 0), 'Bà bán cháo': (21.2, 1.2, 0), 'Cô bán vải': (-17.4, 23., 0), 'Khách xem bình': (17.6, 23., 0), 'Lính gác lối đông': (38.6, 4.4, 0), 'Phu gánh gốm (đi lại)': (-30, 10.4, 0)}
for x, z, _ in MOI.values(): tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z, _ in CU.values(): tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(-38, 8.2, 'về Phố Bậc Thang\n(mở hai chiều)', 11); chu(37.8, 8.2, 'đi Làng Thợ Gốm\n(tạm khóa)', 11); chu(20.6, 13.6, 'TẦNG DƯỚI (cao 0)', 12); chu(-17, -9.6, 'TẦNG TRÊN (cao 4,6)', 12); chu(0, 37.6, 'tường thành thấp ở tầng dưới, nối tiếp cảnh Phố Bậc Thang', 11); chu(-28, -32, 'đồi cỏ lau', 12)
NEN = (34, 34, 42); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 40)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, P(-44, 0)[0] - 1, H], fill=NEN)
d.text((20, H - 20), 'Chấm xanh nhạt: người mới, phải vẽ thêm (4 hình).  Chấm trắng: hình đã có, dùng lại (6 người).', fill=(150, 230, 250), font=F(13))
# ---- soát che khuất: vật ở phía nam cao hơn tia nhìn thì che người (máy quay nghiêng 33 độ)
VAT = {'sạp ' + k: (x - w - .2, x + w + .2, z + 1.6, 4.9, t) for k, (x, z, w, c, t) in SAP.items()}
VAT.update({'bệ chum': (-3.5, 3.5, 9.4, 3.3, 0), 'tường nam': (-31, 31, 27, 1.7, 0), 'khối chum nước': (-34.6, -26.6, -9, 2.2, 1), 'khối chum rượu': (28, 37, -9, 2.4, 1), 'táo tàu': (-10.4, -4.4, -20, 7.4, 1), 'hồng': (4.4, 10.4, -20, 7, 1), 'cờ T': (-14.3, -12.9, 3.4, 5.2, 0), 'cờ Đ': (12.9, 14.3, 3.4, 5.2, 0), 'cờ trên T': (-7.1, -5.7, -12.6, 5.2, 1), 'cờ trên Đ': (5.7, 7.1, -12.6, 5.2, 1)})
loi = 0
for t, (x, z, k) in {**MOI, **CU}.items():
    for v, (a, b, zv, h, kv) in VAT.items():
        if a - .7 < x < b + .7 and zv > z and h + kv * HT > k * HT + .5 + (zv - z) / 1.54: print('CHE', t, 'bởi', v); loi += 1
    if abs(x - BT[0]) < 5.6 and BT[2] < z < BT[1]: print('CHẮN BẬC', t); loi += 1
for k, (x, z, w, c, t) in SAP.items():                                                       # mái sạp có trùm lên tim đường, sân mảnh sành không
    che = z - 2.35 - 1.54 * 5.05
    if t == 0: print(f'sạp {k}: che mặt đất từ z = {che:.1f} tới {z - 2.2:.1f}', '(đường 5,9..12,1)')
print('lỗi che khuất:', loi)
DS = [(1, 0, 11.4, 208, 187), (2, 8.6, 14, 252, 226), (3, 0, -6, 210, 115), (4, 19, -4.4, 279, 122), (5, -17, -20, 129, 66), (6, 17, -20, 304, 66), (7, -26.5, -1.6, 81, 136), (8, 26.5, -1.6, 349, 142), (9, -23, 20.4, 114, 230), (10, 23, 20.4, 316, 230), (11, -32, -10, 36, 78), (12, 32.6, -10, 381, 80), (13, -35.3, -22.8, 71, 40), (14, -7.4, -21, 174, 32), (15, 7.4, -21, 251, 32), (16, -20, 26.8, 79, 272)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/cho_gom_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, H), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Bệ đá bảy cái chum, to dần nhỏ', '2  Sân tròn lát mảnh sành', '3  Bậc đá lên tầng trên', '4  Vách xếp bằng chum nằm', '5  Sạp bát và ấm', '6  Sạp thỏ đất, còi đất nung', '7  Sạp hạt giống, kê đậu', '8  Sạp cháo kê niêu đất, bốc khói',
       '9  Sạp vải', '10 Sạp bình men vàng', '11 Khối chum nước lớn', '12 Khối chum rượu, nắp vải đỏ', '13 Nhà hang trong vách đất (2 cái)', '14 Cây táo tàu, bồn đá', '15 Cây hồng, bồn đá', '16 Tường chum thấp, bịt kín mé nam']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 732 + (i % 8) * 36), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/cho_gom/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(CU), 'nguoi')
