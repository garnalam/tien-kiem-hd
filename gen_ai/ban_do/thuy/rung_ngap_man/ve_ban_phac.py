"""Bản phác bố cục 3D - Thủy 11, Rừng Ngập Mặn (bạn chọn Bản 1: đúng như ảnh, bãi bùn nới rộng). py -X utf8 gen_ai/ban_do/thuy/rung_ngap_man/ve_ban_phac.py
Vẽ xong tự soát lối đi, chỗ quái đứng, yêu ngư đủ gần chỗ đứng để đánh gần với tới, chỗ nghỉ ngoài tầm bắn, mỗi bãi có mấy lối ra."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(9); G = 'gen_ai/ban_do/thuy/rung_ngap_man/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -46, -40; RX, RZ = 92, 78; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 150
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
di = Image.new('L', (RX * 4, RZ * 4), 0); dd = ImageDraw.Draw(di); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)      # lưới đi được, 4 ô = 1 đơn vị
def dg(ps, c, o=None, w=2, ch=None):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
    if ch is not None: dd.polygon([C(*p) for p in ps], fill=ch)
def tron(x, z, a, c, o=None, w=2, ch=None):
    X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=c, outline=o, width=w)
    if ch is not None: X, Y = C(x, z); dd.ellipse([X - a * 4, Y - a * 4, X + a * 4, Y + a * 4], fill=ch)
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
def chu(x, z, t, s=12, c=(30, 28, 50)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(248, 248, 255), outline=(60, 60, 90))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
SAU, NONG, CO, CO2, BUN, VAN, VAN2, DEN, LA, HONG, LAU, CAM, DA = (38, 112, 150), (112, 196, 208), (138, 178, 84), (164, 200, 104), (142, 112, 84), (196, 150, 96), (120, 82, 48), (40, 52, 40), (74, 150, 74), (240, 130, 176), (92, 104, 84), (104, 130, 214), (206, 206, 200)
def bau(cx, cz, a, b, t=0., le=.05, n=60): return [(cx + math.cos(k) * (a * (1 + le * math.sin(5 * k + cx)) + t), cz + math.sin(k) * (b * (1 + le * math.cos(4 * k + cz)) + t)) for k in [i * 2 * math.pi / n for i in range(n)]]

CAT, DATU = (236, 214, 160), (166, 124, 90)
def muot(ps, n=3):                                                       # cắt góc cho bờ cong
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
# ======================== đất ========================
CHINH = muot([(-6, -44), (6, -44), (7, -34), (14, -32), (40, -33), (41, -21), (34, -18.6), (27, -17.4), (21, -13), (17, -9), (15, -4), (14, 2), (18, 9), (27, 11), (35, 12.4), (38, 18), (33, 24.6), (24, 26), (20, 31), (9, 31.6), (5, 30), (-5, 30), (-10, 27), (-18, 22), (-28, 18), (-29, 12.6), (-21, 9), (-14, 5), (-12, 0), (-14, -5), (-16, -10), (-17, -16), (-21, -20), (-21, -27), (-9, -32), (-7, -36)])
TAY = muot([(-52, -14), (-38, -15), (-28, -12), (-23, -7), (-23, 0), (-27, 6), (-36, 8.4), (-52, 9)]); DONG = muot([(52, -14), (37, -13), (27, -11), (23, -6), (24, 1), (29, 5.6), (38, 7), (52, 7)])
DAT = {'bãi giữa': CHINH, 'bãi tây': TAY, 'bãi đông': DONG}; NG = 1.8
dg([(X0, ZN), (46, ZN), (46, 38), (X0, 38)], SAU)
_m = Image.new('L', (RX * 4, RZ * 4), 0); _dm = ImageDraw.Draw(_m); [_dm.polygon([C(*p) for p in v], fill=255) for v in DAT.values()]
NONG_ = [[(-37, 7), (-27, 4), (-22, 11), (-28, 15)], [(28, 4), (38, 5), (36, 14), (27, 12)]]                                       # hai chỗ cạn lội qua
[_dm.polygon([C(*p) for p in v], fill=255) for v in NONG_]
_n = nd.distance_transform_edt(np.array(_m) == 0) / 4 <= NG; _n[: int(3 * 4)] = np.array(_m)[: int(3 * 4)] > 0
_a = np.array(pl); _b = np.kron(_n, np.ones((3, 3), bool)); _a[OY:OY + RZ * S, OX:OX + RX * S][_b] = NONG; pl.paste(Image.fromarray(_a)); di.paste(255, (0, 0), Image.fromarray((_n * 255).astype(np.uint8)))
for v in DAT.values(): dg(v, BUN, (96, 74, 56), 4)
net([(0, -40), (0.6, -30), (-1, -20), (1, -10), (0, 0), (0.6, 12), (0, 30)], DATU, 5.4); net([(0, -8), (-14, -8)], DATU, 3); net([(0, -7), (15, -7)], DATU, 3); net([(1, -22), (14, -24), (26, -24)], DATU, 3.4)
dg([(-6, -40), (6, -40), (6.4, -35.6), (3, -34), (-3, -34.4), (-6.4, -35.6)], CAT)                                                      # cát trắng dẫn ra Bãi San Hô
for x, z, a in ((-6, 9, 1.7), (7, 6, 1.4), (5, -9, 1.3), (20, 26 - 5, 1.6), (-35, 1, 1.8), (36, -7, 1.3), (-15, 17, 1.2)): tron(x, z, a, (150, 172, 190), (110, 90, 74), 2)
tron(8.6, 17.6, 2.6, NONG, (96, 74, 56), 3)                              # vũng nước giữa bãi
def cau(a, b, w):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); dg([(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])], VAN, VAN2, 3, 255)
    for i in range(1, int(L)): p = (a[0] + u[0] * i, a[1] + u[1] * i); d.line([P(p[0] + n[0], p[1] + n[1]), P(p[0] - n[0], p[1] - n[1])], fill=(164, 118, 72), width=1)

def cau_da(z0, z1, w):
    dg([(-w / 2, z0), (w / 2, z0), (w / 2, z1), (-w / 2, z1)], DA, (120, 120, 126), 3, 255)
    for i in range(int(z0) + 1, int(z1), 2): d.line([P(-w / 2, i), P(w / 2, i)], fill=(150, 150, 150), width=1)
    for e in (-1, 1): net([(e * w / 2, z0), (e * w / 2, z1)], (236, 236, 230), .6); dd.rectangle([*C(e * w / 2 - .2, z0), *C(e * w / 2 + .2, z1)], fill=0)
cau_da(28.6, 38, 7)
CAU = [((-12.6, -8), (-25, -8), 4.2), ((14, -7), (25.6, -7), 4.2), ((37, -20), (37, -11.6), 3.6), ((-19, -23), (-27, -23), 3.2)]
for q in CAU: cau(*q)
# nhà sàn góc tây bắc: sàn đi được, là chỗ nghỉ
dg([(-38, -31), (-26, -31), (-26, -20), (-38, -20)], VAN, VAN2, 4, 255); dg([(-37, -30.4), (-29, -30.4), (-29, -24.6), (-37, -24.6)], (52, 72, 120), (30, 40, 76), 3, 0)
for e, f_ in (((-38, -31), (-26, -31)), ((-38, -31), (-38, -20)), ((-38, -20), (-26, -20)), ((-26, -31), (-26, -24.8)), ((-26, -21.2), (-26, -20))): dd.line([C(*e), C(*f_)], fill=0, width=2)
# trại buôn lậu
dg([(23, -31.4), (33, -31.4), (33, -26.4), (23, -26.4)], (150, 150, 146), (90, 90, 90), 3, 0); [dg([(x, z), (x + 1.8, z), (x + 1.8, z + 1.6), (x, z + 1.6)], VAN, VAN2, 2, 0) for x, z in ((20, -29), (20.6, -26.8), (35, -28.4), (36.6, -26.6))]
for x, z in ((29.5, -16.4), (33.6, -16.9)): dg([(x - 1, z - 2.4), (x, z - 3.6), (x + 1, z - 2.4), (x + 1, z + 2), (x, z + 3), (x - 1, z + 2)], (150, 104, 62), VAN2, 2, 0)
# ======================== đước ========================
DUOC = [(-9.6, -12.4, 1.9, 4.2), (13, -17.4, 1.9, 4.2), (-18.4, 14.4, 1.4, 3), (15.6, 15.6, 1.9, 4.2), (-41, -9, 1.8, 4), (-42.4, 3.4, 1.8, 4), (42, -9, 1.8, 4), (42.6, 3, 1.8, 4), (-14, -28.6, 1.8, 4), (15, -31, 1.6, 3.8), (31, 21, 1.3, 2.8), (10.6, 29.4, 1.2, 2.6), (-30, -13, 1.2, 2.6), (29, -10, 1.2, 2.6)]
NUOC_ = [(-42, -34, 4.4), (-22, -36, 4.2), (-12.6, -37, 3.6), (12.6, -37.4, 3.6), (22, -37, 4.2), (32, -37, 4.4), (42, -36, 4.4), (-43, 32, 4.8), (-32, 35.4, 3), (43, 33, 4.8), (43.6, 14, 3.2), (-43.6, 16.6, 3.4), (-24, 35, 2.6)]
def duoc(x, z, g, a):
    for k in range(9): t = k * .7; d.line([P(x, z), P(x + math.cos(t) * g * 1.5, z + math.sin(t) * g * 1.5)], fill=(110, 74, 54), width=4)
    X, Y = P(x, z); o_ = Image.new('RGBA', pl.size, (0, 0, 0, 0)); ImageDraw.Draw(o_).ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=(120, 180, 60, 110), outline=(40, 80, 34, 255), width=2); pl.paste(o_, (0, 0), o_); tron(x, z, g * .45, (92, 60, 44), DEN, 2)
for x, z, g, a in DUOC: duoc(x, z, g, a); X, Y = C(x, z); dd.ellipse([X - g * 4, Y - g * 4, X + g * 4, Y + g * 4], fill=0)
for x, z, a in NUOC_: duoc(x, z, a * .42, a)
for x, z in ((-7.4, -34), (7.4, -34), (-5.4, 27.4), (5.4, 27.4), (-24.4, -11), (25, -10)): tron(x, z, .4, VAN2, DEN); dg([(x + .3, z - .3), (x + 1.7, z - .3), (x + 1.7, z + 1.5), (x + 1, z + 1.1), (x + .3, z + 1.5)], (244, 246, 255), (70, 100, 180), 2); X, Y = C(x, z); dd.ellipse([X - 2, Y - 2, X + 2, Y + 2], fill=0)
for i in range(120):
    x, z = R.uniform(-45, 45), R.uniform(-34, 30); r_, c_ = int((z - ZN) * 4), int((x - X0) * 4)
    if np.array(_m)[r_, c_] and abs(x) > 4: [d.line([P(x + e * .3, z), P(x + e * .6, z - .9)], fill=(170, 204, 70), width=2) for e in (-1, 0, 1)]
# ======================== quái ========================
_x, _i = nd.distance_transform_edt(np.array(di) == 0, return_indices=True)
def sat(x, z):      # yêu ngư: kéo sát mép nước nông, cách chỗ người đứng 1,4
    r_, c_ = int((z - ZN) * 4), int((x - X0) * 4); L = _x[r_, c_] / 4; bx, bz = _i[1][r_, c_] / 4 + X0, _i[0][r_, c_] / 4 + ZN; k = 1.4 / max(L, .01); return round(float(bx + (x - bx) * k), 1), round(float(bz + (z - bz) * k), 1)
CA = [sat(*q) for q in ((-18.4, -2), (19, 3), (-33, 14.6), (30, 30), (-16, 27.6), (44, -18))]
MA = {'S': [(-15.2, 7.6), (-29, 1), (-35, -9.6), (18.6, 11), (30.4, 0), (36, 3.4), (26, 16.4), (-24, 17.4)], 'C': [(-8, 14), (-12, 21.6), (8, 24), (22, 23.4), (-31.4, 6.8), (-37.4, 5), (37.6, -3), (33.4, 15)], 'B': [(24, -23.4), (29, -21.6), (33.6, -24), (17.6, -23), (9.6, -26), (-6, -22), (9, -12.6)], 'N': [(28, -24.8), (37.6, -22.4), (13.6, -27.6), (-12, -21), (8.6, -2.6)], 'Y': CA}
MAU = {'S': ((150, 190, 100), (50, 70, 24)), 'C': ((240, 140, 90), (130, 50, 20)), 'B': ((236, 214, 120), (120, 90, 10)), 'N': ((250, 110, 100), (130, 16, 16)), 'Y': ((190, 130, 236), (70, 26, 110))}; XA_ = {'Y': ((200, 150, 250), 8.), 'N': ((250, 130, 120), 8.5)}
for k, (c_, a) in XA_.items():
    for x, z in MA[k]: X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], outline=c_, width=1)
for k, v in MA.items():
    for x, z in v: tron(x, z, 1, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
LOI = [([(0, -39), (.6, -30), (-1, -20), (1, -10), (0, 0), (.6, 12), (0, 27), (0, 37)], 'đường giữa bắc nam'), ([(0, -8), (-12.6, -8), (-25, -8), (-33, -4)], 'cầu tây'), ([(0, -7), (14, -7), (25.6, -7), (33, -4)], 'cầu đông'), ([(1, -22), (14, -23), (26, -22.6), (37, -22), (37, -11), (35, -4)], 'vào trại, ra bãi đông'),
       ([(-33, -4), (-32, 6), (-26, 11.4), (-20, 10.8), (-12, 10), (0, 12)], 'bãi tây lội về bãi giữa'), ([(35, -4), (33, 5), (31.6, 12), (24, 19), (12, 23), (0, 23)], 'bãi đông lội về bãi giữa'), ([(-1, -20), (-10, -22.4), (-19, -23), (-27.4, -22.6), (-34, -22.4)], 'ra nhà sàn')]
for ps, _ in LOI: net(ps, (20, 70, 200), .25)
chu(0, -39.6, 'về Bãi San Hô (mở được)'); chu(0, 34.6, 'sang Cầu Cổng Đông\n(chưa mở)'); chu(0, 3, 'BÃI GIỮA', 12, (120, 74, 10)); chu(-37, -3.4, 'BÃI TÂY', 12, (120, 74, 10)); chu(39.6, -.6, 'BÃI ĐÔNG', 12, (120, 74, 10)); chu(28, -33.6, 'TRẠI BUÔN LẬU', 12, (150, 30, 20)); chu(-32, -19.4, 'NHÀ SÀN, chỗ nghỉ', 12, (20, 110, 50)); chu(-26.6, 9.4, 'lội qua', 11); chu(32, 8.4, 'lội qua', 11)
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 38)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – RỪNG NGẬP MẶN (nhìn từ trên, 92 × 78 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Bùn, cầu, sàn gỗ: đi được.  Xanh nhạt: nước nông, lội được.  Xanh đậm: nước sâu, không qua.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
n = {k: len(v) for k, v in MA.items()}
d.text((20, H - 68), f'QUÁI ({sum(n.values())} con), đánh gần:  S xanh rêu = cá sấu ({n["S"]}).  C cam = cua lớn ({n["C"]}).  B vàng = kẻ buôn lậu cầm đao ({n["B"]}).', fill=(150, 230, 250), font=F(14))
d.text((20, H - 46), f'Đánh xa:  N đỏ = kẻ buôn lậu bắn nỏ ({n["N"]}).  Y tím = yêu ngư ({n["Y"]}). Vòng mảnh cùng màu là tầm bắn, tầm phun.', fill=(150, 230, 250), font=F(14))
d.text((20, H - 24), 'Nhà sàn nằm ngoài tầm bắn nên nghỉ được. Hai lối ra cổng không đặt quái.', fill=(150, 230, 250), font=F(14))
DS = [(1, -2.6, -4, 205, 160), (2, -30, -28, 65, 48), (3, 27, -29, 340, 48), (4, 31.4, -15, 352, 76), (5, -38, -12, 50, 118), (6, 33, -9.4, 345, 152), (7, -19, -8, 124, 112), (8, 20, -7, 292, 118), (9, -2, 32, 203, 248), (10, 2.6, -37.6, 223, 30), (11, 8.6, 17.6, 245, 194), (12, 15.6, 13, 278, 180), (13, 37, -16, 385, 92), (14, -27, 13, 78, 176), (15, 32, 11, 372, 178)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open(G + 'ban_1.png').convert('RGB'); K = 948 / 421; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Bãi bùn giữa, rộng nhất', '2   Nhà sàn: chỗ nghỉ', '3   Trại buôn lậu: lều bạt, hòm hàng', '4   Hai thuyền giấu dưới tán', '5   Bãi tây', '6   Bãi đông', '7   Cầu ván sang bãi tây', '8   Cầu ván sang bãi đông', '9   Cầu đá sang Cầu Cổng Đông', '10  Lối cát ra Bãi San Hô', '11  Vũng nước nông', '12  Cây đước (vòng xanh là tán)', '13  THÊM: cầu từ trại sang bãi đông', '14  THÊM: chỗ cạn lội sang bãi tây', '15  THÊM: chỗ cạn lội sang bãi đông']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 460, 740 + (i % 8) * 32), t, fill=(250, 214, 120) if 'THÊM' in t else (225, 225, 235), font=F(18))
d3.text((X2, 1016), 'Số 13, 14, 15 không có trong ảnh: thêm vào để đi vòng được, không phải quay lại đường cũ.', fill=(150, 230, 250), font=F(15))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát (người rộng 0,9) ========================
A = np.array(di) > 0; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; xa = nd.distance_transform_edt(~A) / 4; I = lambda x, z: (min(RZ * 4 - 1, int((z - ZN) * 4)), min(RX * 4 - 1, int((x - X0) * 4)))
for ps, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25) if -38 < p[1] < 36]; print('lối', t, 'hẹp nhất', min(v))
l, _ = nd.label(tu > .45); g = l[I(0, 0)]; CAN = [q for k in 'SCBN' for q in MA[k]]; CONG = [(0, -39), (0, 37)]; T = CAN + CA; NGHI = [(-34, -22.4), (-28, -22.6)]
print('đi được', round(float((l == g).sum()) / 16), 'đơn vị vuông; quái trên bờ đứng vướng:', [q for q in CAN if l[I(*q)] != g or tu[I(*q)] < .8])
print('yêu ngư cách chỗ người đứng được:', [(q, round(float(xa[I(*q)]), 1)) for q in CA]); print('chỗ nghỉ: quái gần nhất', [round(min(math.dist(q, p) for q in T), 1) for p in NGHI], 'bắn xa gần nhất', [round(min(math.dist(q, p) for q in CA + MA['N']), 1) for p in NGHI])
print('gần cổng nhất', round(min(math.dist(q, c) for q in T for c in CONG), 1), '; hai con sát nhau nhất', sorted((round(math.dist(a, b), 1), a, b) for i, a in enumerate(T) for b in T[i + 1:])[0])
