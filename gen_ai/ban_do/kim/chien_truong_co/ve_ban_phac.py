"""Bản phác bố cục 3D - Kim 12, Chiến Trường Cổ (ảnh anh gửi 28/12/2026). py -X utf8 gen_ai/ban_do/kim/chien_truong_co/ve_ban_phac.py
Vẽ xong tự soát: đi bộ từ cổng đông tới chân bậc đá được không, theo từng lối."""
from PIL import Image, ImageDraw, ImageFont
import random, math
import numpy as np
from scipy import ndimage as nd
R = random.Random(12)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 74; X0, ZN = -45, -36; RX, RZ = 90, 66; NEN = (26, 24, 34)
W, H = RX * S + 40, RZ * S + 104
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
chan = Image.new('L', (RX * 4, RZ * 4), 0); dc_ = ImageDraw.Draw(chan); C = lambda x, z: ((x - X0) * 4, (z - ZN) * 4)      # lưới chặn, 4 ô = 1 đơn vị
def dg(ps, c, o=None, w=2, ch=False):
    d.polygon([P(*p) for p in ps], fill=c)
    if o: d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
    if ch: dc_.polygon([C(*p) for p in ps], fill=255)
def r(x0, z0, x1, z1, c, o=None, w=1, ch=False):
    d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
    if ch: dc_.rectangle([*C(x0, z0), *C(x1, z1)], fill=255)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def net(ps, c, w, ch=False):
    d.line([P(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint='curve')
    if ch: dc_.line([C(*p) for p in ps], fill=255, width=max(1, round(w * 4)), joint='curve')
def chu(x, z, t, s=13, c=(30, 28, 50), nen=(248, 248, 255)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls)
    d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(60, 60, 90))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
TUYET, LOI, DEN, DA, DAM, XUONG, GO, CO = (222, 225, 243), (244, 240, 238), (52, 50, 70), (104, 104, 128), (84, 84, 108), (214, 204, 186), (120, 88, 62), (58, 66, 118)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – CHIẾN TRƯỜNG CỔ (nhìn từ trên, 90 × 66 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Tuyết sáng: đi được khắp nơi.  Xám: vách đá, tường, không qua được.  Tím: khe nứt sâu, không qua được.  Đường xanh lá: các lối đi.', fill=(200, 200, 210), font=F(14))
r(-45, -36, 45, 30, TUYET)
# lối mòn: ven hồ ở phía đông, chân bậc đá ở phía tây
net([(45, -3), (38, -3.4), (31, -6), (28.6, -12), (28, -17)], LOI, 4.4); net([(38, -3.4), (32, 4), (28, 12), (18, 13)], LOI, 4.4); net([(-34.6, -13), (-33.6, -10), (-29, -8)], LOI, 5)
# vách bắc + thành cổ
dg([(-45, -36), (24, -36), (24, -26.6), (17, -26.2), (13, -24.4), (4.6, -24.4), (-2, -25.4), (-10, -26.6), (-20, -26.6), (-27.4, -25), (-29.4, -14), (-31.4, -13.6), (-31.4, -36), (-45, -36)], DA, DEN, 3, True)
dg([(-45, -36), (-38, -36), (-38, -13.6), (-41, -12), (-45, -11.4)], DA, DEN, 3, True)
r(23, -36, 45, -31, (168, 172, 196), None, 1, True); r(23, -31, 45, -25.6, (124, 124, 150), DEN, 3, True)
for i in range(11): r(23.4 + i * 2, -25.9, 24.5 + i * 2, -25.1, (150, 152, 178))
# bậc đá lên Kiếm Trủng
r(-38, -36, -31.4, -13.6, (176, 174, 196), DEN, 2)
for i in range(22): d.line([P(-37.8, -35.4 + i), P(-31.6, -35.4 + i)], fill=(128, 126, 152), width=2)
for x, z in ((-38.8, -28), (-30.6, -28), (-38.8, -19), (-30.6, -19), (-38.8, -13), (-30.4, -12.8)): tron(x, z, 7, (255, 206, 96), DEN)
# lò lửa, tháp gỗ, cần cẩu, tháp đá
r(5, -28.4, 12, -24.6, (92, 82, 92), DEN, 2); r(6.8, -26, 10.2, -24.4, (255, 150, 60), DEN, 2)
for x, z, a in ((2.4, -29.6, 2.3), (-.6, -26.4, 1.7)): r(x - a, z - a, x + a, z + a, GO, DEN, 2); d.line([P(x - a, z - a), P(x + a, z + a)], fill=DEN, width=2); d.line([P(x + a, z - a), P(x - a, z + a)], fill=DEN, width=2)
net([(16.6, -28), (21, -31.6)], GO, .7); tron(21, -31.6, 6, (90, 80, 84), DEN); r(26, -33.6, 31, -29, (146, 146, 172), DEN, 2)
# hồ băng
HO = [(31.4, -17), (34, -20.6), (45, -21), (45, -7.6), (39, -7.4), (34.4, -9.6), (31.6, -13)]
dg(HO, (150, 196, 222), (92, 130, 170), 3, True); [d.line([P(*a), P(*b)], fill=(226, 242, 250), width=2) for a, b in (((33, -14), (44, -17)), ((36, -19.6), (40, -9)), ((38, -13), (45, -11)))]
dg([(37, -13), (38.6, -14.6), (40.6, -13.4), (40.4, -11.4), (37.6, -11.4)], DA, DEN, 2)
# viền đá mép map
def vach(x, z, a, b=1.6):
    dg([(x - a, z + b), (x - a * .9, z - b), (x + a * .9, z - b), (x + a, z + b)], DA, DEN, 2, True); d.polygon([P(x - a * .92, z), P(x - a * .86, z - b - .5), P(x + a * .86, z - b - .5), P(x + a * .92, z)], fill=(248, 248, 254))
for v in ((-42, 10.4, 3.4, 2.4), (-42.6, 20, 2.6), (-40, 28, 5), (-21, 28.6, 4.2, 1.8), (-31, 29.2, 4), (-10, 29.6, 5, 1), (2, 29.8, 7, .9), (15, 29.4, 6, 1.2), (27, 28, 6, 2), (38, 25, 7, 3), (41, 17.6, 4), (42.4, 3.4, 3, 2.6), (43, 10.6, 2.2), (-43, -8, 2.4, 2), (-43.4, -1.6, 2, 1.8), (-43, 4, 2.4, 1.6), (41, -23.4, 4, 1.6), (30.4, -23.6, 2.4, 1.4)): vach(*v)
# khe nứt: hai đoạn, chừa lối hẹp ở giữa
T1 = [(-39, 9.4), (-33, 6.2), (-27.4, 3.6), (-24, .8), (-17.4, -1.4), (-14, -4.4), (-9.4, -6.2)]; T2 = [(-3.4, -9), (1.4, -12.4), (4.6, -15.2), (10, -16.6), (15, -19)]
N = [(T1, 2.2), (T2, 1.8), ([(-3.4, -9), (1.6, -7.4), (6, -8)], .9), ([(-24, .8), (-28, -1.8)], .8), ([(-14, -4.4), (-13, -8)], .8), ([(4.6, -15.2), (2.6, -18)], .7)]
for ps, w in N: net(ps, (166, 110, 230), w + .7, True)
for ps, w in N: net(ps, (44, 26, 74), w)
# vùng quái
for x, z in ((-29, .4), (-20, 3.6), (-12, -1.4), (0, -5), (6, -11.4), (10, -20.4), (-6, -14.6)): tron(x, z, 9, (92, 60, 140), (240, 220, 255), 3)
# xương quỷ
def suon(x, z, n, dai, goc, buoc=1.7):
    a = math.radians(goc); ux, uz = math.cos(a), math.sin(a)
    for i in range(n):
        k = dai * (1 - abs(i - (n - 1) / 2) / n * .7); px, pz = x + ux * buoc * i, z + uz * buoc * i
        net([(px - uz * -k * .5, pz - ux * k * .5), (px + ux * .5, pz + uz * .5), (px + uz * -k * .5, pz + ux * k * .5)], DEN, .85); net([(px - uz * -k * .5, pz - ux * k * .5), (px + ux * .5, pz + uz * .5), (px + uz * -k * .5, pz + ux * k * .5)], XUONG, .5)
    net([(x, z), (x + ux * buoc * (n - 1), z + uz * buoc * (n - 1))], XUONG, .5); dc_.line([C(x, z), C(x + ux * buoc * (n - 1), z + uz * buoc * (n - 1))], fill=255, width=round(dai * 4 * .8))
def dai_x(a, b): net([a, b], DEN, 1.7, True); net([a, b], XUONG, 1.2); [tron(*q, 11, XUONG, DEN) for q in (a, b)]
dg([(-22.4, -23.4), (-20.6, -26), (-16, -25), (-11.4, -21.6), (-11.6, -19), (-16, -19.6), (-21, -21)], XUONG, DEN, 3, True); net([(-21.4, -24.4), (-23, -28), (-20.4, -31)], DEN, 1.9); net([(-21.4, -24.4), (-23, -28), (-20.4, -31)], (190, 178, 160), 1.4)
for x, z in ((-17.6, -23.2), (-14, -21.4)): tron(x, z, 7, (52, 44, 54))
suon(-9, -22, 5, 4.6, 6, 2.0); suon(13, -8, 5, 5, 28, 2.1); dai_x((22, -3), (29, -.4)); suon(-34, 16, 3, 5, 6, 2.6); dai_x((-36.6, 13.6), (-39, 16.8)); dai_x((-19, 20.6), (-10.4, 15))
# cờ rách, trống
for x, z in ((-28, -9), (-26, 10), (31, 15), (25, -21), (18.6, -13), (-29, -22)): net([(x, z), (x + 2.4, z)], CO, 1.1); tron(x, z, 7, GO, DEN)
for x, z in ((-7, -26.2), (28.6, -25.4), (-30, -29)): r(x - 1, z - .4, x + 1, z + .5, CO, (226, 180, 80), 2)
dg([(17, 22), (19.6, 20.4), (22, 22), (21, 24.4), (18, 24.6)], (92, 74, 70), (226, 180, 80), 3, True)
# kiếm: to (chặn), nhỏ (đi xuyên qua)
TO = [(-16, -17.6), (-22, -11), (-29.6, -4), (-38, 0), (-35, 1.6), (-37.4, 5), (-12, -10.4), (-16, 5.4), (-29.4, 13), (-18, 12.4), (-10, 21.8), (8.6, 21), (13, 20), (24, 7.6), (20.4, -23.4), (24.6, -14.6), (27.2, -7.6), (15, -1.6), (10, -2.6), (15.6, 4.6), (18.4, 3.6), (14, 25), (40.6, 20.4), (-24, 24.4), (-36, -4.6)]
def kiem(x, z, k): X, Y = P(x, z); c = (86, 82, 100) if k > 1 else (128, 124, 142); d.line([X, Y - 9 * k, X, Y + 7 * k], fill=c, width=2 + (k > 1) * 2); d.line([X - 5 * k, Y - 3 * k, X + 5 * k, Y - 3 * k], fill=(150, 120, 72), width=2 + (k > 1))
G = (40, 176, 84)
LOI_DI = [([(44, -3), (38, -3.4), (31, 2.6), (16, 9.6), (2, 8), (-6.4, -1), (-6.2, -7.8), (-9, -14), (-22, -15.4), (-30, -11.6), (-34.6, -11)], 'giữa'), ([(38, -3.4), (31, -5), (28.6, -12), (23.4, -18), (18.4, -21.6), (6, -21), (-5, -17)], 'đông bắc'), ([(2, 8), (-8, 10), (-22, 9), (-33, 10.4)], 'nam')]
tat = [np.array(p) for ps, _ in LOI_DI for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 20)]
xa = lambda x, z: min(math.hypot(x - q[0], z - q[1]) for q in tat); trong = lambda x, z: chan.getpixel((min(RX * 4 - 1, int((x - X0) * 4)), min(RZ * 4 - 1, int((z - ZN) * 4)))) == 0
nho, thu = [], 0
while len(nho) < 95 and thu < 9000:
    thu += 1; x, z = R.uniform(-43, 42), R.uniform(-23, 28)
    if trong(x, z) and not (x < -29 and z < -10) and xa(x, z) > 2.2 and math.hypot(x + 1, z - 10) > 8 and all(math.hypot(x - a, z - b) > 2 for a, b in nho + TO): nho.append((x, z))
for q in nho: kiem(*q, 1)
for x, z in TO: kiem(x, z, 1.7); dc_.ellipse([*C(x - .35, z - .35), *C(x + .35, z + .35)], fill=255)
# tùng phủ tuyết
for x, z, a in ((-41, 25, 3.4), (-26.4, -32, 3), (-42.6, -14, 2), (-42, -22, 2.4), (36, -23.4, 2.2), (43, -24, 1.8)): tron(x, z, a * S, (212, 218, 236), (70, 78, 84), 3); tron(x, z, 5, GO)
for ps, _ in LOI_DI: net(ps, G, .25)
chu(-34.6, -34.6, 'lên Kiếm Trủng\n(chưa mở)', 12); chu(39, -5.8, 'sang Băng Hồ (chưa mở)', 12); chu(-1.6, -5.6, 'LỐI BĂNG QUA', 12, (20, 110, 50)); chu(24, -23.4, 'LỐI VÒNG', 12, (20, 110, 50)); chu(0, 12.6, 'BÃI TRỐNG ĐỂ ĐÁNH', 13); chu(-20, 7.4, 'KHE NỨT: 7 quỷ nhỏ', 13, (90, 40, 150))
for q in ((P(45, 0)[0] + 1, 0, W, H), (0, P(0, 30)[1] + 1, W, H), (0, 0, OX - 1, H)): d.rectangle(q, fill=NEN)
d.text((20, H - 24), 'Chấm tím: quỷ nhỏ (hình đã có).  Kiếm to: chặn đường.  Kiếm nhỏ: đi xuyên qua.  Chấm vàng: đèn lồng.', fill=(150, 230, 250), font=F(14))
# số: trên bản phác (x, z), trên ảnh (px, py)
DS = [(1, -34.7, -23, 160, 230), (2, -24, -20.6, 455, 215), (3, 8.4, -30, 900, 160), (4, 2.4, -33.2, 820, 40), (5, 36, -28.6, 1330, 130), (6, 42, -15.4, 1440, 350), (7, -30.6, 5.2, 210, 680), (8, -6.3, -4, 690, 455), (9, 24, -4.6, 1130, 465), (10, 33.6, 13, 1290, 720), (11, 19.6, 26.4, 1105, 905), (12, -36, 1.6, 100, 560), (13, 43, -1, 1450, 520), (14, 36, 27, 1420, 900), (15, -41, 21, 90, 880)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
goc = Image.open('gen_ai/ban_do/kim/y_tuong/chien_truong_co_chot_moi.png').convert('RGB'); K = 948 / goc.width; ch = goc.resize((948, round(goc.height * K)), Image.LANCZOS); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1060)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH BẠN GỬI (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1   Bậc đá lên Kiếm Trủng, đèn lồng hai bên', '2   Sọ quỷ có sừng, dài khoảng 11, kèm sườn', '3   Lò lửa trong vách, chỉ để nhìn', '4   Tháp canh gỗ, cần cẩu, chỉ để nhìn', '5   Tường thành cổ, cờ xanh viền vàng', '6   Hồ băng, không bước xuống được', '7   Khe nứt sâu, sáng tím, quỷ nhỏ trồi lên', '8   Chỗ khe hẹp lại, băng qua được',
       '9   Bộ sườn và xương dài', '10  Cờ rách bay theo gió', '11  Trống trận đổ', '12  Rừng kiếm: ' + f'{len(TO)} kiếm to, {len(nho)} kiếm nhỏ', '13  Lối mòn ven hồ, cổng sang Băng Hồ', '14  Đá phủ tuyết làm mép map', '15  Tùng phủ tuyết']
for i, t in enumerate(CHU): d3.text((X2 + (i // 8) * 480, 726 + (i % 8) * 31), t, fill=(225, 225, 235), font=F(18))
d3.text((X2, 988), 'Đổi so với ảnh: khe nứt tách làm hai đoạn, chừa lối băng qua ở giữa; bãi giữa rộng thêm để đánh quái;', fill=(150, 230, 250), font=F(15))
d3.text((X2, 1010), 'đầu đông bắc khe dừng sớm hơn để có lối vòng trước thành.', fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/kim/chien_truong_co/ban_phac_bo_cuc.png'); print(o.size, 'kiem nho', len(nho))
# ======================== soát lối đi (người rộng 0,9) ========================
A = np.array(chan) > 0; tu = nd.distance_transform_edt(~A) / 4; ok = tu > .45; I = lambda x, z: (int((z - ZN) * 4), int((x - X0) * 4))
def toi(ok_): l, _ = nd.label(ok_); a, b = l[I(44, -3)], l[I(-34.6, -11.6)]; return a > 0 and a == b
def bit(x0, x1, z0, z1): q = ok.copy(); (a, b), (c, e) = I(x0, z0), I(x1, z1); q[a:c, b:e] = False; return q
print('dong -> bac da:', toi(ok), '| chi lối giữa:', toi(bit(14, 24, -25, -18)), '| chỉ lối vòng:', toi(bit(-10, -3, -12, -4)), '| bịt cả hai:', toi(bit(14, 24, -25, -18) & bit(-10, -3, -12, -4)))
for ps, t in LOI_DI: v = [(round(float(tu[I(*p)]) * 2, 1), tuple(np.round(p, 1).tolist())) for a, b in zip(ps, ps[1:]) for p in np.linspace(a, b, 25)]; print('lối', t, 'hẹp nhất', min(v))
