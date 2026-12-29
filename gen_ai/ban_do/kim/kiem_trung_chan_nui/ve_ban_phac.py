"""Bản phác bố cục 3D - Kim 13, Kiếm Trủng: Chân Núi (bạn chọn Bản 1). py -X utf8 gen_ai/ban_do/kim/kiem_trung_chan_nui/ve_ban_phac.py
Vẽ xong tự soát các lối đi có thông không."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(13)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -44, -38; RX, RZ = 88, 68; NEN = (26, 24, 34)
W, H = RX * S + 40, RZ * S + 130
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
chan = Image.new('L', (RX * 4, RZ * 4), 0); dc_ = ImageDraw.Draw(chan); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)      # lưới chặn, 4 ô = 1 đơn vị
def dg(ps, c, o=None, w=2, ch=None):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
    if ch is not None: dc_.polygon([C(*p) for p in ps], fill=ch)
def r(x0, z0, x1, z1, c, o=None, w=1, ch=None): dg([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], c, o, w, ch)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def net(ps, c, w, ch=None):
    d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
    if ch is not None: dc_.line([C(*p) for p in ps], fill=ch, width=max(1, round(w * 4)), joint='curve')
def chu(x, z, t, s=13, c=(30, 28, 50), nen=(248, 248, 255)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(60, 60, 90))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
TUYET, LAT, DEN, DA, VUC, GO, VANG, KEM = (206, 210, 236), (168, 160, 172), (46, 44, 66), (96, 94, 122), (44, 50, 98), (126, 92, 64), (255, 206, 96), (236, 226, 206)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – KIẾM TRỦNG: CHÂN NÚI (nhìn từ trên, 88 × 68 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Tuyết và nền đá lát: đi được.  Xám đậm: vách đá, không qua được.  Xanh đậm: vực sâu.  Đường xanh lá: các lối đi.', fill=(200, 200, 210), font=F(14))
r(-44, -38, 44, 30, TUYET)
# nền đá lát: sân, đường đông, đường nam, bãi nam
SAN = [(-24, -6), (-12, -8), (-6, -15), (7, -15), (12, -10), (26, -11), (44, -11), (44, -2), (30, -1), (22, 3), (12, 6), (10, 12), (12, 16), (14, 21), (9, 26), (0, 26.6), (-6, 22), (-4, 16), (-1, 11), (-4, 7), (-16, 6), (-27, 3), (-29, -3)]
dg(SAN, LAT, (140, 134, 150), 2)
m = Image.new('L', pl.size, 0); ImageDraw.Draw(m).polygon([P(*p) for p in SAN], fill=255); k = pl.copy(); dk = ImageDraw.Draw(k)
for i in range(-44, 45, 2): dk.line([P(i, -38), P(i, 30)], fill=(146, 139, 154))
for j in range(-38, 31, 2): dk.line([P(-44, j), P(44, j)], fill=(146, 139, 154))
pl.paste(k, (0, 0), m); d = ImageDraw.Draw(pl)
# vách bắc, vực đông bắc
dg([(-44, -38), (-5, -38), (-5, -17.4), (-9, -17), (-13, -19), (-20, -20.6), (-30, -21), (-38, -19), (-41, -12), (-44, -10)], DA, DEN, 3, 255)
VU = [(5, -38), (44, -38), (44, -15), (36, -15.4), (28, -17), (20, -17), (13, -18), (9, -17), (5, -17.4)]
dg(VU, VUC, DEN, 3, 255)
for x, z, a in ((12, -21, .35), (22, -19.4, .3), (34, -20, .35), (40, -26, .3), (13, -35, .3), (30, -36, .35), (18, -23, .25), (36, -33.6, .3)): tron(x, z, a * S, (150, 160, 214))
dg([(5, -38), (9.4, -38), (9.4, -24.6), (7.4, -18.4), (5, -17.4)], DA, DEN, 2)
# bậc đá: nhịp dưới đi được, chiếu nghỉ, nhịp trên khóa
r(-4.4, -38, 4.4, -17, (186, 182, 200), DEN, 2, 255); r(-3.8, -27.4, 3.8, -15.4, (196, 192, 208), DEN, 2, 0); r(-4.4, -32, 8.6, -27, (212, 206, 214), DEN, 2, 0)
for i in range(12): d.line([P(-3.8, -26.6 + i), P(3.8, -26.6 + i)], fill=(136, 130, 156), width=2)
for i in range(6): d.line([P(-3.4, -37.4 + i), P(3.4, -37.4 + i)], fill=(116, 110, 138), width=2)
# cầu treo + đảo đá đi được, đảo đá chỉ để nhìn
DAO = [(20, -33.4), (24, -36), (30, -36), (34.6, -33.6), (35, -28.6), (31, -25), (25, -24.6), (20.6, -27)]
dg(DAO, (216, 220, 242), (150, 150, 184), 4, 0); net([(8, -29.6), (21, -30)], GO, 2.4, 0)
for i in range(14): d.line([P(8.6 + i * .9, -30.7), P(8.6 + i * .9, -28.5)], fill=(74, 54, 44), width=2)
def dao(x, z, a): d.ellipse([P(x, z)[0] - a * S, P(x, z)[1] - a * .72 * S, P(x, z)[0] + a * S, P(x, z)[1] + a * .72 * S], fill=(176, 182, 214), outline=(110, 110, 150), width=3)
for v in ((40, -31, 2.8), (16, -20.6, 1.9), (40.6, -20.8, 1.8), (13.6, -36, 1.2)): dao(*v)
# nhà người trông mộ
r(-37, -17, -22.6, -7.6, (104, 102, 124), DEN, 3, 255); dg([(-38.4, -18), (-21.2, -18), (-22.8, -12.4), (-36.8, -12.4)], (226, 230, 246), VANG, 2); r(-29.4, -8.2, -26.4, -7, GO, DEN, 2); r(-34.4, -8, -31.6, -7.3, VANG, DEN, 1); r(-29.8, -7, -26, -5.6, (190, 184, 196), DEN, 1); r(-39, -7.4, -36.6, -5, GO, DEN, 2, 255); r(-21.8, -9.6, -19.4, -7.2, GO, DEN, 2, 255)
# rào gỗ mép vực, rào đông nam
for ps in ([(13, -15.8), (21, -15.6)], [(27, -14.8), (35, -13.4), (43.4, -13.4)], [(30, 5), (38, 3.4), (43.4, 3)]): net(ps, DEN, .8, 255); net(ps, GO, .5)
# đá mép map
def vach(x, z, a, b=1.6):
    dg([(x - a, z + b), (x - a * .9, z - b), (x + a * .9, z - b), (x + a, z + b)], DA, DEN, 2, 255); d.polygon([P(x - a * .92, z), P(x - a * .86, z - b - .5), P(x + a * .86, z - b - .5), P(x + a * .92, z)], fill=(246, 246, 254))
for v in ((-42, 3, 2.4, 2), (-41.6, 11, 3, 2.6), (-40, 20, 4.4, 2.6), (-37, 27.4, 7, 2.6), (-23, 28.4, 6, 1.6), (-11, 28.8, 5.4, 1.2), (3, 29.2, 8, .8), (16, 28.6, 5, 1.4), (27, 27.6, 6, 2.4), (38, 26, 6.4, 4), (41.4, 17, 3, 3), (42, 9, 2.4, 2.6), (-42.4, -4, 1.8, 2.4)): vach(*v)
# tảng đá cắm kiếm, bia đá khắc
TANG = [(-31, 13, 2.6), (-20, 13.4, 2.2), (-27, 21, 2.6), (-13.6, 20, 1.7), (18.4, -13, 2.4), (20, 11.6, 2.4), (31.4, 11, 2.6), (24, 20, 2.4), (34.6, 18.4, 2.2), (-36, 6, 1.8)]
def tang(x, z, a): dg([(x - a, z + a * .5), (x - a * .7, z - a * .6), (x + a * .5, z - a * .7), (x + a, z + a * .1), (x + a * .6, z + a * .7), (x - a * .4, z + a * .8)], DA, DEN, 2, 255); dg([(x - a * .75, z), (x - a * .6, z - a * .55), (x + a * .45, z - a * .62), (x + a * .8, z)], (244, 244, 254))
for q in TANG: tang(*q)
dg([(25.4, 14.6), (26, 11.6), (28.4, 11.4), (29, 14.8)], (72, 70, 96), VANG, 3, 255)
def kiem(x, z, k, c=(98, 92, 110)): X, Y = P(x, z); d.line([X, Y - 9 * k, X, Y + 7 * k], fill=c, width=2 + (k > 1) * 2); d.line([X - 5 * k, Y - 3 * k, X + 5 * k, Y - 3 * k], fill=(176, 134, 70), width=2 + (k > 1))
for x, z, a in TANG: kiem(x - .5, z - .6, 1.6); kiem(x + a * .5, z - .3, 1.1)
for x, z in ((24, -32), (27.4, -33.8), (31.4, -30), (28, -27)): kiem(x, z, 1.5)
for x, z in ((39.4, -31.4), (41, -31), (16, -21), (40.6, -21.4), (-14, -20), (-24, -23), (-33, -25), (-41, -22), (-10, -23)): kiem(x, z, 1.1)
nho = []; A0 = np.array(chan) > 0; TRANH = [(-30, -5), (0, 0), (0, -12), (40, -6)]
while len(nho) < 34:
    x, z = R.uniform(-40, 41), R.uniform(-3, 26)
    trong_san = m.getpixel(tuple(map(int, P(x, z)))) > 0
    if not A0[int((z - ZN) * 4), int((x - X0) * 4)] and not trong_san and all(math.hypot(x - a, z - b) > 5 for a, b in TRANH) and all(math.hypot(x - a, z - b) > 2.4 for a, b in nho) and all(math.hypot(x - a, z - b) > c + 1 for a, b, c in TANG): nho.append((x, z)); kiem(x, z, 1, (128, 124, 142))
# đèn đá, cờ, cây
DEN_ = [(-6.6, -14.2), (6.6, -14.2), (24.4, -15), (37.6, -14.6), (6.6, -31.2), (-23.4, -6.8)]
for x, z in DEN_: tron(x, z, 8, VANG, DEN)
for x, z in ((-10.4, -13), (10.6, -13), (28.8, -16), (37.4, 1.6)): r(x - 1.1, z - .5, x + 1.1, z + .6, KEM, (196, 150, 70), 3); tron(x, z + 1, 4, GO)
for x, z, a in ((-41, -7.6, 2.6), (-39, 15.6, 2), (-31, 25, 2.2), (30.6, 23.6, 1.8), (13.4, -14.6, 1.1), (-16.6, 24.4, 1.4), (38.4, 21.4, 1.8)): tron(x, z, a * S, (226, 230, 246), (120, 124, 160), 3)
# bóng kiếm vàng
MA = [(-22, 9.6), (-30, 17.4), (-19.6, 23.6), (-9, 14), (-5.4, 24.4), (4, 21), (11.4, 24.4), (16.4, 15.4), (27.6, 7), (29.6, 17.8), (37.4, 13), (20, 23.6), (26, -30.6), (31.6, -33)]
for x, z in MA: tron(x, z, 9, (255, 214, 90), (150, 96, 20), 3)
# lối đi
G = (40, 176, 84)
LOI = [([(43, -6), (30, -6), (14, -5), (2, -7), (0, -15), (0, -27), (2, -29.6)], 'đông lên bậc đá'), ([(2, -29.6), (8, -29.6), (21, -30), (28, -30)], 'cầu treo'), ([(2, -7), (-14, -3), (-27.8, -4.6)], 'vào nhà'), ([(2, -5), (4, 8), (4, 20)], 'nam'), ([(4, 20), (-9, 17), (-17, 17), (-23.6, 16.8), (-25, 9.6), (-29, 4.6), (-28, 0)], 'vòng tây nam'), ([(4, 20), (17, 17), (22, 16.5), (30, 15.4), (36, 14.6), (36.4, 8), (26, 6), (24, 0)], 'vòng đông nam')]
for ps, _ in LOI: net(ps, G, .25)
chu(0, -36.4, 'lên Đỉnh (chưa mở)', 12); chu(38.6, -8.4, 'về Chiến Trường Cổ', 12); chu(-14, -4.4 + 5, 'SÂN ĐÁ: không có quái', 13); chu(4, 13, 'BÃI KIẾM PHÍA NAM', 13, (120, 74, 10)); chu(27.6, -24, 'ĐẢO ĐÁ ĐI LÊN ĐƯỢC', 12, (20, 110, 50)); chu(22, -20.4, 'VỰC SÂU', 12, (40, 50, 110))
for q in ((P(44, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H)): d.rectangle(q, fill=NEN)
d.text((20, H - 48), f'Chấm vàng to: bóng kiếm vàng ({len(MA)} con).  Chấm vàng viền đen: đèn.  Vòng trắng: cây phủ tuyết.', fill=(150, 230, 250), font=F(14))
d.text((20, H - 26), 'Kiếm to trên tảng đá: chặn đường theo tảng đá.  Kiếm nhỏ cắm dưới tuyết: đi xuyên qua.', fill=(150, 230, 250), font=F(14))
DS = [(1, -29.6, -15, 280, 520), (2, 0, -22, 830, 440), (3, 14.6, -29.8, 1060, 250), (4, 24.4, -28.4, 1270, 190), (5, 40, -33, 1785, 150), (6, -8.4, -15.6, 680, 500), (7, 12.8, -12, 1118, 440), (8, 33, -4.4, 1640, 690), (9, 8, 3, 960, 860), (10, 7, 16.6, 990, 1160), (11, -31, 15.6, 170, 1010), (12, 27.2, 13.4, 1450, 1040), (13, -39, -8.6, 60, 690), (14, -34, -22, 250, 330), (15, 17, -15.8, 1390, 690), (16, 32, -31.2, 1560, 310)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
goc = Image.open('gen_ai/ban_do/kim/y_tuong/kiem_trung_chan_chot.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(goc.height * K)), Image.LANCZOS); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a / 3 * K, b / 3 * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1080)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Nhà đá của người trông mộ', '2   Bậc đá, đi lên được tới chiếu nghỉ', '3   Cầu treo dây, đi qua được', '4   Đảo đá cắm kiếm, đi lên được', '5   Các đảo đá nổi khác, chỉ để nhìn', '6   Đèn đá lớn, sáng vàng', '7   Cờ trắng rách, hoa văn vàng', '8   Đường về Chiến Trường Cổ',
       '9   Sân đá lát, chỗ an toàn', '10  Đường xuống bãi kiếm phía nam', '11  Tảng đá phủ tuyết cắm kiếm', '12  Bia đá khắc hoa văn cổ', '13  Tùng phủ tuyết', '14  Vách núi phía bắc', '15  Rào gỗ mép vực', '16  Bóng kiếm vàng đánh nhau']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 480, 730 + (i % 8) * 31), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 996), 'Thêm so với ảnh: bãi kiếm phía nam rộng ra để đánh bóng kiếm và đi lại thoải mái;', fill=(150, 230, 250), font=F(15))
d3.text((X2, 1018), 'đi được lên chiếu nghỉ, qua cầu treo sang một đảo đá nổi.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/kim/kiem_trung_chan_nui/ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát lối đi (người rộng 0,9) ========================
A = np.array(chan) > 0; tu = nd.distance_transform_edt(~A) / 4; I = lambda x, z: (int((z - ZN) * 4), int((x - X0) * 4))
for ps, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25)]; print('lối', t, 'hẹp nhất', min(v))
l, _ = nd.label(tu > .45); goc_ = l[I(0, 0)]; print('đi được', round(float((l == goc_).sum()) / 16), 'đơn vị vuông; quái đứng vướng:', [q for q in MA if l[I(*q)] != goc_ or tu[I(*q)] < .8])
