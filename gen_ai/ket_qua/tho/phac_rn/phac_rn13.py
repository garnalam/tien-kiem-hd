# Bảng phác chiêu 4 rìu nam (23/12), phac_rn13_gen.py; E dùng lại hình bảng chiêu 3. python gen_ai/ket_qua/tho/phac_rn/phac_rn13.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; Z = 1.1; PW, PH = int(384 * Z), int(256 * Z)
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Trống Đồng', 'Mặt trống đồng Đông Sơn khổng lồ trồi lên ngay dưới chân cả bầy. Anh nhảy lên mặt trống, lấy chuôi rìu làm dùi: gõ chuôi, xoay rìu, đập bản lưỡi theo nhịp dồn dập, mỗi nhịp mặt trống hất cả bầy nảy tung lên. Nhát cuối bổ trúng ngôi sao giữa trống, chim Lạc trên hoa văn bay vụt lên trong cột sáng.',
         'KHỐNG CHẾ: nảy tung theo nhịp trống, không con nào kịp đứng vững. Đã soát: chưa ai có trống; vòng âm vàng hơi gần phái đàn.',
         [('r_trong1', '1. trống trồi lên, cả bầy đứng trên mặt trống'), ('r_trong2', '2. chuôi rìu gõ nhịp, quái nảy tung'), ('r_trong3', '3. bổ vào ngôi sao, chim Lạc bay lên')]),
        ('B. Khắc Vách', 'Ba năm anh chỉ bổ một tảng đá. Một vách hổ phách mắt hổ khổng lồ dựng lên sau lưng cả bầy. Anh chạy dọc chân vách, mỗi nhát rìu nện một con lún vào đá, hóa thành phù điêu vàng đang giãy. Rồi một nhát dọc, cả vách tách làm đôi.',
         'KHỐNG CHẾ: ghim từng con vào vách. Đã soát: chưa ai có vách đá, phù điêu; đông cứng rồi vỡ hơi gần tượng băng trượng nam và thủy tinh phi tiêu nữ.',
         [('r_vach1', '1. nện từng con vào vách'), ('r_vach2', '2. quái hóa phù điêu trên vách'), ('r_vach3', '3. một nhát, vách tách đôi')]),
        ('C. Kim Giáp', 'Đồng đội đã mất gửi giáp về cho anh. Anh múa rìu quanh người, mỗi vòng rìu đón một mảnh giáp sáng: vai, ngực, mũ trụ. Đủ bộ thì lưỡi rìu dài ra thành lưỡi sáng khổng lồ. Cả bầy khiếp sợ quỳ rạp, anh quét ba nhát kín sân. Giáp còn trên người vài giây, đòn thường mạnh và rộng hơn.',
         'KHỐNG CHẾ: khiếp sợ, quỳ rạp; kiêm chiêu tăng sức. Đã soát: đao nam Đốt Máu và đao nữ Niết Bàn cũng khoác hiệu ứng lên người để tăng sức, ở đây là giáp và lưỡi rìu khổng lồ.',
         [('r_giap1', '1. vòng rìu đón từng mảnh giáp'), ('r_giap2', '2. đủ giáp, lưỡi rìu hóa khổng lồ, quái quỳ'), ('r_giap3', '3. quét kín sân')]),
        ('D. Đổ Cột Trời', 'Chuyện cổ: cột chống trời ở núi Bất Chu gãy, trời nghiêng đất lệch. Cột vàng chạm mây cao quá màn hình dựng lên giữa trận. Anh đốn hai bên gốc như đốn cây, nhát cuối cột nghiêng, bóng cột phủ xuống bầy rồi đổ rầm. Anh nhảy lên thân cột, kéo rìu chạy dọc, xẻ cột ra thành một đường sáng.',
         'KHỐNG CHẾ: đè ghim dưới thân cột. Đã soát: chưa ai có cột đổ; đè quái hơi gần Trọng Sơn, nhưng Trọng Sơn là sức nặng vô hình, đây là cột ngã theo hướng anh chọn.',
         [('r_cot1', '1. đốn vào gốc cột trời'), ('r_cot2', '2. cột nghiêng, đổ xuống bầy'), ('r_cot3', '3. chạy dọc thân cột, xẻ đôi')]),
        ('E. Chuông Báo Giặc (ý của bảng trước)', 'Anh hất rìu, chuông vàng khổng lồ úp xuống nhốt cả bầy. Anh chạy quanh chuông nện bằng bản lưỡi, chuôi, lưỡi: mỗi nhát một tiếng chuông, quái bên trong choáng run. Nhát cuối chuông nứt rồi nổ tung.',
         'KHỐNG CHẾ: nhốt, choáng theo từng tiếng chuông. Đã soát: chưa ai có chuông; vòng âm vàng hơi gần phái đàn. Nếu chọn A thì nên bỏ E vì cùng là nhạc khí.',
         [('r_chuong1', '1. chuông úp xuống nhốt cả bầy'), ('r_chuong2', '2. nện chuông, quái choáng run'), ('r_chuong3', '3. chuông nứt rồi nổ tung')])]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


KC = 12; RW = 3 * PW + 4 * KC; TOP = 92; RONG = RW - 2 * KC
KH = [(gay(m, 19, RONG), gay(s, 17, RONG)) for t, m, s, a in HANG]
RHs = [36 + 26 * len(a) + 23 * len(b) + 8 + PH + 34 for a, b in KH]
V = Image.new('RGB', (RW, TOP + sum(RHs) + 10), (24, 19, 14)); d = ImageDraw.Draw(V)
d.text((KC + 4, 8), 'Rìu nam Nghiêm Thạch, phác chiêu 4', font=f(32, 1), fill=(255, 225, 160))
d.text((KC + 4, 54), 'Mỗi hướng có đủ: nhát rìu tạo ra hiệu ứng, một hình lớn, một kiểu khống chế riêng, một cú kết. Hình chỉ là phác, làm thật theo người và quái trong game.', font=f(18), fill=(230, 200, 150))
y = TOP
for (t, m, s, a), (la, lb), rh in zip(HANG, KH, RHs):
    d.text((KC + 4, y), t, font=f(26, 1), fill=(255, 210, 120)); yy = y + 36
    for l in la: d.text((KC + 4, yy), l, font=f(19), fill=(240, 235, 225)); yy += 26
    for l in lb: d.text((KC + 4, yy), l, font=f(17), fill=(200, 210, 160)); yy += 23
    yy += 8
    for i, (n, cap) in enumerate(a):
        x = KC + i * (PW + KC); im = Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST); V.paste(im, (x, yy))
        d.rectangle((x, yy + PH, x + PW, yy + PH + 30), fill=(46, 36, 26)); d.text((x + 8, yy + PH + 4), cap, font=f(17), fill=(240, 235, 225))
    y += rh
V.save('gen_ai/tong_hop/riu_nam_chieu4_phac.png'); print(V.size)
