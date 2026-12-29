# Bảng phác chiêu 4 lần 2 cho phi tiêu nữ Nhật Sa (user 22/12: "thuần sử dụng phi tiêu đi múa may hoa mỹ 1 chút, chán cái kiểu nảy với sát thương hàng loạt").
# Một mục tiêu, không nảy. Chỉ ghép hình đã gen sẵn: co giãn, lật, xoay, mờ, nhuộm. python gen_ai/ket_qua/hoa/phac_tnu/phac_tnu4c.py x
import numpy as np
exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tnu5.py', encoding='utf8').read().split('QUAI = ')[0])
QX = 320; Z1 = 1.75; TZ = 1.05      # một con địch to hơn, tiêu một cỡ
TAY = {'f_luot': (95, 44), 'a_xoay': (10, 10), 'a_thap': (110, 48), 'h_xoe': (118, 30), 'b_da': (76, 14), 'd_quet': (85, 40),
       'e_bat': (96, 34), 'n_da': (110, 40), 'd_tung': (75, 5), 'g_lui': (90, 8), 'f_lat': (85, 60), 'g_ngam': (116, 40)}


def dich(o, k=0, h=False, x=QX):
    a = bien(quai(1, k, h), Z1); o.bong(x, DAT, 32); b = a.getbbox(); o.d(a, x - (b[0] + b[2]) / 2, DAT - b[3])


def nguoi(o, t, x, y=DAT, lat=0):
    p = o.ng(t + '_0', x, y, lat); hx, hy = TAY[t]; bb = im(t + '_0').getbbox(); return p[0] + bb[0] + hx, p[1] + bb[1] + hy


def hien(a, mo): b = np.array(a).astype(float); b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def doan(o, p, q, z=.4, mo=1., a=None):      # một đoạn vệt từ p tới q
    a = a or im('vet_bay_0'); dx, dy = q[0] - p[0], q[1] - p[1]; L_ = np.hypot(dx, dy)
    a = a.resize((max(4, int(L_ * 1.15)), max(2, int(a.height * z))), 0).rotate(-np.degrees(np.arctan2(dy, dx)), expand=True, resample=0)
    o.g(hien(a, mo) if mo < 1 else a, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def duong(o, P, z=.4, mo0=.25, mo1=1., a=None):      # vệt cong theo dãy điểm, mờ ở đuôi, rõ ở đầu
    for i in range(len(P) - 1): doan(o, P[i], P[i + 1], z, mo0 + (mo1 - mo0) * i / max(1, len(P) - 2), a)


def cung(cx, cy, rx, ry, a0, a1, n=10): return [(cx + rx * np.cos(np.radians(a)), cy + ry * np.sin(np.radians(a))) for a in np.linspace(a0, a1, n)]


LUA = nhuom(im('vet_bay_0'), (196, 28, 40), .85)      # dải lụa đỏ (bản phác: vệt bay nhuộm đỏ)


def rA():
    L = []
    o = O(); dich(o); t = nguoi(o, 'f_luot', 175); duong(o, cung(*t, 26, 10, 200, 520, 14), .3, .2, .9); o.tieu(*t, 3, TZ, 1)
    L.append((o, '1. tiêu xoay tít trên đầu ngón tay, cô lướt sát tới'))
    o = O(); dich(o, 1, True); t = nguoi(o, 'a_xoay', 262); duong(o, cung(262, 120, 70, 50, 20, -200, 14), .45, .15, 1.)
    o.tieu(*t, 6, TZ); fx(o, 'trung_cat_0', QX - 10, 190, .38); L.append((o, '2. xoay một vòng, chuyền tiêu qua đầu, cắt ngược'))
    o = O(); dich(o, 2, True); t = nguoi(o, 'a_thap', 235); duong(o, cung(300, 200, 80, 34, 160, 20, 14), .45, .15, 1.)
    o.tieu(*t, 9, TZ); fx(o, 'trung_cat_0', QX, 232, .38); L.append((o, '3. hạ thấp, tiêu lướt sát gối, vệt vàng cong mảnh'))
    o = O(); dich(o, 6, True)
    for P, m in ((cung(300, 150, 60, 40, 200, 340, 10), .55), (cung(330, 210, 70, 30, 170, 20, 10), .55), (cung(320, 160, 40, 80, 250, 120, 10), .6)): duong(o, P, .4, m * .6, m)
    duong(o, [(170, 120), (240, 150), (310, 190), (380, 215)], .6, .5, 1.); fx(o, 'trung_cat_0', QX, 190, .6)
    t = nguoi(o, 'h_xoe', 150); o.tieu(*t, 2, TZ); L.append((o, '4. nhát cuối thật dài: mọi vệt vàng bừng cùng lúc'))
    return L


def rB():
    L = []
    o = O(); dich(o); t = nguoi(o, 'a_xoay', 160); P = cung(160, 205, 84, 24, -160, 180, 20); duong(o, P, .55, .5, 1., LUA); o.tieu(*P[-1], 4, TZ, 1)
    L.append((o, '1. buộc tiêu vào dải lụa đỏ, quay vòng quanh eo'))
    o = O(); dich(o, 1, True); t = nguoi(o, 'b_da', 150); P = [t] + [(t[0] + (QX - 20 - t[0]) * s, t[1] + (175 - t[1]) * s + 10 * np.sin(s * 9)) for s in np.linspace(.1, 1, 9)]
    duong(o, P, .55, .7, 1., LUA); o.tieu(*P[-1], 7, TZ, 1); fx(o, 'trung_cat_0', QX - 15, 178, .4); L.append((o, '2. đá vào dây: tiêu phóng thẳng tới ngực địch'))
    o = O(); dich(o, 2, True); t = nguoi(o, 'd_quet', 190); P = [t] + cung(300, 160, 105, 70, 200, 400, 14)
    duong(o, P, .55, .6, 1., LUA); o.tieu(*P[-1], 10, TZ, 1); fx(o, 'trung_cat_0', QX + 12, 185, .4); L.append((o, '3. lụa vắt qua vai, tiêu vòng ra chém sau lưng địch'))
    o = O(); dich(o, 6, True); t = nguoi(o, 'e_bat', 165); P = [(t[0] + 6 + s * 150, t[1] + 20 + s * 60 + 18 * np.sin(s * 14)) for s in np.linspace(0, 1, 16)]
    duong(o, P, .55, .9, .35, LUA); o.tieu(*t, 0, TZ); L.append((o, '4. giật dây, tiêu về tay, lụa đỏ rơi uốn lượn'))
    return L


def rC():
    L = []
    o = O(); dich(o); t = nguoi(o, 'b_da', 175); duong(o, cung(t[0] - 10, t[1] - 10, 18, 70, 90, -60, 10), .35, .2, .8); o.tieu(t[0] + 10, t[1] - 72, 1, TZ)
    L.append((o, '1. thả tiêu xuống cát, hất gót tung lên'))
    o = O(); dich(o); t = nguoi(o, 'f_lat', 215, DAT - 30)
    for i, (cx, cy) in enumerate(((180, 200), (215, 130), (250, 120))): duong(o, cung(cx, cy, 22, 34, 180, 360, 8), .3, .15 + .2 * i, .4 + .2 * i)
    o.tieu(272, 120, 5, TZ); L.append((o, '2. tâng bằng gối, vai, mu chân: tiêu không chạm đất'))
    o = O(); dich(o, 1, True); t = nguoi(o, 'n_da', 225); duong(o, cung(285, 155, 55, 28, 180, 470, 16), .4, .2, 1.)
    o.tieu(338, 150, 8, TZ); fx(o, 'trung_cat_0', QX - 8, 160, .42); L.append((o, '3. mỗi cú đá, tiêu vạch một vòng sượt qua mặt địch'))
    o = O(); dich(o, 6, True); t = nguoi(o, 'g_lui', 230); duong(o, [t, (270, 120), (320, 185), (380, 240)], .6, .4, 1.)
    fx(o, 'trung_cat_0', QX, 185, .6); o.tieu(388, 244, 11, TZ, 1); L.append((o, '4. lộn ngược đá cú cuối, tiêu xé chéo qua người địch'))
    return L


HANG = [('A. Kim Tiêu Vũ (cầm tiêu múa sát người, như múa dao)', 'Tiêu không rời tay. Tiêu xoay tít trên đầu ngón tay, cô lướt sát tới, xoay một vòng chuyền tiêu qua đầu cắt ngược, hạ thấp lướt sát gối. Mỗi nhát để một vệt vàng cong mảnh; nhát cuối thật dài, mọi vệt bừng sáng cùng lúc.',
         'Đã soát: chưa ai múa phi tiêu cầm tay. Xoay trên đầu ngón tay hơi giống quạt nam chiêu 1 (quạt xoay trên ngón tay), không lăn vai. Vệt bừng cuối chiêu hơi giống đao nam chiêu 2.  Đấu 1 người: áp sát, liên tục.', rA),
        ('B. Thằng Tiêu (tiêu buộc dải lụa đỏ, múa như dây phóng tiêu)', 'Cô buộc tiêu vào một dải lụa đỏ dài, quay vòng quanh eo, đá vào dây cho tiêu phóng thẳng tới ngực địch. Lụa vắt qua vai, cô xoay người, tiêu vòng ra chém sau lưng. Cô giật dây, tiêu về tay, lụa đỏ rơi uốn lượn.',
         'Đã soát: dải lụa giống kiếm nữ (dải lụa), nhưng ở đây lụa chỉ là dây buộc tiêu. Giật tiêu về gần kiểu "ném rồi gọi về", nhưng có dây nối và cô kéo bằng tay.  Đấu 1 người: giữ đối thủ ở xa một sải dây.', rB),
        ('C. Đá Cầu Tiêu (tâng tiêu bằng chân như đá cầu)', 'Cô thả tiêu xuống cát, hất gót tung lên, rồi tâng bằng gối, vai, mu chân; tiêu xoay không chạm đất. Mỗi cú đá, tiêu vạch một vòng ngắn sượt qua mặt địch rồi về chân. Cú cuối cô lộn ngược đá, tiêu xé chéo qua người địch.',
         'Đã soát: chưa ai đá cầu. Tâng hơi giống quạt nam chiêu 4 Cầu Gió (tâng quả gió trên mặt quạt), nhưng ở đây tâng chính cây tiêu bằng chân.  Đấu 1 người: tiêu bay quanh người cô, đối thủ khó lại gần.', rC)]
KC = 10; RW = 4 * W + 5 * KC; RH = H + 34 + 118; TOP = 84
V = Image.new('RGB', (RW, TOP + RH * 3 + 10), (24, 27, 24)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Hỏa phi tiêu nữ (Nhật Sa), chiêu 4 mới lần 2: chỉ múa phi tiêu, một mục tiêu', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Không nảy, không đánh cả bầy. Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng.', font=f(19), fill=(240, 170, 150))
import textwrap
for i, (t, m, s, r) in enumerate(HANG):
    y = TOP + i * RH; d.text((KC + 4, y), t, font=f(25, 1), fill=(255, 200, 110))
    d.text((KC + 4, y + 34), '\n'.join(textwrap.wrap(m, 200)), font=f(18), fill=(235, 235, 225)); d.text((KC + 4, y + 82), '\n'.join(textwrap.wrap(s, 215)), font=f(16), fill=(205, 215, 140))
    for j, (o, c) in enumerate(r()):
        x = KC + j * (W + KC); V.paste(o.v.convert('RGB'), (x, y + 114)); d.rectangle((x, y + 114 + H, x + W - 1, y + 114 + H + 27), fill=(38, 44, 38)); d.text((x + 8, y + 115 + H), c, font=f(16), fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu4_mua_phac.png'); print(V.size)
