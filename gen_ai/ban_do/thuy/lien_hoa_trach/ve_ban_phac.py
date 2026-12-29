"""Bản phác bố cục 3D - Thủy 09, Liên Hoa Trạch (bạn chọn Bản 2: vòng đảo quanh hồ sen). py -X utf8 gen_ai/ban_do/thuy/lien_hoa_trach/ve_ban_phac.py
Vẽ xong tự soát lối đi, chỗ quái đứng, yêu ngư có ở đủ gần bờ để người đánh gần với tới không, đình có nằm ngoài tầm phun nước không."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(9); G = 'gen_ai/ban_do/thuy/lien_hoa_trach/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -46, -37; RX, RZ = 92, 72; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 150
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
# ======================== đất ========================
dg([(X0, ZN), (46, ZN), (46, 35), (X0, 35)], SAU)
DAO = {'bắc': (0, -21, 17, 7.6), 'nam': (0, 20.6, 18, 8), 'tây': (-26, -.6, 10.6, 13), 'đông': (26, -.6, 10.6, 13)}
BAI = {'bùn tây nam': (-34, 24.4, 8, 5.6), 'bùn đông nam': (34, 24.4, 8, 5.6)}; TAM = (0, -.6, 5.4, 5.2); NG = 2.4
for v in list(DAO.values()) + list(BAI.values()): dg(bau(*v, t=NG), NONG, None, 1, 255)      # thềm nước nông lội được
for q in ([(-31, 11), (-24, 12), (-28, 20), (-36, 20)], [(31, 11), (24, 12), (28, 20), (36, 20)], [(-28, 21), (-15, 18.8), (-15, 24), (-28, 26)], [(28, 21), (15, 18.8), (15, 24), (28, 26)]): dg(q, NONG, None, 1, 255)
for v in BAI.values(): dg(bau(*v, le=.08), BUN, (96, 74, 56), 3)
for v in DAO.values(): dg(bau(*v), CO, (150, 108, 66), 4); dg(bau(v[0], v[1], v[2] * .62, v[3] * .6, le=.08), CO2)
dg(bau(*TAM), CO, (150, 108, 66), 4, 255)
# bãi bùn phong cảnh ở mép bắc, không đi tới
for x in (-1, 1): dg([(x * 46, -29), (x * 40, -28), (x * 36, -22), (x * 40, -18), (x * 46, -17)], BUN, (96, 74, 56), 3)
# ======================== cầu ván ========================
def cau(a, b, w):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); dg([(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])], VAN, VAN2, 3, 255)
    for i in range(1, int(L)): p = (a[0] + u[0] * i, a[1] + u[1] * i); d.line([P(p[0] + n[0], p[1] + n[1]), P(p[0] - n[0], p[1] - n[1])], fill=(164, 118, 72), width=1)
CAU = [((-12.4, -17.6), (-20.6, -10), 4), ((12.4, -17.6), (20.6, -10), 4), ((-20.6, 9), (-12.8, 16.6), 4), ((20.6, 9), (12.8, 16.6), 4), ((0, 14), (0, 3.6), 3.4), ((-46, -.6), (-35, -.6), 5.4), ((46, -.6), (35, -.6), 5.4)]
for q in CAU: cau(*q)
# ======================== đồ ========================
def la(x, z, a): tron(x, z, a, LA, (40, 100, 52), 2); X, Y = P(x, z); d.line([X, Y, X + a * S * .8, Y - a * S * .5], fill=(40, 100, 52), width=2)
def sen(x, z): tron(x, z, .75, HONG, (190, 70, 120), 2); tron(x, z, .25, (255, 226, 120))
CX, CZ = 0, -.6
def nuoc_trong(x, z, a): X, Y = C(x, z); s = np.array(di)[max(0, int(Y - a * 4)):int(Y + a * 4) + 1, max(0, int(X - a * 4)):int(X + a * 4) + 1]; return s.size > 0 and s.max() == 0
CA = [(-9.8, -9.6), (9.8, -9.6), (-9.8, 7.6), (9.8, 7.6), (-22.4, -18.4), (22.4, -18.4), (-21, 28.6), (21, 28.6)]      # yêu ngư
_x, _i = nd.distance_transform_edt(np.array(di) == 0, return_indices=True)
def sat(x, z):      # kéo sát mép nước nông, cách chỗ người đứng 1,4
    r_, c_ = int((z - ZN) * 4), int((x - X0) * 4); L = _x[r_, c_] / 4; bx, bz = _i[1][r_, c_] / 4 + X0, _i[0][r_, c_] / 4 + ZN; k = 1.4 / L; return round(bx + (x - bx) * k, 1), round(bz + (z - bz) * k, 1)
CA = [sat(*q) for q in CA]
la_ = []
for i in range(2600):
    x, z, a = R.uniform(-44, 44), R.uniform(-29, 33), R.uniform(.8, 1.7)
    giua = math.hypot(x, z - CZ) < 13
    if (giua or R.random() < .16) and nuoc_trong(x, z, a + .3) and all(math.dist((x, z), q[:2]) > a + q[2] + .25 for q in la_) and all(math.dist((x, z), q) > a + 1.7 for q in CA): la_.append((x, z, a))
for i, q in enumerate(la_): la(*q); i % 3 == 0 and sen(q[0] + .5, q[1] - .5)
def bui(x, z, a, c=CAM): tron(x, z, a, LAU, DEN, 2, 0); [tron(x + math.cos(k) * a * .5, z + math.sin(k) * a * .5, a * .28, c) for k in (0, 1.6, 3.1, 4.7)]
for q in ((-9, -25.4, 1.3), (8, -26, 1.4), (13.4, -22.6, 1.1), (-14.6, -22.6, 1), (-33, -8.4, 1.3), (33.4, -7.8, 1.3), (-33.2, 6.6, 1.2), (33, 7, 1.2), (-14, 24, 1.2), (13.6, 24.6, 1.3), (-5, 26.4, 1.1), (6, 26.2, 1), (-19, -5.6, 1), (19, 5, 1)): bui(*q)
for x, z in ((-17, -19.6), (17, -19.6), (-34.4, -4.4), (34.4, -4.4), (-34.4, 3.4), (34.4, 3.4), (-3, 14.6), (3, 14.6), (-20, 13.4), (20, 13.4)): tron(x, z, .4, VAN2, DEN); dg([(x + .3, z - .3), (x + 1.7, z - .3), (x + 1.7, z + 1.5), (x + 1, z + 1.1), (x + .3, z + 1.5)], (244, 246, 255), (70, 100, 180), 2); X, Y = C(x, z); dd.ellipse([X - 2, Y - 2, X + 2, Y + 2], fill=0)
# đình giữa hồ
dh = [(CX + math.cos(k) * 3.4, CZ - .8 + math.sin(k) * 3.2) for k in [math.pi / 8 + i * math.pi / 4 for i in range(8)]]; dg(dh, DA, (110, 112, 120), 5); dg([(x * .8, CZ - .8 + (z - CZ + .8) * .8) for x, z in dh], (52, 72, 120), (30, 40, 76), 2)
for p in dh: d.line([P(CX, CZ - .8), P(p[0] * .8, CZ - .8 + (p[1] - CZ + .8) * .8)], fill=(30, 40, 76), width=2)
for i, p in enumerate(dh):       # lan can, chừa bậc phía nam
    q = dh[(i + 1) % 8]
    if not (abs((p[0] + q[0]) / 2) < .5 and p[1] > CZ): dd.line([C(*p), C(*q)], fill=0, width=2)
dd.rectangle([*C(-1, CZ - 1.5), *C(1, CZ - .5)], fill=0)      # bàn trà
# mép bắc: lau sậy, liễu, nhà sàn, thuyền
for i in range(150): x, z = R.uniform(-45, 45), R.uniform(-36.4, -32.6); d.line([P(x, z), P(x + .3, z - 1.4)], fill=R.choice([(120, 160, 90), (214, 200, 160), (90, 140, 80)]), width=3)
for x, z in ((-39, -33.6), (-9, -34), (10, -34), (27, -34), (40, -33.4)): tron(x, z, 2.7, (150, 196, 84), DEN, 2); tron(x, z, .7, VAN2, DEN)
dg([(-31, -34.6), (-20, -34.6), (-20, -28.4), (-31, -28.4)], VAN, VAN2, 3); dg([(-30, -34), (-22, -34), (-22, -29.8), (-30, -29.8)], (52, 72, 120), (30, 40, 76), 3); dg([(-18.6, -30.4), (-13, -30.4), (-12, -29.4), (-13, -28.4), (-18.6, -28.4), (-19.4, -29.4)], (150, 104, 62), VAN2, 2)
def lau(x, z):
    for i in range(7): a = R.uniform(-1.2, 1.2); d.line([P(x + a, z + .6), P(x + a * 1.3, z - 1.1)], fill=R.choice([(96, 150, 80), (214, 200, 160)]), width=3)
for q in ((-42.4, 21), (-43, 26.4), (-38, 31), (-30, 31.4), (42.4, 21), (43, 26.4), (38, 31), (30, 31.4), (-43, -24), (43, -24), (-40, -20), (40, -20), (-12, 31.6), (12, 31.6), (-40, 9), (40, 9)): lau(*q)
# ======================== quái ========================
MA = {'C': [(-37, 22), (-31.4, 22.6), (-36, 27), (-30.4, 27), (37, 22), (31.4, 22.6), (36, 27), (30.4, 27), (-27, 14), (27, 14)], 'E': [(-28, -8), (-22, 3.4), (28, -8.6), (22.4, -4.4), (-7.6, 18.4), (8, 23), (4.6, -23.4), (-4.4, -18.4)],
      'R': [(-30, 5.4), (-23, -4.6), (30, 5.4), (-10.6, -21.6), (10.4, -20), (-10, 23.6), (8.6, 17.6)], 'Y': CA}
MAU = {'C': ((240, 140, 90), (130, 50, 20)), 'E': ((150, 226, 110), (30, 90, 30)), 'R': ((120, 220, 230), (10, 80, 110)), 'Y': ((190, 130, 236), (70, 26, 110))}; TAM_Y = 8.
for x, z in CA: X, Y = P(x, z); d.ellipse([X - TAM_Y * S, Y - TAM_Y * S, X + TAM_Y * S, Y + TAM_Y * S], outline=(200, 150, 250), width=1)
for k, v in MA.items():
    for x, z in v: tron(x, z, 1, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
LOI = [([(-20.6, 9), (-22, 0), (-20.6, -10), (-12.4, -17.6), (0, -19), (12.4, -17.6), (20.6, -10), (22, 0), (20.6, 9), (12.8, 16.6), (0, 18), (-12.8, 16.6), (-20.6, 9)], 'vòng quanh bốn đảo'), ([(0, 18), (0, 14), (0, 3.4), (0, 1.6)], 'vào đình'), ([(-22, 0), (-35, -.6), (-45, -.6)], 'cổng tây'), ([(22, 0), (35, -.6), (45, -.6)], 'cổng đông'),
       ([(-24, 9), (-28, 14), (-33, 22)], 'đảo tây xuống bùn tây nam'), ([(24, 9), (28, 14), (33, 22)], 'đảo đông xuống bùn đông nam'), ([(-14, 21), (-20, 22.4), (-27, 23.6), (-33, 22)], 'đảo nam sang bùn tây nam'), ([(14, 21), (20, 22.4), (27, 23.6), (33, 22)], 'đảo nam sang bùn đông nam')]
for ps, _ in LOI: net(ps, (20, 70, 200), .25)
chu(-39.4, -6.6, 'sang Liên Hoa trấn\n(chưa mở)'); chu(39.4, -6.6, 'về Chợ Nổi\n(mở được)'); chu(0, -28.4, 'ĐẢO BẮC', 12, (120, 74, 10)); chu(0, 30.2, 'ĐẢO NAM', 12, (120, 74, 10)); chu(-27, -14.6, 'ĐẢO TÂY', 12, (120, 74, 10)); chu(27, -14.6, 'ĐẢO ĐÔNG', 12, (120, 74, 10))
chu(-35, 30.2, 'BÃI BÙN CUA', 12, (120, 74, 10)); chu(35, 30.2, 'BÃI BÙN CUA', 12, (120, 74, 10)); chu(0, -9.4, 'ĐÌNH SEN, chỗ nghỉ', 12, (20, 110, 50))
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 35)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – LIÊN HOA TRẠCH (nhìn từ trên, 92 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Cỏ, bùn, cầu ván: đi được.  Xanh nhạt: nước nông, lội được.  Xanh đậm: nước sâu, không qua.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
n = {k: len(v) for k, v in MA.items()}
d.text((20, H - 68), f'QUÁI ({sum(n.values())} con):  C cam = cua ({n["C"]}), đánh gần.  E xanh lá = ếch ({n["E"]}), đánh gần.  R xanh lam = rắn nước ({n["R"]}), đánh gần.', fill=(150, 230, 250), font=F(14))
d.text((20, H - 46), f'Y tím = yêu ngư ({n["Y"]}), trồi lên phun nước từ xa rồi lặn; vòng tím là tầm phun. Nó nấp sát mép nước nông nên người đánh gần vẫn chém tới.', fill=(150, 230, 250), font=F(14))
d.text((20, H - 24), 'Đình giữa hồ nằm ngoài tầm phun nên nghỉ được. Hai cầu ra cổng không đặt quái.', fill=(150, 230, 250), font=F(14))
DS = [(1, 0, -4.4, 213, 116), (2, -6.6, 1.4, 165, 160), (3, 12, -24.6, 180, 68), (4, 30.4, -1.6, 345, 150), (5, 12.6, 20.6, 180, 235), (6, -30.4, -1.6, 85, 150), (7, 16.6, -13.8, 292, 90), (8, 0, 9.4, 211, 186), (9, -43.4, 1, 24, 143), (10, 43.4, 1, 396, 143), (11, -39.6, 24.4, 32, 255), (12, -26, -32, 102, 32), (13, 27, -34, 265, 16), (14, 20, 13.4, 332, 88)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open(G + 'ban_2.png').convert('RGB'); K = 948 / 421; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 2 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Đình mái lam trên cồn giữa hồ', '2   Hồ sen: lá sen to, hoa sen hồng', '3   Đảo bắc', '4   Đảo đông', '5   Đảo nam (rộng nhất)', '6   Đảo tây', '7   Bốn cầu ván nối đảo thành vòng', '8   Cầu ván vào đình', '9   Cầu sang Liên Hoa trấn', '10  Cầu về Chợ Nổi', '11  Hai bãi bùn cua (nới rộng, lội ra được)', '12  Nhà sàn, thuyền nan (cảnh nền)', '13  Liễu rủ, lau sậy dọc mép bắc', '14  Cột đèn treo cờ hoa sen']
for i, t in enumerate(CHU): d3.text((X2 + (i // 7) * 460, 740 + (i % 7) * 32), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 984), 'Mỗi đảo, mỗi bãi bùn đều có ít nhất 2 đường ra nên không bị dồn vào góc.', fill=(150, 230, 250), font=F(15))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát (người rộng 0,9) ========================
A = np.array(di) > 0; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; xa = nd.distance_transform_edt(~A) / 4; I = lambda x, z: (min(RZ * 4 - 1, int((z - ZN) * 4)), min(RX * 4 - 1, int((x - X0) * 4)))
for ps, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25) if abs(p[0]) < 44]; print('lối', t, 'hẹp nhất', min(v))
l, _ = nd.label(tu > .45); g = l[I(0, 18)]; CAN = [q for k in 'CER' for q in MA[k]]; CONG = [(-45, -.6), (45, -.6)]; T = CAN + CA
print('đi được', round(float((l == g).sum()) / 16), 'đơn vị vuông; quái trên bờ đứng vướng:', [q for q in CAN if l[I(*q)] != g or tu[I(*q)] < .8])
print('yêu ngư cách chỗ người đứng được:', [(q, round(float(xa[I(*q)]), 1)) for q in CA]); print('yêu ngư gần mép cồn đình nhất', round(min(math.dist(q, p) for q in CA for p in bau(*TAM)), 1), '; tới người ngồi trong đình', round(min(math.dist(q, p) for q in CA for p in dh), 1), '(tầm 8)')
print('gần cổng nhất', round(min(math.dist(q, c) for q in T for c in CONG), 1), '; hai con sát nhau nhất', round(min(math.dist(a, b) for i, a in enumerate(T) for b in T[i + 1:]), 1))
for t, (x, z, a, b) in {**DAO, **BAI}.items():
    v = [(x + math.cos(k) * (a + NG + .9), z + math.sin(k) * (b + NG + .9)) for k in np.linspace(0, 2 * math.pi, 240, endpoint=False)]; m = [abs(p[0]) < 45.5 and p[1] < 34.5 and l[I(*p)] == g for p in v]; print(t, 'số lối ra vào', sum(m[i] and not m[i - 1] for i in range(240)))
