"""Bản phác bố cục 3D - Thổ 04, Phố Bậc Thang (anh chọn bản 2, ba tầng bậc so le). py -X utf8 gen_ai/ban_do/tho/pho_bac_thang/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 80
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
D1, D2, D3, VACH, DA, DAT_, VD = (216, 174, 112), (224, 184, 120), (232, 194, 130), (150, 100, 62), (206, 196, 176), (176, 164, 142), (112, 100, 84)
MAI, VM, GO, LUA, KEM, NAU, DO, THONG = (222, 166, 52), (140, 92, 24), (120, 78, 48), (238, 196, 70), (240, 220, 160), (122, 74, 40), (178, 60, 44), (62, 92, 58)
HT = 4.6; V1, V2, V3 = 8., -10., -27.                                                        # mặt vách: tầng 1/2, tầng 2/3, tầng 3/đồi
BT = [(24., 13.7, 3.5), (-24., -4.3, -14.5), (25., -21.3, -31.5)]; BX = 4.                    # bậc thang: tim x, chân z, đỉnh z
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHỐ BẬC THANG (nhìn từ trên, 88 × 80 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng: đất nện.  Xám: đường lát liền một mạch.  Nâu: vách đất.  Chấm trắng, xanh nhạt: người.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-44, -38, 44, V3, (190, 170, 96)); r(-44, V3, 44, V2, D3); r(-44, V2, 44, V1, D2); r(-44, V1, 44, 27, D1); r(-44, 30, 44, 42, (190, 170, 96))
for z in (V1, V2, V3): r(-44, z, 44, z + 1.5, VACH)
for x0, x1, z0, z1 in ((-42, 16, -36.6, -29), (34, 43, -36.6, -29), (-43, -9, 34, 41.4), (9, 43, 34, 41.4)):      # ruộng kê
    r(x0, z0, x1, z1, LUA, (190, 146, 40), 2); [d.line([P(x0 + .5, z0 + .8 + i * 1.2), P(x1 - .5, z0 + .8 + i * 1.2)], fill=(206, 160, 46), width=2) for i in range(int((z1 - z0) / 1.2))]
# ---- đường lát
def lat(x0, z0, x1, z1):
    r(x0, z0, x1, z1, DA)
    for j in range(int(z1 - z0)): d.line([P(x0, z0 + j + 1), P(x1, z0 + j + 1)], fill=(180, 168, 146), width=1)
lat(-3.6, 13.9, 3.6, 34.4); lat(-3.6, 13.9, 28, 20.1); lat(-44, -2.7, 44, 3.5); lat(-28, -4.6, -20, -2.4); lat(-28, -20.7, 29, -14.5)
def bac(x, z0, z1, bx=BX):
    r(x - bx - .8, z1, x + bx + .8, z0, DAT_, VD, 2); r(x - bx, z1, x + bx, z0, (226, 218, 200)); n = 11; [d.line([P(x - bx, z1 + (z0 - z1) * i / n), P(x + bx, z1 + (z0 - z1) * i / n)], fill=VD, width=2) for i in range(n)]
for x, z0, z1 in BT: bac(x, z0, z1)
bac(0, 42, 34.4, 3.6)
# ---- tường thành, Cổng Đá
r(-44, 27, 44, 30, DAT_, VD, 3); [r(-43.6 + i * 1.9, 29.2, -42.6 + i * 1.9, 30, (206, 198, 180), VD) for i in range(47) if not -8 < -43 + i * 1.9 < 7.6]
r(-6.6, 26, 6.6, 31, MAI, VM, 3); [d.line([P(-6.4 + i * .8, 26.1), P(-6.4 + i * .8, 30.9)], fill=VM, width=1) for i in range(17)]; r(-7.2, 28.2, 7.2, 28.8, (246, 200, 90), VM, 2)
# ---- nhà hang trong vách
HANG = [(-34, V1), (-1.6, V1), (32.4, V2), (-34, V3), (-3.4, V3), (37, V3)]
for x, z in HANG: r(x - 2.7, z - .2, x + 2.7, z + 2, DAT_, VD, 2); r(x - 1.9, z + .4, x + 1.9, z + 2, GO)
KHOI = [(-34, V1 - 3), (32.4, V2 - 3), (-1.6, V1 - 3.4)]
for x, z in KHOI: r(x - .6, z - .6, x + .6, z + .6, (150, 140, 124), (80, 70, 60), 2)
# ---- quán
def quan(x0, z0, x1, z1, c):
    r(x0, z0, x1, z1, c, NAU, 3); [d.line([P(x0 + i * 1.2, z0), P(x0 + i * 1.2, z1)], fill=tuple(int(v * .86) for v in c), width=3) for i in range(1, int((x1 - x0) / 1.2) + 1)]; [r(x - .25, z - .25, x + .25, z + .25, GO) for x in (x0, x1) for z in (z1,)]
quan(-21, V3 + .4, -9.4, -22.6, DO); quan(3, V2 + .4, 11, -5.8, (120, 110, 100)); quan(-22, V1 + .4, -12, 12.2, (238, 226, 196))
r(4, V3 + .2, 17, -22, MAI, VM, 3); [d.line([P(4 + i * .8, V3 + .3), P(4 + i * .8, -22.1)], fill=VM, width=1) for i in range(17)]; r(4, -24.9, 17, -24.4, (246, 200, 90))
tron(-18.4, -22., 12, (80, 70, 66), (30, 26, 24), 3); r(-14, -22.8, -10.4, -21.6, GO)       # nồi mì, bàn bát
r(5.6, -5.2, 7.2, -4.4, (90, 92, 100), (40, 40, 46), 2); r(11.8, -8.6, 15, -7.8, GO, NAU, 2)  # đe, giá rìu
r(-21, 12.4, -16.4, 13.2, GO, NAU, 2); [r(-21 + i * 1.1, 9.4, -20.2 + i * 1.1, 11.8, (196, 140, 80), NAU, 1) for i in range(4)]      # bàn thợ, đàn mộc
# ---- cây táo, cối đá
tron(-11, -6, 2.7 * S, DAT_, VD, 3); tron(-11, -6.6, 38, (176, 170, 66), (96, 92, 30), 3); [tron(-11 + a, -6.6 + b, 4, DO) for a, b in ((-1.6, -1), (.4, -2), (1.8, .2), (-.4, 1.2), (-2, 1), (1.4, 1.8))]
COI = (20.4, -6.2); tron(*COI, 2.6 * S, None, (120, 220, 250), 2); tron(*COI, 1.7 * S, (190, 184, 172), VD, 3); tron(*COI, 10, (214, 208, 196), VD, 2); d.line([P(COI[0] - .4, COI[1]), P(COI[0] + 3, COI[1] + .8)], fill=GO, width=6)
# ---- cây, bụi, đèn, cờ
for x, z in ((-41, -24), (-41.6, -13), (41.6, -24.6), (-41, 11), (41, 11), (38, 24), (-14, 32.4), (14, 32.4), (19, -30), (31.4, -30)): tron(x, z, 12, THONG, (36, 56, 38), 2)
tron(38.4, -12.6, 24, (232, 140, 50), (120, 70, 30), 3); tron(-36, 22, 24, (232, 140, 50), (120, 70, 30), 3)
for x, z in ((-39, 5.6), (-8, 6), (14, 6), (38, 6), (-14, -11.8), (8, -11.6), (22, -11.8), (-28, 24.4), (-16, 24.6), (14, 24.4), (30, 24.6), (-30, -23.4), (33.6, 14)): tron(x, z, 8, (150, 156, 84), (90, 96, 50), 2)
for x, z0, z1 in BT: [tron(x + e * 5.6, z, 6, (255, 226, 140), (110, 90, 60), 2) for e in (-1, 1) for z in (z0 + .6, z1 - .4)]
for x, z in ((-8.6, 32), (8.6, 32), (33.2, -22.4), (-17.6, 5.4), (17, 5.4)): r(x - .5, z - .9, x + .5, z + .9, KEM, NAU, 3)
for i in range(7): r(-36.6 + (i % 3) * 1.3, -8.4 + (i // 3) * 1.1, -35.5 + (i % 3) * 1.3, -7.5 + (i // 3) * 1.1, (226, 206, 160), NAU, 1)      # bao kê
# ---- lối đi
G = (50, 180, 90)
for v in ([(0, 40), (0, 17), (24, 17), (24, .4), (-24, .4), (-24, -17.6), (25, -17.6), (25, -30)], [(-43, .4), (43, .4)], [(0, 17), (-8, 15), (-34, 12.4)], [(-24, -17.6), (-34, -21)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
# ---- người: (x, z, tầng)
MOI = {'Cô bán mì': (-15.8, -21.2, 2), 'Thợ rèn rìu': (9, -4.2, 1), 'Thợ làm đàn': (-9.8, 11.6, 0), 'Người xay kê': (COI[0] + 2.6, COI[1] + .7, 1)}
CU = {'Lính gác cổng': (6.4, 33, 0), 'Lính lên cung': (32.4, -19.8, 2), 'Người dắt lạc đà': (-32.4, -5.2, 1), 'Phu gánh': (-4, .6, 1)}
for x, z, _ in MOI.values(): tron(x, z, 8, (110, 225, 255), (10, 50, 110), 3)
for x, z, _ in CU.values(): tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
chu(-37.4, -.2, 'đi Làng Nông Trại\n(tạm khóa)', 11); chu(37.6, -.2, 'đi Chợ Gốm\n(tạm khóa)', 11); chu(25, -36, 'lên Hoàng Thổ Cung\n(tạm khóa)', 11); chu(0, 36.4, 'xuống Đài\nTuyển Người', 11)
chu(-26, 17, 'TẦNG DƯỚI (cao 0)', 12); chu(3, 4.6, 'TẦNG GIỮA (cao 4,6)', 12); chu(-4, -13.4, 'TẦNG TRÊN (cao 9,2)', 12); chu(-20, -33.4, 'ruộng kê trên đồi', 12); chu(-26, 37, 'ruộng kê ngoài thành', 12); chu(28, 37, 'ruộng kê ngoài thành', 12)
NEN = (34, 34, 42); d.rectangle([P(44, 0)[0] + 1, 0, W, H], fill=NEN); d.rectangle([0, P(0, 42)[1] + 1, W, H], fill=NEN); d.rectangle([0, 0, P(-44, 0)[0] - 1, H], fill=NEN)
d.text((20, H - 20), 'Chấm xanh nhạt: người mới, phải vẽ thêm (4 hình).  Chấm trắng: hình đã có, dùng lại (4 người).', fill=(150, 230, 250), font=F(13))
# ---- soát che khuất: vật ở phía nam cao hơn tia nhìn thì che người (máy quay nghiêng 33 độ)
VAT = {'cổng đá': (-7.2, 7.2, 28.5, 6.6, 0), 'tường thành': (-44, 44, 30, 3.6, 0), 'quán mì': (-21, -9.4, -22.6, 3.6, 2), 'lò rèn': (3, 11, -5.8, 3.6, 1), 'xưởng đàn': (-22, -12, 12.2, 3.6, 0), 'cây táo': (-15, -7, -5, 8.4, 1), 'cối': (18.6, 22.2, -4.6, 1.9, 1), 'quán trọ': (4, 17, -22, 6, 2), 'cây hồng 1': (35, 41.6, -12.6, 6, 2), 'cây hồng 2': (-39, -33, 22, 6, 0), 'giá rìu': (11.8, 15, -7.8, 2, 1), 'nồi mì': (-19.4, -17.4, -21.4, 1.6, 2)}
loi = 0
for t, (x, z, k) in {**MOI, **CU}.items():
    for v, (a, b, zv, h, kv) in VAT.items():
        if a - .7 < x < b + .7 and zv > z and h + kv * HT > k * HT + .5 + (zv - z) / 1.54: print('CHE', t, 'bởi', v); loi += 1
    for bx, z0, z1 in BT:
        if abs(x - bx) < 5.6 and z1 < z < z0: print('CHẮN BẬC', t); loi += 1
print('lỗi che khuất:', loi)
DS = [(1, 0, 28.4, 208, 228), (2, 24, 9, 330, 205), (3, -17, 10.4, 129, 196), (4, -11, -7.4, 160, 116), (5, 7, -8, 262, 124), (6, 20.4, -8.8, 297, 138), (7, -24, -9.4, 92, 118), (8, -15, -25, 125, 38), (9, 10.6, -25.6, 254, 38), (10, 25, -26.4, 330, 30), (11, -34, 9.6, 58, 196), (12, 32.4, -8.4, 343, 122), (13, 32.4, -13.2, 398, 82),
      (14, -30, 28.4, 60, 246), (15, -35.4, -9.4, 20, 136), (16, -28, -31, 295, 12)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/tho/y_tuong/pho_bac_thang_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, H), (34, 34, 42)); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Cổng Đá, mái ngói vàng đất', '2  Bậc dưới, bên phải', '3  Xưởng làm đàn, đàn còn mộc', '4  Cây táo tàu già, bồn đá tròn', '5  Lò rèn rìu, đe, giá rìu', '6  Cối đá, có người đẩy đi vòng (em thêm)', '7  Bậc giữa, bên trái', '8  Quán mì, nồi bốc khói',
       '9  Quán trọ, mái ngói', '10 Bậc trên, lên Hoàng Thổ Cung', '11 Nhà hang trong vách đất (6 cái)', '12 Táo khô, bông kê treo cạnh cửa', '13 Ống khói nhô lên từ mái nhà dưới (em thêm)', '14 Tường thành thấp', '15 Bao kê, người Hỏa tới mua (em thêm)', '16 Ruộng kê trên đồi']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 470, 732 + (i % 8) * 36), t, fill=(225, 225, 235), font=F(17))
o.save('gen_ai/ban_do/tho/pho_bac_thang/ban_phac_bo_cuc.png'); print(o.size, len(MOI) + len(CU), 'nguoi')
