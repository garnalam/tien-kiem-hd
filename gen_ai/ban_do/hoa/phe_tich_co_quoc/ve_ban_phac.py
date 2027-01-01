"""Bản phác bố cục 3D - Hỏa 15, Phế Tích Cổ Quốc (người dùng chốt Bản 2 ngày 31/12/2026: y_tuong/phe_tich_co_quoc_chot.png). py -X utf8 gen_ai/ban_do/hoa/phe_tich_co_quoc/ve_ban_phac.py"""
s = open('gen_ai/ban_do/hoa/con_cat_hat/ve_ban_phac.py', encoding='utf8').read()      # mượn các hàm vẽ (bau, tron, da, net, chu, so)
exec(s[s.index('from PIL'):s.index('CAT, SANG')].replace('X0, ZN = -54, -43; RX, RZ = 108, 86', 'X0, ZN = -58, -40; RX, RZ = 116, 82')); lay = lambda a, b: exec(s[s.index(a):s.index(b)], globals())
CAT, SANG, TOI, DA_LAT, DA_DL, VACH, GACH = (244, 200, 124), (252, 224, 160), (198, 142, 92), (206, 176, 158), (222, 196, 176), (150, 112, 100), (178, 104, 72); VIEN = (84, 44, 38)
d.rectangle([*P(-58, -40), *P(58, 42)], fill=CAT)
def con(dinh, toi, sang): da(dinh + toi[::-1], TOI); da(dinh + sang[::-1], SANG); net(dinh, (255, 244, 206), 4)
# ======================== nền: sân đá, đại lộ, sân tròn ========================
da([(-36, -9), (-30, -18), (-20, -20), (54, -20), (54, 21), (10, 21), (-12, 22), (-24, 18), (-36, 9)], DA_LAT)
da([(-50, -4), (-36, -6.4), (42, -6.4), (42, 6.4), (-36, 6.4), (-50, 4)], DA_DL); bau(12, 0, 11.5, 9.6, DA_DL, VACH, 3); da([(38, 2), (52, 2), (52, 12), (36, 12)], DA_DL)
for z in (-6.4, 6.4): net([(-36, z), (1.4, z)], VACH, 3); net([(22.6, z), (40, z)], VACH, 3)
for x in range(-33, 42, 3): abs(x - 12) > 12 and net([(x, -6.2), (x, 6.2)], (204, 176, 158), 1)
# ======================== cồn cát ngoài thành, cát tràn vào ========================
con([(-58, -30), (-40, -34), (-20, -31), (4, -34), (30, -31), (58, -34)], [(-58, -40), (58, -40)], [(-58, -24), (-34, -26), (58, -26)])
con([(-58, -12), (-49, -15), (-42, -19), (-37, -25)], [(-58, -30), (-44, -32)], [(-58, -7), (-46, -8), (-34, -13), (-31, -21)])
con([(-58, 14), (-48, 15), (-36, 27), (-10, 30), (20, 29), (40, 31), (58, 29)], [(-58, 42), (58, 42)], [(-58, 8), (-47, 9), (-34, 23), (-10, 26), (20, 25.6), (40, 27), (58, 26)])
for x, z, a, b in ((-28, -8.6, 7, 2.6), (-31, 8.4, 6, 2.6), (-14, 14, 5, 1.8), (-12, -17.6, 6, 1.8), (17, 20, 8, 2.2), (39, -17.6, 8, 2.4), (28, 8.4, 4.4, 1.4)): bau(x, z, a, b, SANG, (232, 186, 116), 2)
# ======================== vùng quái ========================
QUY, BO, LINH = (110, 40, 150), (150, 70, 14), (30, 96, 130)
VUNG = [(-24, -13.6, 8, 4.4, QUY), (-24, 14.6, 8, 4.4, QUY), (-3, -14.4, 8, 4.2, BO), (0, 16, 8.4, 4.2, BO), (24, -14.4, 8, 4, LINH), (30, 17, 7.6, 4, LINH), (32.6, -.8, 5.6, 4.4, LINH)]
for x, z, a, b, c in VUNG: bau(x, z, a, b, None, c, 3)
# ======================== đồ đạc ========================
lay('def bui(', 'def lo('); lay('def coc(', 'for q in ((-37, -18.6)')
def tuong(ps, w=13): net(ps, VIEN, w + 5); net(ps, GACH, w); [tron(x, z, 5, (214, 146, 100), VIEN, 2) for x, z in ps]
def cot(x, z, k='du'):
    a = 15; d.rectangle([P(x, z)[0] - a, P(x, z)[1] - a, P(x, z)[0] + a, P(x, z)[1] + a], fill=(190, 160, 130), outline=VIEN, width=2); tron(x, z, 11, (240, 214, 176) if k == 'du' else (196, 150, 118), VIEN, 2)
    if k == 'gay': net([(x - .7, z - .5), (x, z + .3), (x + .7, z - .4)], VIEN, 3)
def nga(x, z, l): d.rounded_rectangle([*P(x - l, z - .9), *P(x + l, z + .9)], 8, fill=(232, 204, 166), outline=VIEN, width=2); [net([(x - l + i, z - .8), (x - l + i, z + .8)], (180, 140, 110), 2) for i in range(1, int(2 * l))]
def thap(x, z): d.polygon([P(x - 3, z + 2.6), P(x + 2.4, z + 2.8), P(x + 3.4, z - 2.2), P(x - 1.6, z - 2.8)], fill=(150, 90, 66), outline=VIEN); d.polygon([P(x - 1.4, z + .6), P(x + 1.8, z + .8), P(x + 2.4, z - 1.8), P(x - .6, z - 2.2)], fill=(150, 40, 44), outline=VIEN)
def duong_cay(x, z): tron(x, z, 15, (240, 186, 40), (150, 96, 20), 2)
tuong([(-33, -21), (-31.4, -21.4)]); tuong([(-26, -21.6), (-20, -23)]); tuong([(-12, -23), (4, -23)]); tuong([(16, -23), (40, -23)]); tuong([(48, -23), (57, -22)]); tuong([(57, -22), (57, -8)], 11)
d.rectangle([*P(4, -25), *P(16, -21.4)], fill=(150, 40, 44), outline=VIEN, width=4); net([(4, -23.2), (16, -23.2)], (240, 190, 80), 4); bau(10, -21, 4, 1.8, SANG, VIEN, 2)
thap(-16, -23); thap(44, -23); bau(27, -22.9, 3, 1.5, (236, 210, 176), VIEN, 2); tron(27, -22.9, 8, (214, 70, 40)); bau(-28.8, -21.5, 2.4, 1.4, SANG, VIEN, 2)
d.rectangle([*P(-46, -7.4), *P(-42, -3.4)], fill=(196, 140, 104), outline=VIEN, width=4); d.rectangle([*P(-46, 3.4), *P(-42, 7.4)], fill=(196, 140, 104), outline=VIEN, width=4); [net([(-44 + e, -3.4), (-44 + e, 3.4)], (120, 74, 60), 3) for e in (-1.6, 0, 1.6)]
tuong([(-38, 9.6), (-34, 10.4)], 9); tuong([(-40, -9), (-36, -10)], 9)
for x, z, k in ((-29, -8.6, 'gay'), (-18, -8.6, 'du'), (-7, -8.6, 'du'), (24, -8.6, 'du'), (34, -8.6, 'gay'), (-29, 8.6, 'gay'), (-18, 8.6, 'gay'), (-7, 8.6, 'du'), (24, 9.4, 'du'), (35, 9.4, 'gay')): cot(x, z, k)
A, B = P(24, 9.4); [d.line([A - 11, B - 7 + i * 6, A + 11, B - 2 + i * 6], fill=(110, 40, 30), width=3) for i in range(3)]; [d.ellipse([A + 17 + i * 9, B + 5 + i * 3, A + 27 + i * 9, B + 11 + i * 3], outline=(50, 50, 60), width=3) for i in range(4)]
nga(-11, 11.8, 2.6); nga(4, 11.9, 2.6); nga(14, -12.6, 2)
bau(12, 0, 4, 3, (186, 156, 134), VIEN, 4); bau(12, 0, 2.8, 2, SANG, VIEN, 2); tron(12, 0, 11, (214, 186, 156), VIEN, 3)
d.rectangle([*P(41, -6), *P(51, 2.4)], fill=(160, 128, 110), outline=VIEN, width=4); d.rectangle([*P(42.4, -5), *P(49.6, 2.4)], fill=(28, 20, 26))
for i in range(6): d.rectangle([*P(42.4, 1.5 - i * 1.0), *P(49.6, 2.4 - i * 1.0)], fill=tuple(int(c * (1 - i * .15)) for c in (190, 160, 140)), outline=(60, 40, 40))
for x, z in ((41, -6), (51, -6), (41, 2.4), (51, 2.4)): tron(x, z, 10, (250, 140, 40), (110, 40, 20), 3)
tuong([(-46, 14), (-46, 20)]); tuong([(-46, 14), (-36, 14.6), (-35, 19)]); d.polygon([P(-44.6, 15.6), P(-37, 15.8), P(-37, 20), P(-44.6, 19.6)], fill=(190, 46, 46), outline=VIEN); tuong([(-32, 22), (-24, 22.6)]); [d.rectangle([*P(-22.6, 21.6 + i * .7), *P(-19.4, 22.3 + i * .7)], fill=(206, 170, 140), outline=VIEN) for i in range(3)]; tuong([(-18, 22.8), (-12, 24)])
tuong([(40, 24), (47, 24.4), (55, 23)]); d.rectangle([*P(44, 16), *P(55, 21)], fill=None, outline=(96, 60, 40), width=5); [tron(45 + i * 1.7, 16.6 + (i * 7 % 4), 8, ((120, 150, 50), (96, 50, 130))[i % 2]) for i in range(7)]
for q in ((-34, -17.6), (18, -19), (-41, 23.4), (36, 22.4), (-50, 12.4)): bui(*q)
for q in ((-52, 20), (-28, 25), (-6, 24.6), (54, 13)): lau(*q)
for q in ((8, 24.4), (13, 25), (54, -13), (55, -4)): duong_cay(*q)
for q in ((-55, -5.4), (-51, 5.4), (-55, 5.4), (-51, -5.4)): coc(*q)
for q in ((-8.6, 10.6), (17.6, 2.4), (48, 22), (-39, 21.4)): tron(*q, 7, (190, 90, 50), VIEN, 2)
# ======================== lối đi ========================
XL = (30, 170, 74); CHINH = [(-57, 0), (-36, 0), (5, 0), (9, 4.2), (16, 4.2), (20, 0), (37, 0), (39, 7), (46, 7), (46, 1)]; LACH = [(16, 5), (20, 6.9), (38, 6.9)]
net(CHINH, XL, 3)
for a, b in zip(LACH, LACH[1:]):
    n = int(math.dist(a, b) / 1.3)
    for i in range(0, n, 2): net([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)], (20, 110, 220), 4)
# ======================== quái, người ========================
QUAI = {QUY: [(-29.6, -13), (-26, -15.6), (-22, -12.2), (-19, -15), (-24.6, -11.4), (-29.6, 14.2), (-26, 16.8), (-22.4, 13), (-19, 15.6), (-25.4, 12.4)], BO: [(-8.4, -14), (-4.6, -16.6), (-1, -13), (2.6, -15.4), (-5.4, 16.2), (-1.4, 18.4), (1, 14.4), (5.4, 16.6)], LINH: [(18.8, -14), (22.4, -16.4), (25.6, -13.2), (29.2, -15.4), (25.2, 17), (28.6, 19.2), (31.4, 15.4), (35, 18), (29.4, -2.6), (35.6, -2.6), (30, 1.4), (35, 1.4)]}
for c, ds in QUAI.items(): [tron(x, z, 8, c, (255, 236, 210), 3) for x, z in ds]
for q in ((-51.6, -8.6), (-51.6, 8.6)): tron(*q, 9, (110, 225, 255), (10, 50, 110), 3)
chu(-51, -12.4, 'Người Rập Hoa Văn', 12); chu(-51, 9.8, 'Thợ Dò Giếng Cạn', 12)
chu(-24, -20.2, 'CÁT VÙI BẮC: 5 quỷ nhỏ', 12, QUY); chu(-24, 19.2, 'CÁT VÙI NAM: 5 quỷ nhỏ', 12, QUY); chu(-3, -20.4, 'CHÂN CỔNG: 4 bọ cạp', 12, BO); chu(-1, 20.4, 'NHÀ ĐỔ: 4 bọ cạp', 12, BO); chu(25, -20.2, 'BÍCH HỌA: 4 hồn lính', 12, LINH); chu(28, 21.2, 'GIÀN NHO: 4 hồn lính', 12, LINH); chu(32.6, -6.2, 'GÁC HẦM: 4 hồn lính', 12, LINH)
chu(-52, 1.2, 'về Cồn Cát Hát', 12); chu(46.4, 9.2, 'xuống Lăng Mộ Sa Vương\n(tạm khóa)', 11); chu(10, -30.4, 'cổng bắc bị cát lấp, chỉ nhìn ra được', 11)
for q in ((P(58, 0)[0] + 1, 0, W, H), (0, P(0, 42)[1] + 1, W, H), (0, 0, OX - 1, H), (0, 0, W, OY - 1)): d.rectangle(q, fill=NEN)
d.text((20, 12), 'BẢN PHÁC BỐ CỤC 3D – PHẾ TÍCH CỔ QUỐC (nhìn từ trên, 116 × 82 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(19, True))
d.text((20, 42), 'Nét xanh lá: đường chính dọc đại lộ, không có quái cho tới toán lính gác hầm.  Nét đứt xanh dương: lối lách sát hàng cột nam, né toán gác.', fill=(205, 205, 200), font=F(14))
d.text((20, H - 19), 'Vòng: vùng quái, mỗi vùng một loài, mạnh dần từ tây sang đông.  Tím: quỷ nhỏ.  Nâu: bọ cạp lớn.  Xanh lam: hồn lính cổ.  Xanh nhạt: người.', fill=(150, 230, 250), font=F(14))
DS = [(1, -57, -2.4, 12, 160), (2, -44, -8.6, 46, 88), (3, -39, -17, 60, 34), (4, -28.8, -23.6, 116, 58), (5, -16, -26.6, 170, 26), (6, 10, -25.8, 262, 34), (7, 31.4, -22.8, 315, 58), (8, -18, -11, 218, 88), (9, 12, 3.8, 265, 136), (10, 26.6, 7.2, 306, 172), (11, 46, -7.6, 385, 122), (12, 44, -26.6, 385, 26), (13, 4, 14, 254, 208), (14, -48.6, 16, 26, 200), (15, -21, 25, 122, 240), (16, 49.6, 14.4, 392, 206), (17, 10.4, 26.6, 230, 254)]
for n, x, z, a, b in DS: so(d, n, *P(x, z))
K = 948 / 421; ch = Image.open('gen_ai/ban_do/hoa/y_tuong/phe_tich_co_quoc_chot.png').convert('RGB').resize((948, 635), Image.NEAREST); dc = ImageDraw.Draw(ch)
for n, x, z, a, b in DS: so(dc, n, a * K, b * K)
X2 = W + 10; o = Image.new('RGB', (W + 968, max(H, 1064)), NEN); o.paste(pl, (0, 0)); o.paste(ch, (X2, 74)); d3 = ImageDraw.Draw(o)
d3.text((X2, 34), 'ẢNH CHỐT: BẢN 2 (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
CHU = ['1  Lối tây về Cồn Cát Hát', '2  Cổng vòm đá lớn', '3  Cồn cát cao đổ vào thành', '4  Cổng vòm nhỏ, cờ đỏ', '5  Tháp canh nghiêng phía tây', '6  Cổng thành nứt, mái ngói đỏ', '7  Bích họa mặt trời', '8  Hai hàng cột dọc đại lộ', '9  Sân tròn, đài nước cạn', '10 Cột có vết xích, đoạn xích sắt', '11 Hầm mộ, bốn chậu lửa', '12 Tháp canh nghiêng phía đông', '13 Cột ngã, bình vỡ', '14 Nhà đổ tây nam', '15 Bậc đá, tường thấp', '16 Giàn nho khô', '17 Hồ dương vàng']
for i, t in enumerate(CHU): d3.text((X2 + (i // 9) * 480, 726 + (i % 9) * 28), t, fill=(225, 225, 235), font=F(18))
for i, t in enumerate(('Đổi so với ảnh chốt: đại lộ kéo dài, thêm cột cho đủ hai hàng; mái vải đỏ ở nhà đổ lấy lại từ ảnh gốc;', 'cọc vải đỏ ở lối tây cho liền với đường bên Cồn Cát Hát; phía bắc và nam không có map nên cát và tường đổ bịt kín.', 'Quanh cột có vết xích để trống, không có quái, dành cho nhiệm vụ Dạ Ảnh và Chín Mươi Chín.')): d3.text((X2, 988 + i * 22), t, fill=(150, 230, 250), font=F(15))
o.save('gen_ai/ban_do/hoa/phe_tich_co_quoc/ban_phac_bo_cuc.png'); print(o.size)
if __name__ == '__main__':                                                              # quái cách lối đi bao xa, có nằm gọn trong vùng không
    def cach(p, L): return min(math.dist(p, (a[0] + (b[0] - a[0]) * t / 40, a[1] + (b[1] - a[1]) * t / 40)) for a, b in zip(L, L[1:]) for t in range(41))
    AN = CHINH[:5] + LACH + CHINH[7:]
    for x, z, a, b, c in VUNG: ds = [q for q in QUAI[c] if ((q[0] - x) / a) ** 2 + ((q[1] - z) / b) ** 2 <= 1]; print((x, z), len(ds), 'quái, gần lối lách nhất', round(min(cach(q, AN) for q in ds), 1), '; mép vùng cách lối', round(min(cach((x + a * math.cos(i / 20), z + b * math.sin(i / 20)), AN) for i in range(126)), 1))
