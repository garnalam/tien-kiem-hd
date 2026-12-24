# Bảng phác lần 2 rìu nam Nghiêm Thạch: 7 hướng nặng, dữ, có cảm xúc để user chọn 5. Chỉ ghép hình đã gen (phac_rn_gen.py, phac_rn2_gen.py).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn2.py x  ->  gen_ai/tong_hop/riu_nam_bo5_phac2.png
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn.py', encoding='utf8').read().split('QX = ((255')[0])
ZE.update({'f_gam_0': .78, 'f_vac_0': .74})
QX = ((265, 0), (330, 1), (395, 2))
DEM = (.55, .62, .9)


def ma(o, x, y=DAT, z=.8, mo=.72, goc=0):
    a = bien(im('binh_0'), z, 0, goc, mo); b = a.getbbox(); o.d(a, x - (b[0] + b[2]) / 2, y - b[3])


def do_(a): return nhuom(a, (255, 90, 40), .45)


def rA():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; anh(o, 'f_dong_0', 110); toan(o, DEM); L.append((o, '1. đêm gió lớn trở lại: anh dộng cán rìu, nhắm mắt'))
    o = O(); [o.q(x, l, 2, True) for x, l in QX]
    for x, z, m in ((28, .74, .62), (66, .82, .75), (178, .82, .75), (212, .74, .62)): ma(o, x, DAT - 6, z, m)
    anh(o, 'f_gam_0', 120); toan(o, DEM); L.append((o, '2. trăm người lính năm xưa hiện lên quanh anh'))
    o = O(); [o.q(x, l, 7, True) for x, l in QX]
    fx(o, 'bui_0', 320, DAT + 6, .8, chan=1, mo=.45)
    for x, g in ((235, -28), (300, -30), (365, -26)): ma(o, x, DAT - 12, .86, .95, g); anh(o, 'e_cheo_0', 150); toan(o, (.75, .8, .95)); L.append((o, '3. cả đội bổ cùng anh một nhát, không ai bị bỏ lại'))
    return L


def rB():
    L = []
    o = O(); fx(o, 'cong_0', 345, DAT + 6, .78, chan=1); [o.q(x, l, 0, lat=1) for x, l in ((250, 0), (300, 1))]; fx(o, 'tia_set_0', 70, DAT - 10, .8); anh(o, 'f_keo_0', 140)
    L.append((o, '1. kéo rìu tóe lửa, lao vào cổng thành đóng kín'))
    o = O(); fx(o, 'cong_vo_0', 330, DAT + 8, .95, chan=1); o.q(300, 0, 3, True, y=DAT - 70, goc=30); o.q(360, 1, 3, True, y=DAT - 40, goc=-25); anh(o, 'f_hat_0', 225)
    L.append((o, '2. một nhát hất tung cả cánh cổng'))
    o = O(); [o.q(x, l, 8, True) for x, l in QX]; fx(o, 'cong_vo_0', 300, DAT - 10, 1.25, chan=1, mo=.9); fx(o, 'bui_0', 330, DAT + 6, .9, chan=1, mo=.6); anh(o, 'b_quet_0', 120)
    L.append((o, '3. ván gỗ, đinh đồng, đá cổng văng xuyên cả bầy'))
    return L


def rC():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; fx(o, 'nung_0', 150, DAT - 130, .62, mo=.75); anh(o, 'f_gam_0', 120); L.append((o, '1. sáu năm im lặng, giờ anh gầm lên, rìu nung đỏ'))
    o = O(); o.q(275, 1, 3, True, y=DAT - 95, goc=40); o.q(360, 0, 1, True); anh(o, 'f_hat_0', 215)
    fx(o, 'tia_set_0', 150, DAT - 6, .7); L.append((o, '2. hất lên, bổ xuống, mỗi nhát nặng hơn nhát trước'))
    o = O(); o.g(do_(bien(im('vet_tang_0'), 1.2)), 225, DAT - 44); o.g(do_(bien(im('vet_tang_0'), 1.1, 1, 180, .7)), 205, DAT - 50)
    o.q(55, 0, 3, True, y=DAT - 30, goc=-35, lat=1); o.q(390, 2, 3, True, y=DAT - 40, goc=35); o.q(330, 1, 8, True); anh(o, 'f_xoay_0', 215)
    L.append((o, '3. cầm tận chuôi xoay một vòng, hất văng cả vòng vây'))
    return L


def rD():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; fx(o, 'cu_phu_0', 120, DAT - 150, .55, mo=.65); anh(o, 'f_vac_0', 120); L.append((o, '1. dồn hết sức, đá và bụi tụ quanh lưỡi rìu'))
    o = O(); [o.q(x, l, 1, True) for x, l in QX]; fx(o, 'cu_phu_0', 130, 95, 1.05); anh(o, 'f_vac_0', 120); L.append((o, '2. lưỡi rìu hóa thành một lưỡi đá khổng lồ'))
    o = O(); fx(o, 'bui_0', 310, DAT + 6, 1.2, chan=1, mo=.75); fx(o, 'cu_phu_0', 300, DAT - 75, 1.0, goc=-90)
    o.q(285, 0, 3, True, y=DAT - 120, goc=50); o.q(370, 1, 3, True, y=DAT - 80, goc=-40); o.q(415, 2, 8, True); anh(o, 'b_quet_0', 105); L.append((o, '3. quét ngang một nhát, cả sân bị quét sạch'))
    return L


def rE():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; fx(o, 'bui_0', 200, DAT + 6, .8, chan=1, mo=.8); fx(o, 'manh_0', 225, DAT - 30, .55, mo=.8); anh(o, 'd_gio_0', 120)
    L.append((o, '1. bổ xuống đất, cả sườn núi rung chuyển'))
    o = O(); [o.q(x, l, 2, True) for x, l in QX]; fx(o, 'lo_0', 270, DAT + 10, 1.25, chan=1); anh(o, 'e_cheo_0', 85); L.append((o, '2. đất đá lở ầm ầm, cuốn qua cả bầy'))
    o = O(); [o.q(x, l, 9, True) for x, l in QX]; fx(o, 'lo_0', 330, DAT + 14, .9, chan=1, mo=.55); fx(o, 'manh_0', 300, DAT - 60, .9); anh(o, 'f_hat_0', 175, DAT - 18)
    L.append((o, '3. bổ vỡ tảng đá to nhất chắn đường'))
    return L


def rF():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; fx(o, 'tang_0', 200, DAT - 95, .55); anh(o, 'f_hat_0', 130); L.append((o, '1. hất bổng một tảng đá to bằng người'))
    o = O(); [o.q(x, l, 0) for x, l in QX]; fx(o, 'tang_0', 215, 70, .55); anh(o, 'f_xoay_0', 150); L.append((o, '2. xoay người lấy đà khi đá còn trên không'))
    o = O(); o.q(280, 0, 3, True, y=DAT - 40, goc=-30); o.q(345, 1, 3, True, y=DAT - 20, goc=25); o.q(405, 2, 8, True); fx(o, 'manh_0', 290, DAT - 75, 1.15); anh(o, 'b_quet_0', 115)
    L.append((o, '3. đập vỡ tảng đá, mảnh đá bắn như mưa tên'))
    return L


def rG():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; [fx(o, 'bui_0', 125, DAT + 4, .35 + .12 * i, chan=1, mo=.35) for i in range(3)]; anh(o, 'f_dong_0', 110); toan(o, DEM)
    L.append((o, '1. dộng cán rìu ba nhịp, như ông lính già trên tường'))
    o = O(); [o.q(x, l, 1, True) for x, l in QX]; fx(o, 'song_dan_0', 200, 95, 1.15); anh(o, 'f_dong_0', 110); toan(o, (.7, .72, .9)); L.append((o, '2. từ xa tiếng đàn đáp lại; lần này anh nghe và tin'))
    o = O(); fx(o, 'song_dan_0', 250, DAT - 70, 1.2, mo=.8); fx(o, 'manh_0', 300, DAT - 30, .8, mo=.85); [o.q(x, l, 9, True) for x, l in QX]; fx(o, 'bui_0', 320, DAT + 6, 1.0, chan=1, mo=.7); anh(o, 'e_cheo_0', 140)
    L.append((o, '3. bổ theo nhịp đàn, cả mặt đất cùng lên tiếng'))
    return L


HANG = [('A. Bách Binh (bi tráng: đêm gió lớn, trăm người lính đã mất)', 'Trời tối sầm, gió rít. Anh dộng cán rìu, nhắm mắt. Bóng trăm người lính Thạch Sơn năm xưa hiện lên quanh anh, giơ rìu. Anh bổ một nhát, cả đội bổ cùng, từng lớp rìu vàng giáng xuống cả bầy. Lần này không ai bị bỏ lại.',
         'Đã soát: chưa ai có đồng đội đã mất. Hơi giống: bốn phân thân (phi tiêu nam 4), năm bóng ngọc (cung nữ 2); ở đây là người khác, và anh vẫn tự bổ. Đấu 1 người: một nhát rất nặng, thấy trời tối thì né kịp.', rA),
        ('B. Phá Môn (cánh cổng đã đóng sau lưng anh năm mười sáu tuổi)', 'Anh kéo rìu lết đất tóe lửa, lao tới. Một cánh cổng thành khổng lồ hiện ra chắn trước mặt. Một nhát hất tung cả cánh cổng: ván gỗ, đinh đồng, đá cổng văng xuyên qua cả bầy.',
         'Đã soát: chưa ai có cổng thành. Lao tới rồi dừng lại phá, không lướt xuyên qua. Đấu 1 người: chiêu áp sát, mảnh cổng bay thành hình nón phía trước.', rB),
        ('C. Cuồng Phủ (sáu năm dồn nén, bùng ra một lần)', 'Anh gầm lên, rìu nung đỏ. Liên hoàn nhát này nặng hơn nhát trước: hất lên, bổ xuống, rồi cầm tận chuôi xoay một vòng hất văng cả vòng vây, vệt quét đỏ như sắt nung.',
         'Đã soát: hơi giống đao nam chiêu 3 Đốt Máu (gầm, bùng lửa), nhưng đây là chuỗi đòn chứ không biến thân. Xoay một vòng duy nhất, không phải lốc xoáy. Đấu 1 người: chuỗi đòn dồn ép liên tục.', rC),
        ('D. Khai Thiên Cự Phủ (vác cả ngọn núi trên tay)', 'Anh dồn hết sức, đá và bụi tụ quanh lưỡi rìu, hóa thành một lưỡi rìu đá khổng lồ có vân vàng chảy bên trong. Anh tự vác nó lên rồi quét ngang một nhát, cả sân bị quét sạch.',
         'Đã soát: vũ khí khổng lồ đã có ở kiếm nam 5, giáo nam 4, nhưng ở đó rơi từ trời; ở đây chính anh vác và vung. Đấu 1 người: tầm rất rộng, ra đòn chậm.', rD),
        ('E. Sơn Lở (cả sườn núi đổ theo nhát rìu)', 'Anh bổ thẳng xuống đất, sườn núi rung chuyển rồi lở ầm ầm. Dòng đất đá cuốn qua cả bầy, anh lao theo, bổ vỡ tảng to nhất chắn đường.',
         'Đã soát: Thổ rìu đã có đá và vết nứt (đòn thường, chiêu K); đá lở lăn ngang là mới. Khác núi mực rơi từ trời của côn nam 4. Đấu 1 người: dòng đá đi thẳng một hướng, né sang bên được.', rE),
        ('F. Phá Thạch (tảng đá thành mưa đạn)', 'Anh hất bổng một tảng đá to bằng người, xoay người lấy đà khi đá còn trên không, rồi đập vỡ nó. Mảnh đá bắn như mưa tên vào cả bầy phía trước.',
         'Đã soát: hơi giống quạt nam chiêu 4 (tâng quả cầu gió rồi đập), khác vật liệu và cách nổ. Đấu 1 người: đánh xa vừa, mảnh đá tỏa hình nón.', rF),
        ('G. Tiếng Đàn Đáp Lời (cấp 30: thôi không im lặng nữa)', 'Đêm, anh dộng cán rìu ba nhịp như ông lính già trên tường thành. Từ xa tiếng đàn Thiên Âm đáp lại thành sóng nhạc vàng. Lần này anh nghe và tin: anh bổ theo nhịp đàn, mỗi nhịp một nhát, cả mặt đất cùng lên tiếng.',
         'Đã soát: dây đàn sáng là của chiêu K đàn; ở đây là sóng nhạc từ xa tới, gắn với truyện hai phái. Đấu 1 người: ba nhịp có tiếng báo trước, nhịp cuối nặng nhất.', rG)]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 10; RW = 3 * W + 4 * KC; TOP = 84; RONG = RW - 2 * KC
KH = [(gay(m, 18, RONG), gay(s, 17, RONG)) for t, m, s, r in HANG]
RHs = [34 + 24 * len(a) + 22 * len(b) + 6 + H + 30 for a, b in KH]
V = Image.new('RGB', (RW, TOP + sum(RHs) + 10), (24, 26, 22)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Thổ rìu nam Nghiêm Thạch, phác lần 2: 7 hướng, chọn 5', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Nặng, dữ, có cảm xúc. Hình vẽ thử cho bản phác; làm thật sẽ liền mạch, đủ 3 hướng, rìu đúng hình gốc.', font=f(19), fill=(230, 190, 140))
y = TOP
for (t, m, s, r), (a, b), rh in zip(HANG, KH, RHs):
    d.text((KC + 4, y), t, font=f(25, 1), fill=(255, 200, 110)); yy = y + 34
    for l in a: d.text((KC + 4, yy), l, font=f(18), fill=(235, 235, 225)); yy += 24
    for l in b: d.text((KC + 4, yy), l, font=f(17), fill=(205, 215, 140)); yy += 22
    yy += 6
    for j, (o, c) in enumerate(r()):
        x = KC + j * (W + KC); V.paste(o.v.convert('RGB'), (x, yy)); d.rectangle((x, yy + H, x + W - 1, yy + H + 27), fill=(38, 42, 34)); d.text((x + 8, yy + 1 + H), c, font=f(16), fill='white')
    y += rh
V.save('gen_ai/tong_hop/riu_nam_bo5_phac2.png'); print(V.size)
