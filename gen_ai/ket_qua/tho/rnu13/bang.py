# Bảng phác 3 ý mới chiêu 5 rìu nữ (24/12). python gen_ai/ket_qua/tho/rnu13/bang.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/rnu13/'; K = 14; PW, PH = 640, 415
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
Y = [('A. Đèn Kéo Quân', ('c1_1', 'c2_1', 'c3_1'), ('Vòng đèn kéo quân dựng lên, bóng kỵ binh chạy trên giấy', 'Đạo quân bóng xông ra khỏi đèn, cùng cô rượt theo địch', 'Cả đạo quân nhập làm một tướng khổng lồ, vung cùng nhịp với rìu của cô'),
      'Luật riêng: cô đánh nhát nào, đạo quân bóng đánh theo nhát ấy.   Địch thoát bằng cách: vừa đánh vừa chạy ngược chiều quân, đừng để bị dồn vào giữa.'),
     ('B. Vạn Nhận', ('a1_1', 'a2_2', 'a3_1'), ('Lưỡi rìu vỡ thành hàng chục mảnh vàng sắc, lướt qua hai bên địch', 'Cô chỉ còn cầm cán, quất cả dòng sông lưỡi dao uốn theo tay', 'Mọi mảnh bay về, ghép thành một lưỡi rìu khổng lồ quét ngang'),
      'Luật riêng: đỡ được cán rìu vẫn phải coi chừng dòng mảnh tới sau nửa nhịp.   Địch thoát bằng cách: áp sát người cô lúc rìu chưa ghép lại.'),
     ('C. Đất Dậy Sóng', ('b1_2', 'b2_3', 'b3_1'), ('Rìu chạm đất, gạch sân gợn lên như mặt nước', 'Cả nền sân cuộn thành ngọn sóng, cô chạy trên đầu sóng', 'Sóng gạch đổ ập xuống cùng nhát rìu'),
      'Luật riêng: nền đất thành biển, ai đứng dưới đất thì chao đảo, còn cô cưỡi được sóng.   Địch thoát bằng cách: nhảy lên đúng lúc sóng tới.')]
W = 3 * PW + 4 * K; RH = 56 + PH + 36 + 46; V = Image.new('RGB', (W, 92 + 3 * RH), (18, 17, 24)); d = ImageDraw.Draw(V)
d.text((K, 6), 'Rìu nữ, chiêu 5: ba ý mới thay Khai Thiên', font=f(38, 1), fill=(255, 214, 110)); d.text((K, 56), 'Vẽ ngay trên map thật, đúng hình nhân vật trong game. Đây là phác từng khoảnh khắc, chưa phải hoạt ảnh.', font=f(21), fill=(205, 200, 190))
for i, (t, P, C, L) in enumerate(Y):
    y = 92 + i * RH; d.text((K, y + 6), t, font=f(33, 1), fill=(255, 222, 130))
    for j, p in enumerate(P):
        x = K + j * (PW + K); V.paste(Image.open(f'{R}{p}_0.png').convert('RGB').crop((0, 0, 256, 166)).resize((PW, PH), Image.NEAREST), (x, y + 56)); z = 21
        while f(z).getlength(C[j]) > PW - 4: z -= 1
        d.text((x, y + 56 + PH + 4), C[j], font=f(z), fill=(240, 236, 226))
    assert f(21, 1).getlength(L) < W - 2 * K, (t, f(21, 1).getlength(L)); d.text((K, y + 56 + PH + 38), L, font=f(21, 1), fill=(150, 214, 190))
V.save('gen_ai/tong_hop/riu_nu_chieu5_ba_y.png'); print(V.size)
