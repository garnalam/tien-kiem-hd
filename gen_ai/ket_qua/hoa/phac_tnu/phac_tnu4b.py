# Bảng phác chiêu 4 mới cho phi tiêu nữ Nhật Sa (user 22/12: "Làm lại chiêu 4 ... tôi thấy tệ quá", thay Kính Nắng). 3 hướng, mỗi hướng 4 cảnh.
# Chỉ ghép hình đã gen sẵn trong thư mục này: co giãn, lật, xoay, mờ, nhuộm. python gen_ai/ket_qua/hoa/phac_tnu/phac_tnu4b.py x
import numpy as np
exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tnu5.py', encoding='utf8').read().split('QUAI = ')[0])
Q = ((215, 1, 0), (280, 0, 0), (340, 2, 0), (400, 1, 0))
VAI = {0: -70, 1: -58, 2: -46}      # dấu trên vai: cao bao nhiêu so với chân (ma, khỉ, cóc)


def xq(o, x, l, k=0, h=False, lat=0, w=.75):      # quái xám đi, đứng sững
    a = xam(bien(quai(LO[l], k, h), QZ, lat), w); o.bong(x, DAT, 26); b = a.getbbox(); o.d(a, x - (b[0] + b[2]) / 2, DAT - b[3])


def noi(o, p, q, z=.5, mo=1., t='vet_bay_0'):      # vệt bay của tiêu từ p tới q
    a = im(t); dx, dy = q[0] - p[0], q[1] - p[1]; L_ = np.hypot(dx, dy); a = a.resize((max(4, int(L_)), max(2, int(a.height * z))), 0)
    a = a.rotate(-np.degrees(np.arctan2(dy, dx)), expand=True, resample=0); a = hien(a, mo) if mo < 1 else a; o.g(a, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def hien(a, mo): b = np.array(a).astype(float); b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def xu(o, n_, x0, x1, y0, y1, seed):      # đồng tiền vàng tung / rơi lấp lánh
    r = np.random.RandomState(seed); a = im('no_xu_0')
    for i in range(n_): z = r.randint(16, 30); o.g(a.resize((z, z), 0), r.randint(x0, x1), r.randint(y0, y1))


def rA():
    L = []; V = [(x, DAT + VAI[l]) for x, l, a in Q]
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in Q]; o.ng('p_bao_0', 95); dau(o, *V[0], .75, 1.); L.append((o, '1. cô chỉ từng con, gọi trước chỗ sẽ ném'))
    o = O(); [o.q(x, l, 1, True, lat=a) for x, l, a in Q]; o.ng('b_chi_0', 105)
    for i, v in enumerate(V): dau(o, *v, .62 + .05 * i, .6 + .13 * i)
    L.append((o, '2. dấu tiêu vàng sáng lần lượt trên từng con'))
    o = O(); [o.q(x, l, 1, True, lat=a) for x, l, a in Q]; o.ng('g_vut_0', 95)
    thu = [V[1], V[3], V[0], V[2]]; p0 = (140, 150)
    for i, (p, q) in enumerate(zip([p0] + thu[:2], thu[:3])): noi(o, p, q, .5, .55 + .2 * i)
    for v in thu[2:]: dau(o, *v, .7, .9)
    fx(o, 'trung_cat_0', *thu[0], .45); fx(o, 'trung_cat_0', *thu[1], .45); o.tieu(*thu[2], 3, 1.2, 1); L.append((o, '3. một cú ném: tiêu nảy qua từng dấu, đúng thứ tự đã gọi'))
    o = O(); [o.q(x, l, 5 + i % 3, True, lat=a) for i, (x, l, a) in enumerate(Q)]
    for v in V: fx(o, 'luu_ly_vo_0', *v, .32)
    o.ng('k_truot_0', 150); o.tieu(190, 200, 5, 1.2, 1); L.append((o, '4. dấu nào cũng vỡ đúng chỗ; cô trượt tới bắt tiêu'))
    return L


def rB():
    L = []
    o = O(); fx(o, 'dong_ho_0', 305, 92, .42); [o.q(x, l, 0, lat=a) for x, l, a in Q]; o.ng('e_quy_0', 110); o.tieu(150, DAT - 6, 0, 1.1); L.append((o, '1. cô quỳ chạm tiêu xuống cát, đồng hồ cát hiện'))
    o = O(); fx(o, 'dong_ho_nguoc_0', 305, 92, .42); [xq(o, x, l, 0, lat=a) for x, l, a in Q]
    for i in range(3): o.g(nhuom(im('mua_xu_0').resize((150, 120), 0), (236, 206, 150), .8, .55), 230 + i * 70, 170 - i * 14)
    o.ng('e_chay_0', 150); L.append((o, '2. đồng hồ lật, hạt cát đứng sững: cả bầy đứng im'))
    o = O(); fx(o, 'dong_ho_nguoc_0', 305, 92, .42, mo=.8); [xq(o, x, l, 0, lat=a) for x, l, a in Q[:2]]; [xq(o, x, l, 0, lat=a) for x, l, a in Q[2:]]
    for i, x in enumerate((170, 225)): a_ = nhuom(bien(im('d_quet_0'), 1), (255, 214, 120), .75, .2 + .15 * i); b = a_.getbbox(); o.d(a_, x - (b[0] + b[2]) / 2, DAT - b[3])
    for x, l, a in Q[:3]: fx(o, 'trung_cat_0', x, DAT + VAI[l] + 10, .4, mo=.75)
    o.ng('d_quet_0', 300); L.append((o, '3. chỉ cô còn đi: chém từng con, vết chém treo lại'))
    o = O(); [o.q(x, l, 5 + i % 3, True, lat=a) for i, (x, l, a) in enumerate(Q)]
    for x, l, a in Q: fx(o, 'trung_cat_0', x, DAT + VAI[l] + 10, .55)
    o.g(nhuom(im('mua_xu_0').resize((260, 170), 0), (236, 206, 150), .8, .5), 300, 150); o.ng('e_dung_0', 120, lat=1); L.append((o, '4. cát rơi lại: mọi nhát chém nổ cùng một lúc'))
    return L


def rC():
    L = []; XU = [(170, 70), (250, 40), (330, 78), (390, 36), (290, 120)]
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in Q]; xu(o, 9, 150, 330, 40, 150, 1); o.ng('h_xoe_0', 110); L.append((o, '1. cô hất túi tiền vàng tung lên trời'))
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in Q]
    for x, y in XU: o.g(im('no_xu_0').resize((26, 26), 0), x, y)
    for i, (p, q) in enumerate(zip([(130, 150)] + XU[:3], XU[:4])): noi(o, p, q, .4, .45 + .15 * i)
    o.tieu(*XU[3], 4, 1.0, 1); o.ng('g_vut_0', 95); L.append((o, '2. ném tiêu lên: tiêu nảy từ đồng xu này sang xu khác'))
    o = O(); [o.q(x, l, 2, True, lat=1 if x < 300 else 0) for x, l, a in Q]
    for x, y in XU: o.g(im('no_xu_0').resize((26, 26), 0), x, y + 30)
    for (x, l, a), s in zip(Q, XU[:4]): noi(o, s, (x + 8, DAT + VAI[l]), .35, .6)
    for x, l, a in Q: fx(o, 'trung_cat_0', x, DAT + VAI[l], .4)
    o.ng('e_dung_0', 105); L.append((o, '3. mỗi lần nảy đổi hướng, tiêu đâm xuống từ sau lưng'))
    o = O(); [o.q(x, l, 5 + i % 3, True, lat=a) for i, (x, l, a) in enumerate(Q)]
    xu(o, 14, 190, 420, 120, 250, 2); o.ng('e_bat_0', 150); o.tieu(178, 168, 2, 1.1, 1); L.append((o, '4. tiền rơi lấp lánh, cả bầy khuỵu, cô bắt tiêu'))
    return L


HANG = [('A. Điểm Danh (đúng tật "báo trước" của cô trong truyện)', 'Cô chỉ từng con, gọi trước chỗ mình sẽ ném. Dấu phi tiêu vàng sáng lần lượt trên vai từng con. Một cú ném: tiêu nảy từ con này sang con kia, đúng thứ tự cô đã gọi; dấu nào cũng vỡ đúng chỗ.',
         'Đã soát: chưa ai đóng dấu lên địch rồi cho tiêu nảy dây chuyền qua từng con. Giống bản buff "Lời Báo Trước" (chưa chọn) nhưng nay là đòn đánh.  Đấu 1 người: cô gọi ba chỗ (vai, gối, lưng), tiêu nảy trúng đủ ba.', rA),
        ('B. Cát Treo (cả bầy đứng im trong một nhịp đồng hồ cát)', 'Đồng hồ cát hiện trên đầu bầy rồi lật ngược, hạt cát đứng sững, cả bầy xám đi đứng im. Chỉ cô còn đi: chém từng con, vết chém treo lại; cát rơi thì mọi nhát nổ cùng lúc.',
         'Đã soát: chưa ai làm đứng thời gian. Đồng hồ cát là bản buff B cũ (chưa chọn). Vết chém hiện muộn hơi giống đao nam chiêu 2.  Đấu 1 người: đối thủ đứng im một nhịp, ba nhát nổ cùng lúc.', rB),
        ('C. Mưa Tiền Vàng (tiền của đoàn buôn làm chỗ cho tiêu nảy)', 'Cô hất túi tiền vàng tung lên trời. Ném tiêu lên: tiêu nảy từ đồng xu này sang đồng xu khác, mỗi lần nảy đổi hướng, đâm xuống từ sau lưng địch. Tiền rơi lấp lánh, cả bầy khuỵu, cô bắt tiêu.',
         'Đã soát: chưa ai dùng tiền vàng. Tiêu nảy hơi giống A, nhưng nảy trên xu giữa trời rồi đâm xuống chéo, không chạy qua người địch.  Đấu 1 người: xu chói mắt, tiêu đâm xuống sau lưng đối thủ.', rC)]
KC = 10; RW = 4 * W + 5 * KC; RH = H + 34 + 118; TOP = 84
V = Image.new('RGB', (RW, TOP + RH * 3 + 10), (24, 27, 24)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Hỏa phi tiêu nữ (Nhật Sa), chiêu 4 mới thay Kính Nắng: 3 hướng', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng + đấu 1 người.', font=f(19), fill=(240, 170, 150))
import textwrap
for i, (t, m, s, r) in enumerate(HANG):
    y = TOP + i * RH; d.text((KC + 4, y), t, font=f(25, 1), fill=(255, 200, 110))
    d.text((KC + 4, y + 34), '\n'.join(textwrap.wrap(m, 200)), font=f(18), fill=(235, 235, 225)); d.text((KC + 4, y + 74), '\n'.join(textwrap.wrap(s, 215)), font=f(16), fill=(205, 215, 140))
    for j, (o, c) in enumerate(r()):
        x = KC + j * (W + KC); V.paste(o.v.convert('RGB'), (x, y + 114)); d.rectangle((x, y + 114 + H, x + W - 1, y + 114 + H + 27), fill=(38, 44, 38)); d.text((x + 8, y + 115 + H), c, font=f(16), fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu4_moi_phac.png'); print(V.size)
