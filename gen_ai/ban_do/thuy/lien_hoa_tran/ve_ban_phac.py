"""Bản phác bố cục 3D - Thủy 07, Liên Hoa trấn (bạn chọn Bản 1). py -X utf8 gen_ai/ban_do/thuy/lien_hoa_tran/ve_ban_phac.py
Vẽ xong tự soát: lối đi rộng bao nhiêu, chỗ nào cũng tới được, người đứng không vướng đồ."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -42, -34; RX, RZ = 84, 64; W, H = RX * S + 40, RZ * S + 124; NEN = (34, 36, 44)
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
di = Image.new('L', (RX * 4, RZ * 4), 0); dd = ImageDraw.Draw(di); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)
def r(x0, z0, x1, z1, c, o=None, w=2, can=False):
    d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
    if can: a, b = C(x0, z0), C(x1, z1); dd.rectangle([*a, b[0] - 1, b[1] - 1], fill=0)
def tron(x, z, a, b, c, o=None, w=2, can=False):
    X, Y = P(x, z); d.ellipse([X - a * S, Y - b * S, X + a * S, Y + b * S], fill=c, outline=o, width=w)
    if can: X, Y = C(x, z); dd.ellipse([X - a * 4, Y - b * 4, X + a * 4, Y + b * 4], fill=0)
def chu(x, z, t, s=12, c=(40, 30, 40), nen=(250, 246, 236)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 4, Y - 2, X + w / 2 + 4, Y + len(ls) * (s + 3) + 1], fill=nen)
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
NUOC, GO, VG, THEM, LAM, VIENL, CU, VCU = (30, 128, 150), (206, 160, 124), (110, 70, 42), (240, 212, 156), (62, 80, 128), (24, 34, 66), (112, 118, 128), (60, 66, 60)
r(-42, -34, 42, 30, NUOC)
for i in range(70): x, z = -40 + (i * 17 % 80), -26 + (i * 11 % 54); d.line([P(x, z), P(x + 1.8, z)], fill=(96, 176, 190), width=2)
# bờ bắc: vách đá, thác, cây hoa
r(-42, -34, 42, -30.6, (104, 122, 92)); r(-6, -34, 8, -29.6, (190, 230, 244), (120, 180, 210), 2); tron(-35, -26, 8, 5.4, (124, 140, 96), (90, 96, 84)); tron(-35.6, -27, 4.6, 3.6, (244, 166, 196), (250, 214, 228)); tron(-24, -31, 3, 1.8, (130, 170, 90)); tron(20, -30, 6, 1.8, (130, 150, 110), (90, 96, 84))
# ======================== sàn gỗ ========================
SAN = {'quảng trường': (-14, -10, 14, 12), 'lối bắc': (-3.2, -30, 3.2, -10), 'sân quán trọ': (-29, -19, -7, -9), 'sân xưởng thuyền': (6.4, -20, 25, -9), 'sân phơi sen': (-37, -4, -14, 4.4), 'sân nhà đông': (14, -4, 33, 4.8), 'cầu đông': (33, -3, 42, 2.4),
       'lối nam': (-3.6, 12, 3.6, 21), 'bến': (-7.6, 20, 7.6, 25), 'sân hàng sen': (-38, 9.4, -13.6, 19.4), 'sân nhà ông lão': (19.6, 11, 37.6, 19)}
CAU = {'cầu sang nhà ông lão': (3.6, 14, 19.6, 17.4), 'cầu lên miếu': (33.6, -15.6, 36.8, -3), 'cầu sang hàng sen': (-13.6, 14, -3.6, 17.4), 'cầu phơi sen': (-36, 4.4, -32.6, 9.4)}
for (x0, z0, x1, z1), c in [(v, GO) for v in SAN.values()] + [(v, THEM) for v in CAU.values()]:
    r(x0, z0, x1, z1, c, VG, 3); a, b = C(x0, z0), C(x1, z1); dd.rectangle([*a, b[0] - 1, b[1] - 1], fill=255)
for (x0, z0, x1, z1), c in [(v, GO) for v in SAN.values()] + [(v, THEM) for v in CAU.values()]:
    d.rectangle([P(x0, z0)[0] + 3, P(x0, z0)[1] + 3, P(x1, z1)[0] - 3, P(x1, z1)[1] - 3], fill=c)
    for i in range(1, int(z1 - z0)): d.line([P(x0 + .3, z0 + i), P(x1 - .3, z0 + i)], fill=tuple(int(v * .88) for v in c))
for a, b in (((-3, -10), (3, -10)), ((-3.4, 12), (3.4, 12)), ((-13.8, -9.6), (-7.2, -9.6)), ((6.6, -9.6), (13.8, -9.6)), ((-14, -3.8), (-14, 4.2)), ((14, -3.8), (14, 4.6)), ((33, -2.8), (33, 2.2)), ((-3.4, 20.6), (3.4, 20.6))):      # xóa vạch ở chỗ sàn liền nhau
    d.line([P(*a), P(*b)], fill=GO, width=9)
# miếu
tron(35.2, -20.6, 6.6, 5.4, (176, 172, 160), (110, 108, 104), 3); X, Y = C(35.2, -20.6); dd.ellipse([X - 5.7 * 4, Y - 4.5 * 4, X + 5.7 * 4, Y + 4.5 * 4], fill=255); dd.rectangle([*C(33.6, -17), *C(36.8, -15)], fill=255)
r(32.4, -24, 38, -19.8, LAM, VIENL, 3, True); [tron(x, -18.6, .5, .5, (250, 210, 90), (255, 250, 190), 2, True) for x in (31.4, 39)]
# ======================== nhà, đồ ========================
def nha(x0, z0, x1, z1, c=LAM, o=VIENL): r(x0, z0, x1, z1, c, o, 4, True); d.line([P(x0, (z0 + z1) / 2), P(x1, (z0 + z1) / 2)], fill=o, width=4)
nha(-26.6, -18.4, -12.6, -12.4); nha(18.4, -3.8, 30.4, -.2); nha(-32.4, 10, -17.4, 15.6); nha(23.4, 11.4, 34.4, 15.6, CU, VCU)
r(-35.4, -3.4, -25, .2, (150, 196, 96), (150, 120, 60), 3, True); [tron(x, 1, .8, .6, (240, 232, 196), VG, 2, True) for x in (-32, -29.6)]; tron(-23.4, .2, .8, .8, (190, 150, 90), VG, 2, True)
r(9.4, -19.4, 24, -17.4, (238, 230, 214), (120, 150, 210), 3, True); r(8, -16.6, 11, -12, (222, 184, 120), VG, 2, True); d.polygon([P(*p) for p in ((13.4, -13.8), (15.4, -15.6), (20.6, -15.6), (23, -13.8), (20.6, -12), (15.4, -12))], fill=(176, 126, 74), outline=VG); dd.polygon([C(*p) for p in ((13.4, -13.8), (15.4, -15.6), (20.6, -15.6), (23, -13.8), (20.6, -12), (15.4, -12))], fill=0)
for x, z in ((-37, 10.6), (-36.9, 12.6), (-14.8, 10.6), (-16.4, 11)): tron(x, z, .9, .8, (130, 180, 80), VG, 2, True)
for x, z in ((20.8, 12.2), (36.2, 12.4)): r(x - .8, z - .8, x + .8, z + .8, (150, 110, 76), VG, 2, True)
for x, z in ((-10.6, -1), (10.6, -1), (-4.6, 11), (4.6, 11), (-4.4, -11.2), (4.4, -11.2)):
    tron(x, z, .5, .5, (250, 214, 96), (255, 250, 190), 2, z > -11 and abs(z) < 12); r(x + .7 * (1 if x < 0 else -1) - .5, z + .5, x + .7 * (1 if x < 0 else -1) + .5, z + 2, (236, 242, 255), (80, 110, 200), 2)
for x, z in ((-20, -11.6), (27, .8)): r(x - 1.4, z - .5, x + 1.4, z + .5, (240, 150, 190), VG, 2, True)
# thuyền, sen, đá
def thuyen(x, z, w, h, mui=None):
    d.polygon([P(x + a * w, z + b * h) for a, b in ((-.5, 0), (-.34, -.5), (.34, -.5), (.5, 0), (.34, .5), (-.34, .5))], fill=(130, 84, 52), outline=(70, 40, 26))
    if mui: r(x - w * .28, z - h * .45, x + w * .28, z + h * .3, mui, (90, 110, 170), 2)
thuyen(14.4, 23, 12, 4, (240, 232, 214)); thuyen(-29, 23.4, 7, 2.4); thuyen(-12, 23.4, 6.4, 2.2)
for x, z in ((-39, -10), (-36, -14), (-33, -8), (-20, -6.6), (-17.6, 6.2), (-26, 7), (-39, 23), (-34, 26.6), (-22, 26.6), (-17, 24), (18, 27.4), (25, 24), (30, 27), (36, 24.4), (39.6, 18), (40, 10), (37, 9.4), (28, 7.6), (20, 7), (17, -6.4), (29, -8), (39.6, -8), (40, -14), (27, -14), (27, -23), (21, -25), (12, -24), (-12, -24), (10, 27), (-2, 28)): tron(x, z, 1.4, .9, (84, 164, 90), (46, 110, 66)); tron(x + .4, z - .2, .45, .45, (250, 170, 204))
# người trong trấn
NG = [(-19.6, -10.6, 'chủ quán trọ'), (12.4, -14.6, 'thợ thuyền'), (18, -10.8, 'thợ thuyền'), (-26.6, 1.4, 'người phơi sen'), (-25, 16.7, 'cô bán sen'), (22.4, 1.2, 'người kể chuyện'), (24.8, 17.4, 'ông lão'), (30.6, 17.2, 'người con'), (35.2, -18.2, 'người giữ miếu'), (4.8, 22.8, 'lái đò'), (-6, 4, 'trẻ con'), (7, -5, 'dân trấn')]
for x, z, _ in NG: tron(x, z, .5, .5, (255, 255, 255), (20, 60, 120), 2)
LOI = [([(0, -29), (0, -10), (0, 12), (0, 23)], 'bắc xuống bến'), ([(0, 1), (14, 2), (20, 3), (29.6, 3), (32, .9), (34.4, 0), (41, -.3)], 'sang cổng đông'), ([(35.2, -.4), (35.2, -9), (35.2, -17)], 'lên miếu'), ([(0, 15.7), (12, 15.7), (19.6, 15.7), (21.6, 17.4), (30, 17.4)], 'sang nhà ông lão'),
       ([(0, 15.7), (-8, 15.7), (-14, 15.8), (-15, 16.6), (-19, 17.8), (-30, 17.8), (-34, 17.4), (-33.8, 13.4), (-34, 6), (-34, 2.9), (-24, 2.7), (-14, 1.6), (0, 1.4)], 'vòng tây qua hàng sen, sân phơi'), ([(-10, -7), (-10, -10.6), (-20, -10.4)], 'vào quán trọ'), ([(9, -7), (9, -10.6), (18, -10.6)], 'vào xưởng thuyền')]
for ps, _ in LOI: d.line([P(*p) for p in ps], fill=(20, 80, 210), width=3, joint='curve')
chu(0, -28.6, 'lên Thác Ngân Hà\n(tạm khóa)', 12, (170, 40, 30)); chu(36.4, 5.8, 'sang Liên Hoa Trạch\n(mở được)', 12, (20, 110, 50)); chu(0, 26, 'xuống Bến đò Tây\n(tạm khóa)', 12, (170, 40, 30))
chu(-19.6, -17, 'QUÁN TRỌ'); chu(16.6, -19.2, 'XƯỞNG THUYỀN'); chu(24.4, -3.4, 'NHÀ DÂN'); chu(-30.2, -2.6, 'GIÀN PHƠI SEN'); chu(-25, 11.4, 'HÀNG SEN'); chu(29, 12, 'NHÀ ÔNG LÃO'); chu(35.2, -23.4, 'MIẾU'); chu(0, 4.4, 'QUẢNG TRƯỜNG GỖ')
for q in ((P(42, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – LIÊN HOA TRẤN (nhìn từ trên, 84 × 64 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Nâu: sàn gỗ, đi được.  Vàng nhạt: cầu tôi thêm.  Lam đậm: mái nhà.  Xanh: nước, không xuống được.  Chấm trắng: người.  Vạch xanh: lối đi.', fill=(200, 200, 210), font=F(14))
d.text((20, H - 40), 'Trấn an toàn, không có bãi quái. Nhân vật người chơi rộng khoảng 1 đơn vị, quảng trường rộng 28 × 22.', fill=(150, 230, 250), font=F(14))
DS = [(1, 0, 1.4, 685, 540), (2, -13.6, -15, 360, 130), (3, 22, -13.8, 1015, 245), (4, -24.4, -2, 200, 390), (5, -18.6, 12.6, 272, 600), (6, 21, -2, 1175, 340), (7, 33.4, 13.6, 1225, 640), (8, 35.2, -21.4, 1355, 100), (9, 11.6, 15.7, 940, 745), (10, 35.2, -8, 1360, 340), (11, -8.6, 15.7, 545, 700), (12, -34.3, 6.4, 90, 555), (13, 0, -20, 685, 190), (14, 39.6, -.3, 1470, 465), (15, 0, 22.6, 620, 838), (16, 17.4, 23, 900, 880), (17, 10.6, -3, 868, 330), (18, 2, -32.2, 800, 40), (19, -36, -28, 160, 60)]
for i, x, z, a, b in DS: so(d, i, *P(x, z))
K = 948 / 1536; ch = Image.open(G + 'ban_1.png').convert('RGB').resize((948, 632), Image.LANCZOS); dc = ImageDraw.Draw(ch)
for i, x, z, a, b in DS: so(dc, i, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1090)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o); d3.text((X2, 34), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Quảng trường gỗ', '2   Quán trọ', '3   Xưởng đóng thuyền', '4   Sân phơi lá sen, hạt sen', '5   Hàng bán sen', '6   Nhà dân', '7   Nhà ông lão, mái rêu', '8   Miếu trên đảo đá', '9   Cầu sang nhà ông lão (thêm)', '10  Cầu lên miếu (thêm)', '11  Cầu sang hàng sen (thêm)', '12  Cầu nối sân phơi (thêm)', '13  Lối bắc, lên Thác Ngân Hà', '14  Cầu đông, sang Liên Hoa Trạch', '15  Bến đò, xuống Bến đò Tây', '16  Thuyền mui vải có đèn', '17  Cột đèn treo cờ hoa sen', '18  Thác nước (cảnh nền)', '19  Cây hoa hồng, vách đá']
for i, t in enumerate(CHU): d3.text((X2 + (i // 10) * 470, 724 + (i % 10) * 31), t, fill=(225, 225, 235), font=F(18))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
# ======================== soát ========================
A = np.array(di) > 0; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; I = lambda x, z: (min(RZ * 4 - 1, int((z - ZN) * 4)), min(RX * 4 - 1, int((x - X0) * 4)))
l, _ = nd.label(tu > .5); g = l[I(0, 2)]
for ps, t in LOI:
    v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 40) if abs(p[0]) < 41]; print('lối', t, '- hẹp nhất', min(v), '- liền', all(l[I(*q)] == g for _, q in v))
print('người đứng vướng:', [(t, round(float(tu[I(x, z)]), 1)) for x, z, t in NG if l[I(x, z)] != g])
print('đi được', round(float((l == g).sum()) / 16), 'đơn vị vuông; khu bị tách:', [(int((l == k).sum()) / 16) for k in range(1, l.max() + 1) if k != g and (l == k).sum() > 16])
