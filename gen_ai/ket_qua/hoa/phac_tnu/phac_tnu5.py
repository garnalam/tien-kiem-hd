# Bảng phác chiêu 5 mới cho phi tiêu nữ Nhật Sa: 3 hướng chiêu BUFF (user 22/12: "chiêu 5 là 1 chiêu buff nào đó siêu mạnh siêu ngầu").
# Chỉ ghép hình đã gen (phac_tnu5_gen.py): co giãn, lật, xoay, mờ, nhuộm. python gen_ai/ket_qua/hoa/phac_tnu/phac_tnu5.py x
import numpy as np
exec(open('gen_ai/ket_qua/hoa/phac_tnu/phac_tnu.py', encoding='utf8').read().split('def r1')[0])


def nhuom(a, k=(255, 236, 170), w=.6, mo=1.):      # nhuộm về một màu (viền sáng, bóng vàng)
    b = np.array(a).astype(float); b[..., :3] += (np.array(k) - b[..., :3]) * w; b[..., 3] *= mo; return Image.fromarray(b.astype(np.uint8))


def xam(a, k=.75):      # nhạt màu, xám đi (bị làm chậm)
    b = np.array(a).astype(float); g = b[..., :3].mean(-1, keepdims=True); b[..., :3] = b[..., :3] * (1 - k) + (g * .9 + 30) * k; return Image.fromarray(b.astype(np.uint8))


def toi(o, k=.45):      # trời tối sầm
    b = np.array(o.v).astype(float); b[..., :3] *= k; o.v = Image.fromarray(b.astype(np.uint8))


def hao(o, t, x, y=DAT, lat=0, z=1.12):      # vành sáng nhật hoa quanh người: bản phóng to nhuộm vàng đặt sau lưng
    a = bien(im(t), 1, lat); g = nhuom(a, (255, 220, 120), .92, .85); g = g.resize((int(g.width * z), int(g.height * z)), 0); b = g.getbbox(); o.d(g, x - (b[0] + b[2]) / 2, y + 3 - b[3])
    return o.ng(t, x, y, lat)


def dau(o, x, y, z=.62, mo=.9):      # dấu tiêu vàng: đúng hình phi tiêu gốc, nhuộm vàng, mờ
    o.g(nhuom(tr.crop((0, 0, 72, 72)).resize((int(72 * z), int(72 * z)), 0), (255, 214, 90), .55, mo), x, y)


QUAI = ((60, 0, 1), (130, 2, 1), (305, 1, 0), (380, 0, 0))


def rA():
    L = []
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in QUAI]; o.ng('m_ngua_0', 215); L.append((o, '1. giữa trưa, cô ngửa mặt lên trời'))
    o = O(); toi(o, .42); fx(o, 'nhat_thuc_0', 215, 92, .62); [o.q(x, l, 0, lat=a) for x, l, a in QUAI]; o.ng('m_ngua_0', 215); L.append((o, '2. mặt trăng che mặt trời, cả sân tối sầm'))
    o = O(); toi(o, .42); fx(o, 'nhat_thuc_0', 215, 70, .42, mo=.8); [o.q(x, l, 0, lat=a) for x, l, a in QUAI]; hao(o, 'm_hao_0', 215); L.append((o, '3. vành nhật hoa bọc lấy cô, mắt rực vàng'))
    o = O(); toi(o, .42); [o.q(x, l, 3, True, lat=1) for x, l in ((300, 1), (380, 0))]; v = hao(o, 'b_nem_0', 130)
    for i in range(5): o.g(nhuom(xo.crop((i * 3 % 16 * 72, 0, i * 3 % 16 * 72 + 72, 72)).resize((97, 97), 0), (255, 220, 120), .5, .14 + .17 * i), 170 + i * 26, 150 - i * 4)
    o.tieu(300, 132, 4, 1.35, 1); L.append((o, '4. suốt lúc buff: mỗi cú ném kéo vệt nhật hoa'))
    return L


def rB():
    L = []
    o = O(); fx(o, 'dong_ho_0', 215, DAT + 4, .95, chan=1); [o.q(x, l, 0, lat=a) for x, l, a in QUAI]; o.ng('e_dung_0', 215); L.append((o, '1. đồng hồ cát khổng lồ dựng sau lưng cô'))
    o = O(); fx(o, 'dong_ho_0', 250, 150, .85, goc=-70); [o.q(x, l, 0, lat=a) for x, l, a in QUAI]; o.ng('n_da_0', 160, DAT - 50); L.append((o, '2. cô xoay người đá lật ngược đồng hồ'))
    o = O(); fx(o, 'dong_ho_nguoc_0', 215, DAT + 4, .95, chan=1)
    for x, l, a in QUAI: a_ = xam(bien(quai(LO[l], 0), QZ, a)); o.bong(x, DAT, 26); b = a_.getbbox(); o.d(a_, x - (b[0] + b[2]) / 2, DAT - b[3])
    o.ng('e_dung_0', 215); L.append((o, '3. cát chảy ngược lên: cả bầy xám đi, chậm hẳn'))
    o = O(); fx(o, 'dong_ho_nguoc_0', 120, 52, .32, mo=.9)
    for x, l, a in ((300, 1, 0), (380, 0, 0)): a_ = xam(bien(quai(LO[l], 1), QZ, a)); o.bong(x, DAT, 26); b = a_.getbbox(); o.d(a_, x - (b[0] + b[2]) / 2, DAT - b[3])
    for i, x in enumerate((60, 95, 130)): a_ = nhuom(bien(im('e_chay_0'), 1), (255, 214, 120), .7, .18 + .14 * i); b = a_.getbbox(); o.d(a_, x - (b[0] + b[2]) / 2, DAT - b[3])
    o.ng('e_chay_0', 175); L.append((o, '4. suốt lúc buff: cô nhanh gấp đôi, để bóng vàng'))
    return L


def rC():
    L = []
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in QUAI[2:]]; o.q(240, 1, 0, lat=0); o.ng('p_bao_0', 110); L.append((o, '1. cô chỉ tay gọi lớn: "vai trái ngươi đấy!"'))
    o = O(); [o.q(x, l, 0, lat=a) for x, l, a in QUAI[2:]]; o.q(240, 1, 0, lat=0); o.ng('p_bao_0', 110)
    for x in (240, 305, 380): dau(o, x - 12, DAT - 66)
    L.append((o, '2. dấu tiêu vàng đóng lên vai từng con'))
    o = O(); [o.q(x, l, 1, lat=a) for x, l, a in QUAI[2:]]; o.q(240, 1, 1, lat=0)
    for x in (240, 305, 380): dau(o, x - 12, DAT - 66, .5, .7)
    v = hao(o, 'b_chi_0', 120); dau(o, v[0] + 120, v[1] + 30, .75, 1.); L.append((o, '3. dấu trên tay cô bừng sáng: buff bắt đầu'))
    o = O(); [o.q(x, l, 3, True, lat=a) for x, l, a in QUAI[2:]]; o.q(240, 1, 3, True, lat=0)
    for x in (240, 305, 380): dau(o, x - 12, DAT - 66, .5, .55); fx(o, 'trung_cat_0', x - 12, DAT - 66, .55)
    for i in range(6): xx = 150 + i * 42; o.tieu(xx, 150 - 50 * np.sin(i / 5 * np.pi), i * 2, 1.0, 1)
    o.ng('b_nem_0', 90); L.append((o, '4. suốt lúc buff: tiêu tự lượn trúng đúng dấu'))
    return L


HANG = [('A. Nhật Thực (cường hóa: trời tối, chỉ cô sáng)', 'Giữa trưa cô ngửa mặt lên trời, mặt trăng trôi vào che mặt trời. Cả sân tối sầm, chỉ còn vành nhật hoa rực vàng bọc lấy người cô. Suốt lúc buff, tiêu kéo vệt nhật hoa, đánh mạnh hơn.',
         'Đã soát: chưa ai dùng nhật thực. Hơi gần đao nam chiêu 3 Đốt Máu (người bừng lửa) và đao nữ (mặt trời lặn), nhưng đây là trời tối giữa trưa, vành sáng viền người, không đổi tóc áo.  Đấu 1 người: trời tối cả sân, đối thủ vẫn rõ.', rA),
        ('B. Cát Chảy Ngược (tăng tốc: thời gian của địch chậm lại)', 'Đồng hồ cát khổng lồ dựng sau lưng cô. Cô xoay người đá lật ngược nó, cát cháy chảy ngược lên trên. Cả bầy xám đi, chậm hẳn; cô nhanh gấp đôi, chạy để lại bóng vàng.',
         'Đã soát: chưa ai dùng đồng hồ cát hay làm chậm thời gian. Bóng vàng hơi giống phân thân phi tiêu nam chiêu 4 nhưng không đánh thay cô.  Đấu 1 người: đối thủ xám đi, cô nhanh hơn rõ.', rB),
        ('C. Lời Báo Trước (khóa mục tiêu, theo tật của cô trong truyện)', 'Cô chỉ tay gọi lớn chỗ mình sẽ ném. Dấu phi tiêu vàng đóng lên vai từng con, dấu trên tay cô bừng sáng. Suốt lúc buff, tiêu ném đi đâu cũng tự lượn trúng đúng dấu, không trượt.',
         'Đã soát: chưa ai dùng dấu đóng lên địch. Gần ý La Bàn Thương Đoàn (bản phác chiêu 2 cũ, khóa hướng) nhưng đây là dấu trên người địch, đúng câu "Ta ném vào vai trái ngươi đấy".  Đấu 1 người: một dấu trên vai trái đối thủ.', rC)]
KC = 10; RW = 4 * W + 5 * KC; RH = H + 34 + 118; TOP = 84
V = Image.new('RGB', (RW, TOP + RH * 3 + 10), (24, 27, 24)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Hỏa phi tiêu nữ (Nhật Sa), chiêu 5 mới: chiêu BUFF, 3 hướng', font=f(32, 1), fill=(255, 236, 190))
d.text((KC + 4, 52), 'Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng + đấu 1 người.', font=f(19), fill=(240, 170, 150))
import textwrap
for i, (t, m, s, r) in enumerate(HANG):
    y = TOP + i * RH; d.text((KC + 4, y), t, font=f(25, 1), fill=(255, 200, 110))
    d.text((KC + 4, y + 34), m, font=f(18), fill=(235, 235, 225)); d.text((KC + 4, y + 62), '\n'.join(textwrap.wrap(s, 190)), font=f(17), fill=(205, 215, 140))
    for j, (o, c) in enumerate(r()):
        x = KC + j * (W + KC); V.paste(o.v.convert('RGB'), (x, y + 114)); d.rectangle((x, y + 114 + H, x + W - 1, y + 114 + H + 27), fill=(38, 44, 38)); d.text((x + 8, y + 115 + H), c, font=f(16), fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu5_buff_phac.png'); print(V.size)
