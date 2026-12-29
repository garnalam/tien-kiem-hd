# Bảng phác bộ 5 chiêu Thổ rìu nam Nghiêm Thạch. Chỉ ghép hình đã gen (phac_rn_gen.py): co giãn, lật, xoay, mờ, nhuộm.
# python gen_ai/ket_qua/tho/phac_rn/phac_rn.py x  ->  gen_ai/tong_hop/riu_nam_bo5_phac.png
import numpy as np
exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tnu.py', encoding='utf8').read().split('def r1')[0])
R = 'gen_ai/ket_qua/tho/phac_rn/'; NEN = (70, 74, 56)
CHOP = Image.open('gen_ai/ket_qua/hoa/kim_tieu/chop/02.png').convert('RGBA')
BAN = Image.open('gen_ai/don_moi/tho_riu_nu/goc_east.png').convert('RGBA')
ZE = {'e_dung_0': .8}


def nhuom(a, k=(255, 236, 170), w=.6, mo=1.):
    b = np.array(a).astype(float); b[..., :3] += (np.array(k) - b[..., :3]) * w; b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def toan(o, k=(1., 1., 1.)):      # nhuộm cả khung (giờ trong ngày)
    b = np.array(o.v).astype(float); b[..., :3] *= np.array(k); o.v = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))


def anh(o, t, x, y=DAT, lat=0, mo=1.):      # người, cỡ đồng đều
    a = bien(im(t), ZE.get(t, 1), lat, 0, mo); o.bong(x); b = a.getbbox(); o.d(a, x - (b[0] + b[2]) / 2, y - b[3])


def bong_dai(o, t, x, huong, mo=.55):      # bóng người đổ dài trên đất (chính hình người, đen, ép dẹt, nghiêng)
    a = bien(im(t), ZE.get(t, 1)); a = a.crop(a.getbbox()); b = np.array(a); b[..., :3] = 10; b[..., 3] = (b[..., 3] > 0) * 255 * mo
    s = Image.fromarray(b.astype(np.uint8)).transpose(1).resize((a.width, int(a.height * .32)), 0)
    w0, h0 = s.size; s = s.transform((w0 + h0 * 3, h0), Image.AFFINE, (1, -3 * huong, -3 * h0 if huong < 0 else 0, 0, 1, 0), 0)
    o.d(s, x - w0 / 2 - (3 * h0 if huong < 0 else 0), DAT - 4)


def tia(o, x, y, z=.55): o.g(bien(CHOP, z), x, y)


def van(o, x, y=DAT - 34, z=.44, mo=.95, sang=0):
    a = bien(im('van_0'), z, 0, 25, mo); o.g(nhuom(a, (255, 255, 235), .7) if sang else a, x, y)


def cat(o, x, y, dai=1., goc=-24, mo=1.):
    a = im('duong_cat_0'); a = a.resize((int(a.width * dai), a.height), 0); o.g(bien(a, 1, 0, goc, mo), x, y)


QX = ((255, 0), (322, 1), (392, 2))


def rA():
    L = []
    o = O(); [o.q(x, l, 0, lat=0) for x, l in QX]; anh(o, 'a_nhin_0', 95); L.append((o, '1. đứng yên, nhìn thật lâu'))
    o = O(); [o.q(x, l, 0) for x, l in QX]; [van(o, x) for x, l in QX]; anh(o, 'a_nhin_0', 95); o.g(nhuom(bien(im('van_0'), .16), (255, 240, 170), .3, .9), 112, DAT - 92); L.append((o, '2. anh thấy "vân" của từng con'))
    o = O(); [o.q(x, l, 1, True) for x, l in QX]; [van(o, x) for x, l in QX]; anh(o, 'a_cat_0', 185); L.append((o, '3. một bước, một nhát nhẹ'))
    o = O(); [o.q(x, l, 6, True) for x, l in QX]; [van(o, x, sang=1) for x, l in QX]; [cat(o, x, DAT - 40, .3) for x, l in QX]; anh(o, 'a_cat_0', 185)
    L.append((o, '4. một nhịp sau, mọi vân cùng tách'))
    return L


def rB():
    L = []
    o = O(); o.q(245, 0, 0, lat=1); o.q(320, 1, 0, lat=1); anh(o, 'b_do_0', 140); tia(o, 205, 175); L.append((o, '1. dựng rìu làm tường, đỡ không lùi'))
    o = O(); o.q(240, 2, 0, lat=1); o.q(318, 0, 1, lat=1); o.q(385, 1, 0, lat=1); anh(o, 'b_do_0', 140); [tia(o, 200 + dx, 160 + dy, .45) for dx, dy in ((0, 0), (10, 30), (-6, 52))]
    L.append((o, '2. đỡ bao nhiêu đòn, tích bấy nhiêu sức'))
    o = O(); [o.q(x + 15, l, 3, True, goc=-10) for x, l in QX]; o.g(bien(im('vet_tang_0'), 1.15), 290, DAT - 42); anh(o, 'b_quet_0', 140)
    L.append((o, '3. nhả ra một nhát quét ngang thật rộng'))
    o = O(); fx(o, 'bui_0', 320, DAT + 4, .9, chan=1, mo=.8); o.g(bien(im('vet_tang_0'), 1.15, 0, 0, .4), 290, DAT - 42); [o.q(x + 25, l, 8, True) for x, l in QX]; anh(o, 'b_quet_0', 140)
    L.append((o, '4. vệt quét là vách đá nhiều tầng, đẩy văng cả bầy'))
    return L


def rC():
    L = []
    o = O(); [o.q(x + 10, l, 0, lat=0) for x, l in QX]; anh(o, 'c_cam_0', 130); L.append((o, '1. cắm rìu xuống đất, đứng thẳng'))
    o = O(); fx(o, 'bui_0', 215, DAT + 2, 1.1, chan=1, mo=.7); fx(o, 'tuong_0', 215, DAT - 30, .7, chan=1, mo=.45); [o.q(x + 20, l, 0) for x, l in QX]; anh(o, 'c_cam_0', 130)
    L.append((o, '2. bụi đất tụ lại thành một đoạn tường thành'))
    o = O(); o.q(345, 0, 3, True, goc=-12); o.q(388, 1, 3, True, goc=-10); o.q(418, 2, 3, True); fx(o, 'tuong_0', 232, DAT + 6, .62, chan=1); anh(o, 'c_cam_0', 95); tia(o, 318, DAT - 40, .5)
    L.append((o, '3. tường dựng trước mặt: quái, đạn đều dội lại'))
    o = O(); o.q(350, 0, 0); o.q(405, 2, 0); fx(o, 'tuong_0', 245, DAT + 6, .62, chan=1, mo=.85); b = BAN.crop(BAN.getbbox()); o.c(nhuom(b, (255, 225, 150), .18), 60); anh(o, 'c_cam_0', 140)
    L.append((o, '4. ai đứng sau tường được che chắn'))
    return L


def rD():
    L = []
    o = O(); o.q(330, 1, 0, lat=0); o.q(395, 0, 0); anh(o, 'd_gio_0', 150); L.append((o, '1. giơ rìu bổ một nhát hết sức'))
    o = O(); o.q(305, 1, 1, True); o.q(390, 0, 0); anh(o, 'd_gio_0', 245); L.append((o, '2. lưỡi rìu dừng ngay trên đầu địch'))
    o = O(); fx(o, 'ap_0', 305, DAT + 10, .62, chan=1); o.q(305, 1, 6, True); o.q(390, 0, 2, True); anh(o, 'd_gio_0', 245)
    L.append((o, '3. sức nhát rìu không mất, đè địch quỳ xuống'))
    o = O()
    for x, l in ((290, 1), (350, 0), (405, 2)): fx(o, 'ap_0', x, DAT + 10, .45, chan=1, mo=.75); o.q(x, l, 7, True)
    anh(o, 'd_gio_0', 200); L.append((o, '4. cả vùng trước mặt bị ép quỳ, đứng im'))
    return L


Q5 = ((55, 0, 1), (125, 2, 1), (310, 1, 0), (385, 0, 0))


def rE():
    L = []
    o = O(); bong_dai(o, 'e_dung_0', 215, -1); [o.q(x, l, 0, lat=a) for x, l, a in Q5]; anh(o, 'e_dung_0', 215); toan(o, (1.08, .98, .85)); L.append((o, '1. sáng: đứng nhìn, bóng đổ dài về tây'))
    o = O(); bong_dai(o, 'e_dung_0', 215, 1); [o.q(x + (12 if x > 215 else -12) * 0 , l, 0, lat=a) for x, l, a in Q5]; anh(o, 'e_dung_0', 215); toan(o, (1.1, .8, .66))
    L.append((o, '2. bóng xoay quanh chân: cả ngày dồn vào một nhát'))
    o = O(); [o.q(x, l, 1, True, lat=a) for x, l, a in Q5]; anh(o, 'e_cheo_0', 215); cat(o, 215, DAT - 50, 1.6, -16); L.append((o, '3. một nhát chéo: một đường sáng cắt ngang cả cảnh'))
    o = O(); [o.q(x, l, 9, True, lat=a) for x, l, a in Q5]; anh(o, 'e_cheo_0', 215); cat(o, 215, DAT - 50, 1.6, -16, .7)
    v = np.array(o.v); yy, xx = np.mgrid[:H, :W]; tren = yy < (DAT - 50) + np.tan(np.radians(16)) * (215 - xx); m = np.roll(np.roll(v, 7, 1), -3, 0); v[tren] = m[tren]; o.v = Image.fromarray(v)
    [fx(o, 'bui_0', x, DAT + 6, .42, chan=1, mo=.6) for x in (70, 330, 395)]; L.append((o, '4. cả cảnh lệch theo vết cắt rồi khép lại'))
    return L


HANG = [('1. Đọc Vân (đánh dấu rồi tách, theo tích tập bổ đá)', 'Đứng yên nhìn một nhịp, trên mỗi con hiện một đường vân vàng như vân đá. Một bước, một nhát nhẹ. Một nhịp sau mọi đường vân cùng tách, cả bầy khuỵu.',
         'Đã soát: chưa ai dùng vân đá. Hơi giống: vết chém hiện muộn của đao nam chiêu 2 (chữ X lửa). Đấu 1 người: đứng yên nhìn là để lộ mình, bù lại nhát tách rất nặng.', rA),
        ('2. Hai Mươi Chiêu (đỡ đòn rồi nhả, theo trận ở đại hội)', 'Dựng rìu làm tường, đỡ mà không lùi; mỗi đòn đỡ được làm lưỡi rìu sáng thêm. Nhả ra một nhát quét ngang thật rộng, vệt quét là cả vách đá nhiều tầng như vách hẻm núi.',
         'Đã soát: chưa ai có thế đỡ rồi nhả đòn; vệt vách đá nhiều tầng là của riêng anh. Quét ngang rộng thì chiêu khác đã có, chỗ khác là sức tích từ đòn đỡ. Đấu 1 người: đối thủ phải chọn ngừng đánh hay để anh tích sức.', rB),
        ('3. Tường Còn Nhà Còn (che chắn, câu cửa miệng của phái)', 'Cắm rìu xuống đất. Bụi đất bốc lên tụ thành một đoạn Trường Thành trước mặt: quái và đạn đều dội lại, người phe mình đứng sau được che.',
         'Đã soát: chưa ai dựng tường. Hơi giống: "mọc từ đất" (ở đây tường tụ từ bụi trên không); vai che chắn hơi giống cờ lửa đao nữ (cờ tăng sát thương). Đấu 1 người: chặn đạn phái đánh xa; cận chiến đi vòng được.', rC),
        ('4. Đình Phủ (nhát rìu dừng giữa chừng, theo truyện cấp 1–5)', 'Giơ rìu bổ hết sức, rồi dừng ngay trên đầu địch. Sức nhát rìu không mất: nó đè cả vùng trước mặt quỳ xuống, đứng im một lúc.',
         'Đã soát: chưa ai có nhát rìu dừng lại; không bổ trúng, không nứt đất, không cọc đá. Cùng vai khống chế với quạt nữ chiêu 4 (ru ngủ), khác cách làm. Đấu 1 người: thấy anh giơ rìu thì né kịp.', rD),
        ('5. Bá Phủ (chiêu lớn, cấp 30: dồn cả ngày vào một nhát)', 'Đứng nhìn, bóng anh xoay quanh chân như cả một ngày trôi qua, quái quanh cứ kéo tới. Rồi một nhát chéo: một đường sáng cắt ngang cả cảnh, cả cảnh lệch theo vết cắt rồi khép lại.',
         'Đã soát: chưa ai cắt đôi cả khung cảnh, không dùng mặt trời (chỉ có bóng xoay). Hơi giống: xẻ đôi mặt trời (đao nữ chiêu 4), bổ đôi thành vàng (phi tiêu nữ chiêu 3). Đấu 1 người: đường cắt thẳng nên né sang bên được.', rE)]
KC = 10; RW = 4 * W + 5 * KC; RH = H + 34 + 92; TOP = 84
V = Image.new('RGB', (RW, TOP + RH * 5 + 10), (24, 26, 22)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Thổ rìu nam (Nghiêm Thạch), bộ 5 chiêu: đứng nhìn rất lâu, rồi một nhát', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Dáng người và hiệu ứng vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng, rìu giữ đúng hình gốc.', font=f(19), fill=(230, 190, 140))
for i, (t, m, s, r) in enumerate(HANG):
    y = TOP + i * RH; d.text((KC + 4, y), t, font=f(25, 1), fill=(255, 200, 110)); d.text((KC + 4, y + 34), m, font=f(18), fill=(235, 235, 225)); d.text((KC + 4, y + 60), s, font=f(17), fill=(205, 215, 140))
    for j, (o, c) in enumerate(r()):
        x = KC + j * (W + KC); V.paste(o.v.convert('RGB'), (x, y + 88)); d.rectangle((x, y + 88 + H, x + W - 1, y + 88 + H + 27), fill=(38, 42, 34)); d.text((x + 8, y + 89 + H), c, font=f(16), fill='white')
V.save('gen_ai/tong_hop/riu_nam_bo5_phac.png'); print(V.size)
