# Bảng phác riêng chiêu 2 buff Nhật Thực rìu nam (user chọn 23/12). python gen_ai/ket_qua/tho/phac_rn/phac_rn16.py
from PIL import Image, ImageDraw, ImageFont
R = 'gen_ai/ket_qua/tho/phac_rn/'; PW, PH = 576, 384; K = 14
f = lambda z, b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf' % ('b' if b else ''), z)
C = [('r_thuc1', '1. Che mặt trời', 'Anh xoay rìu một vòng quanh người rồi hất thẳng lên trời. Lưỡi rìu khuyết trượt qua, mặt trời đen dần, cả sân tối sầm. Quái ôm mắt, mù một nhịp.'),
     ('r_vanh', '2. Kéo mặt trời xuống', 'Anh giật rìu xuống, mặt trời đen viền lửa rơi theo, treo sau lưng thành vành sáng lớn. Lưỡi rìu hóa đen, mép cháy trắng vàng. Sóng sáng quét ra, quái bị đẩy lùi.'),
     ('r_thuc2', '3. Đánh khi đang có buff', 'Bước nhanh hẳn, để lại bóng đen viền vàng. Đòn thường ra nhanh hơn. Trúng chí mạng thì trời chớp tối, một vệt trăng khuyết trắng vàng xé ngang con quái. Hết giờ, vành sáng cháy hết rồi tắt.')]


def gay(t, z, rong):
    ds, d0 = [], ''
    for w in t.split(' '):
        if d0 and f(z).getlength(d0 + ' ' + w) > rong: ds.append(d0); d0 = w
        else: d0 = (d0 + ' ' + w).strip()
    return ds + [d0]


W = 3 * PW + 4 * K; V = Image.new('RGB', (W, 96 + PH + 210), (16, 18, 28)); d = ImageDraw.Draw(V)
d.text((K, 8), 'Rìu nam, chiêu 2: Nhật Thực (buff)', font=f(36, 1), fill=(255, 225, 160)); d.text((K, 58), 'Tăng tốc độ chạy, tốc độ đánh và tỉ lệ chí mạng trong vài giây. Hình chỉ là phác, làm thật theo người và quái trong game.', font=f(21), fill=(225, 205, 165))
for i, (n, t, m) in enumerate(C):
    x = K + i * (PW + K); V.paste(Image.open(f'{R}{n}_0.png').convert('RGB').resize((PW, PH), Image.NEAREST), (x, 96)); d.text((x, 96 + PH + 8), t, font=f(26, 1), fill=(255, 210, 120)); y = 96 + PH + 48
    for l in gay(m, 21, PW - 6): d.text((x, y), l, font=f(21), fill=(240, 236, 226)); y += 29
    assert y < V.height
V.save('gen_ai/tong_hop/riu_nam_chieu2_nhat_thuc_phac.png'); print(V.size)
