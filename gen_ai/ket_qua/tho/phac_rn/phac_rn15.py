# Bảng phác chiêu 2 BUFF rìu nam (23/12), phac_rn15_gen.py. python gen_ai/ket_qua/tho/phac_rn/phac_rn15.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; PW, PH = 510, 340
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Rìu Thao Thiết', 'Rìu đồng cổ nào cũng đúc mặt thú Thao Thiết, con thú tham ăn. Anh múa rìu một vòng rồi dộng chuôi: mặt thú đồng khổng lồ trồi lên sau lưng, gầm một tiếng làm cả bầy lùi lại, rồi nhập vào rìu. Lưỡi rìu to gấp ba, có mắt sáng và răng nanh.',
         'BUFF: rìu to, đánh rộng hơn, chém trúng là hút máu.', 'Đã soát: chưa ai có vũ khí hóa thú, chưa ai có hút máu theo từng nhát.',
         [('r_thao1', '1. mặt thú đồng trồi lên, gầm'), ('r_nhap', '2. thú nhập vào rìu, chém hút máu')]),
        ('B. Nhật Thực', 'Anh xoay rìu trên đầu, lưỡi rìu khuyết che dần mặt trời, cả sân tối đen, quái ôm mắt. Anh giật rìu xuống, mặt trời đen viền lửa rơi theo và treo sau lưng anh thành vành sáng lớn. Lưỡi rìu hóa đen, mép cháy trắng vàng.',
         'BUFF: chạy và đánh nhanh hơn, dễ chí mạng. Lúc mở chiêu quái bị mù một nhịp.', 'Đã soát: đao nữ có mặt trời lặn. Ở đây là mặt trời đen, và nó nằm sau lưng người.',
         [('r_thuc1', '1. rìu che mặt trời, trời tối đen'), ('r_vanh', '2. mặt trời đen treo sau lưng anh')]),
        ('C. Quân Đất Nung', 'Rìu lệnh của tướng thời xưa: giơ rìu là ra quân. Dưới đất vùng Thổ có hàng nghìn lính đất nung đang ngủ. Anh dộng chuôi ba nhịp, giơ rìu, từng hàng lính sáng vàng đứng dậy hô vang. Ba viên tướng khổng lồ bước lên dựng khiên quanh anh.',
         'BUFF: khiên cho anh và đồng đội đứng gần. Khiên đỡ đòn thay, vỡ thì hất văng quái.', 'Đã soát: trượng nam có khiên nước, đao nữ có cờ cho cả đội. Ở đây là đội quân đứng ra đỡ.',
         [('r_quan1', '1. giơ rìu, quân đất nung đứng dậy'), ('r_tuong', '2. ba tướng dựng khiên quanh anh')]),
        ('D. Bàn Cổ', 'Người cầm rìu đầu tiên trong thần thoại, bổ đôi trời đất. Anh múa rìu chậm và nặng, mỗi nhịp một phần người khổng lồ ánh sáng hiện ra sau lưng: tay, vai, đầu, cây rìu. Đủ hình thì người khổng lồ làm y hệt từng động tác của anh.',
         'BUFF: mỗi đòn thường có thêm một nhát rìu khổng lồ chém theo.', 'Đã soát: côn nam có Hầu Vương đánh thay. Ở đây người khổng lồ chỉ nhại động tác, anh vẫn là người đánh.',
         [('r_banco1', '1. người khổng lồ hiện ra sau lưng'), ('r_banco2', '2. anh chém, người khổng lồ chém theo')])]


def gay(t, z, rong, b=0):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z, b).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 14; CHU = 480; RW = CHU + 2 * PW + 4 * KC; TOP = 100; RH = PH + 52
V = Image.new('RGB', (RW, TOP + RH * len(HANG)), (16, 18, 28)); d = ImageDraw.Draw(V)
d.text((KC, 8), 'Rìu nam Nghiêm Thạch, chiêu 2: chiêu buff', font=f(34, 1), fill=(255, 225, 160))
d.text((KC, 58), 'Bốn hướng, mỗi hướng tăng sức một kiểu khác nhau. Buff kéo dài vài giây, nhìn vào là biết anh đang mạnh lên. Hình chỉ là phác.', font=f(20), fill=(225, 205, 165))
y = TOP
for t, m, s, k, a in HANG:
    d.line((KC, y - 6, RW - KC, y - 6), fill=(70, 62, 48)); d.text((KC, y), t, font=f(30, 1), fill=(255, 210, 120)); yy = y + 46
    for l in gay(m, 20, CHU - 10): d.text((KC, yy), l, font=f(20), fill=(240, 236, 226)); yy += 27
    yy += 8
    for l in gay(s, 19, CHU - 10, 1): d.text((KC, yy), l, font=f(19, 1), fill=(180, 225, 150)); yy += 26
    yy += 6
    for l in gay(k, 17, CHU - 10): d.text((KC, yy), l, font=f(17), fill=(165, 175, 195)); yy += 23
    assert yy < y + RH - 4, (t, yy - y)
    for i, (n, cap) in enumerate(a):
        x = CHU + 2 * KC + i * (PW + KC); im = Image.open(f'{R}{n}_0.png').convert('RGB')
        V.paste(im.resize((PW, PH), Image.NEAREST), (x, y)); d.rectangle((x, y + PH, x + PW, y + PH + 32), fill=(40, 36, 32)); d.text((x + 8, y + PH + 3), cap, font=f(19), fill=(240, 235, 225))
    y += RH
V.save('gen_ai/tong_hop/riu_nam_chieu2_buff_phac.png'); print(V.size)
