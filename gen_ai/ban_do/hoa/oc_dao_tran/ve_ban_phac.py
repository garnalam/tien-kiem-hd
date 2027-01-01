"""Bản phác bố cục 3D - Hỏa 07, Ốc Đảo trấn (user chọn Bản 1). python -X utf8 ve_ban_phac.py   Vẽ xong tự soát lối đi và chỗ người đứng."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__)) + '/'
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 13, 20, 74; X0, ZN = -42, -34; RX, RZ = 84, 64; W, H = RX * S + 40, RZ * S + 124; NEN = (34, 36, 44)
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl); P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
di = Image.new('L', (RX * 4, RZ * 4), 0); dd = ImageDraw.Draw(di); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)
def r(x0, z0, x1, z1, c, o=None, w=2, can=True):
    d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w); can and dd.rectangle([*C(x0, z0), C(x1, z1)[0] - 1, C(x1, z1)[1] - 1], fill=0)
def tron(x, z, a, b, c, o=None, w=2, can=True):
    X, Y = P(x, z); d.ellipse([X - a * S, Y - b * S, X + a * S, Y + b * S], fill=c, outline=o, width=w)
    if can: X, Y = C(x, z); dd.ellipse([X - a * 4, Y - b * 4, X + a * 4, Y + b * 4], fill=0)
def chu(x, z, t, s=12, c=(60, 30, 20)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 4, Y - 2, X + w / 2 + 4, Y + len(ls) * (s + 3) + 1], fill=(250, 246, 236)); [d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f) for i, l in enumerate(ls)]
def so(dr, n, X, Y): dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); dr.text((X - dr.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
CAT, DA, VD, DO, VDO, NUOC, NHA, VN, NHO, VNH = (238, 194, 128), (206, 184, 160), (168, 142, 120), (178, 86, 70), (120, 50, 44), (64, 150, 178), (206, 146, 100), (120, 70, 44), (140, 186, 74), (90, 62, 40)
r(-42, -34, 42, 30, CAT, can=False); dd.rectangle([*C(-40.5, -26), *C(40.5, 28.6)], fill=255)
r(-42, -34, 42, -29, (244, 210, 160), can=False); tron(1, -33, 13, 4.6, NUOC, (110, 150, 80), 5); r(-42, -29, -5.6, -24.6, DO, VDO); r(5.6, -29, 42, -24.6, DO, VDO); dd.rectangle([*C(-5.4, -29), *C(5.4, -24)], fill=255)
for x, z, a, b in ((-37, 28.6, 7, 3.4), (-27, 30, 7, 3), (-40, 24.6, 3.4, 2.4), (38, 27, 6, 4.4), (28, 29.6, 7, 2.8), (18.6, 30.2, 5, 1.6)): tron(x, z, a, b, DO, VDO)
# ---- nền đá: đường nam, quảng trường, hai lối dọc mương ----
for q in ((-5, 3, 5, 30), (-9, -13, 9, 6), (-13, -9.6, 13, 5), (-4.8, -24, 4.8, -13)): r(*q, DA, can=False)
for x in np.arange(-13, 13.1, 2): d.line([P(x, -9.6), P(x, 5)], fill=VD)
for z in np.arange(-24, 30, 2): d.line([P(-4.8, z), P(4.8, z)], fill=VD)
r(-1.4, -30, 1.4, -8.4, NUOC, (232, 214, 184), 4); r(-5, -8.8, 5, 1.6, (222, 200, 168), VN, 3); r(-3.6, -7.4, 3.6, .2, NUOC, can=False); r(-1.6, 1.6, 1.6, 3.2, (236, 220, 190), VN, 2)
for z in (-18.4,): r(-2.2, z - 1, 2.2, z + 1, (244, 226, 180), VN, 3, False); dd.rectangle([*C(-2.2, z - 1), *C(2.2, z + 1)], fill=255)                    # phiến đá bắc qua mương (thêm)
def nha(x0, z0, x1, z1): r(x0, z0, x1, z1, NHA, VN, 4); d.rectangle([P(x0 + .8, z0 + .8), P(x1 - .8, z1 - .8)], outline=(236, 190, 140), width=3)
def gian(x0, z0, x1, z1):                                                    # giàn nho: đi dưới bóng được, chỉ cột là chắn
    r(x0, z0, x1, z1, NHO, VNH, 3, False)
    for x in (x0 + .3, x1 - .3):
        for z in (z0 + .3, z1 - .3): tron(x, z, .35, .35, VNH)
nha(-23.4, -21, -11.4, -14.4); gian(-33.6, -20.4, -23.6, -13.6); nha(17.6, -21.6, 31, -14); gian(11.6, -20, 17.4, -14); nha(-34, -8.4, -23.8, -1); gian(-40.6, -8, -34.2, 0); nha(24, -9.4, 36.6, -2); gian(19, -8, 23.8, -1.4); nha(21, 7, 33, 13.6); gian(15.4, 7.4, 20.8, 14)
r(-39.6, 4, -25.6, 11.4, (134, 160, 70), VNH, 4); [tron(x, z, 1, .8, (70, 140, 60), (40, 90, 40), 2) for x, z in ((-36.6, 6.2), (-32.4, 8.6), (-28.6, 6.4), (-35.4, 9.6), (-29, 9.6))]
for x, z in ((-20.6, -13.6), (14.4, -13), (19.6, -13.2), (-26, 0), (22, -.6), (24, 14.8)): r(x - 1.5, z - .5, x + 1.5, z + .5, (170, 112, 66), VN, 2)
for x, z in ((-24, -13.4), (28, -13), (30, -13), (-22.8, -.4), (30.6, -1), (32, 15), (34, 14.4)): tron(x, z, .9, .7, (176, 104, 72), VN)
for x, z in ((-10.6, -8.4), (10.6, -8.4), (-10.6, 3.8), (10.6, 3.8)): tron(x, z, .8, .8, (255, 190, 70), (150, 80, 30), 3)
for x, z in ((-6.2, -22), (6.2, -22), (-6.4, 21.4), (6.4, 21.4)): r(x - .7, z - .7, x + .7, z + .7, (180, 40, 44), (240, 200, 90), 2)
tron(-15.6, -3.6, 2.6, 1.3, (170, 116, 66), VN, 3); r(16.4, 17.2, 19.6, 18.8, (170, 50, 50), (240, 200, 90), 2)
for i in range(18): x = -40 + i * 4.8; abs(x) > 8 and tron(x, -27.4, 1.5, 1.2, (244, 196, 56), (180, 130, 30)); abs(x) > 9 and tron(x + 2.3, -25.4, 1.1, .8, (222, 90, 120), (150, 50, 80))
for x, z in ((-40, 19), (39.6, 20), (30, 24.6), (39.8, 5.4)): tron(x, z, 1.8, 1.4, (222, 90, 120), (150, 50, 80))
NG = [(9.6, -4.6, 'trưởng trấn giữ bể nước'), (-9.6, -1.6, 'người gánh nước'), (-15.4, -.9, 'người dắt lạc đà'), (22.4, -11.8, 'người phơi nho khô'), (-31.4, 13, 'người trồng dưa'), (-16.6, -12.6, 'bà già ngồi hiên'), (22.6, 15.8, 'chủ nhà bán nho'), (-7.6, 11, 'trẻ con'), (26.4, .8, 'dân trấn')]
for x, z, _ in NG: tron(x, z, .5, .5, (255, 255, 255), (20, 60, 120), 2, False)
LOI = [([(0, 29), (0, 5), (7.2, 5), (7.2, -8), (3.4, -12), (3.4, -28)], 'nam lên bắc'), ([(3.4, -18.4), (-3.4, -18.4), (-3.4, -12), (-7.2, -8), (-7.2, 5), (0, 5)], 'vòng tây quanh bể'), ([(-6.4, 0), (-20, 1.4), (-22, 2), (-41 + 1.6, 1.9)], 'sang nhà tây'), ([(-22, 2), (-22.6, 13.4), (-32, 13.4)], 'ra ruộng dưa'), ([(-7.2, -9), (-11, -11.4), (-28, -11.6), (-28.6, -17)], 'lên nhà tây bắc, dưới giàn nho'),
       ([(7.2, -9), (11, -11.4), (30, -11.4)], 'lên nhà phơi nho'), ([(6.6, 0), (17, 1.6), (37.6, 1)], 'sang nhà đông'), ([(0, 16), (18, 16), (30, 16.4)], 'sang nhà đông nam')]
for ps, _ in LOI: d.line([P(*p) for p in ps], fill=(20, 80, 210), width=3, joint='curve')
chu(17, -33, 'Hồ (cảnh nền)', 12); chu(-11, -33.4, 'lên Ốc đảo Lục Châu\n(mở được)', 12, (20, 110, 50)); chu(0, 26.4, 'xuống Trạm Lạc Đà\n(tạm khóa)', 12, (170, 40, 30))
chu(-17.4, -19.4, 'NHÀ TÂY BẮC'); chu(24.4, -20, 'NHÀ PHƠI NHO KHÔ'); chu(-29, -6.6, 'NHÀ TÂY'); chu(30.4, -7.6, 'NHÀ ĐÔNG'); chu(27, 8.6, 'NHÀ ĐÔNG NAM'); chu(-32.6, 7, 'RUỘNG DƯA'); chu(0, -4.4, 'BỂ NƯỚC'); chu(0, 8, 'QUẢNG TRƯỜNG')
for q in ((P(42, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ỐC ĐẢO TRẤN (nhìn từ trên, 84 × 64 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(17, True))
d.text((20, 42), 'Vàng: cát, đi được.  Xám hồng: đá lát.  Cam: mái nhà.  Xanh lá: giàn nho, đi dưới bóng được.  Chấm trắng: người.  Vạch xanh: lối đi.', fill=(200, 200, 210), font=F(14))
d.text((20, H - 40), 'Trấn an toàn, không có quái. Nhân vật người chơi rộng khoảng 1 đơn vị, quảng trường rộng 26 × 18.', fill=(150, 230, 250), font=F(14))
DS = [(1, 'Bể nước đá, bậc lên xem nước', 4.2, -1, 785, 480), (2, 'Mương nước từ hồ chảy về', 0, -14.6, 773, 340), (3, 'Phiến đá bắc qua mương (thêm)', 0, -18.4, 773, 284), (4, 'Nhà tây bắc, giàn nho', -12.6, -16, 440, 250), (5, 'Nhà phơi nho khô, tường lỗ', 29.6, -16, 1215, 260), (6, 'Nhà tây, giàn nho', -25, -3, 250, 480), (7, 'Nhà đông, giàn nho', 35, -4, 1390, 440),
      (8, 'Nhà đông nam, giàn nho', 31.6, 12, 1230, 720), (9, 'Ruộng dưa có rào', -26.8, 10, 170, 660), (10, 'Lạc đà hai bướu chở nước', -18.6, -4.6, 485, 440), (11, 'Chó ngủ trên thảm', 18, 18, 1112, 853), (12, 'Bốn chậu lửa', 10.6, 3.8, 915, 550), (13, 'Cột cờ đầu đường', -6.4, 21.4, 634, 850), (14, 'Lối bắc, lên Lục Châu', 3.4, -25.6, 830, 215), (15, 'Đường nam, xuống Trạm Lạc Đà', 0, 21, 760, 930), (16, 'Hàng cây vàng, bụi hoa đỏ', -24, -27.4, 350, 80), (17, 'Đá đỏ chắn góc nam', -37, 28, 110, 940)]
for i, t, x, z, a, b in DS: so(d, i, *P(x, z))
K = 948 / 1536; ch = Image.open(G + 'ban_1.png').convert('RGB').resize((948, 632), Image.LANCZOS); dc = ImageDraw.Draw(ch); [so(dc, i, a * K, b * K) for i, t, x, z, a, b in DS]
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1070)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o); d3.text((X2, 34), 'BẢN 1 ANH ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for i, v in enumerate(DS): d3.text((X2 + (i // 9) * 470, 724 + (i % 9) * 34), f'{v[0]}   {v[1]}', fill=(225, 225, 235), font=F(18))
o.save(G + 'ban_phac_bo_cuc.png'); print(o.size)
A = np.array(di) > 0; tu = nd.distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] / 4; I = lambda x, z: (min(RZ * 4 - 1, int((z - ZN) * 4)), min(RX * 4 - 1, int((x - X0) * 4))); l, _ = nd.label(tu > .5); g = l[I(0, 8)]
for ps, t in LOI:
    v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 40) if p[1] < 27.6 and p[1] > -27.6]; print('lối', t, '- hẹp nhất', min(v), '- liền', all(l[I(*q)] == g for _, q in v))
print('người đứng vướng:', [(t, round(float(tu[I(x, z)]), 1)) for x, z, t in NG if l[I(x, z)] != g]); print('khu bị tách:', [int((l == k).sum()) / 16 for k in range(1, l.max() + 1) if k != g and (l == k).sum() > 16])
