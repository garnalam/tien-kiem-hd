"""Mặt bằng Rừng Thông Núi (user chọn Bản 1, 30/12/2026).  python -X utf8 gen_ai/ban_do/tho/rung_thong_nui/ve_ban_phac.py   (ở thư mục project)"""
t_ = open('gen_ai/ban_do/tho/doi_bac_thang/ve_ban_phac.py', encoding='utf8').read(); exec(t_[t_.index('import math'):t_.index("d.rectangle([*P(-48, -42)")])      # đồ nghề vẽ dùng chung với bản phác Đồi Bậc Thang
CO_, DATR, SET, SET2, VDA, VDA2, BAC = (150, 172, 82), (206, 168, 114), (176, 98, 62), (204, 126, 84), (122, 116, 112), (88, 82, 80), (190, 184, 168)
d.rectangle([*P(-48, -42), *P(48, 42)], fill=CO_)
for _ in range(900): X, Y = P(R.uniform(-48, 48), R.uniform(-42, 42)); d.line([(X, Y), (X + 3, Y - 5)], fill=R.choice([(170, 190, 92), (132, 156, 72), (186, 160, 84)]), width=2)
pg(cong([(-9, -20), (3, -21), (12, -15), (13, -4), (15, 4), (12, 12), (6, 18), (5, 30), (5, 42), (-5, 42), (-5, 30), (-7, 20), (-11, 14), (-11, 5), (-8, -4), (-12, -12), (-9, -20)]), DATR, (184, 148, 98), 3)      # bãi trống giữa rừng
NAM, DONG, BAC_D, HO_D = [(0, 43), (0, 30), (0, 16), (1, 2), (2, -12), (2.6, -22)], [(1, 6), (12, 6.4), (21, 5), (27, 1), (33, -4), (37, -9.6), (42, -14.6), (49, -18)], [(1, -8), (-8, -13), (-17, -17), (-21, -23), (-21, -32), (-19.6, -43)], [(0, 14), (-9, 15.6), (-18, 16.4)]
duong(HO_D, 1.8); duong(DONG, 2.4)
# vách núi phía bắc, khe núi, vách đông hai tầng
pg([(-49, -43), (49, -43), (49, -25), (40, -24), (30, -23.4), (20, -24.6), (12, -26), (12, -29), (-7, -29), (-7, -26), (-14, -24.6), (-30, -22), (-40, -21), (-49, -20)], VDA, VDA2, 5)
for x0, x1, z in ((-48, -25, -31), (-16, -9, -33), (15, 48, -33)): d.line([P(x + 0., z + .8 * math.sin(x / 3)) for x in range(x0, x1 + 1)], fill=VDA2, width=4); [d.line([P(x, z + 1), P(x, z + 7)], fill=(104, 98, 95), width=2) for x in range(x0 + 1, x1, 3)]
pg([(-26, -43), (-16, -43), (-16.6, -24), (-26, -22)], VDA2); duong(BAC_D, 2.6)
pg(cong([(-9, -20), (3, -21), (12, -15), (13, -4), (15, 4), (12, 12), (6, 18), (5, 30), (5, 42), (-5, 42), (-5, 30), (-7, 20), (-11, 14), (-11, 5), (-8, -4), (-12, -12), (-9, -20)]), DATR)      # bãi trống giữa rừng
pg([(49, -11), (43, -8.4), (38, -3.4), (34, 1.4), (30, 5.6), (36, 8), (49, 7)], (168, 186, 96), (128, 84, 56), 6); pg([(16, 1), (22, 0), (27, -4), (32, -9), (36, -14), (41, -19), (49, -23), (49, -25), (40, -23), (31, -14), (25, -7), (16, -2)], (168, 186, 96), (128, 84, 56), 4)
def bac(p, q, r, n):      # bậc đá trên đường
    a = math.atan2(q[1] - p[1], q[0] - p[0]); nx, nz = -math.sin(a) * r, math.cos(a) * r
    for i in range(n + 1): x, z = p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n; d.line([P(x - nx, z - nz), P(x + nx, z + nz)], fill=BAC, width=7); d.line([P(x - nx, z - nz), P(x + nx, z + nz)], fill=(110, 104, 94), width=2)
bac((22, 4.6), (27, 1), 2.4, 5); bac((33.4, -4.4), (37.4, -10), 2.4, 6); bac((-21, -25), (-20.6, -38), 2.5, 10)
d.rectangle([*P(-3.4, -29), *P(8.6, -23.4)], fill=BAC, outline=(110, 104, 94), width=3); [d.line([P(-3.4, -28 + i * 1.1), P(8.6, -28 + i * 1.1)], fill=(120, 114, 104), width=2) for i in range(5)]
d.rectangle([*P(-3.4, -32), *P(8.6, -29)], fill=(164, 154, 142), outline=(60, 54, 50), width=5); d.line([P(2.6, -32), P(2.6, -29)], fill=(40, 36, 34), width=5)
for x, s in ((-4.4, 1), (9.6, -1)): d.line([P(x + s * .8 * math.sin(k * 1.1), -34 + k * 1.1) for k in range(9)], fill=(120, 76, 44), width=8, joint='curve')
# hố đất sét ba bậc
for a, b, c, dz in ((13, 8.8, (138, 70, 44), 0), (12, 7.8, SET, 0), (9.6, 5.6, SET2, 1.2)): tron(-31, 13 + dz, a, b, c, (110, 56, 36), 3)
[d.rectangle([*P(-32 + i * 1.7, 7.4 + i * 1.3), *P(-25 + i * 1.7, 8.7 + i * 1.3)], fill=(214, 138, 96), outline=(130, 66, 42), width=2) for i in range(3)]; pg([(-21, 14), (-16, 14.4), (-16, 18.6), (-21.6, 18.4)], SET2)
d.rectangle([*P(-34, 15.4), *P(-29.4, 18)], fill=(124, 86, 52), outline=(70, 44, 26), width=3); [tron(x, z, .9, .9, (222, 186, 116), (130, 96, 50)) for x, z in ((-33, 16.6), (-30.8, 16.6), (-26.6, 17.6), (-25, 16.8))]
for q in ([(-45, 10), (-41, 4.6), (-34, 2.4), (-26, 2.4), (-22, 4)], [(-43, 19.6), (-38, 22.4), (-32, 23.4)]):
    q = [P(*a) for a in q]; d.line(q, fill=(124, 78, 44), width=5); [d.rectangle([X - 4, Y - 7, X + 4, Y + 7], fill=(96, 58, 32)) for X, Y in q]
# cây, đá, gỗ mục
def thong(x, z, a): tron(x, z, a, a * .85, (70, 106, 66), (36, 62, 40), 4); tron(x - a * .3, z - a * .2, a * .5, a * .4, (98, 134, 80)); tron(x, z, a * .2, a * .18, (150, 78, 46), (90, 44, 26))
for x, z, a in ((-40, -15.6, 4.4), (-32, -6, 3.2), (-44, -3, 3), (-13.4, -20.6, 3), (28.6, -19, 3.6), (43.4, 25.6, 5), (33, 24.4, 3), (38, 37.6, 3.4), (22, 37.6, 2.8), (-44.4, 29, 3), (-38, 38.4, 3)): thong(x, z, a)
for x, z in ((-27, -20.6), (-29.6, -20), (-45, 6.6), (15, -20.6), (17.4, -21.4), (36, -21), (38.6, -20.4), (44.6, 13), (46, 16.4), (20.4, -2.4)): tron(x, z, 1.1, 1.1, (48, 84, 50), (28, 52, 32))
for x, z, c in ((-9, -8.6, (206, 48, 38)), (14, -16, (240, 140, 40)), (20, 23, (240, 140, 40)), (-16, 23.4, (206, 48, 38))): tron(x, z, 2, 1.8, (112, 128, 56), (66, 70, 34), 3); [tron(x + 1.3 * math.cos(k), z + 1.1 * math.sin(k), .38, .36, c) for k in range(7)]
for x, z, a in ((-17.4, 8.4, 2), (-14.6, 11.4, 1.4), (12.6, 31, 2.6), (-14, 38.6, 2), (-46, 24, 2.4), (12, -9.4, 1.6), (46, 35, 2.6), (30, 40, 2.2)): tron(x, z, a, a * .7, (150, 148, 144), (90, 90, 92), 3)
d.line([P(-31, 26.4), P(-21.6, 27.8)], fill=(74, 46, 30), width=26); d.line([P(-31, 25.9), P(-24, 27)], fill=(132, 158, 62), width=9); [tron(x, z, .6, .5, (232, 190, 140), (140, 90, 56)) for x, z in ((-23, 28.6), (-21.8, 27.6), (-24.6, 29))]
for x, z in ((-13, 32), (-12, 34.4), (24, 11.4), (37, 13.6), (19, -9), (24.6, -13.6), (9, 38), (-34, 26.4)): [d.line([P(x + i * .7, z + .7), P(x + i * .7 + .9, z - 1)], fill=(240, 236, 220), width=4) for i in range(4)]
# vùng quái
C, L_, B = (214, 104, 20), (206, 52, 44), (30, 96, 196); VUNG = [(-37, -9.4, 9.4, 7, B, 'TINH RỄ THÔNG', 8), (32, 32, 12.4, 6.4, B, 'TINH RỄ THÔNG', 9), (-18.6, -3.8, 8, 4.8, L_, 'LỢN RỪNG', 7), (12.4, 25.4, 6, 7, L_, 'LỢN RỪNG', 6), (-28, 33.4, 13, 5.6, L_, 'LỢN RỪNG', 9), (20.4, -13, 10, 5.4, C, 'HỔ NÚI', 7), (31, 15.6, 12.6, 6, C, 'HỔ NÚI', 9)]
for x, z, a, b, c, t, n in VUNG:
    for k in range(0, 360, 10): d.line([P(x + a * math.cos(math.radians(k + i)), z + b * math.sin(math.radians(k + i))) for i in (0, 6)], fill=c, width=5)
    for k in range(n): g = k * 6.283 / n + .4; tron(x + a * .74 * math.cos(g), z + b * .7 * math.sin(g), .6, .6, c, (255, 255, 255))
    chu(x, z, f'{t}: {n} con' if a > 7 else f'{t}\n{n} con', 13, (255, 255, 255), c)
for x, z in ((-20.4, 13), (5.6, -20.6), (18.6, 8.4), (5, 37), (-15.6, -13.4)): tron(x, z, .75, .75, (255, 255, 255), (30, 90, 60), 3)
for o in ((0, 0, RONG, OY - 1), (0, OY + H + 1, RONG, CAO), (0, 0, OX - 1, CAO), (OX + W + 1, 0, RONG, CAO)): d.rectangle(o, fill=(34, 36, 44))
d.text((20, 12), 'BẢN PHÁC BỐ CỤC – RỪNG THÔNG NÚI (nhìn từ trên, 96 × 84 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(20, True))
d.text((20, 44), 'Xám: vách núi, không leo được.  Vàng đất: bãi trống và đường đi, không có quái.  Đỏ nâu: hố đất sét thấp hơn mặt đất, xuống được.', fill=(200, 200, 210), font=F(14))
chu(-33, -39.4, 'lên Làng Thợ Gốm\n(tạm khóa)'); chu(42, -27.4, 'lên Sơn Tự\n(tạm khóa)'); chu(-11.4, 40.2, 'xuống Thạch Sơn\nPhái (mở)'); chu(2.6, -37.4, 'cửa đá xuống Lăng Đất Nung (đóng kín)')
DS = [(1, 0, 32, 745, 960), (2, -21, -30, 428, 60), (3, 40, -13, 1420, 330), (4, 2.6, -30.4, 812, 130), (5, 2.6, -25.6, 812, 280), (6, 2, 0, 640, 600), (7, -37, 11, 220, 600), (8, -27.4, 26.8, 310, 850), (9, 29.6, -1.4, 1215, 520), (10, 43.4, 25.6, 1450, 780), (11, -40, -15.6, 170, 330), (12, 20, 23, 1120, 720), (13, -9, -8.6, 640, 350)]
for n, x, z, a, b in DS: so(*P(x, z), n)
X0 = OX + W + 30; ch = Image.open('gen_ai/ban_do/tho/rung_thong_nui/ban_1.png').convert('RGB'); K = 920 / 1536; im.paste(ch.resize((920, 613), Image.LANCZOS), (X0, OY)); d.text((X0, 44), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for n, x, z, a, b in DS: so(X0 + a * K, OY + b * K, n)
CHU = ['Lối nam: xuống Thạch Sơn Phái, đi được ngay', 'Khe núi bậc đá: lên Làng Thợ Gốm, tạm khóa', 'Lối đông: lên Sơn Tự, tạm khóa', 'Cửa đá Lăng Đất Nung, rễ cây quấn, đóng kín', 'Bậc đá trước cửa, chỗ nghỉ, không có quái', 'Bãi trống giữa rừng, đường đi an toàn', 'Hố đất sét ba bậc: xe kéo, giỏ, xẻng, hàng rào', 'Thân gỗ mục phủ rêu, có nấm', 'Bậc đá hai đoạn, leo lên tầng cao phía đông', 'Thông già lớn nhất map', 'Cụm thông già, rễ nổi trên mặt đất', 'Cây hồng, bụi quả cam, lau trắng', 'Cây táo đỏ']
for i, t in enumerate(CHU): X, Y = X0 + 12 + i % 2 * 470, OY + 640 + i // 2 * 32; so(X + 4, Y + 10, i + 1); d.text((X + 26, Y), t, fill=(225, 225, 235), font=F(16))
Y = OY + 640 + 7 * 32 + 14; N = {}
for v in VUNG: N[v[5]] = N.get(v[5], 0) + v[6]
d.text((X0, Y), f'QUÁI: {sum(N.values())} con, mỗi vùng một loài, đường đi để trống', fill=(240, 220, 150), font=F(17, True))
for i, (c, t) in enumerate(((L_, f'Lợn rừng ({N["LỢN RỪNG"]}): đánh gần, lấy đà rồi húc. Dùng lại con ở Đồi Bậc Thang'), (C, f'Hổ núi ({N["HỔ NÚI"]}): đánh gần, nấp trong lau, chồm tới vồ. Vẽ mới'), (B, f'Tinh rễ thông ({N["TINH RỄ THÔNG"]}): đánh xa, cho rễ nhọn trồi lên dưới chân người chơi. Vẽ mới'))): d.ellipse([X0 + 4, Y + 34 + i * 28, X0 + 20, Y + 50 + i * 28], fill=c); d.text((X0 + 30, Y + 32 + i * 28), t, fill=(225, 225, 235), font=F(16))
d.text((20, OY + H + 14), 'Chấm trắng: người (5): thợ gốm đào đất, ông lão ngồi nghe ở cửa đá, chú tiểu ở chân bậc đá, lính Thạch Sơn ở lối nam, người hái nấm ở lối bắc.', fill=(170, 226, 236), font=F(15))
d.text((20, OY + H + 40), 'Đi theo đường từ lối nam tới cửa đá, hố đất sét và hai lối còn lại đều không chạm vùng quái nào.', fill=(170, 226, 236), font=F(15))
im = im.crop((0, 0, RONG, OY + H + 76)); im.save('gen_ai/ban_do/tho/rung_thong_nui/ban_phac_bo_cuc.png'); print(im.size, N)
# soát: vùng quái có chạm đường / chạm nhau không
for v in VUNG:
    for ten, p, r in (('nam', NAM, 4.5), ('đông', DONG, 2.4), ('bắc', BAC_D, 2.6), ('hố', HO_D, 1.8)):
        m = min(math.hypot((x - v[0]) / (v[2] + r), (z - v[1]) / (v[3] + r)) for x, z in cong(p))
        if m < 1: print('CHẠM', v[5], v[:2], ten, round(m, 2))
    for w in VUNG:
        if w is not v and any(((v[0] + v[2] * math.cos(k / 9) - w[0]) / w[2]) ** 2 + ((v[1] + v[3] * math.sin(k / 9) - w[1]) / w[3]) ** 2 < 1 for k in range(57)): print('CHỒNG', v[5], v[:2], w[5], w[:2])
