# Bảng phác LẠI chiêu 2 rìu nam (23/12), phac_rn14_gen.py. python gen_ai/ket_qua/tho/phac_rn/phac_rn14.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; PW, PH = 510, 340
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Nhật Thực', 'Anh giơ rìu, lưỡi rìu khuyết che dần mặt trời. Cả sân tối đen, chỉ còn vành lửa vàng khổng lồ trên trời. Trong bóng tối không thấy người, chỉ thấy từng vệt rìu lóe lên ở chỗ này rồi chỗ kia. Nhát cuối mặt trời ló ra, nắng ập xuống, cả bầy cùng đổ.',
         'KHỐNG CHẾ: mù. Quái ôm mắt, đánh loạn, không thấy anh.', 'Đã soát: đao nữ có mặt trời lặn. Ở đây là mặt trời đen, trời tối hẳn.',
         [('r_thuc1', '1. rìu che mặt trời, quái mù'), ('r_thuc2', '2. chỉ thấy vệt rìu trong bóng tối')]),
        ('B. Khai Thiên', 'Chuyện Bàn Cổ cầm rìu bổ đôi hỗn độn thành trời và đất. Khối mây đen vân vàng to như cung điện nuốt chửng cả bầy. Anh chém quanh khối cho vân vàng nứt sáng, rồi một nhát ngang: nửa trên bay lên thành trời, nửa dưới sập xuống thành đất.',
         'KHỐNG CHẾ: nuốt chửng. Quái trôi bên trong, không đánh ra được.', 'Đã soát: trượng nam nhốt trong ngục nước, phi tiêu nữ hút vào thành cát. Ở đây khối bị chẻ đôi.',
         [('r_khai1', '1. hỗn độn nuốt cả bầy'), ('r_khai2', '2. một nhát chẻ đôi trời đất')]),
        ('C. Thao Thiết', 'Rìu đồng cổ nào cũng đúc mặt thú Thao Thiết, con thú tham ăn. Mặt thú đồng khổng lồ hiện ra sau lưng anh và nhai theo tay rìu: hất rìu lên thì hàm mở, bổ xuống thì hàm sập. Ngoạm ba miếng, miếng cuối nghiến nát rồi phun ra.',
         'KHỐNG CHẾ: ngoạm giữ. Quái kẹt giữa hai hàm răng đồng.', 'Đã soát: chưa ai có mặt thú đồng. Nhiều phái có con vật, nhưng đây là hàm răng chạy theo nhát rìu.',
         [('r_thao1', '1. hất rìu, hàm thú mở ra'), ('r_thao2', '2. bổ xuống, hàm sập lại')]),
        ('D. Lật Đất', 'Anh cắm lưỡi rìu xuống mép sân, tì vai bẩy. Cả mặt sân dựng đứng lên như một phiến đá khổng lồ, mặt dưới chạm vân vàng rực. Quái trượt dốc, anh vòng ra sau bổ một nhát, cả phiến lật úp xuống chôn bầy.',
         'KHỐNG CHẾ: trượt rồi chôn dưới phiến đá.', 'Đã soát: chưa ai lật cả mặt đất. Đè quái hơi gần chiêu 1 Trọng Sơn.',
         [('r_lat1', '1. bẩy cả mặt sân lên'), ('r_lat2', '2. sân lật úp, chôn cả bầy')]),
        ('E. Quân Đất Nung', 'Rìu lệnh của tướng thời xưa: giơ rìu là ra quân. Dưới đất vùng Thổ có hàng nghìn lính đất nung đang ngủ. Anh giơ rìu, từng hàng lính sáng vàng đứng dậy, dựng khiên ép từ hai bên. Anh xông vào giữa, chém dọc đường quân mở ra.',
         'KHỐNG CHẾ: ép chặt giữa hai hàng khiên.', 'Đã soát: côn nam, phi tiêu nam có phân thân. Ở đây là cả đội quân, lấy từ truyện vùng Thổ.',
         [('r_quan1', '1. giơ rìu, quân đất nung đứng dậy'), ('r_quan2', '2. hai hàng khiên ép, anh xông giữa')])]


def gay(t, z, rong, b=0):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z, b).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 14; CHU = 480; RW = CHU + 2 * PW + 4 * KC; TOP = 100; RH = PH + 52
V = Image.new('RGB', (RW, TOP + RH * len(HANG)), (16, 18, 28)); d = ImageDraw.Draw(V)
d.text((KC, 8), 'Rìu nam Nghiêm Thạch, chiêu 2 làm lại', font=f(34, 1), fill=(255, 225, 160))
d.text((KC, 58), 'Bốn chiêu kia đã có: đè, treo, hất nảy, dừng thời gian. Năm hướng dưới đều khống chế kiểu khác. Hình chỉ là phác.', font=f(20), fill=(225, 205, 165))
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
        if n == 'r_quan2': im = im.crop((6, 4, im.width - 6, im.height - 4))
        V.paste(im.resize((PW, PH), Image.NEAREST), (x, y)); d.rectangle((x, y + PH, x + PW, y + PH + 32), fill=(40, 36, 32)); d.text((x + 8, y + PH + 3), cap, font=f(19), fill=(240, 235, 225))
    y += RH
V.save('gen_ai/tong_hop/riu_nam_chieu2_moi_phac.png'); print(V.size)
