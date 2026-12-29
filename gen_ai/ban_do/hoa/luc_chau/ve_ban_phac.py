"""Bản phác bố cục 3D - Hỏa 12, Ốc đảo Lục Châu (bạn chọn Bản 1: đúng như ảnh gốc). py -X utf8 gen_ai/ban_do/hoa/luc_chau/ve_ban_phac.py
Vẽ xong tự soát lối đi, chỗ quái đứng, chỗ nghỉ; chỗ quái ghi ra cho_quai.json để lúc dựng dùng lại."""
from PIL import Image, ImageDraw, ImageFont
import random, math, json
import numpy as np
from scipy import ndimage as nd
R = random.Random(4); G = 'gen_ai/ban_do/hoa/luc_chau/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -46, -40; RX, RZ = 92, 78; NEN = (26, 24, 34); W, H = RX * S + 40, RZ * S + 172
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)                             # lưới đi được, 4 ô = 1 đơn vị
zz, xx = np.mgrid[0:RZ * 4, 0:RX * 4]; xx = (xx + .5) / 4 + X0; zz = (zz + .5) / 4 + ZN
def mat(ps): i = Image.new('L', (RX * 4, RZ * 4), 0); ImageDraw.Draw(i).polygon([C(*p) for p in ps], fill=255); return np.array(i) > 0
def quanh(ps, r):                                                        # dải rộng r quanh một đường gãy
    i = Image.new('L', (RX * 4, RZ * 4), 0); q = ImageDraw.Draw(i); q.line([C(*p) for p in ps], fill=255, width=max(1, int(r * 4)), joint='curve')
    for p in ps: X, Y = C(*p); q.ellipse([X - r * 2, Y - r * 2, X + r * 2, Y + r * 2], fill=255)
    return np.array(i) > 0
def muot(ps, n=2):
    for _ in range(n): ps = [q for a, b in zip(ps, ps[1:] + ps[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return ps
def cong(ps, n=3):
    for _ in range(n): ps = [ps[0]] + [q for a, b in zip(ps, ps[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [ps[-1]]
    return ps
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a * S, Y - a * S, X + a * S, Y + a * S], fill=c, outline=o, width=w)
def dg(ps, c, o=None, w=2):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def hop(x, z, a, b, c, o=None, w=2): dg([(x - a, z - b), (x + a, z - b), (x + a, z + b), (x - a, z + b)], c, o, w)
def chu(x, z, t, s=12, c=(30, 28, 50)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=(255, 250, 240), outline=(110, 60, 40))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(30, 90, 190), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
# ======================== đất ========================
DAT = muot([(-11, -33), (2, -33.6), (18, -33), (31, -31), (39, -25), (41, -14), (40, 4), (41, 16), (36, 26), (24, 31), (8, 33), (-10, 33), (-26, 31), (-37, 26), (-41, 14), (-40, 0), (-41, -13), (-36, -26), (-25, -31)])
LOI_DAT = [([(-6, -31), (-7, -36), (-5, -42)], 9), ([(37, -4), (42, -5), (48, -5)], 9), ([(0, 31), (0, 40)], 9)]
dat = np.logical_or.reduce([mat(DAT)] + [quanh(p, r) for p, r in LOI_DAT])
el = lambda cx, cz, a, b: ((xx - cx) / a) ** 2 + ((zz - cz) / b) ** 2 < 1
ho = el(0, -12, 25, 13.4) & ~el(1, -19, 19.4, 11.6); l, n = nd.label(ho); ho = l == 1 + np.argmax([(l == i + 1).sum() for i in range(n)]); ho = nd.binary_opening(ho, iterations=5); cach_ho = nd.distance_transform_edt(~ho) / 4; sau = nd.distance_transform_edt(ho) / 4 > 1.6
GO = [(-31, -20, 6), (31, 17, 6.4), (-14, 21, 5.4)]                       # gò cát cho cướp cầm cung
A0 = np.array(pl); V = A0[OY:OY + RZ * S, OX:OX + RX * S]
def to(m, c): V[np.kron(m, np.ones((3, 3), bool))] = c
to(np.ones_like(dat), (206, 142, 84)); [to((np.sin(xx * .16 + zz * .42 + k) > .86) & ~dat, (226, 166, 100)) for k in (0, 2.4)]; to(dat, (246, 204, 134)); to(dat & ~nd.binary_erosion(dat, iterations=1), (150, 92, 50))
bo_bac = el(1, -19, 19.4, 11.6) & (zz > -29) & dat & ~ho
for x, z, r in GO:
    for a, c in ((1, (250, 216, 150)), (.78, (254, 228, 168)), (.52, (255, 240, 192))): to(np.hypot(xx - x, zz - z) < r * a, c)
to((cach_ho < 1.7) & dat, (170, 190, 90)); to(ho, (110, 200, 196)); to(sau, (44, 146, 160))
pl.paste(Image.fromarray(A0)); chan = np.zeros_like(dat)
def CH(x, z, a, b=None): global chan; b = b or a; chan |= (np.abs(xx - x) < a) & (np.abs(zz - z) < b)
# ======================== vách đá đỏ, đường, rãnh nước ========================
for ps in ([(-46, -40), (-15, -40), (-13, -34), (-25, -32), (-36, -27), (-42, -14), (-46, -12)], [(46, -40), (3, -40), (1, -36), (18, -34), (32, -32), (40, -25), (42, -13), (46, -11)], [(46, 1), (42, 1.4), (42, 14), (46, 18)], [(-46, 3), (-41.4, 2), (-42.4, 12), (-46, 14)]): dg(ps, (176, 84, 58), (104, 44, 34), 3)
net([(34, -4), (41, -5), (46, -5)], (232, 180, 108), 4.6); net([(-6, -31), (-7, -36), (-5.4, -40)], (232, 180, 108), 4); net([(0, 24), (0, 38)], (222, 196, 160), 5.4)
RANH = [(6, 1), (6, 14), (4.6, 24), (4.6, 38)]; net(cong(RANH), (150, 140, 130), 1.7); net(cong(RANH), (70, 176, 186), .8)
for x in (-3.4, 3.2): hop(x, 34.4, .5, 3.4, (190, 180, 168), (90, 80, 76)); CH(x, 34.4, .5, 3.4)
# ======================== công trình ========================
hop(10, -19, 4, 3.4, (206, 200, 190), (90, 80, 76), 3); hop(10, -19.4, 3.2, 2.5, (150, 44, 44), (80, 20, 24), 3); [CH(10 + a, -19 + b, .4) for a in (-2.9, 2.9) for b in (-2.3, 2.3)]
tron(-8, -19, 2.3, (190, 186, 178), (80, 76, 74), 3); tron(-8, -19, 1.5, (120, 74, 40), (70, 40, 20), 2); CH(-8, -19, 2.2)
UG = [(-7.4, -25), (-7.6, -30.6), (-9.4, -34.4), (-8.8, -38)]; [(tron(x, z, 1.1, (186, 120, 80), (100, 56, 36), 2), tron(x, z, .5, (90, 50, 36)), CH(x, z, .9)) for x, z in UG]
hop(-34, -2, 4, 2.8, (200, 50, 56), (110, 20, 30), 3); [CH(-34 + a, -2 + b, .3) for a in (-3.8, 3.8) for b in (-2.6, 2.6)]; hop(-35.4, -1, 1.4, 1, (150, 100, 56), (80, 50, 26)); CH(-35.4, -1, 1.4, 1)
hop(-33.6, 13, 4, 3, (120, 160, 70), (60, 90, 30), 3); [tron(-36 + i * 1.6, 13 + (i % 2) - .5, .5, (120, 60, 150)) for i in range(4)]; [CH(-33.6 + a, 13 + b, .3) for a in (-3.8, 3.8) for b in (-2.8, 2.8)]; hop(-35.4, 14.6, 1.3, .8, (150, 100, 56), (80, 50, 26)); CH(-35.4, 14.6, 1.3, .8)
hop(18, 9, 2.4, 1.2, (190, 186, 178), (80, 76, 74), 3); hop(18, 9, 1.8, .6, (80, 180, 190)); CH(18, 9, 2.4, 1.2); hop(22.6, 8.8, 2, .8, (196, 150, 96), (110, 76, 40)); CH(22.6, 8.8, 2, .8)
for x, z in ((-5.6, 32), (7.6, 32)): hop(x, z, .9, .9, (190, 180, 168), (90, 80, 76)); tron(x, z, .6, (255, 170, 40), (190, 70, 10)); CH(x, z, .9)
for x, z in ((-7.4, 33), (9.4, 33), (39, -9.4), (39, .4), (-33, -9), (28, -14)): hop(x, z, .9, .25, (190, 30, 60), (90, 10, 30)); CH(x, z, .3)
DA = [(-22, 9, 1.1), (-36, 22, 1.5), (13, 26, 1.4), (24, 26, 1.2), (36, 7, 1.3), (-24, 27.6, 1.2), (28, 2, 1.1), (-35.6, -11.4, 1.1), (14, -30, 1.3), (35, -19, 1.4), (-21, -30.6, 1.1), (-3, 13, .8)]
for x, z, a in DA: dg([(x + math.cos(k) * a * R.uniform(.85, 1.1), z + math.sin(k) * a * R.uniform(.8, 1.1)) for k in np.arange(0, 6.2, .9)], (190, 116, 84), (104, 56, 40), 3); chan |= np.hypot(xx - x, zz - z) < a
for x, z, v in ((-13.6, -20, 1), (-11, -23.6, 1), (3.4, -21.6, 0), (6, -23.4, 1), (16, -22.6, 0), (17, -18, 1), (-37, -7.4, 1), (37, -21, 1), (-38, 19, 0)): tron(x, z, 1.5, (250, 206, 60) if v else (130, 190, 70), (120, 100, 20), 2); chan |= np.hypot(xx - x, zz - z) < .5
for x, z in ((-1, -20.6), (24, -29), (-28, -28), (39, -14), (-39, 6), (38, 13), (-32, 28), (30, 28), (-16, 31), (17, 31.4), (-37, -16), (25, -31)): tron(x, z, 1, (200, 40, 70), (100, 14, 36), 2)
# lau ven hồ
bo = np.argwhere((cach_ho > .3) & (cach_ho < 1.3) & dat); R2 = np.random.default_rng(3)
for i in R2.choice(len(bo), 120, False): X, Y = P(float(xx[tuple(bo[i])]), float(zz[tuple(bo[i])])); d.line([(X, Y), (X + R.randint(-3, 3), Y - 11)], fill=(250, 240, 200), width=2)
# ======================== lối đi, soát (người rộng 0,9) ========================
LOI = [([(45, -5), (36, -4), (29.4, -2), (22, 4), (10, 7), (-8, 7), (-20, 4.6), (-28, 4), (-27, -4), (-28, -11), (-31, -14)], 'cổng đông, bờ nam hồ, sang tây'), ([(-31, -14), (-31, -24), (-24, -27), (-14, -27), (-3.4, -27.4), (-3, -36), (-3, -39)], 'vòng qua bờ tây bắc, ra lối bắc'), ([(-3.4, -27.4), (2, -26.4), (9, -27), (21, -27.6), (29, -23), (30.6, -14), (31, -6)], 'qua bờ bắc cạnh đình, về bờ đông'),
       ([(-1, 7), (-1, 20), (0, 28), (0, 37)], 'bãi cát xuống cổng nam'), ([(29.4, -2), (33, 6), (23, 14), (22, 21), (10, 21), (-1, 20)], 'bãi đông nam'), ([(-28, 4), (-28, 16), (-24, 22), (-14, 21), (-1, 20)], 'bãi tây nam')]
A = dat & ~sau & ~chan; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; I = lambda x, z: (max(0, min(RZ * 4 - 1, int((z - ZN) * 4))), max(0, min(RX * 4 - 1, int((x - X0) * 4))))
l, _ = nd.label(tu > .45); g = l[I(-1, 20)]; duoc = l == g; dien = duoc.sum() / 16
# ======================== quái ========================
NGHI = [(1, -20, 14.4)]; CONG = [(44, -5, 9.5), (0, 36, 9), (-6, -37, 8)]
trong = duoc & (tu > 1.2)
for x, z, r in CONG: trong &= np.hypot(xx - x, zz - z) > r
trong &= ~nd.binary_dilation(bo_bac, iterations=14)
def rai(m, n, da, seed):                                                  # rải n điểm cách đều nhau và cách những con đã có
    ps = np.argwhere(m); r_ = np.random.default_rng(seed); X = xx[m]; Z = zz[m]; kc = np.full(len(ps), 99.); q = []
    for p in da: kc = np.minimum(kc, np.hypot(X - p[0], Z - p[1]))
    for _ in range(n): i = (kc * r_.uniform(.85, 1, len(ps))).argmax(); p = (round(float(X[i]), 1), round(float(Z[i]), 1)); q.append(p); kc = np.minimum(kc, np.hypot(X - p[0], Z - p[1]))
    return q
CU = [(x + a, z + b) for x, z, r in GO for a, b in ((-1.9, -.6), (1.9, .6))]
RA = rai(trong & (cach_ho > .2) & (cach_ho < 2.2) & (zz > -26), 13, CU, 2)
trong &= ~((xx < -37) & (zz > -6) & (zz < 17))                            # không đứng kẹt sau lều, sau giàn nho
gan = lambda ds, r: np.logical_or.reduce([np.hypot(xx - x, zz - z) < r for x, z in ds])
TAM = rai(trong & (tu > 3.2) & (cach_ho > 5) & ~gan([(x, z) for x, z, _r in GO], 6.5) & ~gan([(20, 9), (-34, -2), (-33, 13)], 6), 10, [c[:2] for c in CONG] + RA[::3] + [(33, -23)], 5) + [(33, -23)]; LI = []
for x, z in TAM:
    ds = [(x, z)]
    for a in np.arange(0, 6.28, .35):
        p = (round(x + 2.6 * math.cos(a), 1), round(z + 2.3 * math.sin(a), 1))
        if len(ds) < 3 and trong[I(*p)] and min(math.dist(p, o) for o in ds + CU + RA + LI) > 2.2: ds.append(p)
    LI += ds
DAO = []
for t, n_ in (((20, 9.6), 4), ((-32, -1), 4), ((-32, 13), 3), ((-10, -31), 2), ((8, 19), 2)): DAO += rai(trong & gan([t], 6.4) & (cach_ho > 2.4) & (tu > 1), n_, DAO + LI + CU + RA, 6)
CU += rai(trong & (tu > 1.4) & (cach_ho > 3) & ~gan([c[:2] for c in CONG], 13) & ~gan([(10, -19), (-8, -19)], 12.5) & ~gan(CU, 11) & ~gan(DAO + LI + RA, 2.6), 7, CU, 8)
MA = {'L': LI, 'R': RA, 'Đ': DAO, 'C': CU}; json.dump(MA, open(G + 'cho_quai.json', 'w', encoding='utf8'), ensure_ascii=False); T = sum(MA.values(), [])
MAU = {'L': ((214, 170, 120), (90, 50, 20)), 'R': ((120, 220, 160), (10, 80, 50)), 'Đ': ((255, 120, 100), (120, 10, 10)), 'C': ((210, 150, 250), (70, 20, 110))}
for x, z in CU: X, Y = P(x, z); d.ellipse([X - 96, Y - 96, X + 96, Y + 96], outline=(150, 90, 200), width=1)
for q, _t in LOI: net(q, (20, 70, 200), .25)
for k, v in MA.items():
    for x, z in v: tron(x, z, .95, *MAU[k], 3); X, Y = P(x, z); d.text((X - 5, Y - 9), k, fill=(20, 20, 20), font=F(15, True))
chu(41.4, -8.6, 'sang Hoàng Sa'); chu(-13.4, 35, 'xuống Ốc Đảo trấn\n(khóa)'); chu(4.6, -39.2, 'lên Đèo Bắc\n(khóa)'); chu(1, -16, 'BỜ BẮC, chỗ nghỉ', 12, (20, 110, 50)); chu(0, -4, 'HỒ LƯỠI LIỀM', 12, (10, 70, 110))
for x, z, r in GO: chu(x, z + r - 1.6, 'gò cát', 11)
for q in ((P(46, 0)[0] + 1, 0, W, H), (0, P(0, 38)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ỐC ĐẢO LỤC CHÂU (nhìn từ trên, 92 × 78 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Vàng nhạt: cát đi được.  Nâu có gợn: cồn cát cao.  Đỏ nâu: vách đá.  Xanh nhạt: mép nước nông, lội được.  Vạch xanh dương: các lối đi.', fill=(200, 200, 210), font=F(14))
for i, t in enumerate((f'QUÁI ({len(T)} con), đánh gần:  L nâu = linh cẩu ({len(LI)}), đi bầy ba con.  R xanh = rắn nước ({len(RA)}), ven bờ lau.  Đ đỏ = cướp nước cầm đao ({len(DAO)}).', f'Đánh xa:  C tím = cướp nước cầm cung ({len(CU)}), đứng trên gò hoặc rải thưa. Vòng mảnh màu tím là tầm bắn.', 'Bờ bắc quanh đình và ba cổng không đặt quái.')): d.text((20, H - 90 + i * 22), t, fill=(150, 230, 250), font=F(14))
DS = [(1, 41.6, -5, 400, 90), (2, 0, 34, 205, 262), (3, -4.6, -35, 189, 28), (4, -14, -6, 122, 88), (5, 10, -19, 244, 44), (6, -8, -19, 172, 56), (7, -34, -3, 47, 124), (8, -33.6, 11.4, 40, 172), (9, 20.4, 7.2, 312, 160), (10, 31, 17, 0, 0), (11, 5.6, 20, 0, 0)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
goc = Image.open(G + 'ban_1.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(948 * goc.height / goc.width)), Image.NEAREST); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS:
    if a: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for i, t in enumerate(['1   Lối đông sang Hoàng Sa', '2   Lối nam xuống Ốc Đảo trấn (khóa)', '3   Lối bắc lên Đèo Bắc (khóa), dãy ụ giếng', '4   Hồ lưỡi liềm', '5   Đình ngói đỏ', '6   Giếng có nắp gỗ', '7   Lều vải đỏ, bị cướp chiếm', '8   Giàn nho', '9   Máng nước, lạc đà', '10  THÊM: gò cát cho cướp cầm cung', '11  THÊM: rãnh dẫn nước về trấn']): d3.text((X2 + (i // 6) * 480, 740 + (i % 6) * 34), t, fill=(250, 214, 120) if 'THÊM' in t else (225, 225, 235), font=F(18))
d3.text((X2, 966), 'Bờ bắc sau đình được nới rộng để đi trọn một vòng quanh hồ. Rãnh nước nông, bước qua được.', fill=(150, 230, 250), font=F(15))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
for q, t in LOI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(q, q[1:]) for p in np.linspace(a, b, 30) if max(abs(p[0]) - 43, p[1] - 35, -37 - p[1]) < 0]; print('lối', t, '| hẹp nhất', min(v))
print('đi được', round(float(dien)), 'đv vuông,', round(float(dien) / len(T)), 'đv/con; vùng lạc:', [round((l == i).sum() / 16) for i in range(1, l.max() + 1) if i != g and (l == i).sum() > 60]); print({k: len(v) for k, v in MA.items()})
print('sát nhau nhất', sorted((round(math.dist(a, b), 1), a, b) for i, a in enumerate(T) for b in T[i + 1:])[:2], '| đứng kẹt:', [q for q in T if not duoc[I(*q)] or tu[I(*q)] < .7], '| gần cổng nhất', [round(min(math.dist(q, c[:2]) for q in T), 1) for c in CONG], '| gần đình nhất', round(min(math.dist(q, (10, -19)) for q in T), 1), '| cung tới đình, giếng', round(min(math.dist(q, c) for q in CU for c in ((10, -19), (-8, -19))), 1), '| dải bắc', sum(q[1] < -23 for q in T), '| trong chỗ nghỉ', sum(bo_bac[I(*q)] for q in T))
print('cung sát nhau nhất', min(round(math.dist(a, b), 1) for i, a in enumerate(CU[6:]) for b in CU[:6] + CU[6:][i + 1:]))
