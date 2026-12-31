"""Mặt bằng Thành Lũy Hắc Biên (user chọn Bản 2, 31/12/2026).  python -X utf8 gen_ai/ban_do/kim/thanh_luy_hac_bien/ve_ban_phac.py   (ở thư mục project)"""
t_ = open('gen_ai/ban_do/tho/doi_bac_thang/ve_ban_phac.py', encoding='utf8').read(); t_ = t_[t_.index('import math'):t_.index("d.rectangle([*P(-48, -42)")]
for a, b in (('S, OX, OY = 12, 20, 78; W, H = 96 * S, 84 * S', 'S, OX, OY = 12, 20, 78; W, H = 96 * S, 100 * S'), ('(z + 42) * S', '(z + 50) * S')): assert a in t_ and b; t_ = t_.replace(a, b)
exec(t_)                                                               # đồ nghề vẽ dùng chung với bản phác Đồi Bậc Thang
DTIM, DTIM2, TUYET, GACH, GACH2, TUONG, TUONG2, VANG, GO_, BANG, LINH = (112, 98, 124), (92, 78, 106), (214, 220, 234), (150, 148, 160), (126, 124, 138), (74, 72, 86), (48, 46, 58), (222, 172, 66), (122, 84, 54), (150, 206, 232), (52, 62, 108)
hv = lambda x0, z0, x1, z1, c, o=None, w=3: d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
hv(-48, -50, 48, 2, DTIM); hv(-48, 22, 48, 50, TUYET); DAT, DA = (146, 130, 152), (104, 90, 116)
for _ in range(700): X, Y = P(R.uniform(-48, 48), R.uniform(-50, -8)); d.line([(X, Y), (X + 4, Y - 3)], fill=R.choice([DTIM2, (128, 114, 138), (170, 164, 186)]), width=2)
BAC_ = [(0, 4), (0, -8), (.6, -20), (-1, -34), (0, -51)]; duong(BAC_, 4)
d.line([P(*p) for p in cong([(-48, -27), (-36, -28.6), (-27, -23.6), (-12, -24), (-5, -21)])], fill=(150, 70, 200), width=9); d.line([P(*p) for p in cong([(6, -23), (16, -21.6), (27, -25), (40, -27.6), (48, -26)])], fill=(150, 70, 200), width=9)      # vết nứt
for x, z in ((-41, -31.4), (13, -45)): [d.arc([*P(x + i * 1.5 - 1.6, z - 2.2), *P(x + i * 1.5 + 1.6, z + 2.4)], 180, 340, fill=(232, 226, 214), width=6) for i in range(5)]
for x, z in ((-9, -14), (-14, -39.6), (9, -13), (11.6, -37), (-45, -9.6), (44, -10), (-7, -44), (8, -28), (46, -34), (-20, -47)): d.line([P(x, z + 1), P(x + .3, z - 1.4)], fill=(56, 52, 64), width=5); d.line([P(x - .8, z - .6), P(x + 1, z - .5)], fill=(56, 52, 64), width=4)
for x, z, a in ((-46, -48, 3), (46, -48.6, 2.8), (-46.6, -20, 2), (46.6, -22, 2), (22, -47.6, 1.8)): tron(x, z, a, a * .7, (96, 90, 104), (60, 54, 70), 3)
# hào cọc nhọn sát chân tường
for s in (-1, 1):
    x0, x1 = (-48, -5.4) if s < 0 else (5.4, 48); hv(x0, -8, x1, -1, (70, 60, 82)); [d.line([P(x0 + 1 + i * 1.7, -2.4 - (i % 3) * 1.6), P(x0 + 1.7 + i * 1.7, -4.4 - (i % 3) * 1.6)], fill=(176, 146, 108), width=5) for i in range(int((x1 - x0) / 1.7) - 1)]
# tường ngoài, hai tháp cổng, cánh cổng, hàng đuốc
hv(-48, -1, -4.4, 4.4, TUONG, TUONG2, 5); hv(4.4, -1, 48, 4.4, TUONG, TUONG2, 5)
for x in range(-47, 48, 3): (hv(x, -1.4, x + 1.5, -.2, (190, 194, 208)) if abs(x + .7) > 5.6 else None)
for x in (-9.6, 9.6): hv(x - 4, -2, x + 4, 5.6, (92, 90, 106), TUONG2, 5); hv(x - 3, -1.2, x + 3, 3.4, VANG, (140, 96, 30), 4); d.line([P(x - 3, 1), P(x + 3, 1)], fill=(140, 96, 30), width=3)
for x, a in ((-4.4, -2.6), (4.4, 2.6)): d.line([P(x, 3.4), P(a, 7.6)], fill=(104, 62, 36), width=13)
hv(-48, 4.4, 48, 20, GACH); [d.line([P(x, 4.6), P(x, 20)], fill=GACH2, width=1) for x in range(-47, 48, 2)]; [d.line([P(-48, z), P(48, z)], fill=GACH2, width=1) for z in range(6, 20, 2)]
for x, a in ((-4.4, -3), (4.4, 3)): d.line([P(x, 4), P(a, 8.4)], fill=(104, 62, 36), width=13)
hv(-4.4, -8, 4.4, 4.6, DAT); hv(-48, 20, -5.6, 21.6, TUONG, TUONG2, 4); hv(5.6, 20, 42, 21.6, TUONG, TUONG2, 4)
hv(-4.6, 20, 4.6, 31.6, (176, 174, 186), (90, 88, 102), 4); [d.line([P(-4.6, 20.6 + i * .8), P(4.6, 20.6 + i * .8)], fill=(120, 118, 132), width=2) for i in range(14)]; [hv(x - .7, 19.6, x + .7, 32.4, VANG, (140, 96, 30), 3) for x in (-5.4, 5.4)]
pg([(-4, 32), (4, 32), (4.6, 51), (-4.6, 51)], (168, 164, 178))
def lua(x, z): tron(x, z, 1, .9, (92, 66, 40), (50, 36, 26)); tron(x, z, .6, .55, (255, 150, 40))
for x in (-44, -36, -28, -20, 20, 28, 36): lua(x, 5.6)
for x in (-40, -30, -20, -11, 11, 20, 30): lua(x, 20.6)
for x, z in ((-8, 13), (8, 13)): tron(x, z, 1.7, 1.6, VANG, (110, 76, 30), 3); tron(x, z, 1, .95, (255, 140, 40))
# đồ trên sân tường
tron(-32, 12.6, 3.2, 2.6, (150, 88, 54), (70, 40, 24), 4); tron(-32, 12.6, 2.2, 1.7, (232, 218, 188), (140, 100, 60), 2)
hv(24, 8.6, 31, 15.4, GO_, (64, 42, 28), 5); hv(25.2, 9.6, 29.8, 13.6, VANG, (140, 96, 30), 4)
for x, z in ((-20, 9.4), (17, 9.4)): hv(x - 2, z - .6, x + 2, z + .6, GO_, (64, 42, 28)); [d.line([P(x - 1.6 + i * .8, z), P(x - 1.6 + i * .8, z - 1.8)], fill=(236, 238, 246), width=4) for i in range(5)]
for s in (-1, 1):
    for i in range(5):
        for j in range(2): tron(s * (11.6 + i * 1.7), 14.4 + j * 2, .55, .55, LINH, (210, 214, 230))
# vách băng phía đông, cổng sau
pg([(48.5, 4.6), (45, 6), (44, 9), (48.5, 10)], (120, 128, 148), (80, 86, 104)); pg([(48.5, 17), (42, 18.4), (41, 24), (43.6, 30), (42, 38), (45, 44), (44, 50.5), (48.5, 50.5)], (120, 128, 148), (80, 86, 104), 4); [d.line([P(45.4 + i, 20 + i * 3), P(45.4 + i, 28 + i * 4)], fill=BANG, width=9) for i in range(3)]
hv(38.4, 4.4, 43.4, 8, TUONG, TUONG2, 5); hv(39.8, 5.4, 42, 8, (34, 32, 42), VANG, 4); duong([(41, 8.6), (42, 12), (45.4, 14), (49, 14.6)], 1.7)
# trại dưới: lò rèn bên tây, lều bên đông
pg([(-48.5, 24), (-45, 25), (-43.6, 34), (-45, 44), (-40, 50.5), (-48.5, 50.5)], (120, 128, 148), (80, 86, 104), 4)
hv(-38, 25.6, -24, 33, GO_, (64, 42, 28), 4); hv(-37, 24.6, -25, 28.6, VANG, (140, 96, 30), 4); hv(-41.6, 27, -38, 33, (104, 100, 112), (60, 58, 70), 4); hv(-34, 30.4, -28, 33, (255, 150, 50), (120, 60, 30), 3)
d.line([P(*p) for p in cong([(-13, 27), (-14, 33), (-20, 39), (-30, 43), (-38, 47)])], fill=(92, 66, 48), width=13); d.line([P(*p) for p in cong([(-13, 27), (-14, 33), (-20, 39), (-30, 43), (-38, 47)])], fill=TUYET, width=6)
for x, z in ((-14, 32.6), (-20.6, 39.2), (-26, 41.6)): hv(x - 1.8, z - 1.1, x + 1.8, z + 1.1, (96, 66, 46), (52, 34, 24), 4); tron(x, z, 1.2, .7, (40, 38, 46))
for x, z, a, b in ((18, 27, 5.4, 3), (32.6, 31.6, 5.4, 3.4), (26, 43, 5.6, 3.4)): pg([(x - a, z + b), (x - a, z - b), (x + a, z - b), (x + a, z + b)], (228, 218, 198), (150, 116, 70), 4); d.line([P(x - a, z), P(x + a, z)], fill=(170, 136, 84), width=4)
tron(17, 36.4, 2, 1.7, (104, 100, 106), (60, 58, 66), 3); tron(17, 36.4, 1.1, .9, (255, 140, 40)); hv(8.6, 25.4, 12, 26.6, GO_, (64, 42, 28)); [d.line([P(9 + i * .8, 26), P(9 + i * .8, 24.2)], fill=(250, 250, 255), width=4) for i in range(4)]
for x, z in ((-10, 45), (-42, 38.6), (38.6, 40), (40, 45.6), (13, 47), (36, 25.4)): tron(x, z, 2, 1.8, (76, 112, 112), (40, 66, 74), 3); tron(x - .4, z - .4, 1, .8, (236, 242, 250))
for x, z in ((-7.6, 34), (7.6, 34), (-7.6, 23.6), (7.6, 23.6)): hv(x - .5, z - 1.3, x + .5, z + 1.3, LINH, VANG, 3)
# vùng quái
C, L_, B = (226, 120, 24), (214, 48, 44), (24, 92, 206); LEO, QN, HV_ = 'YÊU THÚ LEO TƯỜNG', 'QUỶ NHỎ', 'LÍNH HẮC VỰC'
VUNG = [(-30, -15.6, 14, 6.2, L_, LEO, 10), (30, -15.6, 14, 6.2, L_, LEO, 10), (-18.4, -31.6, 10, 5.4, C, QN, 9), (19, -32.4, 10.4, 5.4, C, QN, 9), (-35, -42, 11, 5.8, B, HV_, 9), (34.4, -42.6, 11, 5.6, B, HV_, 9)]
for x, z, a, b, c, t, n in VUNG:
    for k in range(0, 360, 10): d.line([P(x + a * math.cos(math.radians(k + i)), z + b * math.sin(math.radians(k + i))) for i in (0, 6)], fill=c, width=5)
    for k in range(n): g = k * 6.283 / n + .4; tron(x + a * .78 * math.cos(g), z + b * .7 * math.sin(g), .6, .6, c, (255, 255, 255))
    chu(x, z, f'{t}: {n} con', 13, (255, 255, 255), c)
NG = [(-3, 9.6), (-27.4, 14), (33, 14), (38, 10.6), (-31, 34.4), (-23, 34.2), (19.6, 38), (5.6, 44)]
for x, z in NG: tron(x, z, .75, .75, (255, 255, 255), (30, 90, 60), 3)
for o in ((0, 0, RONG, OY - 1), (0, OY + H + 1, RONG, CAO), (0, 0, OX - 1, CAO), (OX + W + 1, 0, RONG, CAO)): d.rectangle(o, fill=(34, 36, 44))
d.text((20, 12), 'BẢN PHÁC BỐ CỤC – THÀNH LŨY HẮC BIÊN (nhìn từ trên, 96 × 100 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(20, True))
d.text((20, 44), 'Tím: đất chết ngoài thành, có quái.  Xám: sân tường trên cao.  Trắng: trại dưới chân tường. Trong thành không có quái.', fill=(200, 200, 210), font=F(14))
chu(-14, -48, 'sang Cầu Vong Hồn, Hắc Vực (tạm khóa)'); chu(41.4, 1.6, 'ra Hẻm Băng Lăng\n(tạm khóa)'); chu(-15, 47.8, 'xuống Doanh Trại\nThiên Cương Môn (mở)')
DS = [(1, 0, 46.6, 415, 1000), (2, 0, 27, 420, 965), (3, 0, 16.4, 700, 890), (4, 0, 2, 708, 560), (5, 9.6, 1.4, 922, 400), (6, -32, 12.6, 225, 780), (7, 27.5, 11.6, 1170, 650), (8, 40.8, 6.8, 1390, 730), (9, 16.4, 15.4, 1000, 890), (10, -31, 27, None, None), (11, -20.6, 39.2, None, None), (12, 32.6, 31.6, None, None), (13, 17, 36.4, None, None), (14, -20, -5, 180, 480), (15, 0, -24, 640, 300), (16, -9, -24, 480, 330)]
DS[0] = (1, 0, 46.6, None, None); DS[1] = (2, 0, 27, 700, 1005)
for n, x, z, a, b in DS: so(*P(x, z), n)
X0 = OX + W + 30; ch = Image.open('gen_ai/ban_do/kim/thanh_luy_hac_bien/ban_2.png').convert('RGB'); K = 920 / 1536; im.paste(ch.resize((920, 613), Image.LANCZOS), (X0, OY)); d.text((X0, 44), 'BẢN 2 ANH ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for n, x, z, a, b in DS: a and so(X0 + a * K, OY + b * K, n)
duoi = Image.open('gen_ai/ban_do/kim/thanh_luy_hac_bien/anh_goc.png').convert('RGB').crop((0, 660, 1536, 1024)).resize((920, 218), Image.LANCZOS); Y1 = OY + 613 + 8; im.paste(duoi, (X0, Y1))      # trại dưới lấy từ ảnh gốc
for n, a, b in ((1, 710, 985), (10, 300, 820), (11, 400, 930), (12, 1290, 850), (13, 1028, 890)): so(X0 + a * K, Y1 + (b - 660) * K, n)
CHU = ['Lối nam: xuống Doanh Trại, đi được ngay', 'Bậc đá lớn lên sân tường, hai bên đèn vàng', 'Sân tường: chỗ nghỉ, không có quái', 'Cổng lớn mở sẵn, cánh gỗ đầu sư tử', 'Hai tháp cổng mái vàng, hàng đuốc trên tường', 'Trống trận', 'Tháp canh có lửa hiệu', 'Cổng sau: ra Hẻm Băng Lăng, tạm khóa', 'Hàng lính cầm thương đứng giữ cổng', 'Lò rèn, ống khói, thợ rèn', 'Đường ray, xe goòng chở than', 'Lều lính, thùng hàng', 'Bếp lửa, lính bị thương ngồi nghỉ', 'Hào cọc nhọn sát chân tường, không vào được', 'Đường đá ra Hắc Vực, đi an toàn', 'Vết nứt tím, xương thú, kiếm gãy']
Y2 = Y1 + 218 + 20
for i, t in enumerate(CHU): X, Y = X0 + 12 + i % 2 * 470, Y2 + i // 2 * 30; so(X + 4, Y + 10, i + 1); d.text((X + 26, Y), t, fill=(225, 225, 235), font=F(16))
Y = Y2 + 8 * 30 + 10; N = {}
for v in VUNG: N[v[5]] = N.get(v[5], 0) + v[6]
d.text((X0, Y), f'QUÁI: {sum(N.values())} con, đều ở ngoài cổng, mỗi vùng một loài', fill=(240, 220, 150), font=F(17, True))
for i, (c, t) in enumerate(((L_, f'Yêu thú leo tường ({N[LEO]}): đánh gần, bò bằng bốn chi, nhảy bổ tới cào. Vẽ mới'), (C, f'Quỷ nhỏ ({N[QN]}): đánh gần, chạy nhanh. Có sẵn trong game'), (B, f'Lính Hắc Vực ({N[HV_]}): đánh xa, ném lao, có vạch báo trước để né. Vẽ mới'))): d.ellipse([X0 + 4, Y + 32 + i * 27, X0 + 20, Y + 48 + i * 27], fill=c); d.text((X0 + 30, Y + 30 + i * 27), t, fill=(225, 225, 235), font=F(16))
d.text((20, OY + H + 12), f'Chấm trắng: người ({len(NG)}): lính gác cổng, lính đánh trống, lính canh tháp, lính gác cổng sau, hai thợ rèn, lính bị thương, lính gác lối nam.', fill=(170, 226, 236), font=F(15))
im = im.crop((0, 0, RONG, OY + H + 44)); im.save('gen_ai/ban_do/kim/thanh_luy_hac_bien/ban_phac_bo_cuc.png'); print(im.size, N, 'cuoi cot phai', Y + 32 + 3 * 27, OY + H)
for v in VUNG:                                                         # soát: vùng quái có chạm đường / hào / chạm nhau không
    m = min(math.hypot((x - v[0]) / (v[2] + 4), (z - v[1]) / (v[3] + 4)) for x, z in cong(BAC_)); print(v[5], v[:2], 'đường', round(m, 2), 'hào', round(-8 - (v[1] + v[3]), 1)) if m < 1 or v[1] + v[3] > -8 else None
    for w in VUNG:
        if w is not v and any(((v[0] + v[2] * math.cos(k / 9) - w[0]) / w[2]) ** 2 + ((v[1] + v[3] * math.sin(k / 9) - w[1]) / w[3]) ** 2 < 1 for k in range(57)): print('CHỒNG', v[5], v[:2], w[5], w[:2])
