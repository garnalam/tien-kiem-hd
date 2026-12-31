"""Mặt bằng Tháp Thiết Vệ, ba tầng (user chọn Bản 2, 31/12/2026).  python -X utf8 gen_ai/ban_do/kim/thap_thiet_ve/ve_ban_phac.py   (ở thư mục project)"""
import math
from PIL import Image, ImageDraw, ImageFont
G = 'gen_ai/ban_do/kim/thap_thiet_ve/'; S = 13; RW, RH = 54, 36; OX = 24; OYS = {3: 84, 2: 84 + 1 * (RH * S + 40), 1: 84 + 2 * (RH * S + 40)}; X0 = OX + RW * S + 40
RONG, CAO = X0 + 940, OYS[1] + RH * S + 50; im = Image.new('RGB', (RONG, CAO), (34, 36, 44)); d = ImageDraw.Draw(im); T = 1
F = lambda n, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd' if b else 'arial') + '.ttf', n)
P = lambda x, z: (OX + (x + RW / 2) * S, OYS[T] + (z + RH / 2) * S)
def hv(x0, z0, x1, z1, c, o=None, w=3): d.rectangle([*P(x0, z0), *P(x1, z1)], fill=c, outline=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): d.ellipse([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=w)
def chu(x, z, t, n=14, c=(60, 34, 20), v=(60, 34, 20)): X, Y = P(x, z); b = d.multiline_textbbox((X, Y), t, font=F(n, True), anchor='mm', align='center'); d.rectangle([b[0] - 5, b[1] - 4, b[2] + 5, b[3] + 4], fill=(250, 244, 226), outline=v, width=1); d.multiline_text((X, Y), t, font=F(n, True), fill=c, anchor='mm', align='center')
def so(X, Y, n): d.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(226, 54, 46), outline=(255, 255, 255), width=2); d.text((X, Y), str(n), font=F(15, True), fill=(255, 255, 255), anchor='mm')
TUONG, TUONG2, GACH, GACH2, GO, GO2, VANG, LINH, ROM = (72, 72, 86), (44, 44, 56), (150, 150, 162), (128, 128, 142), (142, 92, 62), (96, 60, 38), (222, 172, 66), (60, 74, 128), (222, 184, 104)
def gia(x, z): hv(x - 2, z - .5, x + 2, z + .5, GO2, (60, 38, 26)); [d.line([P(x - 1.6 + i * .8, z), P(x - 1.6 + i * .8, z - 1.8)], fill=(240, 242, 250), width=4) for i in range(5)]
def den(x, z): tron(x, z, .8, .8, (255, 206, 100), (120, 80, 30))
def phong(t):
    global T; T = t; hv(-27, -18, 27, 18, (20, 20, 26))
    for a in ((-24, -17, 24, 17), (-26, -11, 26, 12)): hv(*a, TUONG, TUONG2, 5)
    for a in ((-22.6, -12.6, 22.6, 14.4), (-24.6, -9, 24.6, 10.4)): hv(*a, GACH)
    for x in range(-24, 25, 2): d.line([P(x, -9 if abs(x) > 22 else -12.6), P(x, 10.4 if abs(x) > 22 else 14.4)], fill=GACH2)
    for z in range(-12, 15, 2): d.line([P(-24.6 if -9 < z < 10.4 else -22.6, z), P(24.6 if -9 < z < 10.4 else 22.6, z)], fill=GACH2)
    for x in (-19, -4, 15, 20): hv(x - .7, -16.6, x + .7, -13.4, (178, 214, 240), (100, 130, 160), 2)      # cửa sổ tuyết
    hv(-3, 14.4, 3, 18, (176, 170, 172), (90, 80, 70), 3); hv(-2.6, 15, 2.6, 16.4, GO, VANG, 3)              # cửa nam
    if t < 3: hv(5, -18, 11, -9.6, (182, 180, 192), (90, 88, 102), 4); [d.line([P(5, -17.4 + i * .8), P(11, -17.4 + i * .8)], fill=(120, 118, 132), width=2) for i in range(10)]; den(4, -10); den(12, -10)
    hv(-11, -5.6, 11, 8.4, GO, VANG, 5); [d.line([P(-10.7, z), P(10.7, z)], fill=GO2, width=1) for z in range(-5, 9)]
    for x, z in ((-24, -3), (24, -3), (-24, 6), (24, 6)): den(x, z)
def bac(x=-11, r=5): hv(x - r, -14, x + r, -9.4, GO, GO2, 4); hv(x - 2, -9.4, x + 2, -8, (170, 116, 78), GO2, 3); hv(x - 1.6, -17, x + 1.6, -13, LINH, VANG, 3); hv(x - 2, -12.6, x + 2, -11.4, (110, 56, 44), (60, 30, 24), 2)
C1, C2, C3 = (226, 120, 24), (24, 92, 206), (214, 48, 44)
def vung(x, z, a, b, c, t, n):
    for k in range(0, 360, 12): d.line([P(x + a * math.cos(math.radians(k + i)), z + b * math.sin(math.radians(k + i))) for i in (0, 7)], fill=c, width=5)
    if n == 1: tron(x, z - 1.6, 1.8, 1.8, c, (255, 255, 255), 4)
    else: L = [(x + (i - (cot - 1) / 2) * 3.4, z + (j - (h - 1) / 2) * 3.4) for h, cot in ((n // 2, 2),) for j in range(h) for i in range(cot)]; [tron(p, q, .75, .75, c, (255, 255, 255)) for p, q in L]
    chu(x, z + (2.2 if n == 1 else 0), t, 13, (255, 255, 255), c); X, Y = P(x, z + (2.2 if n == 1 else 0)); b_ = d.multiline_textbbox((X, Y), t, font=F(13, True), anchor='mm', align='center'); d.rectangle([b_[0] - 5, b_[1] - 4, b_[2] + 5, b_[3] + 4], fill=c, outline=(255, 255, 255)); d.multiline_text((X, Y), t, font=F(13, True), fill=(255, 255, 255), anchor='mm', align='center')
nguoi = lambda x, z: tron(x, z, .8, .8, (255, 255, 255), (30, 90, 60), 3)
def duong(L): d.line([P(*p) for p in L], fill=(120, 220, 140), width=4); (x0, z0), (x1, z1) = L[-2:]; q = math.atan2(z1 - z0, x1 - x0); d.polygon([P(x1 + 1.2 * math.cos(q + a), z1 + 1.2 * math.sin(q + a)) for a in (0, 2.4, -2.4)], fill=(120, 220, 140))
# ---- tầng 1
phong(1); bac(); [gia(x, z) for x, z in ((-19, -11), (0, -11), (15.4, -11), (-19, 12.6), (19, 12.6))]
vung(-17.8, 1.6, 5.6, 8.2, C1, 'HÌNH NHÂN RƠM\n8 con', 8); vung(17.8, 1.6, 5.6, 8.2, C1, 'HÌNH NHÂN RƠM\n8 con', 8); duong([(0, 13), (0, 4), (8, -5), (8, -11)]); nguoi(-8, -8.6); nguoi(4.4, 12); chu(14, 16, 'về Doanh Trại (mở)', 13); chu(16.6, -16, 'lên tầng 2', 13)
# ---- tầng 2
phong(2); [gia(x, z) for x, z in ((-19, -11), (0, -11), (15.4, -11))]
hv(-14, -13.4, -8, -11, (110, 112, 126), TUONG2, 4); tron(-11, -12.2, 1.6, 1, LINH, VANG, 3)                 # giá treo giáp
vung(-17.8, 1.6, 5.6, 9, C2, 'GIÁP TRỐNG\n10 con', 10); vung(17.8, 1.6, 5.6, 9, C2, 'GIÁP TRỐNG\n10 con', 10); duong([(0, 13), (0, 4), (8, -5), (8, -11)]); nguoi(-4.6, 12); chu(14, 16, 'xuống tầng 1', 13); chu(16.6, -16, 'lên tầng 3', 13)
# ---- tầng 3
phong(3); hv(-9, -14, 9, -9.4, GO, GO2, 4); hv(-2, -9.4, 2, -8, (170, 116, 78), GO2, 3); [hv(x - 1.5, -17, x + 1.5, -13, LINH, VANG, 3) for x in (-6, 0, 6)]; d.line([P(-3.4, -11.6), P(3.4, -11.6)], fill=(240, 242, 250), width=7); d.line([P(3.2, -11.6), P(4.6, -11.6)], fill=(214, 60, 50), width=10)
[gia(x, z) for x, z in ((-19, -11), (19, -11))]; [tron(x, z, 1.3, 1.3, VANG, (110, 76, 30), 3) or tron(x, z, .8, .8, (255, 140, 40)) for x, z in ((-14.6, -5), (14.6, -5), (-14.6, 8), (14.6, 8))]
vung(0, 1.4, 10.4, 6.6, C3, 'THIẾT VỆ GIÁP: trùm, 1 con', 1); duong([(0, 13), (-13, 12), (-13, -7), (-3, -7.4)]); nguoi(-6, -11.4); chu(14, 16, 'xuống tầng 2', 13)
d.text((24, 12), 'BẢN PHÁC BỐ CỤC – THÁP THIẾT VỆ (ba tầng, mỗi tầng 54 × 36 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(20, True)); d.text((24, 44), 'Tầng cao nhất vẽ trên cùng.  Đường xanh: lối đi trống, không bị quái đánh.  Chấm trắng: người nói chuyện.', fill=(200, 200, 210), font=F(14))
DS = {1: [(1, 0, 16), (2, -10.8, 0), (3, -13.6, -11.6), (4, 8, -14), (5, -19, 13.4)], 2: [(6, -10.8, 0), (7, -11, -10.4), (4, 8, -14)], 3: [(8, -10.8, -4), (9, 0, -12.6), (10, 14.6, 8)]}
for t in DS:
    T = t; d.text((P(-26.4, 0)[0], OYS[t] - 0 + 5), f'TẦNG {t}', fill=(255, 236, 190), font=F(19, True), stroke_width=3, stroke_fill=(14, 10, 16)); [so(*P(x, z), n) for n, x, z in DS[t]]
ch = Image.open(G + 'ban_2.png').convert('RGB'); K = 920 / 1536; OY = 84; im.paste(ch.resize((920, 613), Image.LANCZOS), (X0, OY)); d.text((X0, 48), 'BẢN 2 ANH ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for n, a, b in ((1, 768, 990), (2, 700, 820), (3, 610, 660), (4, 872, 600), (5, 520, 880), (6, 1150, 290), (4, 1262, 90), (8, 400, 300), (9, 232, 130)): so(X0 + a * K, OY + b * K, n)
CHU = ['Cửa nam: về Doanh Trại, đi được ngay', 'Sàn gỗ viền vàng ở giữa, chỗ đứng trống', 'Bục giáo đầu, bàn, cờ phái Thương', 'Cầu thang đá lên tầng trên, luôn mở', 'Giá thương tua đỏ dọc tường', 'Hai khối giáp đứng thẳng hàng', 'Giá treo giáp thay cho bục giáo đầu', 'Sàn đấu trùm, ra khỏi sàn thì trùm thôi đuổi', 'Bệ thờ cây thương cổ, ba lá cờ', 'Bốn chậu lửa vàng ở góc sàn']; Y = OY + 613 + 22
for i, t in enumerate(CHU): X, y = X0 + 12 + i % 2 * 470, Y + i // 2 * 32; so(X + 4, y + 10, i + 1); d.text((X + 28, y), t, fill=(225, 225, 235), font=F(16))
Y += 5 * 32 + 14; d.text((X0, Y), 'QUÁI: 37 con, mỗi tầng một loài, đứng yên tới khi mình bước vào vùng', fill=(240, 220, 150), font=F(18, True))
for i, (c, t, u) in enumerate(((C1, 'Hình nhân rơm (16): đánh gần, xoay người quất hai tay gỗ.', 'Chân gỗ nên nhích từng bước, chậm, máu ít. Hợp cấp 5.'), (C2, 'Giáp trống (20): bộ giáp sắt cầm thương, bên trong không có người.', 'Cả hàng cùng đâm một nhịp, mũi thương với xa. Đứng lẻ thì dễ hạ. Cấp 8–12.'), (C3, 'Thiết Vệ Giáp (trùm): giáp lớn gấp đôi người, cầm thương dài.', 'Giậm chân lấy đà, đâm thẳng một mạch, có báo trước để né. Cấp 13–15.'))): y = Y + 36 + i * 54; d.ellipse([X0 + 4, y + 2, X0 + 22, y + 20], fill=c, outline=(255, 255, 255)); d.text((X0 + 34, y), t, fill=(235, 235, 242), font=F(16, True)); d.text((X0 + 34, y + 22), u, fill=(200, 200, 212), font=F(16))
Y += 36 + 3 * 54 + 14; d.text((X0, Y), 'NGƯỜI: 4', fill=(240, 220, 150), font=F(18, True))
for i, t in enumerate(('Tầng 1: giáo đầu dạy "đứng yên, giữ hàng"; lính gác cửa.', 'Tầng 2: người lính từng bị thương vì có kẻ rời hàng (chuyện Bạch Nhạn).', 'Tầng 3: ông lão giữ cây thương cổ.')): d.text((X0 + 8, Y + 32 + i * 26), t, fill=(225, 225, 235), font=F(16))
Y += 32 + 3 * 26 + 16; d.text((X0, Y), 'LƯỢT PIXELLAB: tối đa 60', fill=(240, 220, 150), font=F(18, True))
for i, t in enumerate(('20 lượt: 4 mẫu hình nhân và 4 mẫu giáp để anh chọn. Trùm phóng to từ mẫu giáp anh chọn.', '34 lượt: cử động của ba loài.   6 lượt: dự phòng.', 'Phòng, đồ đạc, người: dựng bằng mã và dùng lại đồ có sẵn, không tốn lượt.')): d.text((X0 + 8, Y + 32 + i * 26), t, fill=(225, 225, 235), font=F(16))
print('cuoi cot phai', Y + 32 + 78, CAO); im.save(G + 'ban_phac_bo_cuc.png')
