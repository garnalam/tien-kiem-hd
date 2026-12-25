"""Bản phác bố cục 3D - Hắc Vực 10, Đầm Độc (anh chọn bản 1). py -X utf8 gen_ai/ban_do/hac_vuc/dam_doc/ve_ban_phac.py"""
from PIL import Image, ImageDraw, ImageFont
import random; R = random.Random(10)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 10, 20, 74; X0, ZN = -48, -36; RX, RZ = 96, 72; NEN = (22, 26, 32)
W, H = RX * S + 40, RZ * S + 96
pl = Image.new('RGB', (W, H), NEN); d = ImageDraw.Draw(pl)
P = lambda x, z: (OX + (x - X0) * S, OY + (z - ZN) * S)
def bau(x, z, a, b, c=None, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def tron(x, z, a, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a, Y - a, X + a, Y + a], fill=c, outline=o, width=w)
def da(ps, c, o=None, w=4): d.polygon([P(*p) for p in ps], fill=c); o and d.line([P(*p) for p in ps + ps[:1]], fill=o, width=w, joint='curve')
def net(ps, c, w): d.line([P(*p) for p in ps], fill=c, width=w, joint='curve')
def chu(x, z, t, s=13, c=(40, 34, 30), nen=(250, 248, 238)):
    X, Y = P(x, z); f = F(s, True); ls = t.split('\n'); w = max(d.textlength(l, font=f) for l in ls); d.rectangle([X - w / 2 - 5, Y - 3, X + w / 2 + 5, Y + len(ls) * (s + 3) + 2], fill=nen, outline=(90, 80, 70))
    for i, l in enumerate(ls): d.text((X - d.textlength(l, font=f) / 2, Y + i * (s + 3)), l, fill=c, font=f)
def so(dr, n, X, Y):
    dr.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(214, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); w = dr.textlength(t, font=f); dr.text((X - w / 2, Y - 9), t, fill=(255, 255, 255), font=f)
NUOC, DAT, VIEN, DA, VAN = (96, 108, 116), (188, 170, 180), (112, 98, 116), (78, 70, 92), (140, 110, 86)
d.rectangle([*P(-48, -36), *P(48, 36)], fill=NUOC)
for _ in range(60): x, z = R.uniform(-46, 46), R.uniform(-34, 34); bau(x, z, R.uniform(1.5, 4), R.uniform(.5, 1.2), (124, 104, 150))            # váng tím
# vách núi phía Kim (tây bắc), tuyết trên đỉnh, nước tuyết tan chảy xuống
da([(-48, -36), (-13, -36), (-17, -30), (-25, -25), (-35, -21), (-48, -19)], DA, (50, 44, 62)); da([(-48, -36), (-22, -36), (-27, -32), (-38, -29), (-48, -28)], (226, 230, 240))
for p in ([(-37, -30), (-36, -25), (-34, -20)], [(-30, -32), (-28, -27), (-27, -23)]): net(p, (214, 232, 246), 12)
da([(-13, -36), (48, -36), (48, -32), (30, -33), (8, -34)], DA); da([(-48, 27), (-38, 29), (-30, 36), (-48, 36)], DA, (50, 44, 62)); da([(48, 26), (38, 29), (32, 36), (48, 36)], DA, (50, 44, 62))
# bốn bãi đất khô
BO = dict(tay=[(-48, -18), (-36, -19), (-26, -16), (-22, -9), (-23, -2), (-29, 3), (-40, 2), (-48, 4)], giua=[(-14, -5), (-5, -9), (6, -8), (13, -3), (13, 4), (6, 11), (-3, 12), (-11, 8), (-15, 1)],
          dong=[(8, -17), (16, -22), (34, -24), (48, -22), (48, 3), (38, 4), (27, 3), (25, -5), (17, -8), (9, -10)], nam=[(-14, 20), (-4, 18), (8, 19), (18, 22), (27, 27), (26, 36), (-8, 36), (-12, 30), (-16, 25)])
for p in BO.values(): da(p, DAT, VIEN, 9)
# cầu ván trên cọc, có dây vịn
for x0, z0, x1, z1 in ((-24, -3.4, -13, 2), (12, -3, 26.4, 2.4), (-1.6, 10.6, 4, 19.4)):
    d.rectangle([*P(x0, z0), *P(x1, z1)], fill=VAN, outline=(70, 52, 44), width=3)
    if x1 - x0 > z1 - z0: [net([(x, z0), (x, z1)], (104, 80, 64), 2) for x in range(int(x0) + 1, int(x1) + 1)]
    else: [net([(x0, z), (x1, z)], (104, 80, 64), 2) for z in range(int(z0) + 1, int(z1) + 1)]
# nhà sàn, thang, giàn phơi sậy, sào đo nước, thuyền
d.rectangle([*P(18, -30), *P(29, -22.6)], fill=(176, 160, 124), outline=(70, 56, 46), width=4); net([(18, -26.4), (29, -26.4)], (120, 104, 80), 3); d.rectangle([*P(25, -22.6), *P(27.4, -19.6)], fill=(120, 92, 70)); tron(17, -24, 7, (255, 170, 60), (140, 80, 20))
d.rectangle([*P(35, -22.4), *P(44, -20.4)], fill=(206, 190, 140), outline=(70, 56, 46), width=3)
for x, z in ((-17, -27), (-11, -23), (-3, -25.6), (3, -20.6)): tron(x, z, 7, (64, 48, 44), (230, 226, 214), 2)
da([(-33, 14), (-27, 13), (-25, 15.6), (-28, 18), (-34, 17.4)], (110, 88, 72), (60, 46, 40), 3); tron(-24, 14, 4, (64, 48, 44))
tron(-2, 33.6, 6, (64, 48, 44)); tron(4.4, 33.6, 6, (64, 48, 44))
# sậy, liễu chết, bụi gai, đá
def say(x, z): X, Y = P(x, z); [d.line([X + a, Y, X + a - 3, Y - 16], fill=(226, 218, 196), width=2) for a in (-7, -3, 1, 5)]
for x, z in ((-44, -21), (-30, -18), (-20, -13), (-21, 4), (-34, 5), (-16, -8), (-8, -11), (9, -11), (15, 6), (8, 13), (-9, 12), (-18, 17), (-10, 17), (12, 18), (22, 21), (30, 30), (-14, 32), (30, 5), (42, 6), (46, -8), (12, -20), (33, -27), (-40, 24), (-22, 30), (40, 20), (-6, -30), (-44, 8), (34, 14), (20, 12), (-30, 24)): say(x, z)
for x, z, r in ((-41, 21, 30), (9.6, -29, 26), (44, -31, 20), (39, 23, 20)): tron(x, z, r, None, (60, 46, 52), 4); tron(x, z, 6, (60, 46, 52))
for x, z in ((-42, -4), (41, -14), (16, 31), (-6, 26), (33, -1)): tron(x, z, 7, (120, 84, 92), (70, 50, 58))
for x, z, a, b in ((-44, -12, 1.8, 1.2), (20, 33, 2, 1.3), (-3, 2, 1.4, 1), (45, 0, 1.6, 1.1), (-10, 23, 1.5, 1)): bau(x, z, a, b, DA, (50, 44, 62))
# vùng quái
bau(-36, -8, 11, 9, None, (238, 110, 30), 3); bau(-2, 26, 11.4, 6.6, None, (210, 56, 46), 3); bau(20, 29.6, 6.4, 5.4, None, (190, 40, 200), 4)
# lối đi
G = (30, 150, 64)
for v in ([(-47, -8), (-36, -8), (-24, -.6), (-13, -.6), (0, 1), (12, -.2), (26, -.2), (36, -6), (47, -8)], [(0, 1), (1.2, 11), (1.2, 19), (1.2, 35)], [(36, -6), (30, -14), (26.2, -20)], [(30, -14), (39, -18)], [(-36, -8), (-38, -16), (-30, -12)], [(1.2, 22), (-9, 27), (4, 31)], [(1.2, 24), (14, 26), (22, 30)], [(36, -6), (40, 0), (30, 0)]): net(v, G, 3)
for x, z in ((-39, -12), (-31, -5), (-41, -3), (-33, -13)): bau(x, z, 1.6, .6, (70, 96, 70), (255, 170, 90), 3)
for x, z in ((-9, 23), (-3, 28), (4, 23.6), (7, 29), (-7, 31)): tron(x, z, 9, (92, 110, 84), (255, 120, 120), 4)
tron(20, 29.6, 18, (104, 84, 128), (255, 110, 255), 5)
tron(21, -15, 9, (110, 225, 255), (10, 50, 110), 3); tron(39.6, -9, 9, (110, 225, 255), (10, 50, 110), 3); net([(39.6, -9), (41, 1)], (10, 50, 110), 2); net([(39.6, -9), (39.6, -19)], (10, 50, 110), 2)
chu(21, -13.4, 'Người Đo Nước'); chu(37, -14.6, 'Người Cắt Sậy\n(đi bãi sậy ↔ giàn phơi)', 12)
chu(-36, 1.6, 'BỜ TÂY: 4 rắn nước', 14, (170, 84, 10)); chu(-14, 13.6, 'BỜ NAM: 5 Thiềm Yêu', 14, (170, 30, 30)); chu(24, 22.6, 'Thiềm Vương (trùm nhỏ)', 13, (130, 20, 150))
chu(-34, -17.6, 'sang Cầu Vong Hồn (khóa)', 11); chu(1, 31.6, 'xuống Làng Bỏ Hoang (khóa)', 11); chu(41, -3.4, 'về Trại Lưu Đày', 12); chu(26, 5, 'bờ đông: không có quái', 12, (20, 110, 50)); chu(-32, -34, 'núi phía Kim, tuyết tan chảy xuống', 11)
for q in ((P(48, 0)[0] + 1, 0, W, H), (0, P(0, 36)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – ĐẦM ĐỘC (nhìn từ trên, 96 × 72 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Tím nhạt: bãi đất khô, đi và đánh được.  Nâu: cầu ván trên cọc.  Xám xanh: nước độc, không đi được.  Nét xanh lá: lối đi.  Viền cam, đỏ, tím: ba vùng quái.', fill=(205, 205, 200), font=F(13))
d.text((20, H - 19), 'Bầu xanh viền cam: rắn nước.  Chấm xanh viền đỏ: Thiềm Yêu.  Chấm tím to: Thiềm Vương.  Chấm xanh nhạt: người vẽ mới.  Vòng nâu: liễu chết.', fill=(150, 230, 250), font=F(14))
DS = [(1, -46, -11, 8, 118), (2, 1.2, 34, 214, 270), (3, 46, -4, 412, 128), (4, 23, -32, 318, 30), (5, 39.6, -24.4, 392, 58), (6, -7, -27, 168, 22), (7, -36, -26, 52, 36), (8, -18.6, -5.6, 126, 122), (9, 19, -5, 292, 122), (10, 1.2, 15, 214, 196), (11, -1, -3, 206, 150), (12, -30, 19, 78, 196), (13, -42, 17, 30, 228), (14, 12, 25, 262, 252)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421
ch = Image.open('gen_ai/ban_do/hac_vuc/y_tuong/dam_doc_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1000)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 1 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây sang Cầu Vong Hồn', '2  Lối nam xuống Làng Bỏ Hoang', '3  Lối đông về Trại Lưu Đày', '4  Nhà sàn mái sậy, đèn cam', '5  Giàn phơi sậy', '6  Hàng sào đo nước', '7  Vách núi, nước tuyết tan',
       '8  Cầu ván tây', '9  Cầu ván đông', '10 Cầu ván nam', '11 Cồn giữa, ngã ba', '12 Thuyền nan chìm nửa', '13 Liễu chết', '14 Bờ nam, bãi đánh quái']
for i, t in enumerate(CHU): d3.text((X2 + (i // 7) * 480, 726 + (i % 7) * 30), t, fill=(225, 225, 235), font=F(18))
for i, t in enumerate(('Đổi so với ảnh chốt: sào đo nước bỏ vải đỏ và nét giống chữ, chỉ khắc vạch; hai cọc lối nam bỏ vải đỏ; bụi gai không có hoa đỏ;', 'đỉnh vách tây bắc có tuyết để thấy nước từ núi Kim chảy xuống; bờ đông có nhà sàn là chỗ yên, quái chỉ ở bờ tây và bờ nam.')): d3.text((X2, 946 + i * 22), t, fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hac_vuc/dam_doc/ban_phac_bo_cuc.png'); print(o.size)
