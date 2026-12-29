# Bảng phác lần 3 rìu nam: 6 hướng, mỗi hướng một hình biểu tượng Thổ thật lớn, rực sáng vàng hổ phách (rút từ khảo sát 30 chiêu đã duyệt).
# python gen_ai/ket_qua/tho/phac_rn/phac_rn3.py x  ->  gen_ai/tong_hop/riu_nam_bo5_phac3.png
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn.py', encoding='utf8').read().split('QX = ((255')[0])
ZE.update({'f_gam_0': .78, 'f_vac_0': .74})
QX = ((275, 0), (338, 1), (400, 2))


def mo_day(a, k=.3):      # mờ dần phần đáy (hình bị cắt ngang ở đáy)
    b = np.array(a).astype(float); h = b.shape[0]; t = int(h * (1 - k)); b[t:, :, 3] *= np.linspace(1, 0, h - t)[:, None]; return Image.fromarray(b.astype(np.uint8))


def bt(o, t, x, y, z=1., lat=0, goc=0, mo=1., chan=0, day=0):
    a = bien(im(t), z, lat, goc, mo)
    if day: a = mo_day(a, day)
    (o.c if chan else o.g)(a, x, y)


def rA():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; bt(o, 'g_dung_0', 120, DAT + 4, .8, mo=.4, chan=1, day=.25); anh(o, 'f_dong_0', 150)
    L.append((o, '1. dộng cán rìu: đạo quân đất nung thức dậy'))
    o = O(); [o.q(x + 10, l, 1, True) for x, l in QX]; bt(o, 'g_dung_0', 130, DAT + 6, .95, chan=1); anh(o, 'f_keo_0', 245)
    L.append((o, '2. anh dẫn đầu, cả đạo quân xông lên'))
    o = O(); o.q(300, 0, 3, True, y=DAT - 60, goc=35); o.q(360, 1, 3, True, y=DAT - 30, goc=-30); o.q(410, 2, 8, True); bt(o, 'g_dung_vo_0', 300, DAT + 6, 1.05, chan=1); anh(o, 'b_quet_0', 140)
    L.append((o, '3. đâm xuyên bầy rồi vỡ tung thành mảnh sáng'))
    return L


def rB():
    L = []
    o = O(); [o.q(x + 15, l, 0) for x, l in QX]; bt(o, 'g_su_0', 50, DAT + 4, .55, 1, chan=1); bt(o, 'g_su_0', 225, DAT + 4, .55, chan=1); anh(o, 'c_cam_0', 140)
    L.append((o, '1. cắm rìu, đôi sư tử đá giữ cổng mở mắt'))
    o = O(); [o.q(x + 15, l, 2, True) for x, l in QX]; bt(o, 'g_su_0', 50, DAT + 4, .62, 1, chan=1); bt(o, 'g_su_0', 228, DAT + 4, .62, chan=1); anh(o, 'f_gam_0', 140)
    L.append((o, '2. anh gầm, đôi sư tử gầm theo'))
    o = O(); bt(o, 'g_no_vang_0', 320, DAT + 6, .9, chan=1); bt(o, 'g_su_0', 315, DAT - 30, .78, chan=1); o.q(385, 0, 3, True, y=DAT - 50, goc=40); o.q(420, 2, 8, True); anh(o, 'd_gio_0', 160)
    L.append((o, '3. sư tử vồ, anh bổ, đất nổ vàng'))
    return L


def rC():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; bt(o, 'g_son_than_0', 140, DAT - 10, .85, mo=.4, chan=1, day=.35); anh(o, 'f_vac_0', 140)
    L.append((o, '1. dồn sức, ngọn núi sau lưng thức dậy'))
    o = O(); [o.q(x, l, 1, True) for x, l in QX]; bt(o, 'g_son_than_0', 140, DAT - 6, 1.0, chan=1, day=.3); anh(o, 'd_gio_0', 150)
    L.append((o, '2. Sơn Thần giơ rìu đá cùng lúc với anh'))
    o = O(); bt(o, 'g_son_than_0', 95, DAT - 10, .9, mo=.75, chan=1, day=.3); bt(o, 'g_no_vang_0', 320, DAT + 8, 1.15, chan=1)
    o.q(300, 0, 3, True, y=DAT - 90, goc=50); o.q(370, 1, 3, True, y=DAT - 60, goc=-40); o.q(415, 2, 8, True); anh(o, 'e_cheo_0', 175)
    L.append((o, '3. cả hai cùng bổ: sóng vàng nổ tung cả sân'))
    return L


def rD():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; bt(o, 'g_dinh_0', 140, 75, .5); anh(o, 'f_vac_0', 140); L.append((o, '1. nhấc bổng chiếc đỉnh đồng khổng lồ'))
    o = O(); o.q(280, 0, 0); bt(o, 'g_dinh_0', 345, DAT + 8, .78, chan=1); anh(o, 'b_quet_0', 140); L.append((o, '2. ném xuống, úp gọn cả bầy'))
    o = O(); bt(o, 'g_no_vang_0', 330, DAT + 8, 1.1, chan=1); bt(o, 'g_dinh_0', 330, DAT - 6, .72, chan=1)
    o.q(260, 0, 3, True, y=DAT - 70, goc=-40, lat=1); o.q(410, 1, 3, True, y=DAT - 90, goc=45); anh(o, 'd_gio_0', 205)
    L.append((o, '3. bổ rìu vào đỉnh: tiếng đồng rền, sóng vàng hất tung'))
    return L


def rF():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; bt(o, 'g_dia_mach_0', 215, DAT + 8, .55, chan=1); anh(o, 'd_gio_0', 110); L.append((o, '1. bổ xuống, mạch đất vỡ ra'))
    o = O(); bt(o, 'g_dia_mach_0', 300, DAT + 8, .95, chan=1); o.q(285, 0, 3, True, y=DAT - 120, goc=30); o.q(350, 1, 3, True, y=DAT - 100, goc=-25); o.q(410, 2, 1, True); anh(o, 'f_hat_0', 150)
    L.append((o, '2. mảng đất bật lên, cột sáng vàng phun'))
    o = O()
    for x, z in ((190, .5), (280, .7), (380, .85)): bt(o, 'g_dia_mach_0', x, DAT + 8, z, chan=1)
    o.q(280, 0, 3, True, y=DAT - 140, goc=60); o.q(380, 1, 3, True, y=DAT - 170, goc=-50); anh(o, 'e_cheo_0', 100); L.append((o, '3. ba nhát liền, mạch vàng chạy suốt hàng'))
    return L


def rG():
    L = []
    o = O(); [o.q(x, l, 0) for x, l in QX]; bt(o, 'g_vet_vang_0', 150, DAT - 150, .45, mo=.7); anh(o, 'f_vac_0', 140); L.append((o, '1. rìu hút ánh vàng từ lòng đất'))
    o = O(); [o.q(x, l, 1, True) for x, l in QX]; bt(o, 'g_vet_vang_0', 300, DAT - 85, 1.15); anh(o, 'e_cheo_0', 160); L.append((o, '2. một nhát chém vàng khổng lồ'))
    o = O(); bt(o, 'g_no_vang_0', 330, DAT + 8, 1.15, chan=1); [o.q(x, l, 9, True) for x, l in QX]; anh(o, 'e_cheo_0', 160); L.append((o, '3. vệt chém nổ thành sóng vàng'))
    return L


HANG = [('A. Đạo Quân Đất Nung (Lăng Đất Nung, trụ trấn của vùng Thổ)', 'Anh dộng cán rìu, hàng lính đất nung trong lòng đất thức dậy, thân nứt đầy ánh vàng. Anh kéo rìu dẫn đầu, cả đạo quân giương giáo xông theo, đâm xuyên bầy rồi vỡ tung thành nghìn mảnh sáng.',
         'Đã soát: chưa ai có đạo quân đất nung. Anh vẫn tự lao lên chém, lính chỉ xông theo. Hơi giống: phân thân phi tiêu nam 4 (ở đây là tượng lính, không phải chính anh). Đấu 1 người: cả hàng lao thẳng, né sang bên được.', rA),
        ('B. Thạch Sư Trấn Môn (đôi sư tử đá giữ cổng Trường Thành)', 'Anh cắm rìu, đôi sư tử đá giữ cổng mở mắt vàng rực. Anh gầm, đôi sư tử gầm theo. Sư tử vồ vào bầy, anh bổ xuống cùng lúc, đất nổ thành sóng vàng.',
         'Đã soát: chưa ai có sư tử đá (sư tử lửa của phi tiêu nữ đã bỏ). Có con vật cùng đánh như cáo lửa (phi tiêu nam 5), Hầu Vương (côn nam 5); anh vẫn tự bổ. Đấu 1 người: hai đòn vồ, có tiếng gầm báo trước.', rB),
        ('C. Sơn Thần (ngọn núi sau lưng cùng ra đòn)', 'Anh dồn sức, ngọn núi sau lưng thức dậy thành Sơn Thần bằng đá, mắt vàng, râu là rễ cây. Anh giơ rìu, Sơn Thần giơ rìu đá; cả hai cùng bổ, sóng vàng nổ tung cả sân.',
         'Đã soát: thân lớn đứng sau lưng như Hầu Vương (côn nam 5), nữ thần nước (trượng nữ 5); Sơn Thần đá là mới. Đấu 1 người: đòn rất nặng, ra chậm.', rC),
        ('D. Bá Vương Cử Đỉnh (sức nhấc đỉnh của Bá Vương)', 'Anh nhấc bổng chiếc đỉnh đồng khổng lồ khắc chữ vàng, ném xuống úp gọn cả bầy. Rồi bổ rìu vào đỉnh: tiếng đồng rền vang, sóng vàng hất tung tất cả ra ngoài.',
         'Đã soát: chưa ai có đỉnh đồng. Úp nhốt rồi hất ra là kiểu khống chế mới. Đấu 1 người: nhốt đối thủ một lúc rồi đánh mạnh.', rD),
        ('E. Địa Mạch (mạch đất vàng vỡ ra theo nhát rìu)', 'Anh bổ xuống, mặt đất vỡ thành từng mảng lớn, cột sáng vàng phun lên từ khe nứt, hất bầy lên trời. Ba nhát liền, mạch vàng chạy suốt hàng.',
         'Đã soát: Thổ rìu đã có vết nứt và cọc đá (chiêu K); ở đây là mảng đất bật lên và cột sáng vàng. Đấu 1 người: chạy theo hàng thẳng, né sang bên được.', rF),
        ('F. Hoàng Thổ Trảm (một nhát chém vàng khổng lồ)', 'Rìu hút ánh vàng từ lòng đất, rực lên. Một nhát chém vàng khổng lồ, đá vỡ bay theo vệt chém, rồi vệt chém nổ thành sóng vàng trên đất.',
         'Đã soát: nhát chém lớn giống nhát chém lửa của phi tiêu nữ chiêu 3 và vệt chém đao; khác màu và có đá vỡ. Đấu 1 người: một đòn, tầm rộng.', rG)]
exec(open('gen_ai/ket_qua/tho/phac_rn/phac_rn2.py', encoding='utf8').read().split('def gay')[1].join(['def gay', '']).replace("'Thổ rìu nam Nghiêm Thạch, phác lần 2: 7 hướng, chọn 5'", "'Thổ rìu nam Nghiêm Thạch, phác lần 3: 6 hướng, chọn 5'")
     .replace("'Nặng, dữ, có cảm xúc. Hình vẽ thử cho bản phác; làm thật sẽ liền mạch, đủ 3 hướng, rìu đúng hình gốc.'", "'Mỗi chiêu một hình biểu tượng Thổ thật lớn, rực sáng vàng hổ phách: đá nứt, ánh vàng nóng chảy bên trong. Hình vẽ thử cho bản phác.'")
     .replace('riu_nam_bo5_phac2.png', 'riu_nam_bo5_phac3.png'))
