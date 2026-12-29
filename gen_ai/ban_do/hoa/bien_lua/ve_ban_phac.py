"""Bản phác bố cục 3D - Hỏa 10, Hẻm Xích Nham: Biển Lửa (bạn chọn Bản 3: khe lửa sâu, cầu đá). py -X utf8 gen_ai/ban_do/hoa/bien_lua/ve_ban_phac.py
Ba tầng thấp dần từ tây sang đông: 2,4 / 1,2 / 0. Vẽ xong tự soát lối đi, chỗ quái đứng, chỗ nghỉ; chỗ quái ghi ra cho_quai.json để lúc dựng dùng lại."""
from PIL import Image, ImageDraw, ImageFont
import random, math, json
import numpy as np
from scipy import ndimage as nd
R = random.Random(4); G = 'gen_ai/ban_do/hoa/bien_lua/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -46, -40; RX, RZ = 92, 78; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 172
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
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(255, 250, 240), outline=(110, 60, 40))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(30, 90, 190), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
def muot(ps, n=2):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
VACH, CAO, GIUA, THAP, MEP, KEM, CAT = (92, 38, 34), (226, 160, 104), (200, 108, 82), (172, 84, 70), (70, 28, 26), (240, 222, 182), (244, 196, 124)
# ======================== đất ========================
dg([(X0, ZN), (46, ZN), (46, 38), (X0, 38)], VACH)
T_GIUA = muot([(-24, -31), (-6, -33), (24, -33), (24, 33), (4, 33), (-14, 32), (-30, 31), (-43, 27), (-43, 8), (-24, 8)])
T_THAP = muot([(8, -33), (20, -33), (30, -32), (44, -31), (44, 3), (33.4, 4), (33, 14), (34, 17), (44, 17), (44, 32), (28, 34), (4, 34), (2, 20), (10, 0)])
T_CAO = [(-46, -17), (-44, -26), (-36, -30), (-24, -31), (-20, -30), (-20, 2), (-24, 5), (-43, 5), (-44, -7), (-46, -7)]
KHE = [(-1, -38), (3, -30), (10, -22), (15.6, -12), (17, -2), (15, 7), (8.6, 14), (1, 21), (-6, 29), (-10, 40)]; RKHE = 6.4     # tim khe lửa, bề ngang
def quanh(ps, r, n=16):                                                  # dải rộng r quanh một đường gãy
    m = Image.new('L', (RX * 4, RZ * 4), 0); q = ImageDraw.Draw(m); q.line([C(*p) for p in ps], fill=255, width=int(r * 4), joint='curve'); [q.ellipse([C(*p)[0] - r * 2, C(*p)[1] - r * 2, C(*p)[0] + r * 2, C(*p)[1] + r * 2], fill=255) for p in ps]; return np.array(m) > 0
def cong(ps, n=3):                                                       # làm cong đường hở
    for _ in range(n): ps = [ps[0]] + [q for a, b in zip(ps, ps[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [ps[-1]]
    return ps
KHE = cong(KHE); khe = quanh(KHE, RKHE)
def m_(ps): i = Image.new('L', (RX * 4, RZ * 4), 0); ImageDraw.Draw(i).polygon([C(*p) for p in ps], fill=255); return np.array(i) > 0
zz, xx = np.mgrid[0:RZ * 4, 0:RX * 4]; xx = xx / 4 + X0; zz = zz / 4 + ZN; kx = np.interp(zz, [p[1] for p in KHE], [p[0] for p in KHE])
cao = m_(T_CAO); dong = (m_(T_THAP) & (xx > kx)) & ~khe; giua = m_(T_GIUA) & (xx <= kx) & ~khe & ~cao & ~(nd.distance_transform_edt(~cao) < 4)      # vách bậc 1 rộng 1 quanh tầng cao
A0 = np.array(pl)
def to(m, c): A0[OY:OY + RZ * S, OX:OX + RX * S][np.kron(m, np.ones((3, 3), bool))] = c
to(giua, GIUA); to(dong, THAP); to(cao, CAO)
for m in (giua, dong, cao): to(m & ~nd.binary_erosion(m, iterations=1), MEP)
to(khe, (60, 22, 24)); to(quanh(KHE, RKHE - 1.6), (236, 96, 20)); to(quanh(KHE, RKHE - 3.6), (255, 206, 70)); to(quanh(KHE, .7), (120, 140, 255))
pl.paste(Image.fromarray(A0)); di.paste(Image.fromarray(((giua | dong | cao) * 255).astype(np.uint8)))
dg([(-46, -16), (-34, -17), (-22, -15), (-21, -8), (-33, -6.4), (-46, -8)], CAT)
# ======================== bậc thang, dốc, cầu ========================
def bac(x0, z0, x1, z1, doc, c=KEM):
    dg([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], c, MEP, 2, 255)
    if doc == 'x': [d.line([P(x0 + i, z0), P(x0 + i, z1)], fill=(180, 150, 116), width=2) for i in np.arange(.6, x1 - x0, .6)]
    else: [d.line([P(x0, z0 + i), P(x1, z0 + i)], fill=(180, 150, 116), width=2) for i in np.arange(.6, z1 - z0, .6)]
bac(-20.4, -16, -16, -8, 'x'); bac(-36, 4.6, -29, 9.4, 'z', (214, 130, 90)); bac(-26, 4.4, -26, 4.4, 'z')
def cau(a, b, w, c, o, soc):
    L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1] * w / 2, u[0] * w / 2); dg([(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])], c, o, 4, 255)
    for i in np.arange(1, L, 1.4): p = (a[0] + u[0] * i, a[1] + u[1] * i); d.line([P(p[0] + n[0], p[1] + n[1]), P(p[0] - n[0], p[1] - n[1])], fill=soc, width=1)
cau((4.2, -20.2), (19.4, -16.6), 5.4, KEM, (150, 120, 90), (190, 164, 130)); cau((-3, 17.4), (6.4, 26), 5.4, (190, 110, 90), MEP, (130, 66, 56)); cau((11.6, -1.6), (22.4, .4), 4, (150, 76, 66), MEP, (110, 50, 46))
# ======================== lửa thở: vệt lửa nông trên mặt đất, có chỗ hở ========================
LUA = [[[(-15, -3), (-8, -5), (-1, -4.4)], [(4.4, -5.6), (10.6, -8)]], [[(-41, 18), (-34, 16), (-28, 16.4)], [(-23, 15), (-14, 12.6), (-9, 13)]], [[(-15, -24.6), (-8, -26), (-3, -25)]],
       [[(11.6, -24), (15, -23.4), (23, -21.2), (31, -21.6), (38, -22.4), (44, -24.6)]], [[(24.4, -6), (31, -8), (34, -8)], [(38.4, -9), (43.6, -10)]], [[(4, 31), (12, 29), (17, 28.4)], [(22, 27.6), (30, 26.4), (34, 27)]]]
for v in LUA:
    for q in v:
        q = cong(q, 2); net(q, (60, 22, 24), 1.1); net(q, (120, 140, 255), .8); net(q, (255, 190, 60), .45)
        for i in range(0, len(q), 2): X, Y = P(*q[i]); d.polygon([(X - 5, Y), (X + 5, Y), (X + R.randint(-3, 3), Y - R.randint(14, 26))], fill=(255, 150, 30))
# ======================== công trình, cây đá ========================
CHAN = lambda x, z, a: dd.ellipse([C(x, z)[0] - a * 4, C(x, z)[1] - a * 4, C(x, z)[0] + a * 4, C(x, z)[1] + a * 4], fill=0)
for z in (-16.4, -7.6): dg([(-43.6, z - .9), (-41.8, z - .9), (-41.8, z + .9), (-43.6, z + .9)], KEM, MEP, 3, 0)
dg([(-43.2, -15.6), (-42.2, -15.6), (-42.2, -8.4), (-43.2, -8.4)], (222, 200, 160), MEP, 2)
dg([(-37, -21.6), (-30, -21.6), (-30, -18.6), (-37, -18.6)], (196, 50, 44), MEP, 3, 0); [tron(x, -20, .4, (255, 214, 70), MEP, 1) for x in (-35.8, -34.4, -33, -31.6)]
for x, z in ((-28.4, -20.6), (-27, -19.6), (-38.6, -20)): tron(x, z, .7, (90, 80, 110), MEP, 2, 0)
dg([(-40, -3.4), (-35.6, -3.4), (-35.6, -2.2), (-40, -2.2)], (190, 130, 60), MEP, 2, 0)
dg([(23, -33), (36, -33), (36, -26.4), (23, -26.4)], (214, 168, 136), MEP, 4, 255); dg([(25, -33), (34, -33), (34, -29), (25, -29)], (170, 34, 36), (90, 16, 20), 3, 0); bac(27, -26.6, 32, -24.8, 'z')
dd.line([C(23, -26.4), C(27, -26.4)], fill=0, width=2); dd.line([C(32, -26.4), C(36, -26.4)], fill=0, width=2); dd.line([C(23, -33), C(23, -26.4)], fill=0, width=2); dd.line([C(36, -33), C(36, -26.4)], fill=0, width=2)
dg([(37, 12.6), (42, 12.6), (42, 17.4), (37, 17.4)], (20, 12, 16), KEM, 3); net([(35.6, 17), (43.6, 17)], (150, 170, 60), .8)
for x, z in ((-18.6, -28.6), (-7, -30.4), (38.6, -28), (34.6, 19.6), (-24.4, 3), (5.6, -13)): dg([(x - .9, z - .9), (x + .9, z - .9), (x + .9, z + .9), (x - .9, z + .9)], KEM, MEP, 2, 0); tron(x, z, .6, (255, 170, 40), (190, 70, 10), 2)      # chậu lửa
DA = [(-12, 4, 1.5), (-4, 8, 1.2), (-20, 25.4, 1.7), (-36, 23, 1.6), (-12, -16.6, 1.3), (-5, -8.4, 1.), (29, -10.8, 1.3), (39, -3, 1.6), (24, 9.6, 1.4), (14, 22, 1.5), (24, 31, 1.3), (40, 28, 1.4), (-8, 24, 1.1), (-30, -27, 1.4), (21.6, 15.6, 1.1)]
for x, z, a in DA: dg([(x + math.cos(k) * a * R.uniform(.85, 1.1), z + math.sin(k) * a * R.uniform(.8, 1.1)) for k in np.arange(0, 6.2, .9)], (136, 60, 50), MEP, 3); CHAN(x, z, a)
for x, z in ((-41, -25), (-25.6, -29), (-13, -31), (41, -14), (42, 1.4), (-41, 10), (-41, 25), (-32, 30), (41, 30), (6.6, 10 - 4.6), (21, -29)): tron(x, z, 1.7, (250, 206, 60), (150, 100, 10), 2); CHAN(x, z, .5)     # hồ dương
for x, z in ((-43, -4), (-22, -28), (-38, 28.6), (-18, 30), (42.4, -20), (20, 32), (43, 20), (-17, 10)): tron(x, z, 1., (190, 30, 60), (90, 10, 30), 2)       # bụi đỏ
# ======================== lối đi, soát (người rộng 0,9) ========================
LOI = [([(-45, -12), (-33, -12), (-18, -12), (-8, -14), (2, -20.7), (10, -18.8), (19.4, -16.6), (26, -14)], 'cổng, bậc thang, cầu đá phía bắc'), ([(-33, -12), (-32.4, 0), (-32.4, 10), (-26, 12), (-25.5, 20), (-14, 20), (-4, 17), (1.7, 21.7), (8, 26), (12, 25)], 'dốc nam, vòm đá'), ([(-8, -14), (1.6, -9), (2, -3.4), (17, -.6), (24, 1), (29.4, 3), (29, 14)], 'phiến đá đổ giữa khe'),
       ([(26, -14), (30.6, -20.6), (29.6, -25)], 'lên miếu lửa'), ([(26, -14), (33, -13.6), (36.2, -10), (36, -4), (29.4, 3)], 'bờ đông'), ([(12, 25), (19.6, 24), (29, 14)], 'bờ đông nam'), ([(29, 18), (32, 22), (39.5, 22), (39.5, 17.6)], 'tới cửa động')]
A = np.array(di) > 0; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; I = lambda x, z: (min(RZ * 4 - 1, int((z - ZN) * 4)), min(RX * 4 - 1, int((x - X0) * 4)))
l, _ = nd.label(tu > .45); g = l[I(-8, -14)]; dien = (l == g).sum() / 16; ca_loi = nd.distance_transform_edt(~np.logical_or.reduce([quanh(q, .3) for ps, _t in LOI for q in [ps]])) / 4
lua = nd.distance_transform_edt(~np.logical_or.reduce([quanh(q, .3) for v in LUA for q in v])) / 4
# ======================== quái: rải đều, không đứng trong chỗ nghỉ ========================
NGHI = [(-36, -12, 15.5), (29.5, -28, 6.5), (39.5, 17, 5), (-15, -12, 6.5), (-32.4, 10, 5)]
CON = 64; dc_ = (l == g) & (tu > 1.3) & (lua > 1.1); [dc_.__iand__(np.hypot(xx - x, zz - z) > r) for x, z, r in NGHI]; dc_ &= ~(nd.distance_transform_edt(~cao) < 20) & ~quanh([(4.2, -20.2), (19.4, -16.6)], 7) & ~quanh([(-3, 17.4), (6.4, 26)], 7) & ~quanh([(11.6, -1.6), (22.4, .4)], 6)
ps = np.argwhere(dc_); r_ = np.random.default_rng(7); Q = [ps[r_.integers(len(ps))]]; kc = np.hypot(*(ps - Q[0]).T)
while len(Q) < CON: w = kc * r_.uniform(.8, 1, len(ps)); Q.append(ps[w.argmax()]); kc = np.minimum(kc, np.hypot(*(ps - Q[-1]).T))
Q = [(round(float(xx[tuple(q)]), 1), round(float(zz[tuple(q)]), 1)) for q in Q]; MA = {'T': [], 'C': [], 'B': []}
xa_ = [q for q in Q if q[0] < 10][:1]                                   # bọ lửa (đánh xa) rải thưa đều khắp map; còn lại gần lửa là thằn lằn, xa lửa là bọ cạp
while len(xa_) < 19: xa_.append(max((q for q in Q if q not in xa_), key=lambda q: min(math.dist(q, p) for p in xa_)))
con = sorted((q for q in Q if q not in xa_), key=lambda q: lua[I(*q)]); MA['B'], MA['T'], MA['C'] = xa_, con[:25], con[25:]
json.dump(MA, open(G + 'cho_quai.json', 'w'))
chu(-40, -6.6, 'về Phượng\nHoàng Sơn'); chu(39.4, 8, 'xuống Hỏa Diệm Động\n(khóa theo truyện)'); chu(-33, -25.4, 'TẦNG CAO, chỗ nghỉ', 12, (20, 110, 50)); chu(-15.6, 5.6, 'TẦNG GIỮA', 12, (120, 40, 10)); chu(37.4, -.2, 'TẦNG THẤP', 12, (120, 40, 10)); chu(29.6, -36.6, 'MIẾU LỬA', 12, (150, 30, 20)); chu(19, 9.6, 'KHE LỬA SÂU\n(không qua được)', 11, (150, 30, 20))
MAU = {'T': ((255, 120, 60), (110, 20, 10)), 'C': ((250, 220, 120), (110, 70, 10)), 'B': ((210, 150, 250), (70, 20, 110))}
for x, z in MA['B']: X, Y = P(x, z); d.ellipse([X - 72, Y - 72, X + 72, Y + 72], outline=(220, 170, 255), width=1)
for k, v in MA.items():
    for x, z in v: tron(x, z, 1, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
for q, _t in LOI: net(q, (20, 70, 200), .25)
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 38)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – HẺM XÍCH NHAM: BIỂN LỬA (nhìn từ trên, 92 × 78 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Màu đất càng nhạt càng cao.  Nâu sẫm: vách đá.  Vệt lửa mảnh: lửa thở, chờ lửa hạ thì bước qua hoặc đi chỗ hở.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
n = {k: len(v) for k, v in MA.items()}
for i, t in enumerate((f'QUÁI ({sum(n.values())} con), đánh gần:  T cam = thằn lằn lửa ({n["T"]}), quanh các vệt lửa.  C vàng = bọ cạp đỏ ({n["C"]}), chỗ đất trống.', f'Đánh xa:  B tím = bọ lửa ({n["B"]}), phun tia nóng. Vòng mảnh màu tím là tầm phun.', 'Cả tầng cao, thềm miếu, cửa động và trên ba cầu không đặt quái. Muốn lên miếu phải chờ nhịp lửa hạ mới bước qua.')): d.text((20, H - 90 + i * 22), t, fill=(150, 230, 250), font=F(14))
DS = [(1, -42.6, -14, 28, 92), (2, -31, -20, 83, 80), (3, -18, -14.6, 92, 130), (4, 7, -19.4, 270, 88), (5, 0, 20, 245, 214), (6, 15.6, -9, 300, 142), (7, 29.6, -31, 326, 38), (8, 39.5, 14.4, 386, 226), (9, -5, -5, 180, 150), (10, 40, -23, 366, 92), (11, 14.6, -1.1, 0, 0), (12, -34, 7.4, 0, 0), (13, -27, 16.4, 100, 214)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open(G + 'ban_3.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 3 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Cổng đá, về Phượng Hoàng Sơn', '2   Quầy bày vòng vàng', '3   Bậc thang xuống tầng giữa', '4   Cầu đá phía bắc', '5   Vòm đá tự nhiên phía nam', '6   Khe lửa sâu', '7   Miếu lửa', '8   Cửa Hỏa Diệm Động (khóa)', '9   Vệt lửa thở ở tầng giữa', '10  Vệt lửa chắn đường lên miếu', '11  THÊM: phiến đá đổ bắc qua khe', '12  THÊM: dốc xuống bãi tây nam', '13  Vệt lửa thở ở bãi tây nam']
for i, t in enumerate(CHU): d3.text((X2 + (i // 7) * 460, 740 + (i % 7) * 34), t, fill=(250, 214, 120) if 'THÊM' in t else (225, 225, 235), font=F(18))
d3.text((X2, 1000), 'Số 11 và 12 không có trong ảnh: thêm vào để có ba chỗ qua khe, đi vòng được, không kẹt ở cầu.', fill=(150, 230, 250), font=F(15))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
for q, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(q, q[1:]) for p in np.linspace(a, b, 30) if p[0] > -44]; print('lối', t, '| hẹp nhất', min(v), '| cắt vệt lửa' if min(lua[I(*p)] for a, b in zip(q, q[1:]) for p in np.linspace(a, b, 30)) < .7 else '| không chạm lửa')
print('đi được', round(float(dien)), 'đv vuông,', round(float(dien) / CON), 'đv/con; vùng lạc:', [(i, round((l == i).sum() / 16)) for i in range(1, l.max() + 1) if i != g and (l == i).sum() > 60])
T = sum(MA.values(), []); print('sát nhau nhất', min(round(math.dist(a, b), 1) for i, a in enumerate(T) for b in T[i + 1:]), '; gần cổng nhất', round(min(math.dist(q, (-42, -12)) for q in T), 1), '; quái cách lối đi dưới 5:', sum(ca_loi[I(*q)] < 5 for q in T))
vl = np.logical_or.reduce([quanh(cong(q, 2), 1.1) for q in LUA[3]]); l2, _ = nd.label((tu > .45) & ~vl); print('miếu bị lửa chắn kín:', l2[I(29.6, -25.2)] != l2[I(26, -14)])
print('bọ lửa sát nhau nhất', min(round(math.dist(a, b), 1) for i, a in enumerate(MA['B']) for b in MA['B'][i + 1:]), '; quái gần chân bậc thang nhất', round(min(math.dist(q, (-15, -12)) for q in T), 1))
