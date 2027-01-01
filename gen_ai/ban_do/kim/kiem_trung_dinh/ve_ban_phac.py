"""Bản phác bố cục 3D - Kim 14, Kiếm Trủng: Đảo Đá Cao Nhất (người dùng chốt Bản 3 ngày 31/12/2026: y_tuong/kiem_trung_dinh_chot.png). py -X utf8 gen_ai/ban_do/kim/kiem_trung_dinh/ve_ban_phac.py
Vẽ xong tự soát: lối đi có thông không, cầu có đủ rộng không, quái có đứng gọn trên đảo không."""
import numpy as np
from scipy import ndimage as nd
s = open('gen_ai/ban_do/hoa/con_cat_hat/ve_ban_phac.py', encoding='utf8').read()      # mượn các hàm vẽ (bau, tron, da, net, chu, so)
exec(s[s.index('from PIL'):s.index('CAT, SANG')].replace('X0, ZN = -54, -43; RX, RZ = 108, 86', 'X0, ZN = -48, -33; RX, RZ = 96, 76').replace('S, OX, OY = 10', 'S, OX, OY = 12'))
VUC, MAY, TUYET, DA_, LAT, LAT2, VACH, DEN, VANG, MAU = (52, 60, 116), (112, 118, 182), (214, 220, 246), (74, 74, 108), (104, 110, 146), (124, 130, 166), (58, 58, 88), (24, 24, 44), (255, 206, 96), (132, 14, 30)
d.rectangle([*P(-48, -33), *P(48, 43)], fill=VUC)
for i in range(70): x, z = R.uniform(-48, 48), R.uniform(-33, 43); bau(x, z, R.uniform(2, 6), R.uniform(.8, 2), tuple(int(VUC[k] + (MAY[k] - VUC[k]) * R.uniform(.2, .6)) for k in range(3)))
K4 = 4; chan = Image.new('L', (RX * K4, RZ * K4), 255); dc_ = ImageDraw.Draw(chan); C = lambda x, z: ((x - X0) * K4, (z - ZN) * K4)      # 0 = đi được
def mep(cx, cz, a, b, seed, k=.05, n=48): g = random.Random(seed); f = [g.uniform(0, 6.28) for _ in range(3)]; return [(cx + a * math.cos(t) * r_, cz + b * math.sin(t) * r_) for t in [i / n * 2 * math.pi for i in range(n)] for r_ in [1 + k * (math.sin(3 * t + f[0]) + .6 * math.sin(5 * t + f[1]) + .4 * math.sin(9 * t + f[2]))]]
def dao(ps, day=2.6, di=True, m=TUYET):                                                     # đảo đá: vách thò xuống phía nam, mặt tuyết
    da([(x, z + day) for x, z in ps], VACH); da(ps, DA_); cx, cz = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps); t = [(cx + (x - cx) * .97, cz + (z - cz) * .97) for x, z in ps]; da(t, m); net(ps + ps[:1], DEN, 2); di and dc_.polygon([C(cx + (x - cx) * .96, cz + (z - cz) * .96) for x, z in ps], fill=0)
def cam(x, z, a, b=None): dc_.ellipse([*C(x - a, z - (b or a)), *C(x + a, z + (b or a))], fill=255)
def hcn(x0, z0, x1, z1, c, o=DEN, w=2, ch=None): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w); ch is not None and dc_.rectangle([*C(x0, z0), *C(x1, z1)], fill=ch)
# ======================== đá nổi xa, đảo ========================
for i, (x, z, a) in enumerate(((-45, -5, 1.8), (-42, 1, 2.2), (45, -2, 2.4), (43, 32, 1.6), (-44, 33, 2), (-22, -30, 1.8), (24, -30.6, 1.6), (0, -30, 1.4), (46, -31, 1.4), (-30, 29, 1.4))): dao(mep(x, z, a, a * .7, i, .1, 14), 1.4, False, (176, 184, 220))
LON = [p for p in mep(0, 0, 26, 19.6, 4, .022)]; DAO = {'TB': (-35.4, -19.4, 8.8, 6.8), 'DB': (35.4, -19.4, 8.8, 6.8), 'TN': (-35.4, 14.6, 8.8, 6.8), 'DN': (35.4, 14.6, 8.8, 6.8)}
dao([(-13, 30), (-9, 26.6), (9, 26.6), (13, 30), (13.6, 36), (10, 40.6), (-10, 40.6), (-13.6, 36)], 2.6)                       # chiếu dưới chân bậc
dao(LON, 4.4)
for i, (k, (x, z, a, b)) in enumerate(DAO.items()): dao(mep(x, z, a, b, 30 + i, .03), 3)
# ======================== cầu ========================
CAU = {'TB': ((-29.6, -15.2), (-19.2, -9.9)), 'DB': ((29.6, -15.2), (19.2, -9.9)), 'TN': ((-29.6, 11.8), (-20.6, 8.2)), 'DN': ((29.6, 11.8), (20.6, 8.2))}
for a, b in CAU.values():
    net([a, b], DEN, 45); net([a, b], (150, 152, 178), 38); dc_.line([C(*a), C(*b)], fill=0, width=round(3.0 * K4)); L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    for i in range(1, int(L)): x, z = a[0] + u[0] * i, a[1] + u[1] * i; net([(x - u[1] * 1.5, z + u[0] * 1.5), (x + u[1] * 1.5, z - u[0] * 1.5)], (92, 94, 126), 2)
# ======================== nền lát, vòng khắc, rãnh máu ========================
da(mep(0, .4, 22.4, 16.6, 8, .02), LAT); da([(-4.2, 14), (4.2, 14), (4.2, 20), (-4.2, 20)], LAT); hcn(-4, 27, 4, 40.4, LAT, LAT)
for r_ in (7.6, 10.4, 13.2, 16): bau(0, 0, r_, r_ * .82, None, (88, 92, 128), 1)
bau(0, 0, 17.4, 14, None, LAT2, 6); bau(0, 0, 17.4, 14, None, (70, 72, 104), 1)
for t in (180, 0, 218, 322, 142, 38):
    c, q = math.cos(math.radians(t)), math.sin(math.radians(t)); net([(c * 5, q * 4.2), (c * 17.4, q * 14)], LAT2, 14); net([(c * 5, q * 4.2), (c * 11, q * 8.7), (c * 18.4, q * 14.8)], MAU, 7); bau(c * 18, q * 14.4, 1.2, .8, MAU)
for k, (x, z, a, b) in DAO.items(): bau(x, z, 4.6, 3.6, LAT, LAT2, 4)
# ======================== bậc đá nam: sân trên cao 6, chiếu dưới 0 ========================
hcn(-4.4, 17.4, 4.4, 28.4, (150, 152, 180), DEN, 3, 0); [net([(-3.8, 18.2 + i * .8), (3.8, 18.2 + i * .8)], (90, 92, 122), 3) for i in range(13)]
for e in (-1, 1): hcn(min(e * 4.4, e * 5.2), 17.4, max(e * 4.4, e * 5.2), 28.4, (178, 182, 206), DEN, 2, 255)
# ======================== trụ trấn ========================
for r_, c in ((5.4, (128, 126, 150)), (4.6, (160, 150, 150)), (3.8, (190, 168, 130))): bau(0, 0, r_, r_ * .84, c, DEN, 2)
bau(0, 0, 3, 2.4, (150, 146, 160), DEN, 3); bau(0, 0, 2.1, 1.6, MAU); net([(0, -2.4), (0, 1.4)], VANG, 9); net([(-1.1, -1.4), (1.1, -1.4)], VANG, 6); cam(0, 0, 5.4, 4.6)
# ======================== tường đổ, hai lầu, cờ ========================
for e in (-1, 1):
    ps = [(e * 5, -17.4), (e * 8, -18.6), (e * 16.4, -18.6), (e * 18.4, -15.4)]; net(ps, DEN, 34); net(ps, (90, 90, 122), 28); dc_.line([C(*p) for p in ps], fill=255, width=round(2.8 * K4))
    a, b = sorted((e * 8.4, e * 14.8)); hcn(a, -21.4, b, -16.6, (196, 202, 232), VANG, 4, 255); net([(a + .6, -19), (b - .6, -19)], VANG, 3); a, b = sorted((e * 15.4, e * 18.6)); hcn(a, -20, b, -16.8, (196, 202, 232), VANG, 3, 255)
    hcn(e * 13.4 - .7, -16.4, e * 13.4 + .7, -14.6, (30, 28, 44), VANG, 3)
net([(-5, -17.2), (-2.4, -16.6), (0, -16.4), (2.4, -16.6), (5, -17.2)], DEN, 4); dc_.rectangle([*C(-5, -21), *C(5, -16.6)], fill=255); [tron(x, z, 4, (190, 194, 220), DEN) for x, z in ((-2.4, -16.6), (2.4, -16.6))]
# ======================== kiếm khổng lồ, kiếm nhỏ, đèn, cây ========================
def kiem(x, z, k, c): X, Y = P(x, z); d.line([X, Y - 11 * k, X, Y + 9 * k], fill=DEN, width=int(4 * k) + 3); d.line([X, Y - 11 * k, X, Y + 9 * k], fill=c, width=int(4 * k)); d.line([X - 6 * k, Y - 4 * k, X + 6 * k, Y - 4 * k], fill=(196, 150, 70), width=int(3 * k))
TO = [(-10.6, -13.2), (10.6, -13.2), (-19.6, -3.4), (19.6, -3.4), (-17, 9.4), (17, 9.4), (-6.6, 14.4), (6.6, 14.4)]
for x, z in TO: kiem(x, z, 1.6, (232, 208, 150)); cam(x, z, .8)
for i in range(26):
    t = i / 26 * 2 * math.pi + .1; x, z = 24 * math.cos(t), 17.9 * math.sin(t)
    if abs(x) > 6.4 and z > -15 and min(math.dist((x, z), q) for ab in CAU.values() for q in ab) > 4.4: kiem(x, z, .8, (150, 150, 176)); cam(x, z, .4)
for k, (x, z, a, b) in DAO.items(): [kiem(x + a * .8 * math.cos(t), z + b * .78 * math.sin(t), .8, (150, 150, 176)) for t in [i / 9 * 2 * math.pi + .3 for i in range(9)] if math.dist((x + a * .8 * math.cos(t), z + b * .78 * math.sin(t)), CAU[k][0]) > 3.6]
[kiem(x, z, .9, (150, 150, 176)) for x, z in ((-11, 36.6), (11.2, 35), (-7.6, 39), (8, 38.8))]
LUA = [(-6.4, 17.6), (6.4, 17.6), (-6.4, 29), (6.4, 29), (-8, -14.6), (8, -14.6), (-22.6, -7.6), (22.6, -7.6), (-41.2, 17.4), (-30.6, 18), (-31, -22.4), (41.2, 17.4)]
for x, z in LUA: tron(x, z, 9, VANG, DEN, 3); cam(x, z, .6)
def cay(x, z, a=1.4, c=(228, 234, 252), o=(96, 104, 150)): bau(x, z, a, a * .84, c, o, 3); cam(x, z, .5)
for q in ((-17.6, -12.4), (17.6, -12.4), (18.6, 13), (-41, -22.6), (-10.6, 31.4), (40, -23.4)): cay(*q)
for q in ((-6.4, -15.4), (6.4, -15.4), (-10.4, 16), (10.4, 32.4), (-42, 12), (-20.6, -13)): cay(*q, 1.1, (150, 34, 54), (70, 14, 30))
hcn(38, 9, 41, 11.4, (196, 202, 232), VANG, 3, 255)
for ps in ([(-23, 7.4 + 4), (-17, 15.4), (-8, 18.6)], [(23, 7.4 + 4), (17, 15.4), (8, 18.6)]): net(ps, DEN, 2); [tron(*q, 4, (190, 194, 220), DEN) for q in ps]
# ======================== quái ========================
THAY, BONG, TRUM = (250, 120, 20), (255, 214, 90), (170, 20, 40)
QUAI = {k: [(x, z)] + [(x + u, z + v) for u, v in ((-4.4, -1.4), (1.4, -3.6), (e * 3.4, 2.8))] for k, (x, z, a, b) in DAO.items() for e in ((1 if x < 0 else -1),)}
for k, ds in QUAI.items(): [tron(x, z, 14 if i == 0 else 8, THAY if i == 0 else BONG, (110, 50, 10), 3) for i, (x, z) in enumerate(ds)]
tron(0, -9, 18, TRUM, VANG, 4)
# ======================== lối đi ========================
XL, XD = (40, 210, 96), (90, 200, 255)
CHINH = [(0, 40), (0, 17), (0, 11.6)]; VONG = [(10.8 * math.cos(t), 8.9 * math.sin(t) + (1.2 if math.sin(t) > .9 else 0)) for t in [i / 40 * 2 * math.pi for i in range(41)]]
net(CHINH, XL, 4); net(VONG, XL, 4); RE = {'TB': [(-8.6, -6.4), (-17, -8.8), CAU['TB'][1], CAU['TB'][0], (-33.6, -17.4)], 'DB': [(8.6, -6.4), (17, -8.8), CAU['DB'][1], CAU['DB'][0], (33.6, -17.4)], 'TN': [(-9.6, 5), (-19.6, 6.6), CAU['TN'][1], CAU['TN'][0], (-33.4, 13)], 'DN': [(9.6, 5), (19.6, 6.6), CAU['DN'][1], CAU['DN'][0], (33.4, 13)]}
for L in RE.values():
    for a, b in zip(L, L[1:]):
        n = max(2, int(math.dist(a, b) / .9))
        for i in range(0, n, 2): net([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)], XD, 4)
for q in ((-1.8, 6), (8.4, 34.8)): tron(*q, 9, (110, 225, 255), (10, 50, 110), 3)
# ======================== chữ ========================
for k, t in (('TB', 'THẦY KIẾM GÃY MŨI'), ('DB', 'THẦY KIẾM MẢNH'), ('TN', 'THẦY SONG KIẾM\n(mất một thanh)'), ('DN', 'THẦY KIẾM LỤA XANH')): x, z, a, b = DAO[k]; chu(x, z + b - .9, t, 12, (130, 60, 0))
chu(0, -12.8, 'TRÙM: cái bóng trên đảo cao nhất', 12, TRUM); chu(5.6, 3.6, 'TRỤ TRẤN', 13); chu(-15, 1.4, 'sân đấu vòng quanh', 12)
chu(-8, 6.4, 'Cố Thanh Loan', 12); chu(9, 36.2, 'Thẩm Tùng', 12); chu(0, 40.9, 'xuống Kiếm Trủng: Chân Núi', 12); chu(-20, 22.6, 'biển mây, không đi được', 12, (40, 50, 110)); chu(0, 30.8, 'chỗ nghỉ, không quái', 12, (20, 110, 50))
for q in ((P(48, 0)[0] + 1, 0, W, H), (0, P(0, 43)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – KIẾM TRỦNG: ĐẢO ĐÁ CAO NHẤT (nhìn từ trên, 96 × 76 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Nét xanh lá: lên bậc, vào sân, đi vòng quanh trụ.  Nét đứt xanh dương: qua bốn cầu đá sang bốn đảo.  Nét đỏ: máu quỷ trong rãnh.', fill=(205, 205, 200), font=F(14))
d.text((20, H - 19), 'Đỏ to: trùm.  Cam to: bốn người thầy cũ.  Vàng nhỏ: bóng kiếm hóa điên (3 con mỗi đảo).  Xanh nhạt: người.  Chấm vàng viền đen: đèn đá.', fill=(150, 230, 250), font=F(14))
DS = [(1, 2.4, 38.6, 196, 279), (2, 2.4, 23, 210, 254), (3, -8.4, 18.6, 174, 226), (4, 3.4, -2, 226, 100), (5, 14.8, 3.4, 268, 156), (6, 8.8, -11, 291, 176), (7, -21.6, -2, 97, 118), (8, -11.6, -22.4, 149, 14), (9, 11.4, -14.6, 285, 42), (10, 0, -18.4, 210, 61), (11, -25, -14.8, 84, 70), (12, -42.4, -17, 20, 40), (13, 42.4, -17, 390, 32), (14, -43, 16.8, 20, 214), (15, 42.8, 15, 400, 214), (16, -44, -1.4, 43, 150), (17, 20.6, 14.4, 309, 196)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421; ch = Image.open('gen_ai/ban_do/kim/y_tuong/kiem_trung_dinh_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, min(a * K, 934), min(b * K, 620))
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1064)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 3 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối nam, xuống Chân Núi', '2  Bậc đá lớn', '3  Đèn đá hai bên bậc', '4  Trụ trấn: vành đá, kiếm vàng', '5  Sân tròn lát đá, vòng khắc', '6  Sáu rãnh máu quỷ', '7  Tám thanh kiếm khổng lồ', '8  Lầu đá mái tuyết viền vàng', '9  Cờ đen hoa văn vàng', '10 Tường đổ, xích chắn mép vực', '11 Cầu đá', '12 Đảo tây bắc', '13 Đảo đông bắc', '14 Đảo tây nam', '15 Đảo đông nam, miếu nhỏ', '16 Đá nổi xa, chỉ để nhìn', '17 Tùng tuyết, kiếm cắm mép đảo']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 480, 726 + (i % 9) * 27), t, fill=(225, 225, 235), font=F(18))
for i, t in enumerate(('Đổi so với ảnh chốt: bốn đảo nhỏ rộng hơn để có chỗ đánh, cầu rộng 3 đơn vị;', 'thêm chiếu nghỉ dưới chân bậc làm chỗ an toàn; mỗi đảo là một người thầy cũ theo truyện Thẩm Dạ;', 'Cố Thanh Loan ngồi dưới trụ giữ lá chắn, Thẩm Tùng (cha Thẩm Dạ) đứng ở chiếu nghỉ.')): d3.text((X2, 982 + i * 22), t, fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/kim/kiem_trung_dinh/ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát ========================
A = np.array(chan) > 0; tu = nd.distance_transform_edt(~A) / K4; I = lambda x, z: (int((z - ZN) * K4), int((x - X0) * K4)); l, _ = nd.label(tu > .45); g0 = l[I(0, 36)]
for t, ps in {'chính': CHINH, 'vòng quanh trụ': VONG, **RE}.items(): v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 20)]; print('lối', t, 'hẹp nhất', min(v))
print('đi được', round(float((l == g0).sum()) / K4 ** 2), 'đơn vị vuông; quái vướng:', [(k, q) for k, ds in QUAI.items() for q in ds if l[I(*q)] != g0 or tu[I(*q)] < .8], '; trùm thoáng', round(float(tu[I(0, -9)]), 1))
