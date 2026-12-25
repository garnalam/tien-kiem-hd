"""Bản phác bố cục 3D - Hắc Vực 06, Trại Lưu Đày (anh chọn bản 2, ngã ba đường). py -X utf8 gen_ai/ban_do/hac_vuc/trai_luu_day/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random, math; R = random.Random(6)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -46, -38; RX, RZ = 92, 76; NEN = (26, 24, 34)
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
def nhan(x, z, t, s=12):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(244, 236, 246), outline=DEN); chu(x, z, t, s)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(40, 90, 200), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
NGOAI, DAT, DUONG, DEN, GO, NAU, L = (92, 78, 104), (142, 122, 146), (198, 180, 190), (46, 40, 56), (104, 74, 58), (136, 96, 68), (250, 244, 252)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – TRẠI LƯU ĐÀY (nhìn từ trên, 92 × 76 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Đất phẳng, đi được khắp trong trại.  Nâu sẫm: rào cọc.  Tối phía nam: mép đá thấp, bên dưới là vách, không có lối.  Đường xanh: lối đi.', fill=(200, 200, 210), font=F(14))
r(-46, -38, 46, 38, NGOAI); r(-42, -29, 42, 30, DAT)
r(-46, -4, 46, 4, DUONG); r(-3.6, -38, 3.6, 0, DUONG); dg([(-7, -4), (-3.6, -4), (-3.6, -7.4)], DUONG); dg([(7, -4), (3.6, -4), (3.6, -7.4)], DUONG)
r(-4.2, 3, 4.2, 10, DUONG); bau(0, 17, 15, 10.4, DUONG); dg([(-26, 3), (-20, 3), (-19, 14), (-25, 20)], DUONG); dg([(22, 3), (28, 3), (29, 13), (20, 14)], DUONG)
for x in (-32.5, -14.5, 15, 32.5): r(x - 1.7, -15, x + 1.7, -3.6, (170, 151, 168))
# vách nam
MEP = [(-46, 24), (-42, 25), (-33, 26.4), (-22, 25.6), (-14, 28), (-6, 30), (6, 30), (14, 28), (23, 25.8), (34, 26.6), (42, 25), (46, 24)]
dg(MEP + [(46, 38), (-46, 38)], (50, 44, 64))
for i in range(47):
    x = -46 + i * 2; z = next(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(MEP, MEP[1:]) if a[0] <= x <= b[0]); s = R.uniform(1, 1.5); c = R.choice(((86, 76, 104), (74, 65, 92), (100, 90, 118)))
    dg([(x - s, z + .2), (x - .3, z - .7), (x + s, z), (x + s * .9, z + 1.7), (x - s * .8, z + 1.8)], c, DEN, 2)
# rào cọc
def rao(x0, z0, x1, z1):
    n = int(math.hypot(x1 - x0, z1 - z0) / .82)
    for i in range(n + 1): tron(x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n, 5, GO, DEN, 1)
for a in ((-42, -29, -5, -29), (5, -29, 42, -29), (-42, -29, -42, -5.4), (42, -29, 42, -5.4), (-42, 5.4, -42, 25), (42, 5.4, 42, 25)): rao(*a)
for x, z in ((-5, -29), (5, -29), (-42, -5.2), (-42, 5.2), (42, -5.2), (42, 5.2)): r(x - .8, z - .8, x + .8, z + .8, NAU, DEN, 3)
r(-5, -29.4, 5, -28.6, NAU, DEN, 2); r(-42.4, -5, -41.6, 5, NAU, DEN, 2); r(41.6, -5, 42.4, 5, NAU, DEN, 2)
LUA = [(-7.2, -26.6), (7.2, -26.6), (-38.6, -6.4), (-38.6, 6.4), (38.6, -6.4), (38.6, 6.4)]
for x, z in LUA: tron(x, z, 11, (90, 80, 96), DEN, 3); tron(x, z, 6, (252, 160, 62))
# năm nhà
r(-39, -25.6, -26, -15.4, (74, 58, 62), DEN, 3); d.line([P(-39, -20.6), P(-26, -20.6)], fill=(120, 92, 82), width=4); [d.line([P(x, -25.4), P(x, -15.6)], fill=(96, 74, 74), width=1) for x in range(-38, -26)]; r(-29.6, -24.6, -27.6, -22.8, (150, 142, 156), DEN, 3)
bau(-14.5, -20.6, 6.2, 5.2, (158, 118, 68), DEN, 3); [d.line([P(-14.5, -21.4), P(-14.5 + 6 * math.cos(k * .42), -20.6 + 5 * math.sin(k * .42))], fill=(116, 84, 50), width=2) for k in range(15)]
r(8.6, -24.8, 21.4, -16.2, (112, 84, 64), DEN, 3); r(8.2, -25.4, 21.8, -18.2, (204, 178, 118), DEN, 3); [d.line([P(8.4, z), P(21.6, z)], fill=(160, 132, 84), width=2) for z in (-23.6, -21.8, -20)]; r(13.6, -16.2, 16.4, -14.4, NAU, DEN, 2)
r(26.4, -25.4, 38.6, -15.6, (206, 166, 92), DEN, 3); r(26, -25.8, 39, -18.4, (176, 134, 84), DEN, 3); d.line([P(26, -22), P(39, -22)], fill=(120, 88, 60), width=3); d.pieslice([*P(31, -17.6), *P(34, -13.8)], 180, 360, fill=(96, 66, 50), outline=DEN)
dg([(-36, 10), (-26, 10), (-25, 19), (-37, 19)], (222, 200, 172), DEN, 3); [d.line([P(-31, 13.6), P(*q)], fill=(170, 146, 122), width=2) for q in ((-36, 10), (-26, 10), (-25, 19), (-37, 19))]; r(-25.4, 14.4, -21.4, 20, (206, 176, 150), DEN, 2); [r(-25.4, 14.8 + i * 1.4, -21.4, 15.5 + i * 1.4, (176, 92, 78)) for i in range(4)]
# bếp lửa, ghế, chum mưa, bồn kiều mạch, bảng tin, dây phơi, xe
tron(0, 17.4, 26, (124, 114, 130), DEN, 3); tron(0, 17.4, 15, (252, 156, 60), DEN, 2); tron(0, 17.4, 7, (70, 60, 66))
for a, b, c, e in ((-3, 11.4, 3, 12.6), (-3, 22.6, 3, 23.8), (-7.4, 15, -6.2, 20), (6.2, 15, 7.4, 20)): r(a, b, c, e, NAU, DEN, 2)
r(15.6, 9.4, 21, 12.4, (96, 74, 66), DEN, 3); [tron(x, 12.6, 9, (150, 104, 82), DEN, 2) for x in (16.6, 18.3, 20)]
for x, hoa in ((-14.5, 1), (15, 0)):
    r(x - 4.2 + (4.2 + 3.4 if x < 0 else -4.2 - 3.4), -11.2, x + 4.2 + (7.6 if x < 0 else -7.6), -8.6, (84, 58, 48), NAU, 4); cx = x + (7.6 if x < 0 else -7.6)
    if hoa: [tron(cx + R.uniform(-3.6, 3.6), R.uniform(-10.9, -8.9), 3, (250, 250, 240), (90, 130, 80), 1) for _ in range(34)]
    else: [tron(cx + R.uniform(-3.4, 3.4), R.uniform(-10.7, -9.1), 2, (150, 130, 90)) for _ in range(7)]
r(30.4, 8.2, 35.6, 9.2, NAU, DEN, 3); [r(31 + i * 1.1, 8.4, 31.7 + i * 1.1, 9, (240, 234, 220)) for i in range(4)]
d.line([P(22, 20.4), P(30, 20.4)], fill=(230, 220, 210), width=3); [tron(x, 20.4, 5, NAU, DEN) for x in (22, 30)]; [r(23 + i * 1.7, 20.1, 24.2 + i * 1.7, 21.6, c, DEN) for i, c in enumerate(((236, 230, 220), (150, 150, 176), (180, 130, 116), (236, 230, 220)))]
r(34.6, 17.6, 38.4, 20, NAU, DEN, 3); tron(36.4, 20.2, 8, (90, 66, 54), DEN, 3); d.line([P(34.6, 18.2), P(32.6, 18.8)], fill=NAU, width=4)
# cây chết chỉ ở ngoài rào; nền ba phía báo trước map kề
def cay(x, z):
    X, Y = P(x, z)
    for a, b in ((-14, -8), (-8, -16), (5, -17), (14, -9), (-12, 7), (13, 8)): d.line([X, Y, X + a, Y + b], fill=(44, 34, 42), width=4)
    d.ellipse([X - 5, Y - 5, X + 5, Y + 5], fill=(44, 34, 42))
for x, z in ((-36, -34), (-27, -32.6), (-19, -35), (-10, -33), (10, -34), (18, -32.4), (27, -35), (36, -33)): cay(x, z)
bau(-44.6, -12, 1.7, 4, (72, 88, 116)); bau(-44.8, 13, 1.5, 5, (72, 88, 116)); [bau(44.6, z, 1.8, 2.6, (150, 144, 152), (110, 102, 116)) for z in (-16, -10, 11, 17)]
G = (50, 190, 96)
for v in ([(-45, 0), (45, 0)], [(0, -37), (0, 9)], [(-32.5, 0), (-32.5, -14)], [(-14.5, 0), (-14.5, -14.2)], [(15, 0), (15, -13.4)], [(32.5, 0), (32.5, -13.4)], [(-22, 0), (-20, 17)], [(0, 9), (-9.4, 13), (-9.4, 21), (0, 26), (9.4, 21), (9.4, 13), (0, 9)], [(25, 0), (25, 17)], [(9.4, 16), (25, 17), (33, 13)]): d.line([P(*p) for p in v], fill=G, width=3, joint='curve')
for x, z in ((-4.6, 13.8), (-2, -12.6)): tron(x, z, 9, (110, 225, 255), (10, 50, 110), 3)
for x, z in ((21.6, -14.4), (4.6, 21)): tron(x, z, 8, (255, 255, 255), (120, 50, 30), 3)
nhan(-9.6, 9.2, 'Bà Giữ Bếp'); nhan(-14.4, -13.6, 'Người Trồng Kiều Mạch\n(chum mưa ↔ bồn hoa)'); nhan(21.8, -13.2, 'Người Vá Lưới'); nhan(9.6, 22.4, 'Đứa Trẻ')
chu(-33.4, -23.8, 'NHÀ GỖ\n(Kim)', 12, L); nhan(-14.5, -23.6, 'LỀU LÁ (Mộc)'); nhan(15, -23.8, 'NHÀ SÀN (Thủy)'); nhan(32.5, -24.6, 'NHÀ ĐẤT (Thổ)'); nhan(-31, 15.6, 'LỀU VẢI (Hỏa)')
nhan(11, -36.6, 'đi Hắc Lâm', 11); nhan(-40.4, -1, 'đi Đầm Độc', 11); nhan(40.6, -1, 'đi Núi Tro', 11); chu(0, 33, 'VÁCH NÚI SAU LƯNG MA CUNG (không có lối)', 13, L)
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 38)[1] + 1, W, H), (0, 0, OX - 1, H)): d.rectangle(q, fill=NEN)
d.text((20, H - 18), 'Chấm xanh nhạt: hình người mới (2 hình).  Chấm trắng: dùng lại hình cũ.  Map này không có quái.', fill=(150, 230, 250), font=F(13))
DS = [(1, -26, 0, 95, 142), (2, 2, -21, 210, 52), (3, -37, -17.4, 62, 60), (4, -10.4, -18.4, 145, 40), (5, 19.6, -18.8, 292, 42), (6, 36.8, -19.6, 372, 60), (7, -33.6, 11.6, 66, 185), (8, 0, 17.4, 210, 214), (9, 6.6, 21.6, 242, 226), (10, 18.3, 10.4, 262, 186), (11, -7, -9.9, 154, 101), (12, 7.4, -9.9, 266, 103), (13, 33, 7.2, 365, 178), (14, 26, 19, 322, 222), (15, 36.6, 17.2, 374, 224), (16, -5, -28.9, 188, 24), (17, 7.2, -26.6, 237, 34), (18, -20, 31, 90, 262), (19, 27, -34, 332, 16)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/trai_luu_day_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Đường đông tây, rộng 8', '2  Đường từ cổng bắc xuống', '3  Nhà gỗ có ống khói (kiểu Kim)', '4  Lều cành đan, mái lá (kiểu Mộc)', '5  Nhà sàn mái sậy, treo lưới (kiểu Thủy)', '6  Nhà đất nện, cửa vòm (kiểu Thổ)', '7  Lều vải, mái hiên sọc (kiểu Hỏa)', '8  Bếp lửa chung, có nồi', '9  Bốn ghế gỗ quanh bếp', '10 Chum hứng nước mưa, có mái',
       '11 Bồn đất mang từ quê: kiều mạch nở hoa', '12 Bồn đất Hắc Vực: gieo mãi không lên', '13 Bảng tin dán giấy', '14 Dây phơi quần áo', '15 Xe kéo tay', '16 Cổng gỗ, cánh mở sẵn', '17 Sáu chậu lửa ở ba cổng', '18 Mép đá thấp, bên dưới là vách', '19 Cây chết, chỉ ở ngoài rào']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 480, 732 + (i % 10) * 31), t, fill=(225, 225, 235), font=F(17))
d3.text((X2, 1050), 'Đổi so với ảnh chốt: nhà cách nhau thêm, bỏ rào trong quanh bếp, đưa cây chết ra ngoài rào, bỏ chậu lửa đứng giữa ngã ba.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hac_vuc/trai_luu_day/ban_phac_bo_cuc.png'); print(o.size)
