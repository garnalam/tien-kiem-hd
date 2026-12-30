"""Mặt bằng Đồi Bậc Thang (user chọn Bản 1, 30/12/2026).  python -X utf8 gen_ai/ban_do/tho/doi_bac_thang/ve_ban_phac.py   (ở thư mục project)"""
import math, random
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if b else 'arial.ttf'), s)
S, OX, OY = 12, 20, 78; W, H = 96 * S, 84 * S; CAO, RONG = OY + H + 150, 2140
im = Image.new('RGB', (RONG, CAO), (34, 36, 44)); d = ImageDraw.Draw(im); P = lambda x, z: (OX + (x + 48) * S, OY + (z + 42) * S); R = random.Random(3)
CO = [(122, 156, 76), (130, 164, 80), (140, 172, 86), (150, 180, 92), (160, 188, 98), (170, 196, 106), (182, 204, 116)]
VACH, DAT, NUOC, LUA, DA, NAU = (128, 78, 48), (212, 176, 122), (96, 138, 156), (226, 180, 58), (176, 172, 160), (70, 36, 16)
def pg(ds, c, o=None, w=3):
    q = [P(*p) for p in ds]; d.polygon(q, fill=c)
    if o: d.line(q + q[:1], fill=o, width=w)
def tron(x, z, a, b, c, o=None, w=2): X, Y = P(x, z); d.ellipse([X - a * S, Y - b * S, X + a * S, Y + b * S], fill=c, outline=o, width=w)
def chu(x, z, t, s=13, nen=(250, 244, 228), c=NAU):
    f = F(s, True); L = t.split('\n'); w = max(d.textlength(l, font=f) for l in L); X, Y = P(x, z); h = len(L) * (s + 4)
    if nen: d.rectangle([X - w / 2 - 5, Y - h / 2 - 2, X + w / 2 + 5, Y + h / 2 + 3], fill=nen, outline=c)
    for i, l in enumerate(L): d.text((X - d.textlength(l, font=f) / 2, Y - h / 2 + i * (s + 4)), l, fill=c, font=f)
def so(X, Y, n): d.ellipse([X - 13, Y - 13, X + 13, Y + 13], fill=(230, 60, 50), outline=(255, 255, 255), width=2); t = str(n); f = F(15, True); d.text((X - d.textlength(t, font=f) / 2, Y - 9), t, fill=(255, 255, 255), font=f)
def cong(p, n=14):
    p = [p[0]] + list(p) + [p[-1]]; o = []
    for i in range(1, len(p) - 2):
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
    return o + [p[-2]]
def duong(p, r):
    q = [P(*a) for a in cong(p)]
    for c, e in ((DA, .7), (DAT, 0)):
        d.line(q, fill=c, width=int((r + e) * 2 * S), joint='curve')
        for X, Y in q: v = (r + e) * S; d.ellipse([X - v, Y - v, X + v, Y + v], fill=c)
d.rectangle([*P(-48, -42), *P(48, 42)], fill=CO[0]); MEP = [24, 12, 0, -11, -21, -30]
for k, z in enumerate(MEP):
    xd = 38 - k * .9; e = [(x, z + 1.0 * math.sin(x / 9 + k) - (max(0, x - 20) / 18) ** 2 * 3.2) for x in range(-48, int(xd) + 1, 2)]; e.append((xd + .6, e[-1][1] - 2.4)); D = e + [(xd + .8, -48), (-48, -48)]
    pg([(x + (.8 if x > 30 else 0), y + 1.5) for x, y in D], VACH); pg(D, CO[k + 1])
def ruong(x0, x1, z, r, c, vi):      # một dải ruộng cong theo bậc
    t = [(x, z - r + .7 * math.sin(x / 9)) for x in range(x0, x1 + 1)]; b = [(x, z + r + .7 * math.sin(x / 9)) for x in range(x1, x0 - 1, -1)]; pg(t + b, c, vi, 3)
    for _ in range(int((x1 - x0) * r * 3)):
        X, Y = P(R.uniform(x0 + .6, x1 - .6), z + R.uniform(-r + .7, r - .5)); m = (250, 214, 96) if c == LUA else (142, 196, 70); d.line([(X, Y + 5), (X + (3 if c == LUA else 0), Y - 4)], fill=m, width=2)
BO = (120, 84, 46)
ruong(-43, -14, 17.6, 3.6, NUOC, BO); ruong(4, 32, 17.4, 3.6, NUOC, BO); ruong(-43, -27, 5.6, 3.2, NUOC, BO); ruong(-8, 31, 5.4, 3.6, NUOC, BO)
ruong(-12, 14, -5.8, 3, LUA, BO); ruong(-46, -22, -16.4, 2.6, LUA, BO); ruong(-1, 31, -16, 2.9, LUA, BO); ruong(-44, -1, -25.4, 2.4, LUA, BO); ruong(15, 31, -25.6, 2.4, LUA, BO)
DUONG = [(-1, 43), (-1, 32), (-6, 20), (-14, 10), (-20, 2), (-20, -4), (-13, -12), (-2, -20.6), (7, -24), (7, -30), (2, -36), (1, -43)]
DONG = [(49, -9), (43.5, -4), (43.4, 8), (43, 20), (38, 30), (24, 34), (10, 34.4), (0, 34)]
duong(DONG, 2.4); duong(DUONG, 3.2)
q = [P(*a) for a in cong([(-20, -2), (-26, -4.6), (-31, -5.4)])]; d.line(q, fill=DAT, width=30, joint='curve'); q = [P(*a) for a in cong([(3, -35), (-10, -36), (-20, -35.6)])]; d.line(q, fill=DAT, width=30, joint='curve')
# chòi, đình, cây, đá, rào
def vuong(x, z, a, b, c, o): d.rectangle([*P(x - a, z - b), *P(x + a, z + b)], fill=c, outline=o, width=3)
vuong(-34, -6, 4, 2.8, (206, 164, 84), (96, 62, 30)); vuong(-26, -37, 5.4, 3.4, (190, 188, 180), (110, 108, 104)); X, Y = P(-26, -37); d.polygon([(X, Y - 38), (X + 46, Y), (X, Y + 38), (X - 46, Y)], fill=(224, 170, 62), outline=(120, 74, 24))
for x, z, a in ((-43, -37, 3), (-44, 12, 2.6), (43.6, -27, 2.6), (43, 33.4, 3)): tron(x, z, a, a * .85, (74, 104, 52), (40, 60, 30), 3); tron(x, z, .7, .6, (110, 74, 48))
for x, z in ((-14, -38.6), (-11.6, -39.4), (-9.4, -38.6), (28, -38), (31, -38.6), (33.6, -37.4)): tron(x, z, 1.1, 1.1, (48, 84, 50), (28, 52, 32))
tron(27, -6.4, 2.6, 2.2, (92, 132, 58), (50, 76, 34), 3); [tron(27 + 1.8 * math.cos(k), -6.4 + 1.4 * math.sin(k), .45, .4, (240, 140, 40)) for k in range(0, 7)]
for x0, z in ((18, -4.2), (22, -28.6)): [tron(x0 + i * 1.6, z, .6, .7, (238, 206, 120), (150, 110, 50)) for i in range(4)]
for x, z, a in ((-43, 27.5, 3.4), (-40, 38, 3), (40, 39.4, 3.6), (28, 40, 2), (12, -38.4, 4.2), (17, -39, 3), (-46, -29, 2.4)): tron(x, z, a, a * .7, (138, 138, 136), (90, 90, 92), 3)
for x0 in (-34, 14): d.line([P(x0, 30), P(x0 + 18, 30)], fill=(124, 78, 44), width=6); [d.rectangle([P(x0 + i * 4.5, 30)[0] - 4, P(0, 30)[1] - 9, P(x0 + i * 4.5, 30)[0] + 4, P(0, 30)[1] + 7], fill=(96, 58, 32)) for i in range(5)]
for x in (-6.4, 4.6): tron(x, 29.4, .8, .8, (250, 214, 90), (120, 70, 20), 3)
# vùng quái
C, L_, B = (120, 84, 190), (206, 52, 44), (30, 96, 196); VUNG = [(-27, 17.4, 12, 3.6, C, 'CHUỘT ĐỒNG', 7), (18, 17.4, 13, 3.6, C, 'CHUỘT ĐỒNG', 8), (13, 5.4, 15, 3.5, C, 'CHUỘT ĐỒNG', 8), (3, -5.8, 11, 3.2, B, 'BÙ NHÌN RƠM', 7), (15, -15.8, 14, 3.2, L_, 'LỢN RỪNG', 8), (-33.6, -16.4, 11, 3, L_, 'LỢN RỪNG', 6), (-24, -25.4, 16, 2.9, B, 'BÙ NHÌN RƠM', 8), (-26, 36, 10, 3.6, L_, 'LỢN RỪNG', 6)]
for x, z, a, b, c, t, n in VUNG:
    for k in range(0, 360, 10): d.line([P(x + a * math.cos(math.radians(k + i)), z + b * math.sin(math.radians(k + i))) for i in (0, 6)], fill=c, width=5)
    for k in range(n): g = k * 6.283 / n + .4; tron(x + a * .72 * math.cos(g), z + b * .62 * math.sin(g), .55, .55, c, (255, 255, 255))
    chu(x, z, f'{t}: {n} con', 13, (255, 255, 255), c)
for x, z in ((-29.5, -3.4), (-20.6, -34.4), (4.6, 31.6), (39.8, -8), (20.6, -2.2)): tron(x, z, .75, .75, (255, 255, 255), (30, 90, 60), 3)
for o in ((0, 0, RONG, OY - 1), (0, OY + H + 1, RONG, CAO), (0, 0, OX - 1, CAO), (OX + W + 1, 0, RONG, CAO)): d.rectangle(o, fill=(34, 36, 44))
d.text((20, 12), 'BẢN PHÁC BỐ CỤC – ĐỒI BẬC THANG (nhìn từ trên, 96 × 84 đơn vị, bắc ở trên)', fill=(240, 220, 150), font=F(20, True))
d.text((20, 44), 'Sáu bậc ruộng cao dần về phía bắc.  Nâu: vách đất, không leo tắt được.  Vàng: lúa chín, đi xuyên qua được.  Xanh xám: ruộng nước, lội được.', fill=(200, 200, 210), font=F(14))
chu(11.6, -40.6, 'lên Đèo Bắc Sơn (tạm khóa)'); chu(41.6, -13, 'sang Đồng Cỏ\nChăn Thả (mở)'); chu(-12, 40.6, 'xuống Làng Nông\nTrại (tạm khóa)')
DS = [(1, 46, -8, 1470, 410), (2, 43.2, 14, None, 0), (3, -1, 37, 690, 985), (4, 1.4, -38.6, 790, 85), (5, -26, -37, 345, 60), (6, -34, -6, 250, 330), (7, -39, 17.6, 200, 770), (8, 29, 5, 1240, 620), (9, -10.4, -5.8, 640, 480), (10, 28, -16, 1130, 350), (11, 27, -6.4, 1290, 350), (12, 19.6, -4.2, 1130, 465), (13, -6.4, 29.4, 605, 850), (14, -20, 1, 400, 480), (15, 17, -37.6, 920, 85)]
for n, x, z, a, b in DS: so(*P(x, z), n)
X0 = OX + W + 30; ch = Image.open('gen_ai/ban_do/tho/doi_bac_thang/ban_1.png').convert('RGB'); K = 920 / 1536; im.paste(ch.resize((920, 613), Image.LANCZOS), (X0, OY)); d.text((X0, 44), 'BẢN 1 BẠN ĐÃ CHỌN (số trùng với bản phác)', fill=(240, 220, 150), font=F(20, True))
for n, x, z, a, b in DS:
    if a: so(X0 + a * K, OY + b * K, n)
so(X0 + 1465 * K, OY + 640 * K, 2)
CHU = ['Lối đông: sang Đồng Cỏ Chăn Thả, đi được ngay', 'Đường ven chân đồi, nối lối đông vào đường chính', 'Lối nam: xuống Làng Nông Trại, tạm khóa', 'Lối bắc: lên Đèo Bắc Sơn, tạm khóa', 'Đình mái vàng trên đỉnh, chỗ nghỉ, không có quái', 'Chòi rơm giữa đồng, chỗ nghỉ, không có quái', 'Hai ruộng nước bậc 1', 'Hai ruộng nước bậc 2',
       'Ruộng lúa chín bậc 3, có bù nhìn', 'Ruộng lúa chín bậc 4 và 5, lúa rung theo gió', 'Cây hồng sai quả', 'Lúa bó phơi trên cỏ', 'Cổng đèn và cờ vùng Thổ, hàng rào gỗ', 'Đường dốc chữ S, bậc nào cũng rẽ vào ruộng được', 'Núi đá, tùng, lau trắng quanh đỉnh']
for i, t in enumerate(CHU): X, Y = X0 + 12 + i % 2 * 470, OY + 640 + i // 2 * 32; so(X + 4, Y + 10, i + 1); d.text((X + 26, Y), t, fill=(225, 225, 235), font=F(16))
Y = OY + 640 + 8 * 32 + 14; N = {}
for v in VUNG: N[v[5]] = N.get(v[5], 0) + v[6]
d.text((X0, Y), f'QUÁI: {sum(N.values())} con, mỗi vùng một loài, đường đi để trống', fill=(240, 220, 150), font=F(17, True))
for i, (c, t) in enumerate(((C, f'Chuột đồng ({N["CHUỘT ĐỒNG"]}): đánh gần, chạy nhanh, lao vào cắn'), (L_, f'Lợn rừng ({N["LỢN RỪNG"]}): đánh gần, cúi đầu lấy đà rồi húc'), (B, f'Bù nhìn rơm bị quỷ nhập ({N["BÙ NHÌN RƠM"]}): đánh xa, quăng bó rơm từ trong ruộng'))): d.ellipse([X0 + 4, Y + 34 + i * 28, X0 + 20, Y + 50 + i * 28], fill=c); d.text((X0 + 30, Y + 32 + i * 28), t, fill=(225, 225, 235), font=F(16))
d.text((20, OY + H + 14), 'Chấm trắng: người (5): bác giữ chòi, ông lão ở đình, lính gác lối nam, người gánh lúa lối đông, cô gặt lúa.', fill=(170, 226, 236), font=F(15))
d.text((20, OY + H + 40), 'Đi thẳng theo đường từ lối đông lên đỉnh không chạm vùng quái nào.  Ruộng cháy đen ở mấy bậc trên cùng để dành cho đoạn truyện sau.', fill=(170, 226, 236), font=F(15))
im = im.crop((0, 0, RONG, OY + H + 76)); im.save('gen_ai/ban_do/tho/doi_bac_thang/ban_phac_bo_cuc.png'); print(im.size, N)
