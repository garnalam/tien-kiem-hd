# Bảng phác chiêu 3 rìu nam lần 2 (23/12): thế rìu + hình lớn + khống chế (phac_rn12_gen.py). python gen_ai/ket_qua/tho/phac_rn/phac_rn12.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; Z = 1.1; PW, PH = int(384 * Z), int(256 * Z)
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
HANG = [('A. Chuông Báo Giặc', 'Lính gác Trường Thành báo giặc bằng chuông. Anh hất rìu, một quả chuông vàng khổng lồ úp xuống nhốt cả bầy. Anh chạy quanh chuông, nện bằng bản lưỡi, chuôi, lưỡi: mỗi nhát một tiếng chuông, sóng âm vàng dội ra. Nhát cuối chuông nứt rồi nổ tung.',
         'KHỐNG CHẾ: nhốt, choáng run theo từng tiếng chuông. Đã soát: chưa ai có chuông; đàn nam nữ có sóng âm nhưng là lưỡi âm bay, không phải tiếng chuông.',
         [('r_chuong1', '1. chuông vàng úp xuống nhốt cả bầy'), ('r_chuong2', '2. nện rìu vào chuông, quái choáng run'), ('r_chuong3', '3. nhát cuối, chuông nứt rồi nổ tung')]),
        ('B. Đóng Cổng', 'Đêm ấy cánh cổng đóng lại sau lưng anh. Giờ anh là người đóng cổng: chém sang trái, sang phải, mỗi nhát kéo sập một cánh cổng thành bằng vàng, kẹp cứng cả bầy vào giữa. Ánh sáng dồn ở khe cổng. Anh chặt đứt then, cổng bung ra, ánh vàng tràn như lũ.',
         'KHỐNG CHẾ: đẩy dồn lại rồi kẹp cứng, không nhúc nhích được. Đã soát: chưa ai có cổng thành; cảnh thành lớn hơi gần thành ảo ảnh của phi tiêu nữ, nhưng ở đây là hai cánh cửa khép lại.',
         [('r_cong1', '1. hai nhát rìu kéo hai cánh cổng'), ('r_cong2', '2. cổng sập, kẹp cứng cả bầy'), ('r_cong3', '3. chặt then, cổng bung, ánh vàng tràn')]),
        ('C. Rót Vàng', 'Mỗi nhát rìu vẩy ra một dải vàng nóng chảy, uốn lượn như nước. Dải vàng quấn lấy quái, nguội đi thì con nào con nấy thành tượng vàng đứng sững. Anh đi giữa đám tượng, rồi một nhát làm tất cả cùng vỡ, vàng bắn lên như vương miện.',
         'KHỐNG CHẾ: dính chậm dần rồi đông cứng thành tượng. Đã soát: trượng nam có tượng băng, phi tiêu nữ có thủy tinh hổ phách, nên kiểu đông cứng rồi đập vỡ là ĐÃ GẦN; mới ở chất vàng lỏng.',
         [('r_vang1', '1. rìu vẩy ra dải vàng nóng chảy'), ('r_vang2', '2. quái đông thành tượng vàng'), ('r_vang3', '3. một nhát, tất cả cùng vỡ')]),
        ('D. Từ Thạch', 'Đá nam châm là đá của vùng Thổ. Rìu nện xuống, cát sắt đen óng dựng thành những vòng cung lớn theo đường sức nam châm, viền vàng. Binh khí của quái bị hút dính vào rìu, cả bầy treo lơ lửng. Anh vung rìu xuống, chúng đập vào nhau.',
         'KHỐNG CHẾ: tước binh khí, treo lơ lửng, hút đập vào nhau. Đã soát: chưa ai có nam châm, cát sắt; đoạn hút lại hơi gần kiểu gom quái đã nhiều, và treo quái hơi gần Trọng Sơn.',
         [('r_tu1', '1. cát sắt dựng theo đường sức'), ('r_tu2', '2. tước binh khí, treo cả bầy'), ('r_tu3', '3. vung xuống, đập vào nhau')]),
        ('E. Lạn Kha (ván cờ của người đốn củi)', 'Chuyện cổ: người đốn củi xem tiên đánh cờ, xong ván thì cán rìu đã mục. Anh dộng chuôi rìu, bàn cờ tướng vàng trải kín sân, thời gian dừng, mỗi con quái bị khóa vào một ô. Anh đi như quân cờ: thẳng như xe, bẻ góc như mã, nhảy qua đầu như pháo, chém từng con. Thời gian chạy lại, mọi nhát cùng nổ.',
         'KHỐNG CHẾ: dừng thời gian, khóa từng con vào ô. Đã soát: chưa ai có bàn cờ hay dừng thời gian; vết chém nổ muộn cùng lúc gần Múa Hoa Đao và chiêu 2, và là hình lớn trải trên đất như Ngân Hà.',
         [('r_co1', '1. bàn cờ trải ra, quái bị khóa vào ô'), ('r_co2', '2. đi như xe, mã, pháo, chém từng con'), ('r_co3', '3. thời gian chạy lại, mọi nhát cùng nổ')])]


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
d.text((KC + 4, 8), 'Rìu nam Nghiêm Thạch, phác chiêu 3 lần 2', font=f(32, 1), fill=(255, 225, 160))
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
V.save('gen_ai/tong_hop/riu_nam_chieu3_phac2.png'); print(V.size)
